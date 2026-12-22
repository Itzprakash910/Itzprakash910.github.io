# Itzprakash910.github.io

Personal portfolio of Omprakash Ahirwar. A static site for GitHub Pages: no backend, no database, no login.

Live site: https://itzprakash910.github.io

## Files

- `index.html`: the home page (profile card, skills, work, writing, FAQ, contact)
- `privacy.html`: privacy notice
- `404.html`: friendly error page (not indexed)
- `fonts/`: self-hosted Bricolage Grotesque and IBM Plex Sans (SIL Open Font License, licence files included)
- `avatar-320.jpg`, `avatar-480.jpg` and `.webp` versions: profile photo for different screens
- `aimprakash.jpg`: full portrait, used in structured data
- `og-image.jpg`: social share preview (1200x630)
- `icon-32.png`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png`, `site.webmanifest`: icons and app manifest
- `robots.txt`, `sitemap.xml`: crawler files (AI crawler policy is inside robots.txt)
- `llms.txt`: short summary and FAQ for AI tools
- `llms-full.txt`: complete public profile data for AI tools
- `.well-known/security.txt`: security contact
- `googlebd85aa1dfde78f37.html`: Google Search Console verification file. Keep it.
- `CHECKLIST.md`: review of the website against the checklists, with actions
- `.nojekyll`, `.gitignore`, `push.sh`

Icons are inline SVG paths from Font Awesome Free (CC BY 4.0).

## Analytics

Analytics is off. To turn it on, set `GA_MEASUREMENT_ID` in the script of `index.html` and `privacy.html`. A consent banner then appears, and nothing loads until a visitor accepts.

## Contact form

The form sends messages through Web3Forms. Sign up with your own email at web3forms.com, copy the access key, and put it in the `contact-access-key` meta tag in `index.html` and `privacy.html`:

    sed -i 's|name="contact-access-key" content=""|name="contact-access-key" content="YOUR_KEY"|' index.html

The key lives in a meta tag, not in the script, so changing it does not affect the Content Security Policy.

## Checks

Before you push, run:

    python3 scripts/check_site.py

## Security headers

This is a static GitHub Pages site, so repository files cannot add HTTP response headers such as `X-Frame-Options`, `X-Content-Type-Options`, `HSTS`, `Permissions-Policy` or `frame-ancestors`.

The HTML includes a strict CSP, a frame-buster fallback, HTTPS upgrade enforcement, a referrer policy, inline-script hashes and a security contact. For stronger anti-clickjacking and browser isolation on a custom domain, configure the response headers at Cloudflare or another proxy/CDN; do not add them only as `<meta http-equiv>` tags.

## Update the site

Edit the files, then run:

    bash push.sh "Describe the change"
