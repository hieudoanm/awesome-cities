# 05 — Data Model

## Scene asset

The single content type. Invariants enforced by the generator:

| Property    | Value                                                |
| ----------- | ---------------------------------------------------- |
| Dimensions  | 180 × 60 px exactly                                  |
| Format      | PNG, RGBA, 8 bits per channel                        |
| Alpha       | fully opaque (a = 255 for every pixel)               |
| Coordinates | integer-only drawing; no anti-aliasing               |
| Palette     | flat RGBA constants declared in the generator source |

File naming: lowercase ASCII city slug, hyphen-separated — `abu-dhabi.png`,
`andorra-la-vella.png`. The slug is derived from the city name with diacritics
folded (`unicodedata` normalization in the generator).

## Scene catalog (runtime)

Derived, not stored: the app enumerates the bundle's scene resources at launch.
A catalog entry is:

```
slug:        String   // file stem, e.g. "abu-dhabi"
displayName: String   // title-cased from slug unless overridden
image:       NSImage  // lazily loaded, cached
```

## Settings (UserDefaults)

| Key             | Type          | Default    |
| --------------- | ------------- | ---------- |
| `selectedScene` | String (slug) | `"london"` |
| `launchAtLogin` | Bool          | `false`    |

## Why no richer model

The entire domain is a static collection and two settings. Introducing a
database, a JSON manifest, or a schema migration path would be complexity
without a requirement behind it. If scenes later gain animation frames or
variants, a manifest file can be introduced then — see `10` for the plan.
