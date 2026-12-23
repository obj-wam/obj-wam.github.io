# Obj-WAM project page

Source of [obj-wam.github.io](https://obj-wam.github.io/), the project page for *Imagine What Matters: Object-Centric World Action Model for Robust Robotic Manipulation*.

A plain static site (`index.html` + `assets/`); there is no build step.

## Preview locally

```bash
python3 -m http.server 8000   # then open http://localhost:8000
```

## Release checklist

1. Replace `assets/paper.pdf` with the final arXiv version.
2. `python3 scripts/set_arxiv.py <arXiv id> <year>`: links the arXiv button and fills in the BibTeX.
3. `python3 scripts/check_before_public.py`: it should print `ready`.
4. Commit and push, make the repository public, then turn on Settings → Pages → Deploy from a branch → `main` / `(root)`.

When the code is released, replace the grey "Code coming soon" button in `index.html` with a link to the repository.

## Credits

Fonts: IBM Plex, under the SIL Open Font License 1.1 (`assets/fonts/OFL.txt`).
