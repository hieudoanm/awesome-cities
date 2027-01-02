"""Manifest/schema tests tying generated art back to the CSV corpus."""

import csv
import json
from pathlib import Path

ARTS = Path(__file__).resolve().parent.parent
CITIES = ARTS / "sprites" / "cities"
DATA = ARTS.parent.parent / "data" / "csv"

REQUIRED_ENTRY_KEYS = {
    "country",
    "capital",
    "file",
    "environment",
    "continent",
    "code",
    "region",
    "is_capital",
    "lat",
    "lon",
    "timezone",
    "vehicles",
    "water",
}


def read_csv(name):
    with (DATA / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def manifest():
    return json.loads((CITIES / "manifest.json").read_text())


def test_manifest_top_level_shape():
    data = manifest()
    entries = data["capitals"]
    assert data["width"] == 180
    assert data["height"] == 60
    assert data["pixel_size"] == 1
    assert data["count"] == len(entries)
    assert len(entries) == len(read_csv("cities.csv"))
    assert isinstance(data["note"], str) and data["note"]


def test_manifest_entry_schema_and_coordinates():
    for entry in manifest()["capitals"]:
        assert set(entry) == REQUIRED_ENTRY_KEYS
        assert entry["country"].strip()
        assert entry["capital"].strip()
        assert entry["environment"].strip()
        assert entry["continent"].strip()
        assert entry["region"].strip()
        assert len(entry["code"]) == 2 and entry["code"].isupper()
        assert isinstance(entry["is_capital"], bool)
        assert -90 <= entry["lat"] <= 90
        assert -180 <= entry["lon"] <= 180
        assert entry["file"].endswith(".png")
        assert entry["timezone"].strip()
        assert entry["vehicles"] and all(
            isinstance(name, str) and name for name in entry["vehicles"]
        )
        assert isinstance(entry["water"], bool)


def test_manifest_entries_match_countries_and_city_ids():
    countries = {row["code"]: row for row in read_csv("countries.csv")}
    cities = read_csv("cities.csv")
    files = []
    city_keys = []

    for entry in manifest()["capitals"]:
        country = countries[entry["code"]]
        assert entry["country"] == country["name"]
        assert entry["continent"] == country["continent"]
        assert entry["region"] == country["region"]

        matches = [
            row
            for row in cities
            if row["country_code"] == entry["code"] and row["name"] == entry["capital"]
        ]
        assert len(matches) == 1
        assert Path(entry["file"]).stem == matches[0]["id"]
        assert entry["is_capital"] == (entry["capital"] == country["capital"])
        files.append(entry["file"])
        city_keys.append((entry["country"], entry["capital"]))

    assert len(files) == len(set(files))
    assert len(city_keys) == len(set(city_keys))


def test_exactly_one_capital_scene_per_country():
    countries = read_csv("countries.csv")
    entries = manifest()["capitals"]
    capital_entries = [entry for entry in entries if entry["is_capital"]]
    assert len(capital_entries) == len(countries) == 195
    assert {entry["code"] for entry in capital_entries} == {
        row["code"] for row in countries
    }
