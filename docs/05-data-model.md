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
column of `packages/data/csv/cities.csv`; continent, region, and country slugs
derive from `packages/data/csv/countries.csv`. One scene exists per cities.csv
row — capitals hand-authored in the generator's `CAPITALS` table, non-capitals
composed procedurally from region feature palettes. Both may include
environment-specific artifacts such as trees, palms, cacti, bushes, rocks,
street lamps, cars, boats, waves, dunes, hills, or distant mountains.

## Scene catalog (runtime)

The bundle carries `cities/manifest.json` — one entry per city with `country`,
`capital` (the city display name), `file` (nested relative path), `environment`,
`continent`, `code`, `region`, `is_capital`, `lat`, and `lon`. The app joins
entries against `countries.csv` at launch. The app treats `capital` as the city
display-name field for backward compatibility; `is_capital` distinguishes true
national capitals from other cities. Images are lazily loaded from the nested
`file` path and rendered with nearest-neighbor scaling.

## Settings (UserDefaults)

| Key             | Type          | Default    |
| --------------- | ------------- | ---------- |
| `selectedScene` | String (slug) | `"london"` |
| `launchAtLogin` | Bool          | `false`    |

## Why no richer model

The entire domain is a static generated collection, three CSV files, and two
settings. Introducing a database or schema migration path would be complexity
without a requirement behind it. If scenes later gain animation frames or
variants, the manifest can gain explicit versioned fields — see `10` for the
plan.
