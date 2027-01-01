#!/usr/bin/env bash
# Package and publish a GitHub release of Awesome Cities.
#
# Usage: scripts/release.sh <version>   e.g. scripts/release.sh 0.1.0
set -euo pipefail

cd "$(dirname "$0")/.."

version="${1:?usage: scripts/release.sh <version>}"
tag="v$version"

echo "==> building release app"
scripts/install-local.sh >/dev/null 2>&1 || {
  echo "error: build failed — see scripts/install-local.sh" >&2
  exit 1
}

app="build/DerivedData/Build/Products/Release/AwesomeCities.app"
zip="build/AwesomeCities-$tag-macos.zip"
mkdir -p build
ditto -c -k --sequesterRsrc --keepParent "$app" "$zip"
shasum -a 256 "$zip" >"$zip.sha256"

echo "==> publishing $tag"
gh release create "$tag" "$zip" "$zip.sha256" \
  --title "Awesome Cities $tag" \
  --generate-notes
echo "Released $tag"
