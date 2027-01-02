# 02 — Features

## Menu-bar skyline

The core feature: a 180×60 scene displayed in the menu bar. The system menu bar
is ~24 pt tall, so the scene is rendered at a height that fits, using
nearest-neighbor scaling to preserve hard pixel edges at every scale factor —
including Retina 2× backing where 1 point = 4 physical pixels exactly.

## City collection

512 city skylines across 195 countries, one PNG per city in the nested
`packages/assets/arts/sprites/cities/<continent>/<region>/<country>/` tree. Each
scene composes a transparent-background skyline silhouette with city-specific or
regionally appropriate landmarks plus environmental artifacts — trees, palms,
cacti, boats, waves, hills, dunes, or distant mountains. Landmark choice is
data-driven: `landmarks.csv` titles classify into visual archetypes through
multilingual keyword rules, a curated table covers famous non-capital icons
(Sydney's opera house, Osaka's castle, Giza's pyramids), and localized street
life — tuktuks in Thailand, double-deckers and phone boxes in the UK, vending
machines in Japan, yellow taxis in the US — renders in front of the skyline.

## Searchable picker window

The main window's **Choose City…** button (or ⌘F) opens a separate picker window
for the 512-city corpus. It searches case- and diacritic-insensitively across
city, country, region, continent, ISO code, and filename. Cascading popup
filters narrow results by continent, then region, then country: selecting a
continent restricts the region list, and selecting a region restricts the
country list. Rows show the pixel-art skyline and selection is immediate;
double-clicking closes the picker.

## Current-city bars

The persistent bottom bar is a transparent world-clock panel pinned over the
Dock: up to three pinned city slots ordered west-to-east, each with a pill
showing the city name, temperature, and local time in the city's own IANA
timezone. Empty slots show a dashed "+" placeholder that opens the city picker
in pin mode. The skylines are alive: the country's vehicle sprites — tuktuks in
Bangkok, double-deckers in London, boats in water cities — drive across the
bottom edge, while airplanes and helicopters occasionally cross the sky. The
Touch Bar deliberately avoids another long list: each shows only the selected
city. The bottom bar is a transparent panel: the skyline, enlarged to 270×90,
floats bottom-aligned so the artwork touches the Dock, with the city name and
current temperature in a row directly above the image rather than overlaid on
it. Keyboard and random navigation remain scoped by the active continent filter.

## Generator pipeline

`packages/assets/arts/scripts/generate_capitals.py` writes the bundled corpus
directly through `struct`/`zlib` — hand-rolled PNG encoding with zero imaging
dependencies. `draw_awesome_cities.py` remains a standalone original London
scene outside the corpus. This is a deliberate invariant: the pipeline must stay
auditable and deterministic, and adding a city means extending code or data, not
drawing pixels in an editor.
