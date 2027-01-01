# 11 — Deployment

## Distribution model

Direct download — no App Store. `scripts/release.sh <version>`:

1. builds the app in Release configuration via `xcodebuild`
2. zips `AwesomeCities.app` with `ditto --sequesterRsrc` (preserving the bundle
   exactly)
3. publishes a GitHub release with the zip and its SHA-256

## Code signing reality

v1 releases are unsigned/adhoc-signed. The install path must document the
consequence honestly: first launch requires right-click → Open (or removing the
quarantine attribute). This is standard for unsigned open-source macOS apps and
is not a defect, but the landing page and README must say it rather than let
users discover it.

If an Apple Developer account is wired in later, signing and notarization become
a CI step — the scripts are structured so the zip step doesn't change.

## CI topology

| Workflow  | Purpose                                                                                                                                     |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `ci.yaml` | format/lint validation + generator determinism tests (once Phase 5 lands) — runs on every push, no macOS runner needed for the Python parts |
| release   | macOS runner: xcodebuild archive → zip → `gh release` — triggered manually or on tags                                                       |

## Landing site

`packages/landing` is a static GitHub Pages export (not yet scaffolded).
Deployment follows the fleet pattern: `output: "export"`,
`basePath: "/awesome-cities"`, deployed by a `ci-landing.yaml` workflow when the
landing exists.
