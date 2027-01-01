# `assets` — source asset pipelines

Source assets for the Awesome Cities corpus. Files in this tree are upstream
inputs and generated artifacts consumed by applications, the landing site, and
release packaging.

## Collections

| Path                        | Contents                                                                 |
| --------------------------- | ------------------------------------------------------------------------ |
| [`arts/`](./arts/README.md) | Deterministically generated 180×60 pixel-art city scenes and their tests |

## Contract

- **Source-of-truth assets live here.** Applications bundle the committed output
  at build time; they do not download or mutate assets at runtime.
- **Generated output must be reproducible.** Change the generator or source
  data, regenerate the output, and commit both sides together.
- **Do not hand-edit generated files.** Manual edits become unregenerable and
  silently diverge from the pipeline.
- **Keep assets version-control friendly.** Prefer small, deterministic,
  inspectable files over large binaries or opaque intermediate formats.
- **Document each collection.** Every direct child directory owns its detailed
  format, commands, invariants, and regeneration workflow in its own README.

New asset families — icons, sounds, fonts, or other media — belong in a sibling
subdirectory here with a row in the table above and the same reproducibility
contract.
