# 11 — Deployment

## Distribution model

Direct download — no App Store. `scripts/release.sh <version>`:

1. builds the app in Release configuration via SwiftPM/Make
2. zips `AwesomeCities.app` with `ditto --sequesterRsrc` (preserving the bundle
   exactly) and creates a DMG installer image with an `/Applications` symlink
3. publishes a GitHub release with both artifacts and their SHA-256 checksums

## Code signing reality

v1 releases are unsigned/adhoc-signed. The install path must document the
consequence honestly: first launch requires right-click → Open (or removing the
quarantine attribute). This is standard for unsigned open-source macOS apps and
is not a defect, but the landing page and README must say it rather than let
users discover it.

If an Apple Developer account is wired in later, signing and notarization become
a CI step — the scripts are structured so the packaging step doesn't change.

## CI topology

| Workflow                       | Purpose                                                                                            |
| ------------------------------ | -------------------------------------------------------------------------------------------------- |
| `ci-native-desktop-macos.yaml` | validate CSVs/scripts, run Swift tests, build the app, and package zip/DMG artifacts on pushes/PRs |
| `ci-release.yaml`              | download a successful native artifact and publish it as a manually dispatched GitHub release       |

## Landing site

`packages/landing` is a static GitHub Pages export (not yet scaffolded).
Deployment follows the fleet pattern: `output: "export"`,
`basePath: "/awesome-cities"`, deployed by a `ci-landing.yaml` workflow when the
landing exists.
