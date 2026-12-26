#!/usr/bin/env bash
# Safe local verification of educational appendices only.
# Does not rerun the principal simulation, commit changes, or modify user data.
set -euo pipefail

cd "$(dirname "$0")/.."

printf '\n[1/3] Deterministic educational calculations\n'
python appendices/examples/mastery_checks.py

printf '\n[2/3] Reference regression and navigation tests\n'
python -m unittest discover -s tests -p 'test_mastery_reference.py' -v

printf '\n[3/3] Relative appendix Markdown link check\n'
python - <<'PY'
from pathlib import Path
import re
from urllib.parse import unquote

root = Path("appendices")
files = sorted(root.glob("*.md"))
bad = []
checked = 0
for doc in files:
    content = doc.read_text(encoding="utf-8")
    for match in re.finditer(r"!?(?:\[[^]]*\])\(([^)]+)\)", content):
        link = match.group(1).strip().split("#", 1)[0]
        if not link or link.startswith(("https://", "http://", "mailto:", "#")):
            continue
        target = doc.parent / unquote(link)
        checked += 1
        if not target.exists():
            bad.append((str(doc), link))
if bad:
    for source, link in bad:
        print(f"BROKEN: {source} -> {link}")
    raise SystemExit(f"FAIL: {len(bad)} missing paths")
print(f"PASS: {len(files)} Markdown documents, {checked} local reference links resolved")
PY

printf '\nEducational reference verification passed. No real-world policy validation implied.\n'
