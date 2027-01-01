#!/usr/bin/env python3
"""Generate provinces_states.csv for the sovereign countries in countries.csv.

The upstream Countries States Cities Database is pinned to a commit so output
is reproducible. The source marks principal administrative divisions with
level == "1"; a small number of countries lack that flag and are supplemented
with their appropriate first-level unit type. Vatican City has no ISO 3166-2
first-level subdivision, so it is represented by its unitary city-state entry.
"""

import argparse
import csv
import json
import re
import unicodedata
import urllib.request
from collections import Counter
from pathlib import Path

SOURCE_URL = (
    "https://raw.githubusercontent.com/dr5hn/countries-states-cities-database/"
    "67ca9cb2f4fbf6d78f632bc3f2a11e3847d3133c/json/states.json"
)

ROOT = Path(__file__).resolve().parent.parent
CSV_DIR = ROOT / "csv"
OUTPUT = CSV_DIR / "provinces_states.csv"

# Countries whose source rows do not use level == "1" for their first-level
# administrative units.
FALLBACK_TYPES = {
    "BI": {"province"},  # provinces
    "KI": {"island group"},  # island groups are the only ISO-listed divisions
    "MC": {"quarter"},  # quarters
    "MH": {"municipality"},  # municipalities beneath two geographic island chains
}

# Unitary countries with no smaller first-level administrative division.
UNITARY_ENTRIES = {
    "VA": "Vatican City",
}


def slugify(value):
    ascii_value = (
        unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    )
    return re.sub(r"[^a-z0-9]+", "-", ascii_value.lower()).strip("-")


def row_id(row):
    code = (
        row.get("iso3166_2") or f"{row['country_code']}-{row.get('iso2') or row['id']}"
    )
    return code.lower()


def clean_name(name):
    return " ".join(str(name).split())


def read_csv(name):
    with (CSV_DIR / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Generate first-level administrative division rows for every country."
        )
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=OUTPUT,
        help="CSV output path (default: packages/data/csv/provinces_states.csv)",
    )
    args = parser.parse_args()

    with urllib.request.urlopen(SOURCE_URL, timeout=60) as response:
        source_rows = json.loads(response.read().decode("utf-8"))

    countries = read_csv("countries.csv")
    cities = read_csv("cities.csv")
    country_codes = {row["code"] for row in countries}

    selected = [
        row
        for row in source_rows
        if row.get("country_code") in country_codes and str(row.get("level")) == "1"
    ]
    covered = {row["country_code"] for row in selected}

    for code in sorted(country_codes - covered):
        wanted_types = FALLBACK_TYPES.get(code, set())
        supplement = [
            row
            for row in source_rows
            if row.get("country_code") == code
            and (row.get("type") or "").lower() in wanted_types
        ]
        selected.extend(supplement)
        if supplement:
            covered.add(code)

    rows = [
        {
            "id": row_id(row),
            "name": clean_name(row["name"]),
            "country_code": row["country_code"],
        }
        for row in selected
    ]

    for code, name in sorted(UNITARY_ENTRIES.items()):
        if code in country_codes and code not in covered:
            rows.append(
                {
                    "id": f"{code.lower()}-{slugify(name)}",
                    "name": name,
                    "country_code": code,
                }
            )
            covered.add(code)

    rows.sort(key=lambda row: (row["country_code"], row["name"].casefold(), row["id"]))

    ids = [row["id"] for row in rows]
    duplicate_ids = sorted(key for key, count in Counter(ids).items() if count > 1)
    invalid_ids = [value for value in ids if not re.fullmatch(r"[a-z0-9-]+", value)]
    missing_country_codes = sorted(country_codes - covered)
    unknown_country_codes = sorted(
        {row["country_code"] for row in rows} - country_codes
    )
    empty_names = [row for row in rows if not row["name"]]

    if duplicate_ids:
        raise SystemExit(f"duplicate ids: {duplicate_ids[:20]}")
    if invalid_ids:
        raise SystemExit(f"invalid ids: {invalid_ids[:20]}")
    if missing_country_codes:
        raise SystemExit(f"countries without rows: {missing_country_codes}")
    if unknown_country_codes:
        raise SystemExit(f"unknown country codes: {unknown_country_codes}")
    if empty_names:
        raise SystemExit(f"empty subdivision names: {empty_names[:5]}")

    province_keys = {(row["name"], row["country_code"]) for row in rows}
    missing_city_references = sorted(
        {
            (row["province_state"], row["country_code"])
            for row in cities
            if row["province_state"]
        }
        - province_keys
    )
    if missing_city_references:
        raise SystemExit(f"city references missing: {missing_city_references}")

    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["id", "name", "country_code"],
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)

    print(
        f"wrote {len(rows)} rows covering {len(covered)}/{len(country_codes)} countries"
    )


if __name__ == "__main__":
    main()
