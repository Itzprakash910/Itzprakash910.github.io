# Itzprakash910.github.io

Personal portfolio of Omprakash Ahirwar, a single static page for GitHub Pages.

Live site: https://itzprakash910.github.io

## Files

- `index.html`: the whole site (HTML, CSS, JavaScript and structured data)
- `fonts/`: self-hosted Bricolage Grotesque and IBM Plex Sans (SIL Open Font License, see the licence files there)
- `avatar-320.jpg`, `avatar-480.jpg`: profile photo for different screen sizes
- `aimprakash.jpg`: full portrait, used in structured data
- `og-image.jpg`: social share preview (1200x630)
- `icon-32.png`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png`, `site.webmanifest`: icons and app manifest
- `robots.txt`, `sitemap.xml`: crawler files
- `llms.txt`: short summary for AI tools
- `googlebd85aa1dfde78f37.html`: Google Search Console verification file, keep it
- `.nojekyll`: tells GitHub Pages to serve the files as they are
- `push.sh`: commits and pushes changes

Icons are inline SVG paths from Font Awesome Free (CC BY 4.0).

## Update the site

Edit `index.html`, then run:

    bash push.sh "Describe the change"


## SEO and accessibility update (21 December 2026)

- Removed the obsolete `meta keywords` tag and legacy geographic metadata.
- Refined the homepage description and visible portfolio copy.
- Updated the structured-data modification date and sitemap date.
- Improved the profile-share action with clipboard fallback and accessible status feedback.
- Kept the existing one-page structure, design, images, fonts, profile links and Google verification file.
