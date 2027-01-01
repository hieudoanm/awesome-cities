# 08 — Tech Stack

## Native app

- **Swift + AppKit**, macOS 13+ deployment target (for `SMAppService`)
- `NSStatusItem` / menu-bar-extra integration; built with `xcodebuild`, no
  third-party Swift dependencies for the core app
- No SwiftUI for the status-item surface — AppKit owns `NSStatusItem` behavior;
  SwiftUI is acceptable inside the popover if it simplifies the grid

## Asset pipeline

- **Python 3 standard library only** — hand-rolled PNG encoding
  (`struct`/`zlib`); no Pillow, numpy, or any imaging dependency
- Deterministic output as a hard requirement (see `06`)

## Repository tooling

- pnpm workspace + Turborepo for task fan-out
- Prettier + lint-staged + husky + commitlint (Conventional Commits)
- GitHub Actions for CI and release packaging; releases distributed as zip and
  DMG builds of the signed `.app` via `scripts/release.sh`

## Dependency policy

Exact-pinned versions; prefer versions published more than 7 days ago. Renovate
(`renovate.json`) opens update PRs weekly with a 7-day minimum release age. The
strongest statement of the policy is the asset pipeline: zero dependencies
there, permanently.

## Rejected alternatives

| Rejected                 | Why                                                                                  |
| ------------------------ | ------------------------------------------------------------------------------------ |
| Electron/Tauri shell     | menu-bar integration must be native; a webview defeats crispness and footprint goals |
| Pillow/imaging libraries | unneeded — PNG encoding is ~40 lines and stays auditable                             |
| Remote asset delivery    | violates offline-by-construction; scenes are a few KB each and bundle trivially      |
