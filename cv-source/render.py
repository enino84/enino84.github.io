#!/usr/bin/env python3
"""Render cv.html to ../CV-Elias-Nino-Ruiz.pdf.  Needs: pip install playwright && playwright install chromium"""
import pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "CV-Elias-Nino-Ruiz.pdf"

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto((HERE / "cv.html").as_uri())
    pg.wait_for_timeout(2500)          # let the webfonts load
    pg.pdf(path=str(OUT), format="Letter", print_background=True,
           margin={"top": "0", "bottom": "0.5in", "left": "0", "right": "0"})
    b.close()
print("wrote", OUT)
