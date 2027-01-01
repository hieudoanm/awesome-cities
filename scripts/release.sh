#!/usr/bin/env bash
# Package and publish a GitHub release of AwesomeCities.
#
# Usage: scripts/release.sh <version>   e.g. scripts/release.sh 0.1.0
set -euo pipefail

cd "$(dirname "$0")/.."

version="${1:?usage: scripts/release.sh <version>}"
tag="v$version"
app_dir="packages/apps/native/desktop/macos"
echo "==> building and packaging release app"
make -C "$app_dir" package

zip="$app_dir/dist/AwesomeCities-macos.zip"
dmg="$app_dir/dist/AwesomeCities-macos.dmg"

echo "==> publishing $tag"
gh release create "$tag" "$zip" "$zip.sha256" "$dmg" "$dmg.sha256" \
  --title "awesome-cities ($tag)" \
  --notes-file RELEASE.md
echo "Released $tag"
