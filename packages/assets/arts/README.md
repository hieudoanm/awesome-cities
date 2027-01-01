# `assets/arts` — pixel-art pipeline

The pixel-art scene collection and its generator pipeline. Scenes are **authored
in code, never in an image editor**.

## Layout

| Path                             | What it is                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `scripts/generate_capitals.py`   | City-scene generator: one skyline per row of `packages/data/csv/cities.csv`. Capitals use the hand-authored `CAPITALS` table; non-capitals lead with landmark archetypes classified from `landmarks.csv` titles (multilingual keyword rules) plus the curated `CITY_LANDMARKS` icons table, with street furniture per country/region. Vehicles are deliberately absent from the static scenes — each manifest entry exports its country's vehicle sprite names so the app animates them across the skyline instead |
| `scripts/draw_awesome_cities.py` | Standalone original London scene. It writes `london-classic.png` beside the script for reference and is not part of the bundled corpus                                                                                                                                                                                                                                                                                                                                                                             |
| `cities/`                        | Generated 180×60 transparent-background RGBA silhouettes grouped as `<continent>/<region>/<country>/<city>.png`, plus the `manifest.json` catalog                                                                                                                                                                                                                                                                                                                                                                  |
| `scripts/export_sprites.py`      | Exports every scene primitive as a standalone trimmed PNG: non-duplicate archetypes to `sprites/props/structures/`, street props to `sprites/props/<category>/`, plus the contact sheets below. Pure stdlib — includes its own minimal PNG decoder for compositing sheets                                                                                                                                                                                                                                          |
| `scripts/landmark_sprites.py`    | Hand-authored portraits of specific real buildings (pilot: Ho Chi Minh City's five). Output mirrors the `cities/` taxonomy at `sprites/landmarks/<continent>/<region>/<country>/<city>/<landmark>.png`                                                                                                                                                                                                                                                                                                             |
| `sprites/manifest.json`          | Scan-generated catalog of the whole sprite tree: every feature, prop, sheet and per-city landmark PNG with exact pixel dimensions, plus totals. Rewritten at the end of both sprite exporters — truth-by-construction since it walks the files on disk rather than exporter bookkeeping                                                                                                                                                                                                                            |
| `tests/`                         | Invariant, manifest/schema, CLI, and byte-identical regeneration tests                                                                                                                                                                                                                                                                                                                                                                                                                                             |

## Commands

```sh
uv sync                    # create the venv, install dev deps
uv run pytest              # invariant and generator test suite
uv run ruff check .        # lint
python3 scripts/generate_capitals.py         # render missing scenes only
python3 scripts/generate_capitals.py --force # re-render everything
python3 scripts/generate_capitals.py --only united-kingdom:london --force
python3 scripts/generate_capitals.py --only united-arab-emirates:dubai --output-dir /tmp/city-art
```

`--only` accepts a city slug or a `country:city` selector. Use the qualified
form when a city name is ambiguous (for example, `spain:valencia` versus
`venezuela:valencia`). `--output-dir` renders into a separate tree for tests or
review without touching committed assets.

## Sprite catalog

Every primitive the scenes compose is also exported as a standalone transparent
PNG under `sprites/`, trimmed to its bounding box — reusable for documentation,
the landing page, or eyeballing one piece at a time while authoring. Regenerate
with `python3 scripts/export_sprites.py` (and
`python3 scripts/landmark_sprites.py` for the bespoke city landmarks).

### Structure archetypes — `sprites/props/structures/`

Only archetypes that do not already appear byte-identically in the landmark
catalog are kept here — the other 67 render exactly as a real city landmark, so
`sprites/landmarks/` is their reference. The exporter dedupes by content hash at
generation time.

![structure archetypes](sprites/props/structures.png)

### Street props — `sprites/props/`

| Category                 | Sprites                                          |
| ------------------------ | ------------------------------------------------ |
| `vehicles/` (14)         | ![vehicles](sprites/props/vehicles.png)          |
| `nature/` (10)           | ![nature](sprites/props/nature.png)              |
| `street-furniture/` (12) | ![furniture](sprites/props/street-furniture.png) |

### Bespoke city landmarks — `sprites/landmarks/`

Hand-authored portraits of specific real buildings, filed in the same
`<continent>/<region>/<country>/<city>/` taxonomy as the scenes. Pilot set — Ho
Chi Minh City:

| Sprite                          | Building                                                             |
| ------------------------------- | -------------------------------------------------------------------- |
| `independence-palace`           | Independence/Reunification Palace — white lattice modernist slab     |
| `notre-dame-cathedral-basilica` | Notre-Dame Cathedral Basilica of Saigon — red-brick twin towers      |
| `ben-thanh-market`              | Ben Thanh Market — clock tower over the arched market hall           |
| `bitexco-financial-tower`       | Bitexco Financial Tower — tapering glass shaft, cantilevered helipad |
| `landmark-81`                   | Landmark 81 — stepped supertall tier cluster                         |

## Rules

- **Stdlib only, permanently.** PNG encoding is hand-rolled with `struct` +
  `zlib`; do not add Pillow, numpy, or any imaging dependency.
- Determinism is a hard invariant: randomness is seeded per city, never from
  wall-clock or system entropy. The test suite verifies byte-identical
  regeneration into a temporary tree.
- Never hand-edit a PNG in `cities/` — it becomes unregenerable and silently
  diverges. Fix the generator, regenerate, and commit both in the same change.
- Environmental detail is part of the silhouette: trees, palms, bushes, cacti,
  rocks, street lamps, boats, waves, dunes, hills, and mountain backdrops may be
  composed around the buildings when appropriate to the scene environment.
- Street life is localized per country/region: vehicles (double-decker buses,
  yellow taxis, tuktuks, rickshaws, scooters, bicycles, jeepneys, trams,
  pickups) and street furniture (phone boxes, postboxes, hydrants, vending
  machines, traffic lights, lanterns) are chosen from `COUNTRY_*` tables with
  `REGION_*` fallbacks, drawn in front of the landmark layer.
- Real landmarks drive composition: `landmarks.csv` titles classify into visual
  archetypes through ordered multilingual keyword rules (English plus German,
  French, Spanish, Italian, Portuguese, Dutch, Turkish), and the curated
  `CITY_LANDMARKS` table covers famous non-capital icons the noisy geosearch
  data cannot see. Every `CITY_LANDMARKS` key is validated against `cities.csv`
  at generation time.
- Invariants per `docs/05-data-model.md`: exactly 180×60, RGBA, alpha only 0 or
  255 with transparent background and buildings touching the bottom edge,
  integer coordinates, lowercase-slug filenames nested as
  `<continent>/<region>/<country>/<city>.png`. One scene per `cities.csv` row.
