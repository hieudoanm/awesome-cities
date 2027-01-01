#!/usr/bin/env bash
# Install the latest Open Pixel Bar release from GitHub.
set -euo pipefail

REPO="hieudoanm/open.pixel.bar"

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
curl -fsSL "$asset_url" -o "$tmp/open-pixel-bar.zip"
unzip -q "$tmp/open-pixel-bar.zip" -d "$tmp"

app=$(find "$tmp" -maxdepth 2 -name 'OpenPixelBar.app' | head -1)
if [ -z "$app" ]; then
  echo "error: archive did not contain OpenPixelBar.app" >&2
  exit 1
fi

echo "==> installing to /Applications"
cp -R "$app" /Applications/
echo "Installed Open Pixel Bar — launch it from /Applications or Spotlight."
