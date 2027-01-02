"""Landing-page corpus index: every city scene as a flat JSON record the
static explorer can filter client-side. Walks the real scene tree (truth by
construction) and joins display names from the canonical CSV corpus.

    python3 export_landing_index.py
"""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parents[2]
SCENES = ROOT / "sprites" / "cities"
CITIES_CSV = REPO / "packages" / "data" / "csv" / "cities.csv"
OUT = REPO / "packages" / "landing" / "src" / "data" / "cities.json"


def main():
    city_names = {}
    with open(CITIES_CSV) as fh:
        for row in csv.DictReader(fh):
            city_names[row["id"]] = row["name"]

    records = []
    for png in sorted(SCENES.glob("*/*/*/*.png")):
        rel = png.relative_to(SCENES).with_suffix("")
        continent, region, country_slug, city_slug = rel.parts
        records.append(
            {
                "name": city_names.get(city_slug, city_slug.replace("-", " ")),
                "slug": city_slug,
                "path": str(rel),
                "continent": continent.replace("-", " "),
                "region": region.replace("-", " "),
                "country": country_slug.replace("-", " "),
            }
        )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(records, separators=(",", ":")) + "\n")
    print(f"landing index: {len(records)} cities -> {OUT}")


if __name__ == "__main__":
    main()
