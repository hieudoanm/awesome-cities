# AGENTS.md — assets/

Branding pipeline rules for Awesome Cities.

## Rules

- **`branding/svg/` is the only source of truth.** Never edit a PNG in
  `branding/png/` directly — regenerate with `assets/svg-to-png.sh` (requires
  `rsvg-convert`; macOS: `brew install librsvg`).
- The mark is the **PiCityFill** glyph from `react-icons/pi` (Phosphor Icons) on
  the rounded white tile — `#FFFFFF` rect with `rx=72`, glyph in `#0A0A0A`. Do
  not substitute a different glyph or introduce gradients/shadows.
- After changing any brand SVG, run **both** `svg-to-png.sh` and
  `sync-assets.sh` in the same change so the landing never drifts from the
  canonical assets.
- `og.svg` is a full 1280×640 layout (Arial fallback stack, grid pattern) — keep
  text within the documented header/main/footer bands when editing copy.
- The macOS app icon
  (`packages/apps/native/desktop/macos/Resources/AwesomeCities.icns`) is
  generated from `square.svg` via `iconutil`; regenerate it when the mark
  changes.

## Verification

Render any edited SVG to PNG and inspect it visually before committing —
especially `og.svg`, whose text overflow only shows at raster time.
