#!/usr/bin/env python3
"""Generate the awesome-list README.md from the canonical CSV data.

Sources: countries.csv, cities.csv. Output is a generated artifact — never
hand-edit README.md; edit the data or this script and regenerate.
"""

import csv
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent
ROOT = DATA.parent.parent


def load(name):
    rows = list(csv.reader(open(DATA / name, encoding="utf-8")))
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
    slug, name, prov, cc = city
    cname = country[1]
    is_capital = (cc, name.lower()) in capital_keys or country[3] == name
    bits = []
    if prov:
        bits.append(prov)
    bits.append(cname)
    if is_capital:
        bits.append("capital")
    return f"- [{name}]({wiki(name)}) — {', '.join(bits)}."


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
    continent_tables.append(f"| {continent} | {len(regions)} | {total} |")
    section = [f"## {continent}", ""]
    for region in sorted(regions):
        rows = sorted(regions[region], key=lambda rc: rc[0][1])
        section.append(f"### {region}")
        section.append("")
        section.extend(entry(c, ct) for c, ct in rows)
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
`packages/data/` is structured CSV data: {n_countries} countries with UN-style
regions and {n_cities} cities keyed to them. **The art collection** in
`packages/assets/arts/` holds a pixel-art skyline for every city in the
corpus, generated deterministically in code — never drawn in an editor —
at exactly 180×60 opaque pixels, grouped by continent, region, and country. **The
app** in `packages/apps/` is a native macOS explorer: a Touch Bar strip of
skylines, pickers, and a detail pane, fully offline.

The corpus is reusable as a dataset, not only readable as a list: slugs are
stable identifiers, every city joins to its country by ISO code, and the
art collection keys off the same slugs.

## At a glance

|                  |                    |                     |                          |
| ---------------- | ------------------ | ------------------- | ------------------------ |
| **{n_cities}** cities | **{n_countries}** countries | **{region_count}** regions | **{n_cities}** city skylines |

## Download the app

The macOS explorer is distributed as a zipped `.app` on
[GitHub Releases](https://github.com/hieudoanm/awesome-cities/releases) —
early builds are unsigned, so right-click → Open on first launch. The landing
site at [hieudoanm.github.io/awesome-cities](https://hieudoanm.github.io/awesome-cities/)
is the download page.

```sh
curl -fsSL https://raw.githubusercontent.com/hieudoanm/awesome-cities/master/scripts/install.sh | bash
```

## Explore regions

| Continent | Regions | Cities |
| --------- | ------: | -----: |
{chr(10).join(continent_tables)}

## City directory

The full directory below is generated from `packages/data/cities.csv` and
`packages/data/countries.csv` — do not edit it by hand. Capitals are tagged
`· capital`.

{chr(10).join(continent_sections)}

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

- `packages/data/countries.csv` — country, capital, continent, region
- `packages/data/cities.csv` — the city corpus; slugs are stable identifiers
- `packages/data/provinces_states.csv` — first-level administrative divisions;
  incorporates data from the [Countries States Cities Database](https://github.com/dr5hn/countries-states-cities-database),
  used under the [ODC Open Database License (ODbL-1.0)](https://github.com/dr5hn/countries-states-cities-database/blob/master/LICENSE)
  at upstream commit `67ca9cb2f4fbf6d78f632bc3f2a11e3847d3133c`
- City population ranking beyond the curated capitals and majors uses the
  [GeoNames](https://www.geonames.org/) geographical database, licensed
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- Pixel-art scenes are original works generated by the pipeline in
  `packages/assets/arts/` — no third-party artwork

## About

Awesome Cities is maintained by [@hieudoanm](https://github.com/hieudoanm).
The README is a generated artifact — edit the CSVs or
`packages/data/export_readme.py` and regenerate. MIT licensed.
"""

(ROOT / "README.md").write_text(readme)
print(f"README generated — {n_cities} cities, {len(readme.splitlines())} lines")
