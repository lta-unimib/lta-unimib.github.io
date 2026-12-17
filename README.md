# LTA website

Website of the Laboratory of Software Testing and Analysis (LTA), DISCo, University of Milano-Bicocca.
Published at https://lta-unimib.github.io/

## How it works

- **Content** lives in `data/*.yaml`: people, projects, tools, publications, and the home page highlights.
- **`build.py`** turns the data into the static site in `_site/`. The generation is deterministic.
- **`tests/smoke_test.py`** checks the generated site: all pages exist, the faculty are listed,
  every publication and project in the data is rendered, internal links resolve, no leftover text,
  the number of publications did not drop by more than 10% compared with the previous version,
  every DOI resolves, and the BOA profiles in `data/publications.yaml` belong only to current members
  (each profile has `id`, the U-GOV person id, and `rp`, the BOA researcher id used by the combined
  "All publications of LTA members on BOA" search on the Publications page).
  A current member without a BOA profile (for example someone who has just joined) gives a warning,
  not a failure: add their profile as soon as it exists, so that their publications are collected.
  When someone leaves, move them to `past` and remove their BOA profile.
- **GitHub Actions** (`.github/workflows/site.yml`) builds and tests the site on every push and pull request,
  and deploys it to GitHub Pages only when the tests pass on `main`. Once a month it also probes
  the external links (DOIs, project pages) and reports broken ones as warnings.

## Update the content

1. Edit the YAML files in `data/` (for example, add a publication to `data/publications.yaml`).
2. Optionally check locally:
   ```
   pip install pyyaml
   python3 build.py
   python3 tests/smoke_test.py
   ```
   and open `_site/index.html` in a browser.
3. Open a pull request (or push to `main`). The workflow runs the smoke tests and, on `main`, publishes the site.

Automated updates (for example, a monthly agent that adds new publications from BOA) should only
change `data/*.yaml` and go through a pull request, so the smoke tests run before anything is published.

## Files

- `data/`: site content
- `assets/`: style, logo, favicon
- `build.py`: site generator
- `tests/smoke_test.py`: smoke tests
- `.github/workflows/site.yml`: CI and deployment

## Photos on the People page

Put a square photo (at least 200×200 px) in `assets/people/` named after the person,
lowercase with hyphens and no accents: for example `assets/people/mauro-pezze.jpg`
(`.jpg`, `.png` or `.webp`). The build uses it automatically; people without a photo keep the initials.
