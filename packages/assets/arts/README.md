# `assets/arts` — pixel-art pipeline

The pixel-art scene collection and its generator pipeline. Scenes are **authored
in code, never in an image editor**.

## Layout

| Path                     | What it is                                                                                                                                                                                                      |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `generate_capitals.py`   | City-scene generator: one skyline per row of `packages/data/csv/cities.csv`. Capitals use the hand-authored `CAPITALS` table; non-capitals combine region cultural landmarks with modern forms, seeded per city |
| `draw_awesome_cities.py` | Standalone original London scene. It writes `london-classic.png` beside the script for reference and is not part of the bundled corpus                                                                          |
| `cities/`                | Generated 180×60 transparent-background RGBA silhouettes grouped as `<continent>/<region>/<country>/<city>.png`, plus the `manifest.json` catalog                                                               |
| `tests/`                 | Invariant, manifest/schema, CLI, and byte-identical regeneration tests                                                                                                                                          |

## Commands

```sh
uv sync                    # create the venv, install dev deps
uv run pytest              # invariant and generator test suite
uv run ruff check .        # lint
python3 generate_capitals.py         # render missing scenes only
python3 generate_capitals.py --force # re-render everything
python3 generate_capitals.py --only united-kingdom:london --force
python3 generate_capitals.py --only united-arab-emirates:dubai --output-dir /tmp/city-art
```

`--only` accepts a city slug or a `country:city` selector. Use the qualified
form when a city name is ambiguous (for example, `spain:valencia` versus
`venezuela:valencia`). `--output-dir` renders into a separate tree for tests or
review without touching committed assets.

## Rules

- **Stdlib only, permanently.** PNG encoding is hand-rolled with `struct` +
  `zlib`; do not add Pillow, numpy, or any imaging dependency.
- Determinism is a hard invariant: randomness is seeded per city, never from
  wall-clock or system entropy. The test suite verifies byte-identical
  regeneration into a temporary tree.
- Never hand-edit a PNG in `cities/` — it becomes unregenerable and silently
  diverges. Fix the generator, regenerate, and commit both in the same change.
- Environmental detail is part of the silhouette: trees, palms, bushes, cacti,
  rocks, street lamps, cars, boats, waves, dunes, hills, and mountain backdrops
  may be composed around the buildings when appropriate to the scene
  environment.
- Invariants per `docs/05-data-model.md`: exactly 180×60, RGBA, alpha only 0 or
  255 with transparent background and buildings touching the bottom edge,
  integer coordinates, lowercase-slug filenames nested as
  `<continent>/<region>/<country>/<city>.png`. One scene per `cities.csv` row.
