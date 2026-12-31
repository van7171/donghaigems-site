# Site source

The pages published at the repository root (`index.html`, `zodiac/index.html`, `standard/index.html`, `designs/index.html`) are generated from the files in this folder.

## Files

- `home.template.html` + `home-app.js` → `index.html`
- `site-index.template.html` + `site-app.js` → `zodiac/index.html`
- `standard.template.html` + `standard-app.js` → `standard/index.html`
- `designs.template.html` + `designs-app.js` → `designs/index.html`
- `collection_data.py` holds the nine standard-style entries and the seven new-design entries (copy, specs, photo lists).
- `404.template.html` → `404.html` (branded not-found page served by GitHub Pages).
- `site-build.py` holds the twelve sign entries (stories, gift notes, stone specs), the homepage tiles, structured data (FAQPage + BreadcrumbList), and shared build logic.

## Rebuild

From the repository root:

```bash
python src/site-build.py
```

The script rewrites all four pages. Commit the source change together with the rebuilt HTML.

## Notes

- Photos live in `photos/zodiac/` (`warm-NN.webp`, `white-NN.webp`), `photos/standard/` and `photos/new/`.
- Social images `og.png`, `zodiac/og.png`, `standard/og.png` and `designs/og.png` are static 1200×630 files.
- Stone names and sizes are approximate supplier naming; confirm with the supplier before customer-facing edits.
