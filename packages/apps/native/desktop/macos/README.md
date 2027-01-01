# AwesomeCities for macOS

AwesomeCities is a native AppKit capital-city viewer using the offline pixel-art
corpus in `packages/assets/arts/cities`. The main window shows a crisp 3×
nearest-neighbor rendering of the selected capital. The Touch Bar presents the
same artwork in a horizontally scrollable `NSScrubber`; tapping a thumbnail
selects that capital.

## Data

- `packages/assets/arts/cities/manifest.json` maps capitals to image files and
  scene metadata.
- `packages/assets/arts/cities/*.png` contains the 180×60 pixel art.
- `packages/data/countries.csv` is the country metadata source of truth:
  `id,name,code,capital,continent,region`; `region` is additional geographic metadata.

The app joins artwork to `countries.csv` by exact country+capital pair. Rows
are grouped into Europe, Asia, Africa, North America, South America, and
Oceania. North America includes Central America and the Caribbean.

## Build and run

```bash
make build    # swift build + assemble build/AwesomeCities.app
make run      # build and open the app
make test     # run AwesomeCitiesCore unit tests
make art      # regenerate missing capital artwork
make clean    # remove .build/ and build/
```

The build bundles all 195 PNG files, `manifest.json`, and `countries.csv`; the
app does not download artwork or country metadata at runtime. It requires
macOS 13 or later. Physical Touch Bar output requires a MacBook Pro with a
Touch Bar.

## Use

- choose a continent to scope keyboard navigation and the Touch Bar scrubber
- choose a capital from the grouped capital popup
- swipe the Touch Bar horizontally and tap a city thumbnail
- use ←/→ to move within the selected continent, or space for a random capital
- choosing a city outside the active continent switches the filter to that
  city's continent
