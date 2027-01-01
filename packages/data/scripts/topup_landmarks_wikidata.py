#!/usr/bin/env python3
"""Top up under-covered landmark cities from Wikidata's structured graph.

The Wikipedia geosearch pipeline leaves tier-2/3 cities — mostly China and
India, where English article coverage is thin — below the five-landmark
target, and OpenStreetMap's Overpass endpoints are unreachable from some
networks. Wikidata is different in kind: items are instance-typed, so a
single SPARQL spatial query returns exactly structural landmarks (churches,
mosques, temples, museums, stadiums, monuments, towers, castles, palaces,
theatres) with no subdistrict/incident noise.

Rows are appended with source="wikidata" after existing entries, preserving
ranks. Pure stdlib; rerunnable; idempotent per city (existing wikidata rows
are replaced). Wikidata data is CC0.
"""

import csv
import json
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "csv"
ENDPOINT = "https://query.wikidata.org/sparql"
USER_AGENT = (
    "awesome-cities-landmark-topup/1.0 (https://github.com/hieudoanm/awesome-cities)"
)
SOURCE = "wikidata"
TARGET = 5

# structural landmark types: church, mosque, temple, museum, stadium,
# monument, tower, theatre, castle, palace, observatory, archaeological
# site, cemetery, bridge, pagoda, memorial
TYPES = (
    # church, mosque, temple, museum, stadium, monument, tower, theatre,
    # castle, palace, observatory, archaeological site, cemetery, bridge,
    # pagoda, memorial — plus common direct-instance subclasses (cathedral,
    # basilica, art museum, football stadium, clock tower, mosque building)
    "wd:Q16970 wd:Q32815 wd:Q44539 wd:Q33506 wd:Q483453 wd:Q4989906 "
    "wd:Q12518 wd:Q24354 wd:Q23413 wd:Q16560 wd:Q62832 wd:Q839954 "
    "wd:Q39614 wd:Q12280 wd:Q1094632 wd:Q170980 wd:Q2977 wd:Q1639354 "
    "wd:Q207694 wd:Q10480682 wd:Q623525 wd:Q125525315 wd:Q12323"
)

QUERY = """
SELECT DISTINCT ?item ?itemLabel WHERE {{
  SERVICE wikibase:around {{
    ?item wdt:P625 ?coord.
    bd:serviceParam wikibase:center "Point({lon} {lat})"^^geo:wktLiteral.
    bd:serviceParam wikibase:radius "{radius}".
  }}
  ?item wdt:P31 ?type.
  VALUES ?type {{ {types} }}
  SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
}}
LIMIT 40
"""

NOISE = (
    "railway station",
    "metro station",
    "subdistrict",
    "township",
    "airport",
    "station",
)


def rows(name):
    with open(DATA / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def query_city(lat, lon, radius=20):
    q = QUERY.format(lat=lat, lon=lon, radius=radius, types=TYPES)
    url = ENDPOINT + "?" + urllib.parse.urlencode({"query": q, "format": "json"})
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=40) as resp:
        data = json.load(resp)
    labels = []
    for row in data["results"]["bindings"]:
        label = row["itemLabel"]["value"].strip()
        # unlabeled items come back as their QID — useless as titles
        if label.startswith("Q") and label[1:].isdigit():
            continue
        if any(noise in label.lower() for noise in NOISE):
            continue
        if label not in labels:
            labels.append(label)
    return labels


def write_all(cities, by_city):
    out = []
    for city in cities:
        for row in sorted(
            by_city.get(city["id"], []), key=lambda r: int(r["rank"])
        ):
            out.append(row)
    fields = ["city_id", "rank", "title", "lat", "lon", "distance_m", "source"]
    with open(DATA / "landmarks.csv", "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(out)


def main():
    cities = rows("cities.csv")
    landmarks = rows("landmarks.csv")
    by_city = defaultdict(list)
    for row in landmarks:
        by_city[row["city_id"]].append(row)

    for city_id in list(by_city):
        by_city[city_id] = [
            r for r in by_city[city_id] if r.get("source") != SOURCE
        ]

    needy = [c for c in cities if len(by_city.get(c["id"], [])) < TARGET]
    print(f"{len(needy)} cities below {TARGET} landmarks", flush=True)

    gained = 0
    for index, city in enumerate(needy, start=1):
        existing = by_city.get(city["id"], [])
        have = TARGET - len(existing)
        try:
            labels = query_city(float(city["lat"]), float(city["lon"]))
        except Exception as exc:
            print(f"  {city['id']}: wikidata error {exc}", flush=True)
            time.sleep(5)
            continue
        seen = {r["title"].lower() for r in existing}
        added = 0
        for label in labels:
            if added >= have:
                break
            if label.lower() in seen:
                continue
            rank = len(existing) + added + 1
            existing.append(
                {
                    "city_id": city["id"],
                    "rank": rank,
                    "title": label,
                    "lat": "",
                    "lon": "",
                    "distance_m": "",
                    "source": SOURCE,
                }
            )
            seen.add(label.lower())
            added += 1
        if added:
            gained += 1
            print(f"  {city['id']}: +{added} ({'; '.join(labels[:3])})", flush=True)
        by_city[city["id"]] = existing
        write_all(cities, by_city)
        if index % 20 == 0:
            print(f"  {index}/{len(needy)} cities queried", flush=True)
        time.sleep(0.8)  # WDQS fair-use pacing


    write_all(cities, by_city)
    full = sum(1 for c in cities if len(by_city.get(c["id"], [])) >= TARGET)
    total = sum(len(by_city.get(c["id"], [])) for c in cities)
    print(
        f"landmarks.csv topped up: {total} rows — {full} full, "
        f"{len(cities) - full} partial; {gained} cities gained wikidata entries"
    )


if __name__ == "__main__":
    main()
