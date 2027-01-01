#!/usr/bin/env bash
# Build and install Awesome Cities from this checkout.
#
# The app is a native macOS menu-bar app under
# packages/apps/native/desktop/macos. This script builds it with
# xcodebuild and copies the .app into /Applications.
set -euo pipefail

cd "$(dirname "$0")/.."

APP_DIR="packages/apps/native/desktop/macos"
if ! compgen -G "$APP_DIR/*.xcodeproj" >/dev/null && ! compgen -G "$APP_DIR/*.xcworkspace" >/dev/null; then
  echo "error: no Xcode project in $APP_DIR yet — nothing to build." >&2
  echo "The native app has not been scaffolded; see packages/apps/native/desktop/macos/README.md." >&2
  exit 1
fi

echo "==> building Awesome Cities (Release)"
xcodebuild -project "$APP_DIR"/*.xcodeproj \
  -scheme AwesomeCities \
  -configuration Release \
  -derivedDataPath build/DerivedData \
  build

APP_PATH="build/DerivedData/Build/Products/Release/AwesomeCities.app"
if [ ! -d "$APP_PATH" ]; then
  echo "error: expected app bundle at $APP_PATH" >&2
  exit 1
fi

echo "==> installing to /Applications"
cp -R "$APP_PATH" /Applications/
echo "Installed Awesome Cities — launch it from /Applications or Spotlight."
