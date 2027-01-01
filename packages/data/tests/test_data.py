"""Referential-integrity tests for the canonical Awesome Cities CSV corpus."""

import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "csv"


def rows(name):
    with (DATA / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_countries_are_unique_and_complete():
    countries = rows("countries.csv")
    assert len(countries) == 195
    assert len({row["id"] for row in countries}) == len(countries)
    assert len({row["code"] for row in countries}) == len(countries)
    assert all(row["name"] and row["capital"] for row in countries)
    assert {row["continent"] for row in countries} == {
        "Africa",
        "Asia",
        "Europe",
        "North America",
        "South America",
        "Oceania",
    }


def test_cities_have_unique_ids_valid_countries_and_coordinates():
    countries = {row["code"] for row in rows("countries.csv")}
    cities = rows("cities.csv")
    assert len(cities) == 1024
    assert len({row["id"] for row in cities}) == len(cities)
    assert all(row["country_code"] in countries for row in cities)
    assert all(-90 <= float(row["lat"]) <= 90 for row in cities)
    assert all(-180 <= float(row["lon"]) <= 180 for row in cities)


def test_provinces_cover_every_country_and_resolve_city_references():
    countries = {row["code"] for row in rows("countries.csv")}
    cities = rows("cities.csv")
    provinces = rows("provinces_states.csv")
    assert len({row["id"] for row in provinces}) == len(provinces)
    assert {row["country_code"] for row in provinces} == countries
    assert all(row["name"].strip() for row in provinces)

    province_keys = {(row["name"], row["country_code"]) for row in provinces}
    missing = {
        (row["province_state"], row["country_code"])
        for row in cities
        if row["province_state"]
    } - province_keys
    assert not missing


def test_landmarks_reference_cities_and_have_valid_rankings():
    city_ids = {row["id"] for row in rows("cities.csv")}
    landmarks = rows("landmarks.csv")
    assert landmarks
    assert all(row["city_id"] in city_ids for row in landmarks)
    assert all(1 <= int(row["rank"]) <= 5 for row in landmarks)
    assert all(-90 <= float(row["lat"]) <= 90 for row in landmarks)
    assert all(-180 <= float(row["lon"]) <= 180 for row in landmarks)
    assert all(int(row["distance_m"]) >= 0 for row in landmarks)

    by_city = {}
    for row in landmarks:
        by_city.setdefault(row["city_id"], []).append(int(row["rank"]))
    assert all(len(ranks) <= 5 for ranks in by_city.values())
    assert all(sorted(ranks) == ranks for ranks in by_city.values())
