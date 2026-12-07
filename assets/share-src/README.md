# Share card and README banners

`share.html` draws one photo-wall card in several sizes:

| Open with | Size | Output |
|---|---|---|
| `#readme-en`, `#readme-cn`, `#readme-ja`, `#readme-ko` | 2560 × 1280 | `../banner.png`, `../banner_cn.png`, `../banner_ja.png`, `../banner_ko.png` (README banners) |
| `#gh` | 1280 × 640 | `../social-preview.png`, uploaded by hand in Settings → Social preview |
| `#og` | 1200 × 630 | `../../docs/og.png`, the gallery's share image |

To redraw all of them:

```bash
npm i playwright && node render.js
```

The tiles use the gallery's own drawings (from `scripts/gallery_illustrations.js`), copied in as SVG, so
the card carries no third-party images. Titles, tags and tile labels for each language are in the
`TXT` object and the tiles' `data-*` attributes. After changing the card, upload `social-preview.png`
again in the repository settings.
