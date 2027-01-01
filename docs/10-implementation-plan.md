# 10 — Implementation Plan

## Phase 1 — repository shell ✅ done

Fleet plumbing, scripts, docs, CI validation. The asset collection exists.

## Phase 2 — Xcode skeleton

- `packages/apps/native/desktop/macos` Xcode project: SwiftUI-less app target
  with an `NSStatusItem` showing one bundled scene
- Wire `scripts/install-local.sh` end-to-end: archive build → `/Applications`
- Scene copied into the bundle as a resource; hard-coded `london` selection

**Exit criteria**: menu-bar skyline visible on a real machine; crisp at 1×/2×.

## Phase 3 — catalog + picker

- Runtime catalog scanning the bundle (`05`/`06` contracts)
- Picker popover grid with selection persistence
- Full cities collection bundled

## Phase 4 — settings + polish

- Launch-at-login via `SMAppService`
- Settings pane; display-name overrides for awkward slugs
- Release packaging verified (`scripts/release.sh` produces a zip that installs
  cleanly on a second machine — Gatekeeper assessment documented)

## Phase 5 — generator CI + growth

- Determinism/invariant test suite in CI (`09`)
- Contribution path documented: how to author a new city scene

## Explicitly out of the plan

Animation frames, user-imported art, weather-driven scenes. Each is a legitimate
future direction but requires its own requirements cycle — the static collection
must ship first.
