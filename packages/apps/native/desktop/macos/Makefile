APP_NAME := AwesomeCities
ROOT := ../../../../..
BUILD_DIR := build
APP := $(BUILD_DIR)/$(APP_NAME).app
RESOURCES := $(APP)/Contents/Resources
CITY_ART := $(ROOT)/packages/assets/arts/sprites/cities
VEHICLE_SPRITES := $(ROOT)/packages/assets/arts/sprites/props/vehicles
DATA_DIR := $(ROOT)/packages/data/csv
COUNTRIES_CSV := $(DATA_DIR)/countries.csv
CITIES_CSV := $(DATA_DIR)/cities.csv
PROVINCES_STATES_CSV := $(DATA_DIR)/provinces_states.csv
ICON_ICNS := Resources/AwesomeCities.icns
DIST_DIR := dist
ZIP := $(DIST_DIR)/$(APP_NAME)-macos.zip
DMG := $(DIST_DIR)/$(APP_NAME)-macos.dmg
DMG_STAGING := $(DIST_DIR)/dmg-staging

.PHONY: build run clean art check test package zip dmg

build: check
	swift build -c release --arch arm64 --arch x86_64
	rm -rf "$(APP)"
	mkdir -p "$(APP)/Contents/MacOS" "$(RESOURCES)/cities" "$(RESOURCES)/sprites"
	cp "$$(swift build -c release --arch arm64 --arch x86_64 --show-bin-path 2>/dev/null)/$(APP_NAME)" "$(APP)/Contents/MacOS/$(APP_NAME)"
	cp Info.plist "$(APP)/Contents/Info.plist"
	cp "$(COUNTRIES_CSV)" "$(RESOURCES)/countries.csv"
	cp "$(CITIES_CSV)" "$(RESOURCES)/cities.csv"
	cp "$(PROVINCES_STATES_CSV)" "$(RESOURCES)/provinces_states.csv"
	cp "$(ICON_ICNS)" "$(RESOURCES)/AppIcon.icns"
	rsync -a --delete "$(CITY_ART)/" "$(RESOURCES)/cities/"
	rsync -a --delete "$(VEHICLE_SPRITES)/" "$(RESOURCES)/sprites/vehicles/"
	codesign --force --sign - "$(APP)" >/dev/null 2>&1 || true
	plutil -lint "$(APP)/Contents/Info.plist" >/dev/null
	@echo "built $(APP)"

check:
	@test -f "$(CITY_ART)/manifest.json" || { echo "missing $(CITY_ART)/manifest.json — run make art"; exit 1; }
	@test -f "$(CITY_ART)/europe/northern-europe/united-kingdom/london.png" || { echo "missing nested city art — run make art"; exit 1; }
	@test -f "$(COUNTRIES_CSV)" || { echo "missing $(COUNTRIES_CSV)"; exit 1; }
	@test -f "$(CITIES_CSV)" || { echo "missing $(CITIES_CSV)"; exit 1; }
	@test -f "$(PROVINCES_STATES_CSV)" || { echo "missing $(PROVINCES_STATES_CSV)"; exit 1; }

art:
	cd "$(ROOT)/packages/assets/arts" && python3 scripts/generate_capitals.py

test:
	swift test

package: zip dmg

zip: build
	mkdir -p "$(DIST_DIR)"
	rm -f "$(ZIP)"
	ditto -c -k --sequesterRsrc --keepParent "$(APP)" "$(ZIP)"
	shasum -a 256 "$(ZIP)" > "$(ZIP).sha256"

dmg: build
	rm -rf "$(DMG_STAGING)"
	mkdir -p "$(DMG_STAGING)"
	rm -f "$(DMG)"
	cp -R "$(APP)" "$(DMG_STAGING)/"
	ln -s /Applications "$(DMG_STAGING)/Applications"
	@if diskutil image create from --help >/dev/null 2>&1; then \
		diskutil image create from --format UDZO --volumeName "$(APP_NAME)" \
			"$(DMG_STAGING)" "$(DMG)" >/dev/null 2>&1; \
	else \
		hdiutil create -volname "$(APP_NAME)" -srcfolder "$(DMG_STAGING)" \
			-ov -format UDZO "$(DMG)" >/dev/null; \
	fi
	rm -rf "$(DMG_STAGING)"
	shasum -a 256 "$(DMG)" > "$(DMG).sha256"
	@echo "packaged $(ZIP) and $(DMG)"

run: build
	open "$(APP)"

clean:
	rm -rf .build build dist
