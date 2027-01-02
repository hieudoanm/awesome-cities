# 00 — Overview

## Vision

Awesome Cities puts pixel art in the macOS menu bar: a small city skyline —
crisp, animated, unmistakably pixel-art — living next to the clock. Pick a city,
and its skyline sits in the menu bar; click it, and a popover offers the rest of
the collection.

The aesthetic is the product. Every asset obeys the same discipline that the
generators in `packages/assets/arts` already implement: integer coordinates
only, transparent-background RGBA silhouettes, no anti-aliasing, and no scaling
artifacts. What the user sees is exactly what was authored, pixel for pixel.

## Scope

- Native macOS menu-bar (`NSStatusItem`) app written in Swift/AppKit
- A bundled collection of 180×60 pixel-art city skylines — 512 cities across 195
  countries in `packages/assets/arts/sprites/cities/`
- A generator pipeline (stdlib-only Python) that authors new scenes
  deterministically — no image editor, no external art dependencies
- Fully offline: no network access, no telemetry, no accounts

## Non-goals

- Not an image editor and not a wallpaper engine — the menu bar is the canvas
- Not cross-platform: the integration surface is `NSStatusItem` and AppKit
- No user-imported art in v1; the bundled collection is the content
