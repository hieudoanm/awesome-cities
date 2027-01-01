# `desktop` — desktop applications

Native desktop applications in the Awesome Cities family.

| Path                 | Application                                            |
| -------------------- | ------------------------------------------------------ |
| [`macos/`](./macos/) | **AwesomeCities** — macOS city explorer with Touch Bar |

## AwesomeCities (macOS)

A small windowed AppKit app for exploring the corpus: a separate searchable city
picker with continent filtering, a detail pane rendering the selected scene
nearest-neighbor with its country metadata, and current-city-only Touch Bar and
bottom-bar presentations.

Key facts from the implementation:

- **Swift 6 + SwiftPM** — two modules: `AwesomeCities` (thin executable shell:
  `AppDelegate`, menus, window assembly) and `AwesomeCitiesCore` (library:
  `CityStore`, `CitySelectionController`, Touch Bar controllers, pixel-art
  renderer, CSV decoding). XCTest suite in `Tests/AwesomeCitiesCoreTests`.
- **Bundling is a Makefile, not Xcode** — `make build` compiles the release
  binary with `swift build`, assembles `build/AwesomeCities.app` by hand
  (binary, `Info.plist`, CSV metadata, the full `cities/` art tree, the
  `.icns`), and adhoc-signs it. `make package` creates distributable zip and DMG
  artifacts with checksums. `make run` builds and launches.
- **Offline by construction** — `CityStore` reads only bundle resources (with a
  source-tree fallback for `swift run`); no network, accounts, or telemetry.
- **macOS 13+**, Apple Silicon and Intel.

## Conventions

- Desktop shells stay thin: interaction, navigation, and presentation only.
  Corpus semantics (what a city is, how slugs map to scenes) belong to the
  shared data files.
- The pixel-art invariants apply at render time: nearest-neighbor scaling
  everywhere, no resampling filters.
- Linux/Windows desktop shells, if added, get sibling directories here — same
  bundling contract, own toolchain.
