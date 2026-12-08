#!/usr/bin/env python3
"""Build the keyword landing page at /in-myeongdong/ from index.html.

The two pages are the same site; only the canonical/OG URL differs, and the
landing page reaches assets one folder up, so it works whether the site is
served at the domain root (seoul-hairsalon.github.io) or under a project path.

Run from anywhere:  python3 tools/build-landing.py
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://seoul-hairsalon.github.io/in-myeongdong/"
FOLDER = "in-myeongdong"

src = (ROOT / "index.html").read_text(encoding="utf-8")
out = src

out = out.replace(
    '<link rel="canonical" href="https://seoul-hairsalon.github.io/">',
    f'<link rel="canonical" href="{BASE}">',
)
out = out.replace(
    '<meta property="og:url" content="https://seoul-hairsalon.github.io/">',
    f'<meta property="og:url" content="{BASE}">',
)
out = out.replace(
    '"url": "https://seoul-hairsalon.github.io/"',
    f'"url": "{BASE}"',
)
out = out.replace(
    '"@id": "https://seoul-hairsalon.github.io/#salon"',
    f'"@id": "{BASE}#salon"',
)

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
