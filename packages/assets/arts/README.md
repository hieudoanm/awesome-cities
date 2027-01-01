# packages/assets/arts

The pixel-art scene collection and its generator pipeline — the content of Open
Pixel Bar. Scenes are **authored in code, never in an image editor**.

## Layout

| Path                     | What it is                                                                                                                                                                                                                                                                                   |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `generate_capitals.py`   | The city-scene generator — one skyline per row of `packages/data/cities.csv`. Capitals use the hand-authored `CAPITALS` table; non-capitals are composed procedurally from region feature palettes. Seeded per city (`random.Random(country:city)`) so output is byte-for-byte deterministic |
| `draw_awesome_cities.py` | The original hand-written London scene generator                                                                                                                                                                                                                                             |
| `cities/`                | Generated PNGs (180×60, transparent-background RGBA silhouettes) grouped as `<continent>/<region>/<country>/<city>.png`, plus `manifest.json` catalog                                                                                                                                        |     |
| `tests/`                 | Invariant suite: dimensions/alpha decode, slug naming, byte-identical regeneration, manifest consistency                                                                                                                                                                                     |

## Commands

```sh
uv sync                              # create the venv, install dev deps
uv run pytest                        # the invariant suite (docs/09)
uv run ruff check .                  # lint
python3 generate_capitals.py         # render missing scenes only
python3 generate_capitals.py --force # re-render everything
python3 generate_capitals.py --only london --force   # one scene
```

## Rules

- **Stdlib only, permanently.** PNG encoding is hand-rolled with `struct` +
  `zlib`; do not add Pillow, numpy, or any imaging dependency.
- Determinism is a hard invariant: randomness is seeded per city, never from
  wall-clock or system entropy. The test suite verifies byte-identical
  regeneration.
- Never hand-edit a PNG in `cities/` — it becomes unregenerable and silently
  diverges. Fix the generator, regenerate, commit both in the same change.
- Invariants per `docs/05-data-model.md`: exactly 180×60, RGBA, alpha only 0 or
  255 with transparent background and buildings touching the bottom edge,
  integer coordinates, lowercase-slug filenames nested as
  `<continent>/<region>/<country>/<city>.png`. One scene per cities.csv row.
