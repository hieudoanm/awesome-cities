#!/usr/bin/env python3
"""Generate the awesome-list README.md from the canonical CSV data.

Sources: countries.csv, cities.csv. Output is a generated artifact — never
hand-edit README.md; edit the data or this script and regenerate.
"""

import csv
import shutil
import subprocess
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent
CSV_DIR = DATA / "csv"
ROOT = DATA.parent.parent


def load(name):
    with open(CSV_DIR / name, encoding="utf-8") as handle:
        rows = list(csv.reader(handle))
    return rows[0], [r for r in rows[1:] if r and any(r)]


c_header, countries = load("countries.csv")
ct_header, cities = load("cities.csv")

country_by_code = {r[2]: r for r in countries}
capital_keys = {(r[2], r[3].lower()) for r in countries}

# group cities: continent -> region -> [(city_row, country_row)]
tree = defaultdict(lambda: defaultdict(list))
for row in cities:
    country = country_by_code.get(row[3])
    if not country:
        continue
    continent, region = country[4], country[5]
    tree[continent][region].append((row, country))


def wiki(name):
    return "https://en.wikipedia.org/wiki/" + name.replace(" ", "_")


def entry(city, country):
    slug, name, prov, cc = city[:4]
    is_capital = (cc, name.lower()) in capital_keys or country[3] == name
    bits = []
    if prov:
        bits.append(prov)
    if is_capital:
        bits.append("capital")
    if not bits:
        return f"- [{name}]({wiki(name)})"
    return f"- [{name}]({wiki(name)}) — {', '.join(bits)}."


def markdown_table(headers, rows, right_aligned=()):
    widths = [len(str(header)) for header in headers]
    for row in rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(str(cell)))

    def format_row(row):
        cells = []
        for index, cell in enumerate(row):
            value = str(cell)
            cells.append(
                value.rjust(widths[index])
                if index in right_aligned
                else value.ljust(widths[index])
            )
        return "| " + " | ".join(cells) + " |"

    separator = []
    for index, width in enumerate(widths):
        separator.append(
            ("-" * (width - 1) + ":") if index in right_aligned else "-" * width
        )
    return "\n".join(
        [format_row(headers), "| " + " | ".join(separator) + " |"]
        + [format_row(row) for row in rows]
    )


# stats
n_cities = len(cities)
n_countries = len(countries)
n_capitals = sum(1 for r in countries if r)
region_count = len({r[5] for r in countries})

continent_tables = []
continent_sections = []
toc_regions = []
for continent in sorted(tree):
    regions = tree[continent]
    total = sum(len(v) for v in regions.values())
    n_countries_continent = len(
        {country[0] for region_rows in regions.values() for _city, country in region_rows}
    )
    continent_tables.append((continent, len(regions), n_countries_continent, total))
    section = [f"## {continent}", ""]
    for region in sorted(regions):
        rows = sorted(regions[region], key=lambda rc: (rc[1][1], rc[0][1].lower()))
        section.append(f"### {region}")
        section.append("")
        current_country = None
        for c, ct in rows:
            if ct[1] != current_country:
                current_country = ct[1]
                if section[-1] != "":
                    section.append("")
                section.append(f"#### {current_country}")
                section.append("")
            section.append(entry(c, ct))
        section.append("")
    continent_sections.append("\n".join(section).rstrip())
    toc_regions.append(continent)

toc = "\n".join(
    [
        "- [Overview](#overview)",
        "- [At a glance](#at-a-glance)",
        "- [Download the app](#download-the-app)",
        "- [Explore regions](#explore-regions)",
        "- [City directory](#city-directory)",
    ]
    + [f"  - [{c}](#{c.lower().replace(' ', '-')})" for c in toc_regions]
    + [
        "- [Inclusion criteria](#inclusion-criteria)",
        "- [Data & attribution](#data--attribution)",
        "- [About](#about)",
    ]
)

city_sections = "\n\n".join(continent_sections)

readme = f"""# Awesome Cities [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

![cities](https://img.shields.io/badge/cities-{n_cities}-2dd4bf) ![countries](https://img.shields.io/badge/countries-{n_countries}-7c6cf0) [![Contributors](https://img.shields.io/github/contributors/hieudoanm/awesome-cities)](https://github.com/hieudoanm/awesome-cities/graphs/contributors) [![Stars](https://img.shields.io/github/stars/hieudoanm/awesome-cities?style=flat)](https://github.com/hieudoanm/awesome-cities)

![Awesome Cities — pixel-art skylines and a machine-readable city corpus](assets/branding/svg/og.svg)

A curated, machine-readable corpus of the world's significant cities — every
national capital plus the major non-capitals — paired with deterministic
pixel-art skylines and a native macOS explorer app.

## Contents

{toc}

## Overview

Awesome Cities combines three complementary artifacts. **The corpus** in
`packages/data/csv/` is structured CSV data: {n_countries} countries with UN-style
regions and {n_cities} cities keyed to them. **The art collection** in
`packages/assets/arts/` holds a pixel-art skyline for every city in the
corpus, generated deterministically in code — never drawn in an editor —
at exactly 180×60 pixels — transparent-background silhouettes,
grouped by continent, region, and country. **The
app** in `packages/apps/` is a native macOS explorer: a Touch Bar strip of
skylines, pickers, and a detail pane, fully offline.

The corpus is reusable as a dataset, not only readable as a list: slugs are
stable identifiers, every city joins to its country by ISO code, and the
art collection keys off the same slugs.

## At a glance

{markdown_table(("", "", "", ""), [(f"**{n_cities}** cities", f"**{n_countries}** countries", f"**{region_count}** regions", f"**{n_cities}** city skylines")])}

## Download the app

The macOS explorer is distributed as a DMG installer (with a zipped `.app`
also available) on
[GitHub Releases](https://github.com/hieudoanm/awesome-cities/releases) —
early builds are unsigned, so right-click → Open on first launch. The landing
site at [hieudoanm.github.io/awesome-cities](https://hieudoanm.github.io/awesome-cities/)
is the download page.

```sh
curl -fsSL https://raw.githubusercontent.com/hieudoanm/awesome-cities/master/scripts/install.sh | bash
```

## Explore regions

{markdown_table(
        ("Continent", "Regions", "Countries", "Cities"),
        continent_tables,
        right_aligned={1, 2, 3},
    )}

## City directory

The full directory below is generated from `packages/data/csv/cities.csv` and
`packages/data/csv/countries.csv` — do not edit it by hand. Capitals are tagged
`· capital`.

{city_sections}

## Inclusion criteria

A city belongs in the corpus when it:

- Is a national capital of one of the 195 countries (193 UN member states
  plus the Holy See and Palestine), or
- Is a globally significant non-capital — typically a metropolitan area of
  roughly 700,000 people or more, or a city of outsized economic or cultural
  weight (Hong Kong, Geneva, Zurich, …), and
- Has a unique lowercase-hyphen slug and a valid ISO country code joining it
  to `countries.csv`.

## Data & attribution

- `packages/data/csv/countries.csv` — country, capital, continent, region
- `packages/data/csv/cities.csv` — the city corpus; slugs are stable identifiers
- `packages/data/csv/provinces_states.csv` — first-level administrative divisions;
  incorporates data from the [Countries States Cities Database](https://github.com/dr5hn/countries-states-cities-database),
  used under the [ODC Open Database License (ODbL-1.0)](https://github.com/dr5hn/countries-states-cities-database/blob/master/LICENSE)
  at upstream commit `67ca9cb2f4fbf6d78f632bc3f2a11e3847d3133c`
- City population ranking beyond the curated capitals and majors uses the
  [GeoNames](https://www.geonames.org/) geographical database, licensed
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- `packages/data/csv/landmarks.csv` — up to five notable places per city,
  fetched from the [English Wikipedia](https://en.wikipedia.org/) API
  (geosearch candidates merged with human-curated landmark categories and,
  for dense cities, links from the city article itself), filtered to places
  and ranked by Wikipedia sitelink count. Cities with thin Wikipedia coverage
  are topped up with named tourism/historic features from
  [OpenStreetMap](https://www.openstreetmap.org/) via the Overpass API.
  Wikipedia content is licensed
  [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); OpenStreetMap
  data is available under the
  [Open Database License (ODbL)](https://www.openstreetmap.org/copyright) —
  © OpenStreetMap contributors. Regenerate with
  `uv run --project packages/data python packages/data/scripts/fetch_landmarks.py`
  and `uv run --project packages/data python packages/data/scripts/topup_landmarks_osm.py`
- Pixel-art scenes are original works generated by the pipeline in
  `packages/assets/arts/` — no third-party artwork

## About

Awesome Cities is maintained by [@hieudoanm](https://github.com/hieudoanm).
The README is a generated artifact — edit the CSVs or
`packages/data/scripts/export_readme.py` and regenerate with
`uv run --project packages/data python packages/data/scripts/export_readme.py`. MIT licensed.
"""

(ROOT / "README.md").write_text(readme)
if shutil.which("pnpm"):
    subprocess.run(
        ["pnpm", "exec", "prettier", "--write", "README.md"],
        cwd=ROOT,
        check=True,
    )
print(f"README generated — {n_cities} cities, {len(readme.splitlines())} lines")
