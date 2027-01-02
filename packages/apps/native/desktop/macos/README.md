# AwesomeCities for macOS

AwesomeCities is a native AppKit city explorer using the offline pixel-art
corpus in `packages/assets/arts/sprites/cities`. The main window shows a crisp
3× nearest-neighbor rendering of the selected city. A separate searchable picker
window handles the 1,024-city corpus; the Touch Bar and persistent bottom bar
both show only the current city.

## Data

- `packages/assets/arts/sprites/cities/manifest.json` maps cities to
  hierarchical image files and scene metadata.
- `packages/assets/arts/sprites/cities/<continent>/<region>/<country>/*.png`
  contains the 180×60 pixel art.
- `packages/data/csv/countries.csv` is the country metadata source of truth:
  `id,name,code,capital,continent,region`; `region` is additional geographic
  metadata.
- `packages/data/csv/cities.csv` and `packages/data/csv/provinces_states.csv`
  are bundled for city and first-level administrative metadata.

The artwork manifest already carries continent, region, country-code, and
capital flags. Rows are grouped into Europe, Asia, Africa, North America, South
America, and Oceania. North America includes Central America and the Caribbean.

## Build and run

```bash
make build    # swift build + assemble build/AwesomeCities.app
make run      # build and open the app
make test     # run AwesomeCitiesCore unit tests
make package  # build dist/AwesomeCities-macos.zip and .dmg + checksums
make art      # regenerate missing capital artwork
make clean    # remove .build/, build/, and dist/
```

The build bundles all 1,024 PNG files, `manifest.json`, and the CSV metadata;
the app does not download artwork or city metadata at runtime. It requires macOS
13 or later. Physical Touch Bar output requires a MacBook Pro with a Touch Bar.

## Use

- choose **Choose City…** (or press ⌘F) to open the separate picker window
- search by city, country, region, continent, or ISO code; filter results with
  the cascading continent → region → country popups (choosing a continent
  narrows the available regions, and choosing a region narrows the available
  countries)
- click a result to select it immediately; double-click a result to select and
  close
- use ←/→ to move within the selected continent, or space for a random city
- choosing a city outside the active continent switches the filter to that
  city's continent
- the Touch Bar and persistent bottom bar follow the selected city only
- the bottom bar shows the selected skyline at its full 180×60 native size,
  bottom-aligned so the artwork touches the Dock; a compact overlay on the image
  shows the city name and current temperature
