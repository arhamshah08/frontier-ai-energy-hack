#!/usr/bin/env python3
"""Regenerate per-track catalog reference pages from catalog.json.

Run from the repo root:
  python3 tools/scripts/generate_pages.py

Track prep guides (README.md files) are edited by hand and are not overwritten.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAT = json.loads((ROOT / "references" / "catalog.json").read_text())

TRACKS = {
    "track-1": ROOT / "tracks" / "track-1-grid-algorithms" / "references.md",
    "track-2": ROOT / "tracks" / "track-2-intelligence-per-joule" / "references.md",
    "track-3": ROOT / "tracks" / "track-3-self-driving-grid" / "references.md",
    "open-models": ROOT / "references" / "open-models" / "references.md",
}
REF_TITLES = {
    "track-1": "Track 1 references",
    "track-2": "Track 2 references",
    "track-3": "Track 3 references",
    "open-models": "Open models catalog",
}
NAV = {
    "track-1": "[Prep guide](README.md) · [Home](../../README.md) · [Catalog](../../references/catalog.json) · [Credits](../../references/CREDITS.md)\n\n",
    "track-2": "[Prep guide](README.md) · [Home](../../README.md) · [Catalog](../../references/catalog.json) · [Credits](../../references/CREDITS.md)\n\n",
    "track-3": "[Prep guide](README.md) · [Home](../../README.md) · [Catalog](../../references/catalog.json) · [Credits](../../references/CREDITS.md)\n\n",
    "open-models": "[Catalog notes](README.md) · [Home](../../README.md) · [Catalog](../catalog.json) · [Credits](../CREDITS.md)\n\n",
}
CATS = [
    ("repo", "Repos and tools"),
    ("model", "Models (Hugging Face and open weights)"),
    ("dataset", "Datasets"),
    ("paper", "Papers"),
    ("people", "People and labs"),
    ("community", "Communities"),
    ("competition", "Competitions"),
]


def cell(s):
    return str(s if s is not None else "").replace("|", "/").replace("\n", " ")


def table(rows, category):
    if not rows:
        return "_None in this section. See other pages and `catalog.json`._\n"
    if category == "paper":
        head = "| Name | Authors | Year | Link | Why it is useful |\n|---|---|---|---|---|\n"
        body = ""
        for e in rows:
            year = e.get("year") or ""
            body += f"| {cell(e['name'])} | {cell(e['author'])} | {cell(year)} | [link]({e['url']}) | {cell(e['description'])} |\n"
        return head + body
    if category == "people":
        head = "| Name | Affiliation | Profile | Focus |\n|---|---|---|---|\n"
        body = ""
        for e in rows:
            body += f"| {cell(e['name'])} | {cell(e['author'])} | [profile]({e['url']}) | {cell(e['description'])} |\n"
        return head + body
    head = "| Name | Author / org | License | Stars | What it is and why it is useful |\n|---|---|---|---|---|\n"
    body = ""
    for e in rows:
        stars = "" if e.get("stars") is None else str(e["stars"])
        body += (
            f"| [{cell(e['name'])}]({e['url']}) | {cell(e['author'])} | {cell(e.get('license') or '')} | "
            f"{stars} | {cell(e['description'])} |\n"
        )
    return head + body


def render_references(track):
    mine = [e for e in CAT if e["track"] == track]
    title = REF_TITLES[track]
    parts = [
        f"# {title}\n\n",
        NAV[track],
        "Catalog tables for this section. Every entry credits the named authors and organizations. This repo only catalogs them.\n\n",
        f"_{len(mine)} catalog entries in this section._\n",
    ]
    for key, heading in CATS:
        rows = [e for e in mine if e["category"] == key]
        parts.append(f"\n## {heading} ({len(rows)})\n\n")
        parts.append(table(rows, key))
    parts.append(
        "\nSome paper titles came from broad search and sit outside the track question. Skip a row if the title does not match.\n"
    )
    return "".join(parts)


def main():
    for track, ref_path in TRACKS.items():
        ref_path.write_text(render_references(track))
        n = sum(1 for e in CAT if e["track"] == track)
        print("wrote", ref_path, "entries", n)
    print("total", len(CAT), dict(Counter(e["track"] for e in CAT)), dict(Counter(e["category"] for e in CAT)))


if __name__ == "__main__":
    main()
