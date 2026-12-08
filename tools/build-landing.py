#!/usr/bin/env python3
"""Build the keyword landing page at /seoul-hair-salon-in-myeongdong/ from index.html.

The two pages are the same site; only the canonical/OG URL differs, and the
landing page uses root-absolute asset paths so it works one folder deep.

Run from anywhere:  python3 tools/build-landing.py
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://skymicky1-wq.github.io/seoul-hair-salon-in-myeongdong/"

src = (ROOT / "index.html").read_text(encoding="utf-8")
out = src

out = out.replace(
    '<link rel="canonical" href="https://skymicky1-wq.github.io/">',
    f'<link rel="canonical" href="{BASE}">',
)
out = out.replace(
    '<meta property="og:url" content="https://skymicky1-wq.github.io/">',
    f'<meta property="og:url" content="{BASE}">',
)
out = out.replace(
    '"url": "https://skymicky1-wq.github.io/"',
    f'"url": "{BASE}"',
)
out = out.replace(
    '"@id": "https://skymicky1-wq.github.io/#salon"',
    f'"@id": "{BASE}#salon"',
)

for folder in ("videos/", "assets/", "images/"):
    out = (
        out.replace(f'src="{folder}', f'src="/{folder}')
        .replace(f'poster="{folder}', f'poster="/{folder}')
        .replace(f'href="{folder}', f'href="/{folder}')
    )

dest = ROOT / "seoul-hair-salon-in-myeongdong" / "index.html"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(out, encoding="utf-8")
print(f"wrote {dest} ({len(out):,} bytes)")
