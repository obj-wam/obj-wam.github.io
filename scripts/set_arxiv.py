#!/usr/bin/env python3
"""Fill in the arXiv link and the BibTeX of the project page.

Run from the repository root:
    python3 scripts/set_arxiv.py 2701.01234 2027
The grey "arXiv coming soon" button becomes a link to https://arxiv.org/abs/<id>, and the BibTeX gets
journal = {arXiv preprint arXiv:<id>} and year = {<year>}.
"""
import re
import sys
from pathlib import Path

if len(sys.argv) != 3:
    sys.exit("usage: python3 scripts/set_arxiv.py <arXiv id, e.g. 2701.01234> <year, e.g. 2027>")
aid, year = sys.argv[1].strip(), sys.argv[2].strip()
if not re.fullmatch(r"\d{4}\.\d{4,5}", aid):
    sys.exit(f"the arXiv id looks wrong: {aid} (expected something like 2701.01234)")
if not re.fullmatch(r"20\d\d", year):
    sys.exit(f"the year looks wrong: {year}")

page = Path(__file__).resolve().parent.parent / "index.html"
s = page.read_text(encoding="utf8")

button = re.compile(r'<span class="btn btn-disabled" aria-disabled="true">(\s*<svg[^>]*>.*?</svg>\s*)arXiv <small>coming soon</small></span>', re.S)
s, n1 = button.subn(lambda m: f'<a class="btn" href="https://arxiv.org/abs/{aid}" target="_blank" rel="noopener">{m.group(1)}arXiv</a>', s)
s, n2 = re.subn(r"journal = \{[^}]*\}", f"journal = {{arXiv preprint arXiv:{aid}}}", s, count=1)
s, n3 = re.subn(r"year    = \{[^}]*\}", f"year    = {{{year}}}", s, count=1)

if (n1, n2, n3) != (1, 1, 1):
    sys.exit(f"nothing changed (button {n1}, journal {n2}, year {n3}): was it already filled in?")
page.write_text(s, encoding="utf8")
print(f"done: arXiv button -> https://arxiv.org/abs/{aid}; BibTeX journal and year filled ({year}).")
