#!/usr/bin/env python3
"""Build the keyword landing page at /in-myeongdong/ from index.html.

The two pages are the same site: the landing page is a copy that reaches
assets one folder up, so it works whether the site is served at the domain
root (seoul-hair.com) or under a project path. Its canonical, og:url and
JSON-LD keep pointing at https://seoul-hair.com/ so Google treats it as a
duplicate of the main page rather than a second page.

Run from anywhere:  python3 tools/build-landing.py
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FOLDER = "in-myeongdong"

src = (ROOT / "index.html").read_text(encoding="utf-8")
out = src

for folder in ("videos/", "assets/", "images/"):
    out = (
        out.replace(f'src="{folder}', f'src="../{folder}')
        .replace(f'poster="{folder}', f'poster="../{folder}')
        .replace(f'href="{folder}', f'href="../{folder}')
    )

dest = ROOT / FOLDER / "index.html"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(out, encoding="utf-8")
print(f"wrote {dest} ({len(out):,} bytes)")
