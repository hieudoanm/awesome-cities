# 06 — API Specification

Awesome Cities exposes no network API. This document specifies the internal
contracts that the shell, assets, and pipeline must honor.

## Generator contract

`scripts/generate_capitals.py` must satisfy (`draw_awesome_cities.py` is a
standalone historical scene outside the bundled corpus):

1. **Determinism** — identical inputs produce byte-identical PNGs. Any
   randomness is seeded explicitly per scene, never from wall-clock or system
   entropy.
2. **Stdlib-only** — imports limited to the Python 3 standard library; PNG
   encoding is hand-rolled via `struct` + `zlib` as in the current scripts.
3. **Invariants** — output obeys every rule in `05-data-model.md` (180×60,
   transparent-background silhouette, integer coords).
4. **Idempotence** — re-running the generator over an up-to-date `cities/` tree
   is a no-op diff.
5. **Corpus-driven** — the render plan derives from
   `packages/data/csv/cities.csv` joined to `countries.csv`; adding a city to
   the CSV is sufficient to produce its scene. Non-capital landmark selection
   must come from the region feature palettes, seeded per city, never from
   wall-clock randomness.

## Shell ↔ asset catalog contract

```swift
protocol SceneCatalog {
    var scenes: [Scene] { get }        // sorted by displayName
    func image(for slug: String) -> NSImage  // nearest-neighbor rendering
}
```

- The catalog is populated from `manifest.json`; missing or corrupt PNGs are
  surfaced as load errors or empty artwork rather than fatal errors.
- `image(for:)` returns images configured for nearest-neighbor scaling
  (interpolation disabled) — callers must not re-enable smoothing.

## Status item contract

- The `NSStatusItem` image is template-rendered **off** — the scenes carry their
  own color and must not be treated as monochrome template images.
- Width is variable per scene aspect; the item must not reserve fixed length
  that clips the scene.
