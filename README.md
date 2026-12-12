# 2026 Quant Projects

Static project showcase for the Quantitative Finance Department of Finance Club UniPi.

- **Projects**: thirteen presentations, topic filters, search, PDF links, and slide cover previews.
- **Members**: presenter credits and links to their work. Missing names are explicitly marked as placeholders.

## Update the content

Edit `data/projects.json` for names, presentation titles, PDF filenames, or LinkedIn links. Keep project and member IDs stable so existing links continue to work. Descriptions and topic assignments are in `build.py`.

Put PDFs in `presentations/` and first-page PNG previews in `assets/thumbnails/`, then run:

```sh
python3 build.py
python3 -m http.server 8000
```

Commit the regenerated `index.html` and `members.html` with any content changes. The published site requires no runtime, dependencies, or backend.

## GitHub Pages

Publish from the `main` branch and `/ (root)` in Settings → Pages.

