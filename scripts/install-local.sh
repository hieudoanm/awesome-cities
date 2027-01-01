#!/usr/bin/env bash
# Build and install AwesomeCities from this checkout.
#
# The app is a native SwiftPM/AppKit application under
# packages/apps/native/desktop/macos. This script builds it with make and
# copies the .app into /Applications.
set -euo pipefail

cd "$(dirname "$0")/.."

APP_DIR="packages/apps/native/desktop/macos"
APP_PATH="$APP_DIR/build/AwesomeCities.app"

echo "==> building AwesomeCities (Release)"
make -C "$APP_DIR" build

if [ ! -d "$APP_PATH" ]; then
  echo "error: expected app bundle at $APP_PATH" >&2
  exit 1
fi

echo "==> installing to /Applications"
cp -R "$APP_PATH" /Applications/
echo "Installed AwesomeCities — launch it from /Applications or Spotlight."
