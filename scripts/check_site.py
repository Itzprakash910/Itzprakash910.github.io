#!/usr/bin/env python3
"""Checks the site before you push it. Standard library only.

Run from the repo folder:  python3 scripts/check_site.py
It exits with status 1 if any check fails.
"""
import base64, hashlib, json, os, re, sys
from html import unescape as _u
import html as htmlmod
from html.parser import HTMLParser

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PAGES = ['index.html', 'privacy.html', '404.html']
TEXT_EXT = ('.html', '.txt', '.xml', '.md', '.json', '.webmanifest', '.sh', '.py')
problems = []


def fail(msg):
    problems.append(msg)


def read(path):
    return open(os.path.join(ROOT, path), encoding='utf-8').read()


# 1. Private data and secrets must not be published
EMAIL_RE = re.compile(r'[A-Za-z0-9._%+-]{3,}@[A-Za-z0-9-]+\.[a-z]{2,}')
SECRET_RE = re.compile(r'(AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|github_pat_|-----BEGIN [A-Z ]*PRIVATE KEY-----)')
for root, dirs, files in os.walk(ROOT):
    if '.git' in root:
        continue
    for name in files:
        if not name.endswith(TEXT_EXT) or name == 'check_site.py':
            continue
        path = os.path.relpath(os.path.join(root, name), ROOT)
        text = open(os.path.join(root, name), encoding='utf-8', errors='ignore').read()
        if EMAIL_RE.search(text):
            fail(f'email address found in {path}')
        if re.search(r'\b471625\b', text):
            fail(f'postal code found in {path}')
        if SECRET_RE.search(text):
            fail(f'secret-like string in {path}')


class Tags(HTMLParser):
    void = {'meta', 'link', 'img', 'br', 'input', 'hr', 'source', 'path'}

    def __init__(self):
        super().__init__()
        self.refs, self.ids, self.stack, self.bad = [], set(), [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'):
            self.ids.add(a['id'])
        for key in ('href', 'src'):
            if a.get(key):
                self.refs.append(a[key])
        if tag not in self.void:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.void:
            return
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
        else:
            self.bad.append(tag)


# 2. Pages: unsafe DOM use, CSP hashes, JSON-LD, local files, form and honeypot
for page in PAGES:
    html = read(page)
    if re.search(r'innerHTML|outerHTML|insertAdjacentHTML|document\.write|\beval\(', html):
        fail(f'unsafe DOM sink in {page}')
    if '{{' in html:
        fail(f'unfilled template placeholder in {page}')
    if not re.search(r'<!DOCTYPE html>', html, re.I):
        fail(f'{page}: missing doctype')

    tags = Tags()
    tags.feed(html)
    if tags.bad or tags.stack:
        fail(f'{page}: unbalanced tags {tags.bad or tags.stack}')
    for ref in tags.refs:
        if ref.startswith(('http', 'mailto:', 'tel:', '#')):
            continue
        path = ref.split('#')[0].split('?')[0]
        if path and not os.path.exists(os.path.join(ROOT, path)):
            fail(f'{page}: missing file {ref}')
    for srcset in re.findall(r'srcset="([^"]+)"', html):
        for part in srcset.split(','):
            item = part.strip().split(' ')[0]
            if item and not os.path.exists(os.path.join(ROOT, item)):
                fail(f'{page}: missing srcset file {item}')
    for font in re.findall(r'url\("([^"]+)"\)', html):
        if not os.path.exists(os.path.join(ROOT, font)):
            fail(f'{page}: missing font {font}')

    csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', html)
    if not csp:
        fail(f'{page}: no Content-Security-Policy')
        continue
    csp = csp.group(1)
    if "'unsafe-inline'" in csp:
        fail(f'{page}: unsafe-inline in CSP')
    for required in ("object-src 'none'", "base-uri 'self'", "form-action 'none'",
                     "frame-src 'none'", "worker-src 'none'",
                     "upgrade-insecure-requests"):
        if required not in csp:
            fail(f'{page}: missing CSP directive {required}')
    blocks = [m.group(2) for m in re.finditer(r'<script((?:\s[^>]*)?)>([\s\S]*?)</script>', html)
              if 'src=' not in (m.group(1) or '') and 'ld+json' not in (m.group(1) or '')]
    blocks += re.findall(r'<style>([\s\S]*?)</style>', html)
    for block in blocks:
        digest = "'sha256-" + base64.b64encode(hashlib.sha256(block.encode()).digest()).decode() + "'"
        if digest not in csp:
            fail(f'{page}: inline block not allowed by CSP (rebuild the site after editing scripts)')
    for m in re.finditer(r'<script type="application/ld\+json">([\s\S]*?)</script>', html):
        try:
            json.loads(m.group(1))
        except ValueError as err:
            fail(f'{page}: invalid JSON-LD ({err})')

    if page == 'index.html':
        if html.count('class="consent"') != 1:
            fail('class "consent" must belong to the analytics banner only (form uses form-consent)')
        for needed in ['id="contact-form"', 'id="f-website"', 'name="contact-access-key"',
                       'https://api.web3forms.com/submit', 'id="consent-bar"']:
            if needed not in html:
                fail(f'index.html: missing {needed}')
        consent = re.search(r'<input id="f-consent"[^>]*>', html)
        if not consent or ' checked' in consent.group(0):
            fail('consent checkbox missing or ticked by default')
        honeypot = re.search(r'<div class="hp"[^>]*>', html)
        if not honeypot or 'aria-hidden="true"' not in honeypot.group(0):
            fail('honeypot field is not hidden from screen readers')
        for anchor in set(re.findall(r'href="#([^"#]+)"', html)):
            if anchor not in tags.ids and anchor not in ('top', 'main'):
                fail(f'index.html: broken anchor #{anchor}')
        graph = []
        for m in re.finditer(r'<script type="application/ld\+json">([\s\S]*?)</script>', html):
            graph += json.loads(m.group(1)).get('@graph', [])
        faq = [g for g in graph if g.get('@type') == 'FAQPage']
        if len(faq) != 1:
            fail('index.html: expected one FAQPage in JSON-LD')
        else:
            schema_items = [(q['name'], q['acceptedAnswer']['text']) for q in faq[0]['mainEntity']]
            visible = re.findall(r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', html, re.S)
            visible = [(htmlmod.unescape(q), htmlmod.unescape(a)) for q, a in visible]
            if visible != schema_items:
                fail('FAQ on the page does not match the FAQPage JSON-LD')
            if len(visible) < 8:
                fail(f'FAQ has {len(visible)} questions; keep at least 8')
            for q, a in visible:
                words = len(a.split())
                if words < 25 or words > 80:
                    fail(f'FAQ answer for "{q}" has {words} words; keep 25 to 80 for direct answers')
        if not any(g.get('@type') == 'WebSite' and 'presethub' in g.get('url', '') for g in graph):
            fail('PresetHub WebSite entity missing from JSON-LD')
        if html.count('<h1') != 1:
            fail(f'index.html: expected one h1, found {html.count("<h1")}')

# 3. Crawler and security files
robots = read('robots.txt')
if 'Sitemap:' not in robots:
    fail('robots.txt has no Sitemap line')
for ai_file in ('llms.txt', 'llms-full.txt'):
    if not os.path.exists(os.path.join(ROOT, ai_file)):
        fail(f'{ai_file} is missing')
if 'llms.txt' not in read('index.html'):
    fail('index.html does not link to llms.txt')
if not os.path.exists(os.path.join(ROOT, '.well-known', 'security.txt')):
    fail('.well-known/security.txt is missing')
if not os.path.exists(os.path.join(ROOT, '.nojekyll')):
    fail('.nojekyll is missing (GitHub Pages would run Jekyll)')
if not os.path.exists(os.path.join(ROOT, '.gitignore')) or '.env' not in read('.gitignore'):
    fail('.gitignore must ignore .env files')

print('Checks run on', ROOT)
if problems:
    for item in problems:
        print('FAIL:', item)
    sys.exit(1)
print('PASS: all checks passed')
