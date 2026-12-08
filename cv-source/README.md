# CV source

`CV-Elias-Nino-Ruiz.pdf` in the repo root is generated from `cv.html`.

To change the CV, edit `cv.html` and run:

    pip install playwright
    playwright install chromium
    python3 render.py

The three typefaces (Bricolage Grotesque, Source Serif 4, IBM Plex Mono) are in
`fonts/`, all under the SIL Open Font License, so the build works offline.

This folder is excluded from the Jekyll build in `_config.yml`.
