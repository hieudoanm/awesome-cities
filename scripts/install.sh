#!/usr/bin/env bash
# Install the latest Awesome Cities release from GitHub.
set -euo pipefail

REPO="hieudoanm/awesome-cities"

echo "==> resolving latest release"
asset_url=$(curl -fsSL "https://api.github.com/repos/$REPO/releases/latest" |
  grep -m1 'browser_download_url.*\.zip"' |
  sed -E 's/.*"(https[^"]+)".*/\1/')

if [ -z "${asset_url:-}" ]; then
  echo "error: no release asset found — build locally with scripts/install-local.sh" >&2
  exit 1
fi

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

echo "==> downloading $asset_url"
curl -fsSL "$asset_url" -o "$tmp/awesome-cities.zip"
unzip -q "$tmp/awesome-cities.zip" -d "$tmp"

app=$(find "$tmp" -maxdepth 2 -name 'AwesomeCities.app' | head -1)
if [ -z "$app" ]; then
  echo "error: archive did not contain AwesomeCities.app" >&2
  exit 1
fi

echo "==> installing to /Applications"
cp -R "$app" /Applications/
echo "Installed Awesome Cities — launch it from /Applications or Spotlight."
