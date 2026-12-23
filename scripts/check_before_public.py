#!/usr/bin/env python3
"""Checks before making the project page public. Run from the repository root:
    python3 scripts/check_before_public.py
Prints "ready" when nothing is left to do; otherwise lists what to fix and exits with status 1.
"""
import re
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC_URL = "obj-wam.github.io"
problems, notes = [], []

# 1) paper.pdf: the arXiv version carries the public project-page link in its title box
pdf_path = ROOT / "assets" / "paper.pdf"
if not pdf_path.exists():
    problems.append("assets/paper.pdf is missing")
else:
    pdf = pdf_path.read_bytes()
    blobs = [pdf]
    for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", pdf, re.S):
        try:
            blobs.append(zlib.decompressobj().decompress(m.group(1)))
        except zlib.error:
            pass
    uris = sorted({u.decode("latin-1") for b in blobs for u in re.findall(rb"/URI\s*\(([^)]*)\)", b)})
    web = [u for u in uris if u.startswith("http")]
    if not any(PUBLIC_URL.encode() in b for b in blobs):
        problems.append(f"assets/paper.pdf does not link to {PUBLIC_URL}: replace it with the final arXiv version")
    notes.append("links in paper.pdf: " + (", ".join(web) if web else "(none found)"))

# 2) arXiv button and BibTeX
html = (ROOT / "index.html").read_text(encoding="utf8")
if "arXiv <small>coming soon</small>" in html:
    problems.append("the arXiv button is not linked yet: run python3 scripts/set_arxiv.py <arXiv id> <year>")
if re.search(r"journal = \{\s*\}", html):
    problems.append("the BibTeX journal field is empty: run python3 scripts/set_arxiv.py <arXiv id> <year>")

# 3) files referenced by the page exist; file sizes fit GitHub
for ref in sorted(set(re.findall(r"assets/[\w./-]+\.(?:webp|mp4|jpg|png|pdf|woff2)", html))):
    if not (ROOT / ref).exists():
        problems.append(f"missing file referenced by index.html: {ref}")
for f in ROOT.rglob("*"):
    if f.is_file() and ".git" not in f.parts:
        mb = f.stat().st_size / 1e6
        if mb > 100:
            problems.append(f"{f.relative_to(ROOT)} is {mb:.0f} MB (GitHub limit: 100 MB per file)")
        elif mb > 25:
            notes.append(f"{f.relative_to(ROOT)} is {mb:.0f} MB: upload with git, not the GitHub web page (25 MB limit)")

for n in notes:
    print("note:", n)
if problems:
    print("not ready:")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print("ready")
