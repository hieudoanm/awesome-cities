APP_NAME := AwesomeCities
ROOT := ../../../../..
BUILD_DIR := build
APP := $(BUILD_DIR)/$(APP_NAME).app
RESOURCES := $(APP)/Contents/Resources
CITY_ART := $(ROOT)/packages/assets/arts/cities
DATA_DIR := $(ROOT)/packages/data
COUNTRIES_CSV := $(DATA_DIR)/countries.csv
CITIES_CSV := $(DATA_DIR)/cities.csv
PROVINCES_STATES_CSV := $(DATA_DIR)/provinces_states.csv
ICON_ICNS := Resources/AwesomeCities.icns

.PHONY: build run clean art check test

build: check
	swift build -c release
	rm -rf "$(APP)"
	mkdir -p "$(APP)/Contents/MacOS" "$(RESOURCES)/cities"
	cp ".build/release/$(APP_NAME)" "$(APP)/Contents/MacOS/$(APP_NAME)"
	cp Info.plist "$(APP)/Contents/Info.plist"
	cp "$(COUNTRIES_CSV)" "$(RESOURCES)/countries.csv"
	cp "$(CITIES_CSV)" "$(RESOURCES)/cities.csv"
	cp "$(PROVINCES_STATES_CSV)" "$(RESOURCES)/provinces_states.csv"
	cp "$(ICON_ICNS)" "$(RESOURCES)/AppIcon.icns"
	rsync -a --delete "$(CITY_ART)/" "$(RESOURCES)/cities/"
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
	cd "$(ROOT)/packages/assets/arts" && python3 generate_capitals.py

test:
	swift test

run: build
	open "$(APP)"

clean:
	rm -rf .build build
