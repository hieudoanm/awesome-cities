#!/usr/bin/env python3
"""Top up under-covered landmark cities from OpenStreetMap via the Overpass
API. The Wikipedia geosearch pipeline (fetch_landmarks.py) leaves some cities
— mostly in parts of the world with sparse English article coverage — below
the five-landmark target. This pass appends named OSM tourism/historic
features (preferring `name:en` when present) after the Wikipedia entries,
preserving their ranks.

OSM data is ODbL 1.0 — attribution lives in the repository README. Pure
stdlib; rerunnable; idempotent per city (existing OSM rows are replaced).
"""

import csv
import json
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "csv"
OVERPASS = "https://overpass-api.de/api/interpreter"
USER_AGENT = (
    "awesome-cities-landmark-topup/1.0 (https://github.com/hieudoanm/awesome-cities)"
)
OSM_SOURCE = "osm"
TARGET = 5

QUERY_TEMPLATE = """[out:json][timeout:25];
(
  node["tourism"~"museum|attraction|monument"](around:{radius},{lat},{lon});
  node["historic"~"monument|castle|memorial|temple|archaeological_site"](around:{radius},{lat},{lon});
  way["tourism"~"museum|attraction|monument"](around:{radius},{lat},{lon});
  way["historic"~"monument|castle|memorial|temple"](around:{radius},{lat},{lon});
  node["amenity"~"theatre|place_of_worship"]["name"](around:{radius},{lat},{lon});
);
out center 25;"""


def rows(name):
    with (DATA / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def overpass(lat, lon, radius):
    query = QUERY_TEMPLATE.format(radius=radius, lat=lat, lon=lon)
    payload = urllib.parse.urlencode({"data": query}).encode()
    req = urllib.request.Request(
        OVERPASS, data=payload, headers={"User-Agent": USER_AGENT}
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp).get("elements", [])


def element_name(tags):
    return tags.get("name:en") or tags.get("name") or ""


def haversine_m(lat1, lon1, lat2, lon2):
    from math import asin, cos, radians, sin, sqrt

    rlat1, rlat2 = radians(lat1), radians(lat2)
    dlat, dlon = radians(lat2 - lat1), radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(rlat1) * cos(rlat2) * sin(dlon / 2) ** 2
    return 2 * 6371000 * asin(sqrt(a))


def main():
    cities = rows("cities.csv")
    landmarks = rows("landmarks.csv")
    by_city = defaultdict(list)
    for row in landmarks:
        by_city[row["city_id"]].append(row)

    # drop prior osm rows — this pass regenerates them deterministically
    for city_id in list(by_city):
        by_city[city_id] = [
            r for r in by_city[city_id] if r.get("source") != OSM_SOURCE
        ]

    needy = [c for c in cities if len(by_city.get(c["id"], [])) < TARGET]
    print(f"{len(needy)} cities below {TARGET} landmarks", flush=True)

    filled = 0
    for index, city in enumerate(needy, start=1):
        existing = by_city.get(city["id"], [])
        have = TARGET - len(existing)
        try:
            elements = overpass(city["lat"], city["lon"], 15000)
        except Exception as exc:
            print(f"  {city['id']}: overpass error {exc}", flush=True)
            elements = []
        seen = {r["title"].lower() for r in existing}
        added = 0
        for element in elements:
            if added >= have:
                break
            tags = element.get("tags", {})
            name = element_name(tags).strip()
            if not name or name.lower() in seen:
                continue
            center = element.get("center", {})
            lat = element.get("lat", center.get("lat"))
            lon = element.get("lon", center.get("lon"))
            if lat is None or lon is None:
                continue
            rank = len(existing) + added + 1
            existing.append(
                {
                    "city_id": city["id"],
                    "rank": str(rank),
                    "title": name,
                    "lat": f"{lat:.5f}",
                    "lon": f"{lon:.5f}",
                    "distance_m": str(
                        int(
                            round(
                                haversine_m(
                                    float(city["lat"]),
                                    float(city["lon"]),
                                    lat,
                                    lon,
                                )
                            )
                        )
                    ),
                    "source": OSM_SOURCE,
                }
            )
            seen.add(name.lower())
            added += 1
        by_city[city["id"]] = existing
        if added:
            filled += 1
        if index % 20 == 0:
            print(f"  {index}/{len(needy)}", flush=True)
        time.sleep(0.5)  # Overpass courtesy pacing

    # write back: wikipedia rows keep their rank, osm rows follow
    all_rows = []
    full = partial = empty = 0
    for city in cities:
        entries = sorted(by_city.get(city["id"], []), key=lambda r: int(r["rank"]))[
            :TARGET
        ]
        count = len(entries)
        full += count == TARGET
        partial += 0 < count < TARGET
        empty += count == 0
        all_rows.extend(entries)

    fieldnames = ["city_id", "rank", "title", "lat", "lon", "distance_m", "source"]
    with (DATA / "landmarks.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for row in all_rows:
            row = dict(row)
            row.setdefault("source", "wikipedia")
            writer.writerow(row)
    print(
        f"landmarks.csv topped up: {len(all_rows)} rows — "
        f"{full} full, {partial} partial, {empty} empty; "
        f"{filled} cities gained OSM entries",
        flush=True,
    )


if __name__ == "__main__":
    main()
