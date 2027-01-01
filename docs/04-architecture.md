# 04 — Architecture

## Layers

```
┌─────────────────────────────────────────────┐
│ packages/apps/native/desktop/macos          │
│   Swift/AppKit shell                        │
│   ├─ StatusItemController  (menu-bar image) │
│   ├─ PickerPopover         (scene grid)     │
│   └─ SettingsStore         (UserDefaults)   │
├─────────────────────────────────────────────┤
│ bundled assets                              │
│   cities/**.png + manifest.json  →  catalog │
├─────────────────────────────────────────────┤
│ packages/assets/arts (build-time only)      │
│   draw_awesome_cities.py / generate_capitals.py  │
└─────────────────────────────────────────────┘
```

## Rules

- **The shell owns interaction, the catalog owns content.** The Swift app never
  draws scenes programmatically; it only composites bundled PNGs into the status
  item. Scene artistry lives entirely in the generator.
- **Nearest-neighbor at every boundary.** `NSImage` interpolation is set to
  `.none` (or the equivalent `CALayer` magnification filter) wherever the scene
  is scaled — the status item, picker thumbnails, and any preview.
- **Offline by construction.** No networking entitlements; nothing in the app
  target may import `URLSession` or higher networking frameworks.
- **Settings are trivial.** `UserDefaults` is the entire persistence layer;
  there is no database, no file format, no sync.

## Asset flow

Generator (Python, stdlib) → nested `cities/**.png` plus `manifest.json`
(committed, deterministic) → copied into the app bundle at build time →
cataloged at runtime from the manifest and bundled metadata.
