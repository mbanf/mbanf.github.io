#!/usr/bin/env python3
"""Make small card images for the home page.

For every project, take `thumb` (or the hero) and write
public/images/thumbs/<slug>.webp, at most 760 px wide, flattened onto white.
ProjectCard uses the file when it exists and falls back to the full image otherwise.

usage: python3 scripts/make_thumbs.py
"""
import glob
import os

import yaml
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "public", "images", "thumbs")
os.makedirs(OUT, exist_ok=True)

for path in sorted(glob.glob(os.path.join(ROOT, "src", "content", "projects", "*.md"))):
    slug = os.path.basename(path)[:-3]
    fm = yaml.safe_load(open(path, encoding="utf-8").read()[4:].split("\n---\n", 1)[0])
    src = fm.get("thumb") or fm["hero"]["src"]
    if src.endswith(".svg"):
        continue
    im = Image.open(os.path.join(ROOT, "public", src.lstrip("/"))).convert("RGBA")
    flat = Image.new("RGBA", im.size, "white")
    flat.alpha_composite(im)
    im = flat.convert("RGB")
    if im.width > 760:
        im = im.resize((760, round(im.height * 760 / im.width)), Image.LANCZOS)
    im.save(os.path.join(OUT, slug + ".webp"), "WEBP", quality=84, method=6)
    print(f"{slug:32s} {im.size}")
