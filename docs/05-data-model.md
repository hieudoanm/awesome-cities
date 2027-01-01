# 05 — Data Model

## Scene asset

The single content type. Invariants enforced by the generator:

| Property    | Value                                                     |
| ----------- | --------------------------------------------------------- |
| Dimensions  | 180 × 60 px exactly                                       |
| Format      | PNG, RGBA, 8 bits per channel                             |
| Alpha       | 0 or 255 only — transparent background, opaque silhouette |
| Coordinates | integer-only drawing; no anti-aliasing                    |
| Palette     | flat RGBA constants declared in the generator source      |

Buildings touch the bottom edge of the frame; there is no sky, terrain, or
ground strip — everything behind the silhouette stays fully transparent so
scenes composite cleanly onto any surface (Touch Bar, cards, dark mode).

File layout: scenes group as `<continent>/<region>/<country>/<city>.png` — four
lowercase ASCII slug levels, hyphen-separated, diacritics folded (`unicodedata`
normalization in the generator). Example:
`europe/northern-europe/united-kingdom/london.png`. The city slug is the `id`
column of `packages/data/cities.csv`; continent, region, and country slugs
derive from `packages/data/countries.csv`. One scene exists per cities.csv row —
capitals hand-authored in the generator's `CAPITALS` table, non-capitals
composed procedurally from region feature palettes.

## Scene catalog (runtime)

The bundle carries `cities/manifest.json` — one entry per city with `country`,
`capital` (the city display name), `file` (nested relative path), `environment`,
`continent`, `code`, `region`, and `is_capital`. The app joins entries against
`countries.csv` at launch. A catalog entry is:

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
