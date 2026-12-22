# Website checklist: itzprakash910.github.io

Reviewed: 20 December 2026. Scope: a static portfolio on GitHub Pages (HTML, CSS, JavaScript, images, self-hosted fonts). It has no backend, login, database, payments or uploads.

Status key: DONE (already in the project), ADDED (added in this round), ACTION (you need to do it), OPTIONAL, N/A (does not apply to this site).

## 1. Documents used and skipped

Used:
- WEBSITE_SECURITY_SEO_AEO_PLAYBOOK.md: main checklist (section 17), plus the SEO, AEO, privacy and testing sections.
- THE_WEBSITE_PRIVACY___COMPLIANCE_PLAYBOOK.pdf, dpdp-website-checklist.pdf: privacy notice, grievance contact, consent and tracking.
- Website_Launch_Checklist_by_Sundan_Sharma.pdf: Search Console, sitemap, robots.txt, GA4, pre-flight.
- Sundan_-_Website_Security_Checklist.pdf, 5-secutrity-prompt PDF, 27_point_ai_app_security_checklist.pdf: secrets, headers, error handling.
- Vibe-Coded_App_Security_Checklist (Rishabh): XSS, secrets, 10-minute pre-deploy check.
- 103-things-before-shipping-to-production.pdf: frontend and launch items only.
- AEO-GEO-Guide-Hassan-Bhai.pdf: answer-first content, FAQ, AI crawlers, brand consistency.
- Savdhan web attacks guide (6af04...11126c19): account security (passkeys, MFA, ClickFix warning).
- vibe-coding-real-saas-playbook.pdf: only the launch-relevant layers (Git, custom domain, headers, monitoring).
- HEALTH_-_READINESS_AUDIT (.mht): read-only audit method only.

Skipped (not relevant to this site):
- 5_docs_before_you_code.pdf: planning documents for a new app.
- 6af...13f6a889 (BuildMap AI engineering index): RAG, agents and evals, not a website.
- 6af...7d0501c3 (ClaudeDesignStack setup guide): React Bits, MotionSites and unslop tools. The site is hand-written HTML, not React.
- 6af...92613029 (Supabase RLS): the site does not use Supabase.
- Documentary_EP09.mht: only a title and emoji images. The prompt text is missing, so there is nothing to check.

Scanned pages: every PDF has a text layer (checked with pdffonts and per-page text counts). The four short pages of the SaaS playbook (25, 27, 29, 31) were viewed as images. They contain only "Verify" checklist boxes.

## 2. Website checks

| Area | Check | Source | Status | Note |
|---|---|---|---|---|
| Foundations | HTTPS enforced | Playbook 4, Sundan 1 | ACTION | Repo Settings > Pages > Enforce HTTPS ON karein |
| Foundations | One canonical address | Sundan 1 | DONE | canonical tag on every page |
| Foundations | Unique title and description per page | Playbook 11.1, Sundan 1 | DONE | index, privacy and 404 each have their own |
| Foundations | No noindex or Disallow: / on the live site | Sundan 1 | DONE | 404 page is noindex on purpose |
| Foundations | One H1 per indexable page | Playbook 11.1 | DONE | index and privacy |
| Foundations | Real text in HTML, not JavaScript only | Sundan 1, Playbook 11.1 | DONE | static HTML |
| Foundations | lang attribute and hreflang | Playbook 11.1 | DONE | en, with x-default |
| Crawling | robots.txt with sitemap line | Sundan 5, Playbook 11.2 | DONE | |
| Crawling | AI crawler policy written | Playbook 12.3, Hassan step 2 | DONE | Search and answer bots allowed. Training bots blocked (a policy choice; delete the block to allow them) |
| Crawling | sitemap.xml lists indexable pages only | Sundan 3, Playbook 11.2 | DONE | home and privacy; 404 excluded |
| Crawling | Sitemap submitted, status Success | Sundan 3 | ACTION | Search Console > Sitemaps |
| Crawling | Search Console verified | Sundan 2 | DONE | meta tag in index.html |
| Crawling | Bing Webmaster Tools verified | Playbook 11.7, Hassan step 2 | ACTION | GSC se import kar sakte hain |
| Crawling | Request indexing for home and privacy | Sundan 2 | ACTION | URL Inspection |
| Structured data | Person, WebSite, ProfilePage match visible content | Playbook 11.3, Sundan 7 | DONE | every fact is on the page |
| Structured data | FAQPage with the visible FAQ | Hassan step 3, Playbook 12.1 | ADDED | 5 questions; visible text and schema are generated from one list |
| Structured data | sameAs lists every public profile | Playbook 11.6, 12.2 | DONE | Instagram, Facebook, GitHub, Telegram, nchat |
| Structured data | Rich Results Test | Playbook 11.3 | ACTION | paste the home URL into Google's Rich Results Test |
| AEO and GEO | Direct answers under headings | Hassan step 3, Playbook 12.1 | DONE | lede and FAQ |
| AEO and GEO | llms.txt | Hassan step 5, Playbook 12.4 | DONE (optional) | not a ranking trick |
| AEO and GEO | Monthly check of 30 buyer-style questions | Hassan step 1, Playbook 12.6 | ACTION | keep a sheet for ChatGPT, Perplexity, Gemini and Claude |
| AEO and GEO | Same name, role and location on every profile | Hassan step 4, Playbook 12.2 | ACTION | add the website link to Instagram, Facebook, GitHub and Telegram bios |
| Performance | Core Web Vitals in target (LCP 2.5 s, INP 200 ms, CLS 0.1) | Playbook 11.4, Sundan launch 4 | DONE | PageSpeed mobile was 99 before this round; re-test after deploy |
| Performance | Fonts self-hosted, font-display swap | Playbook 11.4, 7 | DONE | |
| Performance | Images: WebP with JPEG fallback, srcset, width and height | Playbook 11.1, 11.4 | ADDED | avatar in WebP |
| Performance | No render-blocking external CSS or JS | Playbook 11.4 | DONE | |
| Performance | Long cache for static assets | Playbook 11.4 | N/A | GitHub Pages sets the cache headers |
| Security | No secrets in frontend or repo | Vibe 10-minute check, Sundan 1, 27-point 11 | DONE | secret scan run, no matches |
| Security | .gitignore covers .env | Playbook 5.10 | ADDED | |
| Security | No innerHTML, eval or document.write | Vibe XSS, Playbook 3 | DONE | grep found none |
| Security | Content Security Policy | Playbook 4, Sundan 5 | ADDED | meta tag with sha256 hashes; no unsafe-inline. Frame rules need headers (see below) |
| Security | Referrer-Policy | Playbook 4 | ADDED | meta tag |
| Security | HSTS, X-Frame-Options, X-Content-Type-Options, Permissions-Policy | Playbook 4, 27-point 14 | OPTIONAL | GitHub Pages does not let us set these. They need a custom domain behind Cloudflare. Check with securityheaders.com |
| Security | security.txt with contact and future Expires | Playbook 4 | ADDED | /.well-known/security.txt |
| Security | Friendly 404 page, no stack trace | 103 things 40, 27-point 5 | ADDED | 404.html |
| Security | No package manager, no third-party scripts | Playbook 7, Savdhan npm | N/A | nothing to audit; fonts and icons are self-hosted or inline |
| Security | Account security: MFA or passkeys on GitHub, Google, email and domain | Playbook 5, Savdhan 02, Vibe | ACTION | most important item; GitHub par 2FA ya passkey on karein |
| Security | Backups: repo on GitHub plus a local zip | 103 things 6-7, Playbook 8 | DONE | keep the zip in a safe place |
| Security | Uptime monitoring (external, free) | 103 things 36, Vibe 14 | OPTIONAL | any free uptime checker |
| Privacy | Privacy notice live and linked in the footer | Privacy playbook 1, DPDP 1, Playbook 5.7 | ADDED | privacy.html |
| Privacy | Contact for privacy questions named | DPDP 3, Privacy playbook 3, Playbook 5.6 | ADDED | name and email on the privacy page |
| Privacy | Data inventory (what is collected, where) | Privacy playbook 1, Playbook 5.1 | DONE | no forms; only the theme choice in local storage |
| Privacy | Cookies and trackers audit | Privacy playbook 4 | DONE | none set |
| Privacy | Consent banner for analytics | Privacy playbook 4, DPDP 2 | ADDED | shows only when an analytics ID is set; Accept and Reject look the same |
| Privacy | Google Analytics 4 | Sundan launch 4 | ACTION | GA4 ka G-ID mujhe dein, main dono pages par enable kar dunga |
| Privacy | Meta Pixel | Sundan launch 6 | N/A | there are no ads; add it later with consent |
| Privacy | Terms and e-commerce disclosures | Privacy playbook 5-6, DPDP bonus | N/A | nothing is sold |
| Privacy | Children's data | DPDP 5, Privacy playbook 7 | N/A | the privacy page says the site is not for children |
| Privacy | Short incident plan | Playbook 8, DPDP 7 | ACTION | write down who checks what, and when you notify people |
| Growth | UTM tags on reels and posts | Sundan launch 7 | ACTION | do this when you start posting links |
| Growth | Internal links, no orphan pages | Sundan launch 5, Playbook 11.1 | DONE | nav, FAQ and footer link to every section |
| Growth | Breadcrumbs | Playbook 11.1 | N/A | the site has only two levels |
| Growth | Backlinks and directories | Sundan launch 6, Playbook 11.6 | ACTION | keep sharing genuine content |
| Accessibility | Skip link, visible focus, labels, reduced motion | Playbook 15 | DONE | |
| Accessibility | Touch targets of 44 px or more | Playbook 15 | DONE | icon buttons, pills, footer links |
| Accessibility | Contrast 4.5:1 or more | Playbook 15 | DONE | checked on the text and button colours |
| Accessibility | Live region for the share message | Playbook 15 | ADDED | aria-live on the share label |
| Accessibility | Lighthouse accessibility score | Playbook 9 | ACTION | run it after deploy |

## 3. Your actions, in order

1. Turn on 2FA or passkeys on GitHub, Google and your email (most important).
2. Repo Settings > Pages > Enforce HTTPS ON.
3. Push the new files, then check https://itzprakash910.github.io/privacy.html, /404 (try a wrong URL) and /.well-known/security.txt.
4. Search Console: confirm the sitemap status is Success, then run URL Inspection on the home page and the privacy page.
5. Bing Webmaster Tools: verify the site.
6. Rich Results Test, PageSpeed Insights and Lighthouse on the live home page.
7. Browser console on the live page: there should be no CSP errors. If one appears, tell me the message.
8. Optional: send me your GA4 measurement ID to turn on analytics (the banner will appear automatically).
9. Optional: decide whether training crawlers (GPTBot, ClaudeBot, CCBot, Google-Extended) should stay blocked in robots.txt.
10. Monthly: check the 30-question AI visibility sheet.

## 4. Verification in this round

- JSON-LD parses, and the 5 FAQ questions and answers match the visible text exactly.
- Tag structure is valid on index, privacy and 404.
- No local file or anchor is missing.
- CSP hashes match every inline script and style, and 'unsafe-inline' is not used.
- Secret scan (playbook pattern) found nothing.
- No innerHTML, outerHTML, insertAdjacentHTML, document.write or eval.
- Inline JavaScript passes a syntax check (node --check).

Not run here (needs the live site): PageSpeed, Lighthouse, Rich Results Test, securityheaders.com, SSL Labs, and a real phone test.

## 5. Round 3: new uploads (token, KILA, RAFTAAR, KHARCHA, LOCK)

Documents:
- Used: Token chori guide (be133063), 10 security attacks / KILA (f731a2ec), RAFTAAR speed guide (c2b5c819), KHARCHA cost guide (a1a5b988), LOCK 18-checks prompt (b828570c).
- Skipped as exact duplicates (same md5 as files already reviewed): 103-things_1, 11126c19_1, 13f6a889_1, b828570c_1.
- Scanned pages: none. Every page has a text layer, and no page has less than 120 characters of text.
- Not relevant to this site: SAP news report inside the Token guide (a company incident, nothing to change here).

| Area | Check | Source | Status | Note |
|---|---|---|---|---|
| Security | Git history scanned: all branches, 15 commits | LOCK 17, Playbook 5.10 | DONE | no keys, tokens or passwords found; no .env file was ever committed |
| Security | Old duplicate verification file in history | LOCK 14 | DONE | a "(3)" copy of the Google file was deleted from the repo earlier. It is not a secret, so keep only the file in use |
| Security | Frame buster (JavaScript) | KILA 10 | ADDED (partial) | GitHub Pages cannot send frame-ancestors, so this is a JavaScript fallback |
| Security | Clickjacking via frame-ancestors 'none' header | KILA 10, LOCK 11 | OPTIONAL | needs a custom domain behind Cloudflare |
| Security | Sign out unknown devices (Google, Instagram, WhatsApp) | Token guide 2-4 | ACTION | Google: g.co/mydevices; Instagram: Accounts Center > Where you're logged in; WhatsApp: Linked devices |
| Security | Passkeys on Google, Instagram, WhatsApp | Token guide 5, KILA 8 | ACTION | a passkey stops fake login pages, but not malware, so clean the PC too |
| Security | Remove cracked software, mod apps and unknown browser extensions, then run a scan | Token guide 1 | ACTION | this is the first step in stopping token theft |
| Security | Admin, login, user data, database, CORS, uploads, server-side checks | LOCK 3, 4, 6, 8, 9, 10, 15, 16; KHARCHA 3 | N/A | the site has no backend |
| Security | Server-side form validation | LOCK 5 | N/A | no forms; if you add one later, use a service that validates on its side |
| Security | Dependency audit | LOCK 13 | N/A | no packages |
| Cost | Spend limit or usage alert on hosting | KHARCHA 1 | ACTION if you move to paid hosting | GitHub Pages is not billed per use. Check GitHub's limits in its docs |
| Cost | Recursion guard and budget for functions | KHARCHA 5 | N/A | no functions |
| Cost | SMS or marketing consent | KHARCHA 4 | N/A | no SMS and no waitlist |
| Accessibility | Alt text, keyboard navigation, labels, contrast | KHARCHA 2 | DONE | Lighthouse run is still an action |
| Performance | Lazy-load images below the first screen | RAFTAAR 5 | ADDED | avatar has loading="lazy" |
| Performance | Self-hosted fonts, few weights, font-display swap | RAFTAAR 6 | DONE | 5 font files only |
| Performance | AVIF with WebP fallback | RAFTAAR 4 | N/A (not needed) | the avatar is about 20 KB in WebP; AVIF would save very little |
| Performance | Brotli, CDN and cache headers | RAFTAAR 7-9 | N/A | GitHub Pages controls these |
| Performance | Third-party scripts loaded after the page | RAFTAAR 12 | DONE | analytics is off; it loads only after consent |
| Performance | Real-user Core Web Vitals tracking | RAFTAAR 29 | OPTIONAL | add web-vitals together with GA4 later |
| Performance | Test on a slow phone (4x CPU, slow 4G) | RAFTAAR 30 | ACTION | Chrome DevTools > Performance |
| Performance | Skeletons, streaming, pagination, database, Redis, queues | RAFTAAR 1-3, 14, 16-28 | N/A | the site has no dynamic data |
| Audit | LOCK 18-point review | LOCK 1-18 | DONE | 1, 2, 7, 12, 14 DONE; 11 partial (headers); 3-6, 8-10, 13, 15, 16 N/A; 17 DONE (history scan); 18 is this file |

Note on the Token guide's myths: 2FA does not stop a token that was stolen after login, and incognito does not stop malware. Passkeys and device sign-out are the real protection.

## 6. UI v3: home page header, buttons and footer

- Header: monogram brand, six navigation links, one primary "Say hello" button, and icon buttons for theme and menu. Below 52rem the navigation becomes a dropdown, so nothing overflows on tablets.
- Active section: the nav link of the section in view is highlighted (aria-current), on both desktop and mobile.
- Buttons: one system for all buttons. Minimum 44 px height, visible focus ring, hover state, and an arrow icon on the main call to action.
- Footer: brand with social icon buttons, Explore links, a contact column, and a bottom bar with the privacy link and back-to-top button. Single column on mobile, three columns on desktop.
- Bug fixed: theme and menu icons were both visible because the hidden attribute does not apply to SVG via the JavaScript property. Now the attribute is toggled correctly.
- Browser checks (Chromium, local HTTP): no horizontal overflow at 375, 820 and 1280 px; no console errors or warnings; menu, theme switch and footer tested in light and dark.

## 7. Round 4: buttons, duplicate links and footer lists

- Hero: the two buttons sit side by side with equal width on mobile, on one line each.
- Profile card: "Message" is one line, not wrapped. Share profile sits next to it.
- Duplicate links removed: the hero text row of social links (Instagram, Facebook, GitHub, Telegram, Email), the profile's Telegram and Email pills (Telegram is the Message button; Email is in Contact), and the footer's Telegram and Email icons (they are in "Get in touch"). The full contact list is still in the Contact section.
- Footer: Explore links in two columns on mobile, three social icon buttons, and one "Get in touch" list.
- Checked in Chromium at 375 px in dark mode and at 1280 px: no horizontal overflow, no console errors.

## 8. Round 5: reel checklist, private data and the contact form

Based on the reels you shared (backend mistakes, vibe-coding failures, AEO and GEO). Items that do not apply to a static site are marked N/A.

| Reel item | Status | Note |
|---|---|---|
| 01 API keys in the frontend | DONE | No secret keys. The Web3Forms access key is public by design; rotate it in the Web3Forms dashboard if it ever leaks |
| 02, 05, 11, 12, 15-18 Auth, role checks, password hashing, sessions, JWT, IDOR | N/A | No login, no accounts, no user data |
| 03, 07 SQL injection | N/A | No database |
| 04 XSS, no input sanitising | DONE | Form input is written with textContent only; no innerHTML, outerHTML, eval or document.write |
| 06, 09 CORS, insecure CORS | N/A | One cross-origin call, to the form API, allowed only in the CSP connect-src |
| 07 .env pushed to GitHub | DONE | No .env files; .gitignore covers them; git history scanned, no keys |
| 08 No rate limit, DDoS | PARTIAL | 30-second cooldown and a honeypot on the form. Server-side limits are the form provider's; check its dashboard |
| 10 Outdated npm packages | N/A | No packages |
| 11-13 Database schema, N+1, caching | N/A | Static files on GitHub Pages' CDN |
| 14 Zero error handling | DONE | Friendly messages for validation, network and API errors; friendly 404 page |
| 15 No logs or monitoring | PARTIAL | Form submissions are kept in the form provider's dashboard. Optional uptime monitor |
| 16 No backups or rollback | DONE | Git history plus a zip copy. Roll back with git revert |
| 17 No tests | DONE | scripts/check_site.py runs before each push; the form was also tested in a browser |
| 18 Copy-paste, no structure | DONE | One template and one build pipeline, described in the README |
| 19 A prompt fix creates new bugs | DONE | Every change was checked: JS syntax, CSP hashes, browser tests |
| Backend: long password, body size | DONE | Form fields have maxlength: name 80, email 120, message 1000 |
| Backend: debug mode, stack traces | N/A | Only generic messages are shown |
| Prompt 2: sensitive data in logs or third parties | DONE | The form sends only name, email, subject and message. No passwords, OTPs or bank data |
| Prompt 3: safe errors | PARTIAL | Users see a generic message. No reference ID, because there is no server log |
| Prompt 4: price on server | N/A | Nothing is sold |
| Private contact details | DONE | The personal email was removed from every page, structured data, FAQ, llms.txt, security.txt and the privacy page. The postal code was removed. Village, district and state stay for local search |
| Security headers | PARTIAL | CSP and referrer policy are set. HSTS, X-Frame-Options and Permissions-Policy need a custom domain behind Cloudflare |
| Privacy: consent for the form | DONE | The consent box is unticked by default and the privacy page explains what is sent, to whom and why |
| Form accessibility | DONE | Labels, aria-invalid, aria-describedby, live messages, focus moves to the first error |

ACTION: Telegram and Instagram stay public, so scammers may still send DMs. In Telegram, hide your phone number and limit who can message you. Never share OTPs or money with anyone who contacts you first.
ACTION: old commits still contain the email address in git history. Rewriting history with git filter-repo is possible but changes every commit ID. Only do it if you are sure.

## 9. Round 6: consent box fixed to the bottom of the screen

- Cause: the form's consent box and the analytics banner both used the class "consent". The banner's CSS (position: fixed, bottom: 0) was also applied to the form, so the checkbox stuck to the bottom of the screen and did not move when ticked.
- Fix: the form now uses the class "form-consent". The check script fails the build if the class "consent" is used anywhere except the analytics banner.
- Browser check at 375 px: the form consent box is position static, it moves with the form, it can be ticked and unticked, and the only fixed element on the page is the hidden analytics banner.

## 10. Round 7: SEO, AEO, GEO, AIO and SXO

| Term | What it means | What the site does now | Still to do (ACTION) |
|---|---|---|---|
| SEO (search engine optimisation) | Pages rank in Google and Bing results | Unique title and description on every page, canonical tags, sitemap with images, robots.txt, mobile layout, fast static pages | Check Search Console Performance once a week. Bing Webmaster Tools |
| AEO (answer engine optimisation) | Short, direct answers that search engines can quote | FAQ with 8 questions. Each question is an H3 and each answer is 25 to 80 words. FAQPage schema is generated from the same list, and the check script fails if they differ | Add a new question when people ask one in DMs or comments |
| GEO (generative engine optimisation) | AI answers mention and cite the site | llms.txt with a summary, key facts and FAQ. Visible quick facts. Named sources through sameAs and rel="me". The last-updated date is visible | Test 30 questions on ChatGPT, Perplexity, Gemini and Claude each month and record the answers |
| AIO (AI optimisation) | AI tools describe the person and brand accurately | One name, one role list and one location on the site, in schema and in llms.txt. PresetHub is linked as its own WebSite entity with the same creator. AI crawler policy in robots.txt | Keep the same bio on Instagram, Facebook, GitHub and Telegram. Optional: create a Wikidata item for the person |
| SXO (search experience optimisation) | The visit is fast, clear and easy to act on | Static HTML, WebP image, self-hosted fonts, clear Contact form, one main call to action per section, reduced-motion support | Test on a real phone and check PageSpeed after each deploy |

Checked by scripts/check_site.py: the FAQ on the page matches the FAQPage schema, there are at least 8 questions, every answer has 25 to 80 words, the PresetHub WebSite entity is present, and the crawler files exist.

Contact form status: the form works only after the Web3Forms access key is added to the contact-access-key meta tag in index.html and privacy.html. Until then it shows "The contact form is not active yet" and no message is sent.
