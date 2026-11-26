#!/usr/bin/env python3
"""Validate project frontmatter without running the Astro build.

usage: python3 scripts/check_fm.py src/content/projects/<slug>.md [...]
"""
import os
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ERAS = {"siegen", "carnegie", "fabforce", "generegulation", "perelyn"}
TOPICS = {
    "gene-regulation", "binding-variation", "plant-metabolism", "genomic-fm", "geometric-dl",
    "knowledge-graphs", "ai-engineering", "manufacturing-ml", "vision-assistive",
}
STATUS = {"published", "ongoing", "legacy", "preprint", "in-preparation"}


def check(path):
    errs = []
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---\n"):
        return ["no frontmatter"]
    try:
        fm_text, body = text[4:].split("\n---\n", 1)
        fm = yaml.safe_load(fm_text)
    except Exception as e:  # noqa: BLE001
        return [f"yaml: {e}"]
    for k in ("title", "start", "era", "topics", "hero", "summary"):
        if k not in fm:
            errs.append(f"missing {k}")
    if fm.get("era") not in ERAS:
        errs.append(f"era {fm.get('era')!r}")
    for t in fm.get("topics", []):
        if t not in TOPICS:
            errs.append(f"topic {t!r}")
    if fm.get("status", "published") not in STATUS:
        errs.append(f"status {fm.get('status')!r}")
    if not isinstance(fm.get("start"), int):
        errs.append("start must be an int")
    if fm.get("end") is not None and not isinstance(fm.get("end"), int):
        errs.append("end must be an int or null")
    if len(fm.get("stats", []) or []) > 4:
        errs.append("more than 4 stats")
    for s in fm.get("stats", []) or []:
        if not isinstance(s.get("value"), str) or not isinstance(s.get("label"), str):
            errs.append(f"stat values and labels must be quoted strings: {s}")
    for f in fm.get("findings", []) or []:
        if not (isinstance(f, dict) and "title" in f and "text" in f):
            errs.append(f"finding needs title and text: {f}")
    imgs = []
    hero = fm.get("hero") or {}
    if "src" in hero:
        imgs.append(hero["src"])
        if not hero.get("alt"):
            errs.append("hero.alt missing")
    if fm.get("thumb"):
        imgs.append(fm["thumb"])
    for f in fm.get("figures", []) or []:
        imgs.append(f.get("src", ""))
        if not f.get("alt"):
            errs.append(f"figure alt missing: {f.get('src')}")
    for src in imgs:
        if not os.path.exists(os.path.join(ROOT, "public", src.lstrip("/"))):
            errs.append(f"image not found: {src}")
    for link in fm.get("links", []) or []:
        if not (isinstance(link, dict) and "label" in link and "url" in link):
            errs.append(f"link needs label and url: {link}")
    exp = fm.get("explore")
    if exp and exp.get("url", "").startswith("/"):
        if not os.path.exists(os.path.join(ROOT, "public", exp["url"].lstrip("/"))):
            errs.append(f"explore target not found: {exp['url']}")
    if len(body.strip()) < 200:
        errs.append("body is very short")
    return errs


if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        e = check(p)
        print(("FAIL " if e else "ok   ") + p + ("" if not e else "\n     " + "\n     ".join(e)))
        bad += bool(e)
    sys.exit(1 if bad else 0)
