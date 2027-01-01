# scripts/

Maintenance and release helpers for Awesome Cities.

| Script             | What it does                                                              |
| ------------------ | ------------------------------------------------------------------------- |
| `check-syntax.sh`  | Syntax-check all shell scripts and data pipeline python files (CI)        |
| `install.sh`       | Install the latest GitHub release into `/Applications` (curl-installable) |
| `install-local.sh` | Build the macOS app from this checkout with SwiftPM/Make and install it   |
| `release.sh`       | Package the `.app` as zip/DMG + checksums and publish a GitHub release    |

The app itself lives in `packages/apps/native/desktop/macos` and builds as
`build/AwesomeCities.app`.
