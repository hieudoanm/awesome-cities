#!/usr/bin/env bash
# Verify a built AwesomeCities.app bundle is complete and universal.
set -euo pipefail

APP="${1:-$(dirname "$0")/../build/AwesomeCities.app}"
ROOT="$(cd "$(dirname "$0")/../../../../../.." && pwd)"

test -x "$APP/Contents/MacOS/AwesomeCities"
archs=$(lipo -archs "$APP/Contents/MacOS/AwesomeCities")
echo "binary architectures: $archs"
echo "$archs" | grep -q x86_64
echo "$archs" | grep -q arm64
test -f "$APP/Contents/Resources/countries.csv"
test -f "$APP/Contents/Resources/cities.csv"
test -f "$APP/Contents/Resources/provinces_states.csv"
test -f "$APP/Contents/Resources/cities/manifest.json"
test -f "$APP/Contents/Resources/cities/europe/northern-europe/united-kingdom/london.png"
expected_pngs=$(find "$ROOT/packages/assets/arts/sprites/cities" -name '*.png' | wc -l | tr -d ' ')
bundled_pngs=$(find "$APP/Contents/Resources/cities" -name '*.png' | wc -l | tr -d ' ')
test "$bundled_pngs" = "$expected_pngs"
plutil -lint "$APP/Contents/Info.plist"
codesign --verify --deep --strict "$APP" 2>&1 || true
echo "bundle verified: $APP"
