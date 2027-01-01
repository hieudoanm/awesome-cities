# 02 — Features

## Menu-bar skyline

The core feature: a 180×60 scene displayed in the menu bar. The system menu bar
is ~24 pt tall, so the scene is rendered at a height that fits, using
nearest-neighbor scaling to preserve hard pixel edges at every scale factor —
including Retina 2× backing where 1 point = 4 physical pixels exactly.

## City collection

~196 world-capital skylines, one PNG per city in `packages/assets/arts/cities/`
(`amsterdam.png`, `tokyo.png`, …). Each scene composes shared primitives — sky
gradient bands, sun/moon, clouds, water, foreground silhouettes — with
city-specific landmarks drawn by the generator.

## Picker popover

Clicking the menu-bar item opens a popover with a scrollable grid of scene
thumbnails labelled by city name. Selection is immediate: the menu-bar image
swaps without restart.

## Generator pipeline

`packages/assets/arts/draw_awesome_cities.py` (the original London scene) and
`generate_capitals.py` (the capitals collection) write PNGs directly through
`struct`/`zlib` — hand-rolled PNG encoding with zero imaging dependencies. This
is a deliberate invariant: the pipeline must stay auditable and deterministic,
and adding a city means writing drawing code, not drawing pixels in an editor.
