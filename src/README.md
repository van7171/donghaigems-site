# Site source

The pages published at the repository root (`index.html` and `zodiac/index.html`) are generated from the files in this folder.

## Files

- `home.template.html` + `home-app.js` → `index.html`
- `site-index.template.html` + `site-app.js` → `zodiac/index.html`
- `designs.template.html` + `designs-app.js` → `designs/index.html`
- `site-build.py` holds the twelve sign entries (stories, gift notes, stone specs), the designs page structured data, and shared build logic.

## Rebuild

From the repository root:

```bash
python src/site-build.py
```

The script rewrites `index.html`, `zodiac/index.html` and `designs/index.html`. Commit the source change together with the rebuilt HTML.

## Notes

- Photos live in `photos/zodiac/` (`warm-NN.webp`, `white-NN.webp`) and `photos/new/` (new-design photos).
- Social images `og.png`, `zodiac/og.png` and `designs/og.png` are static 1200×630 files.
- Stone names and sizes are approximate supplier naming; confirm with the supplier before customer-facing edits.
