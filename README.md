# LTA website

Website of the Laboratory of Software Testing and Analysis (LTA), DISCo, University of Milano-Bicocca.

It is a static site (HTML and CSS, no framework), ready for GitHub Pages.

## Publish on GitHub Pages

1. Create a new repository on GitHub, for example `lta-website`.
2. Upload all the files of this folder (or push them with git).
3. In the repository, open **Settings → Pages**.
4. Under **Build and deployment**, choose **Deploy from a branch**, branch `main`, folder `/ (root)`, and save.
5. After a minute the site is online at `https://<user-or-organization>.github.io/lta-website/`.

To use a custom domain, add it in **Settings → Pages → Custom domain** and configure the DNS record with your provider.

## Update the content

All the content (people, projects, tools, publications) is in `build.py`.

1. Edit the lists in `build.py`.
2. Run `python3 build.py` to regenerate the HTML pages.
3. Commit and push the changed files.

Small text fixes can also be made directly in the `.html` files, but they are overwritten the next time `build.py` runs.

## Files

- `index.html`, `people.html`, `projects.html`, `tools.html`, `publications.html`: the pages
- `assets/style.css`: the style of the site
- `assets/logo-mark.svg`, `assets/logo-mark-white.svg`, `assets/favicon.svg`: logo and icon
- `build.py`: generates the pages from the content
- `.nojekyll`: tells GitHub Pages to serve the files as they are
