# scripts/

Maintenance and release helpers for Open Pixel Bar.

| Script             | What it does                                                              |
| ------------------ | ------------------------------------------------------------------------- |
| `install.sh`       | Install the latest GitHub release into `/Applications` (curl-installable) |
| `install-local.sh` | Build the macOS app from this checkout with `xcodebuild` and install it   |
| `release.sh`       | Package the `.app` as a zip + checksum and publish a GitHub release       |

The app itself lives in `packages/apps/native/desktop/macos` — these scripts
fail with a clear message until the Xcode project is scaffolded there.
