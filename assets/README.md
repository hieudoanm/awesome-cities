# assets/

Canonical branding for Open Pixel Bar, plus the conversion pipeline.

| Path             | What it is                                                                                                                               |
| ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `branding/svg/`  | Source-of-truth vector logos: `logo.svg`, `favicon.svg`, `square.svg`, `og.svg` — the PiCityFill skyline glyph on the rounded white tile |
| `branding/png/`  | Raster renders generated from the SVGs — never edited by hand                                                                            |
| `svg-to-png.sh`  | Converts every `assets/**/svg/*.svg` to a sibling PNG (requires `rsvg-convert`)                                                          |
| `sync-assets.sh` | Syncs branding into `packages/landing/public/` — logo/icon/favicon SVGs, `og.png` at 1200×630, multi-size `favicon.ico`                  |

The pixel-art scene collection is **not** here — it lives in
`packages/assets/arts/` with its own generator pipeline.

## Usage

```sh
assets/svg-to-png.sh     # regenerate PNGs after editing any SVG
assets/sync-assets.sh    # re-sync into packages/landing/public
```
