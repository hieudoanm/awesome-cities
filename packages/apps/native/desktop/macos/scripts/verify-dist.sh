#!/usr/bin/env bash
# Package the app and verify every release artifact exists and is non-empty.
set -euo pipefail

cd "$(dirname "$0")/.."

make package
test -s dist/AwesomeCities-macos.zip
test -s dist/AwesomeCities-macos.zip.sha256
test -s dist/AwesomeCities-macos.dmg
test -s dist/AwesomeCities-macos.dmg.sha256
ls -lh dist/
