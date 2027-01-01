#!/usr/bin/env python3
"""Add IANA timezone identifiers to cities.csv, derived offline from each
city's coordinates with timezonefinder (tz boundary polygons bundled in the
timezonefinder-data package — no network). Idempotent: rewrites the column
wholesale, so rerun after any city addition or coordinate correction."""

import csv
from pathlib import Path

from timezonefinder import TimezoneFinder

DATA = Path(__file__).resolve().parent.parent / "csv"
tf = TimezoneFinder()


def main():
    with (DATA / "cities.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    base_fields = [f for f in rows[0] if f != "timezone"]
    fields = base_fields + ["timezone"]

    missing = []
    for row in rows:
        zone = tf.timezone_at(lat=float(row["lat"]), lng=float(row["lon"]))
        if zone is None:
            # oceanic coordinates (island capitals offshore) — nudge toward
            # the closest landmass by sampling a small ring
            lat, lon = float(row["lat"]), float(row["lon"])
            for ring in (0.05, 0.1, 0.2):
                for dlat, dlon in ((ring, 0), (-ring, 0), (0, ring), (0, -ring)):
                    zone = tf.timezone_at(lat=lat + dlat, lng=lon + dlon)
                    if zone:
                        break
                if zone:
                    break
        if zone is None:
            missing.append(row["id"])
            zone = ""
        row["timezone"] = zone

    with (DATA / "cities.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    zones = {row["timezone"] for row in rows if row["timezone"]}
    print(f"timezones written: {len(rows)} rows, {len(zones)} distinct zones")
    if missing:
        print(f"WARNING unresolved: {missing}")


if __name__ == "__main__":
    main()
