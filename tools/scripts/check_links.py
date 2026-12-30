#!/usr/bin/env python3
"""Check relative links in markdown and text files. Run from the repo root."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SKIP_PREFIX = ("http://", "https://", "mailto:")
OLD_LAYOUT = re.compile(r"(^|/)(\.\./)*hack-[12]/|(^|/)hack-[12]/")

errors = []
checked = 0


def iter_files():
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if ".git" in path.parts or path.suffix.lower() not in {".md", ".txt"}:
            continue
        yield path


for path in iter_files():
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT)
    if OLD_LAYOUT.search(text) or "hack-1/" in text or "hack-2/" in text:
        # catalog tables may mention public contest data names; flag path-like leftovers
        for i, line in enumerate(text.splitlines(), 1):
            if "hack-1/" in line or "hack-2/" in line or "../hack-1" in line:
                errors.append(f"{rel}:{i}: old layout path")
    for match in LINK.finditer(text):
        target = match.group(1).strip()
        if not target or target.startswith(SKIP_PREFIX) or target.startswith("#"):
            continue
        parsed = urlparse(target)
        if parsed.scheme:
            continue
        href = unquote(parsed.path)
        if not href:
            continue
        checked += 1
        dest = (path.parent / href).resolve()
        try:
            dest.relative_to(ROOT)
        except ValueError:
            errors.append(f"{rel}: link escapes repo: {target}")
            continue
        if not dest.exists():
            errors.append(f"{rel}: missing {target}")

for line in errors:
    print(line)
print(f"{checked} relative link(s), {len(errors)} problem(s)", file=sys.stderr)
sys.exit(1 if errors else 0)
