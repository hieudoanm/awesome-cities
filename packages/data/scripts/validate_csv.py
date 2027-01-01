"""Validate referential integrity and uniqueness of the csv data corpus."""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    countries = list(
        csv.DictReader((ROOT / "csv/countries.csv").open(newline="", encoding="utf-8"))
    )
    cities = list(
        csv.DictReader((ROOT / "csv/cities.csv").open(newline="", encoding="utf-8"))
    )
    provinces = list(
        csv.DictReader(
            (ROOT / "csv/provinces_states.csv").open(newline="", encoding="utf-8")
        )
    )
    country_codes = {row["code"] for row in countries}
    province_keys = {(row["name"], row["country_code"]) for row in provinces}
    missing = {
        (row["province_state"], row["country_code"]) for row in cities if row["province_state"]
    } - province_keys

    assert len(countries) == 195, len(countries)
    assert len({row["id"] for row in countries}) == len(countries)
    assert len({row["id"] for row in cities}) == len(cities)
    assert len({row["id"] for row in provinces}) == len(provinces)
    assert all(row["country_code"] in country_codes for row in cities)
    assert all(row["country_code"] in country_codes for row in provinces)
    assert {row["country_code"] for row in provinces} == country_codes
    assert not missing, sorted(missing)
    print(
        f"validated {len(countries)} countries, {len(cities)} cities, "
        f"{len(provinces)} provinces/states"
    )


if __name__ == "__main__":
    main()
