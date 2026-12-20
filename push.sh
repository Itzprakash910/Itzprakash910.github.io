# Usage: bash push.sh "What changed"
# Commits every change in this folder and pushes it to GitHub Pages.
git add -A
git commit -m "${1:-Update site}" || echo "No new changes to commit"
git push
