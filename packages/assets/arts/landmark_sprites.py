#!/usr/bin/env python3
"""Export the bespoke per-city landmark sprites as standalone PNGs.

The drawing functions live in generate_capitals.py (BESPOKE_LANDMARKS), where
the scene composer uses them as the feature layer for cities that have them.
This exporter renders each one standalone into
sprites/landmarks/<continent>/<region>/<country>/<city>/<landmark>.png —
the same taxonomy slot as the city's skyline scene — reusing the corpus build
for the path mapping so the two trees can never drift apart.
"""

import random

import generate_capitals as gen
from export_sprites import OUT, trim, write_png

LANDMARKS_ROOT = OUT / "landmarks"


# Curated landmark titles injected alongside the csv rows: culturally obvious
# landmarks the noisy geosearch data cannot be trusted to carry. Same
# classification+render path as csv rows — these just guarantee presence.
CURATED_TITLES = {
    # ----------------------------------------------------------- vietnam
    "hanoi": [
        "Ho Chi Minh Mausoleum",
        "Temple of Literature",
        "Turtle Tower",
        "Long Bien Bridge",
        "Thang Long Citadel",
    ],
    "da-nang": [
        "Dragon Bridge",
        "Museum of Cham Sculpture",
        "Da Nang Cathedral",
        "Han River Bridge",
        "Thuan Phuoc Bridge",
    ],
    "hue": [
        "Thien Mu Pagoda",
        "Hue Imperial Citadel",
        "Hue Museum of Royal Fine Arts",
        "Truong Tien Bridge",
        "Hue Cathedral",
    ],
    "can-tho": [
        "Can Tho Museum",
        "Ong Pagoda",
        "Can Tho Bridge",
        "Binh Thuy Temple",
        "Ninh Kieu Pier Tower",
    ],
    "hai-phong": [
        "Hai Phong Opera House",
        "Binh Bridge",
        "Lach Tray Stadium",
        "Du Hang Pagoda",
        "Hai Phong Museum",
    ],
    "haiphong": [
        "Hai Phong Opera House",
        "Binh Bridge",
        "Lach Tray Stadium",
        "Du Hang Pagoda",
        "Hai Phong Museum",
    ],
    "vinh": [
        "Vinh Stadium",
        "Hong Son Temple",
        "Ben Thuy Bridge",
        "Nghe An Museum",
        "Vinh Cathedral",
    ],
    "thanh-hoa": [
        "Ham Rong Bridge",
        "Thanh Hoa Stadium",
        "Thanh Hoa Cathedral",
        "Ho Citadel",
        "Thanh Hoa Museum",
    ],
    "bien-hoa": [
        "Citadel of Bien Hoa",
        "Buu Long Pagoda",
        "Bien Hoa Cathedral",
        "Dong Nai Bridge",
        "Bien Hoa Museum",
    ],
    # ------------------------------------------------------- united kingdom
    "liverpool": [
        "Anfield",
        "Goodison Park",
        "Liverpool Cathedral",
        "Royal Liver Building Tower",
        "Walker Art Gallery",
    ],
    "manchester": [
        "Old Trafford",
        "Etihad Stadium",
        "Manchester Cathedral",
        "Manchester City Hall",
        "Manchester Museum",
    ],
    "london": [
        "Wembley Stadium",
        "Tower Bridge",
        "Big Ben",
        "Westminster Abbey",
        "Emirates Stadium",
    ],
    "newcastle-upon-tyne": [
        "St James' Park",
        "Tyne Bridge",
        "Newcastle Castle",
        "Grey's Monument",
        "Newcastle Cathedral",
    ],
    "leeds": [
        "Elland Road",
        "Leeds City Hall",
        "Leeds Cathedral",
        "Kirkstall Abbey",
        "Leeds Minster Church",
    ],
    "birmingham": [
        "Villa Park",
        "Birmingham Museum",
        "St Philip's Cathedral",
        "Birmingham Council House Palace",
        "BT Tower Birmingham",
    ],
    "glasgow": [
        "Celtic Park",
        "Ibrox Stadium",
        "Hampden Park",
        "Glasgow Cathedral",
        "Glasgow City Chambers Palace",
    ],
    "sheffield": [
        "Hillsborough Stadium",
        "Bramall Lane",
        "Sheffield Cathedral",
        "Sheffield City Hall",
        "Sheffield Castle",
    ],
    "southampton": [
        "St Mary's Stadium",
        "Southampton Castle",
        "Southampton City Art Gallery",
        "St Mary's Church Southampton",
        "Southampton Civic Centre Tower",
    ],
    "belfast": [
        "Windsor Park",
        "Belfast City Hall",
        "Belfast Castle",
        "St Anne's Cathedral Belfast",
        "Albert Memorial Clock Belfast",
    ],
    "edinburgh": [
        "Edinburgh Castle",
        "Murrayfield Stadium",
        "Easter Road",
        "St Giles' Cathedral",
        "Scott Monument",
    ],
    "bristol": [
        "Ashton Gate",
        "Clifton Suspension Bridge",
        "Bristol Cathedral",
        "Bristol Museum",
        "Cabot Tower Bristol",
    ],
    "nottingham": [
        "City Ground",
        "Nottingham Castle",
        "Ye Olde Trip to Jerusalem Church",
        "Nottingham Cathedral",
        "Trent Bridge Stadium",
    ],
    # -------------------------------------------------------- united states
    "new-york-city": [
        "Statue of Liberty",
        "Empire State Building",
        "Chrysler Building",
        "Brooklyn Bridge",
        "One World Trade Center",
    ],
    "manhattan": [
        "Empire State Building",
        "Chrysler Building",
        "One World Trade Center",
        "Metropolitan Museum of Art",
        "St Patrick's Cathedral",
    ],
    "brooklyn": [
        "Brooklyn Bridge",
        "Brooklyn Museum",
        "Williamsburg Bridge",
        "Manhattan Bridge",
        "Greenpoint Church",
    ],
    "queens": [
        "Queensboro Bridge",
        "Queens Museum",
        "Triborough Bridge",
        "Flushing Meadows Stadium",
        "Queens Borough Hall",
    ],
    "the-bronx": [
        "Yankee Stadium",
        "Bronx Museum of the Arts",
        "High Bridge",
        "Bronx County Courthouse Palace",
        "Kingsbridge Armory Castle",
    ],
    "los-angeles": [
        "Los Angeles City Hall",
        "Wilshire Grand Tower",
        "Cathedral of Our Lady of the Angels",
        "Griffith Observatory",
        "Sixth Street Viaduct Bridge",
    ],
    "chicago": [
        "Willis Tower",
        "John Hancock Center Tower",
        "Chicago Water Tower",
        "Museum of Science and Industry",
        "DuSable Bridge",
    ],
    "san-francisco": [
        "Golden Gate Bridge",
        "Transamerica Pyramid",
        "Coit Tower",
        "Palace of Fine Arts",
        "San Francisco City Hall",
    ],
    "washington-d-c": [
        "United States Capitol",
        "White House",
        "Washington Monument",
        "Lincoln Memorial",
        "Jefferson Memorial",
    ],
    "washington": [
        "United States Capitol",
        "White House",
        "Washington Monument",
        "Lincoln Memorial",
        "National Cathedral",
    ],
    "boston": [
        "Boston City Hall",
        "Trinity Church Boston",
        "Boston Museum of Fine Arts",
        "Zakim Bridge",
        "Old North Church",
    ],
    "philadelphia": [
        "Philadelphia City Hall",
        "Independence Hall Tower",
        "Philadelphia Museum of Art",
        "Ben Franklin Bridge",
        "Cathedral Basilica of Saints Peter and Paul",
    ],
    "seattle": [
        "Space Needle",
        "Seattle Art Museum",
        "Smith Tower",
        "Aurora Bridge",
        "Seattle Great Wheel",
    ],
    "st-louis": [
        "Gateway Arch",
        "St Louis Cathedral Basilica",
        "St Louis Art Museum",
        "Eads Bridge",
        "Civil Courts Building Tower",
    ],
    "las-vegas": [
        "Stratosphere Tower",
        "Mob Museum",
        "Las Vegas Stadium",
        "Caesars Palace",
        "Luxor Pyramid",
    ],
    "miami": [
        "Freedom Tower Miami",
        "Miami Museum Tower",
        "Vizcaya Museum",
        "Cathedral of Saint Mary Miami",
        "American Airlines Arena Stadium",
    ],
    "atlanta": [
        "Bank of America Plaza Tower",
        "Atlanta Fox Theatre",
        "Atlanta History Center Museum",
        "Mercedes-Benz Stadium",
        "Atlanta City Hall",
    ],
    "houston": [
        "JPMorgan Chase Tower",
        "Houston Museum of Fine Arts",
        "Williams Tower",
        "Astrodome Stadium",
        "Houston City Hall",
    ],
    "dallas": [
        "Reunion Tower",
        "Dallas Museum of Art",
        "Bank of America Plaza Tower Dallas",
        "Margaret Hunt Hill Bridge",
        "Dallas Cathedral",
    ],
    "denver": [
        "Denver Art Museum",
        "Colorado State Capitol",
        "Denver Cathedral",
        "Mile High Stadium",
        "Daniels and Fisher Tower",
    ],
    "detroit": [
        "Detroit Institute of Arts Museum",
        "Michigan Central Station Tower",
        "Ambassador Bridge",
        "Cathedral of the Most Blessed Sacrament",
        "Fisher Building Tower",
    ],
    "minneapolis": [
        "Minneapolis Institute of Art Museum",
        "Stone Arch Bridge",
        "Basilica of Saint Mary",
        "US Bank Stadium",
        "Foshay Tower",
    ],
    "cincinnati": [
        "Cincinnati Museum Center",
        "Roebling Suspension Bridge",
        "Cincinnati Cathedral",
        "Carew Tower",
        "Cincinnati City Hall",
    ],
    "nashville": [
        "Nashville Parthenon",
        "Ryman Auditorium Palace",
        "Country Music Hall of Fame Museum",
        "Shelby Street Bridge",
        "Tennessee State Museum",
        "Tennessee State Capitol",
    ],
    "orlando": [
        "Orlando Eye Wheel",
        "Orlando Museum of Art",
        "St James Cathedral Orlando",
        "Camping World Stadium",
        "Orlando City Hall Tower",
    ],
    "salt-lake-city": [
        "Salt Lake Temple",
        "Utah State Capitol",
        "Salt Lake City Hall",
        "Natural History Museum of Utah",
        "Salt Lake Tabernacle",
    ],
    "portland": [
        "Portland Art Museum",
        "St Johns Bridge",
        "Portland Cathedral",
        "Providence Park Stadium",
        "Portlandia Statue",
    ],
    "san-diego": [
        "San Diego Museum of Art",
        "Coronado Bridge",
        "San Diego Stadium",
        "California Tower San Diego",
        "San Diego Cathedral",
    ],
    "phoenix": [
        "Arizona State Capitol",
        "Phoenix Art Museum",
        "Chase Tower Phoenix",
        "Phoenix Cathedral",
        "State Farm Stadium",
    ],
    "pittsburgh": [
        "Cathedral of Learning Tower",
        "Pittsburgh Steel Bridge",
        "Carnegie Museum",
        "Heinz Field Stadium",
        "Pittsburgh City County Building Palace",
    ],
    "cleveland": [
        "Terminal Tower",
        "Cleveland Museum of Art",
        "Cleveland Cathedral",
        "Rock Hall Museum Pyramid",
        "Cleveland Stadium",
    ],
    "baltimore": [
        "Baltimore Washington Monument",
        "Baltimore Museum of Art",
        "Baltimore Basilica",
        "Camden Yards Stadium",
        "Baltimore City Hall",
    ],
    "buffalo": [
        "Buffalo City Hall",
        "Albright Knox Gallery",
        "Buffalo Cathedral",
        "Peace Bridge",
        "Buffalo Central Terminal Tower",
    ],
    "milwaukee": [
        "Milwaukee Art Museum",
        "Milwaukee Cathedral",
        "Milwaukee City Hall",
        "Miller Park Stadium",
        "Northwestern Mutual Tower",
    ],
    "indianapolis": [
        "Soldiers and Sailors Monument",
        "Indianapolis Museum of Art",
        "Lucas Oil Stadium",
        "Indianapolis Cathedral",
        "Circle Tower",
    ],
    "kansas-city": [
        "Kansas City City Hall",
        "Nelson Atkins Museum",
        "Kansas City Cathedral",
        "Arrowhead Stadium",
        "Kansas City Power and Light Tower",
    ],
    "columbus": [
        "Ohio State Capitol",
        "Columbus Museum of Art",
        "Columbus Cathedral",
        "Ohio Stadium",
        "LeVeque Tower",
    ],
    "charlotte": [
        "Bank of America Stadium",
        "Mint Museum",
        "Charlotte Cathedral",
        "Bank of America Corporate Center Tower",
        "Charlotte City Hall",
    ],
    "memphis": [
        "Memphis Pyramid",
        "Memphis Brooks Museum",
        "Memphis Cathedral",
        "Hernando de Soto Bridge",
        "Memphis Sterick Tower",
    ],
    "louisville": [
        "Louisville Cathedral",
        "Speed Art Museum",
        "Louisville Slugger Museum Tower",
        "Kennedy Bridge Louisville",
        "Louisville Metro Hall Palace",
    ],
    "jacksonville": [
        "Basilica of the Immaculate Conception Jacksonville",
        "Jacksonville Museum",
        "EverBank Stadium",
        "Main Street Bridge Jacksonville",
        "Jacksonville City Hall Tower",
    ],
    "new-orleans": [
        "St Louis Cathedral New Orleans",
        "New Orleans Museum of Art",
        "Superdome Stadium",
        "Crescent City Connection Bridge",
        "New Orleans City Hall Tower",
    ],
    "tampa": [
        "Tampa Museum of Art",
        "Raymond James Stadium",
        "Tampa Theatre",
        "Sunshine Skyway Bridge",
        "Plant Hall Minaret Tampa",
    ],
    "raleigh": [
        "North Carolina State Capitol",
        "North Carolina Museum of Art",
        "Raleigh Cathedral",
        "PNC Arena Stadium",
        "Raleigh Memorial Auditorium",
    ],
    "sacramento": [
        "California State Capitol",
        "Sacramento Tower Bridge",
        "Crocker Art Museum",
        "Sacramento Cathedral",
        "Sacramento Memorial Auditorium",
    ],
    "san-jose-us": [
        "San Jose City Hall",
        "San Jose Museum of Art",
        "Cathedral Basilica of St Joseph",
        "SAP Center Stadium",
        "San Jose Electric Light Tower",
    ],
    "san-antonio": [
        "Alamo Mission",
        "Tower of the Americas",
        "San Antonio Museum of Art",
        "Cathedral of San Fernando",
        "Tobin Center",
    ],
    "tucson": [
        "Arizona Stadium",
        "Tucson Museum of Art",
        "San Xavier Mission Church",
        "Tucson Cathedral",
        "Pima County Courthouse",
    ],
    "fort-worth": [
        "Fort Worth Water Gardens Monument",
        "Kimbell Art Museum",
        "Fort Worth Cathedral",
        "AT&T Stadium",
        "Fort Worth City Hall Tower",
    ],
    "austin": [
        "Texas State Capitol",
        "Austin Cathedral",
        "Austin Museum Tower",
        "Pennybacker Bridge",
        "Frost Bank Tower",
    ],
    "honolulu": [
        "Iolani Palace",
        "Honolulu Cathedral",
        "Aloha Tower",
        "Honolulu Museum of Art",
        "Diamond Head Lighthouse",
    ],
    "anchorage": [
        "Anchorage Museum",
        "Holy Family Cathedral Anchorage",
        "Alaska Stadium Anchorage",
        "Fourth Avenue Theatre Anchorage",
        "Captain Cook Statue",
    ],
}


def vary_palette(pixels, rng):
    """Deterministically jitter channel mix so two landmarks sharing an
    archetype within one city still differ visually. Structural identity is
    preserved — only material tint shifts (a stone temple vs a brick one)."""
    fr = 0.82 + rng.random() * 0.36
    fg = 0.82 + rng.random() * 0.36
    fb = 0.82 + rng.random() * 0.36
    out = bytearray(pixels)
    for i in range(0, len(out), 4):
        if out[i + 3] == 0:
            continue
        out[i] = min(255, int(out[i] * fr))
        out[i + 1] = min(255, int(out[i + 1] * fg))
        out[i + 2] = min(255, int(out[i + 2] * fb))
    return out


def slugify_title(title):
    """'Statue of Liberty (New York)' -> 'statue-of-liberty'."""
    import re
    import unicodedata

    text = title.split("(")[0].strip().lower()
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def target_countries():
    """country code set driven by CLI-ish constant — pilot scope."""
    return {"VN", "US", "GB"}


def main():
    gen.validate_capitals()
    plan = gen.build_corpus()
    paths = {entry["id"]: entry["path"].parent for entry in plan}
    landmarks = gen.load_landmarks()

    if LANDMARKS_ROOT.exists():
        import shutil

        shutil.rmtree(LANDMARKS_ROOT)

    written = 0
    skipped_unclassified = 0
    stats = {}

    for entry in plan:
        if entry["code"] not in target_countries():
            continue
        city_id = entry["id"]
        target_dir = LANDMARKS_ROOT / paths[city_id] / city_id
        bespoke = {
            slug: draw for slug, draw, _x in gen.BESPOKE_LANDMARKS.get(city_id, [])
        }
        emitted = set()

        # csv-driven: top-5 landmarks, archetype-classified, bespoke override
        # when a hand-authored portrait exists for the same slug
        used_archetypes = []
        rows = []
        for rank, title in enumerate(CURATED_TITLES.get(city_id, []), start=1):
            rows.append((rank, title))
        for rank, title in landmarks.get(city_id, []):
            rows.append((100 + rank, title))
        city_written = 0
        for _rank, title in rows:
            slug = slugify_title(title)
            if not slug or slug in emitted:
                continue
            draw_bespoke = bespoke.get(slug)
            feature = None
            if draw_bespoke is None:
                feature = gen.classify_landmark(title)
                if feature is None or feature not in gen.FEATURES:
                    skipped_unclassified += 1
                    continue
                draw_feature = gen.FEATURES[feature]
            canvas = gen.Canvas()
            rng = random.Random(f"landmark:{city_id}:{slug}")
            if draw_bespoke is not None:
                draw_bespoke(canvas, gen.W // 2, gen.BASE_Y)
            else:
                draw_feature(canvas, gen.W // 2, gen.BASE_Y, rng)
            result = trim(canvas)
            if result is None:
                continue
            target_dir.mkdir(parents=True, exist_ok=True)
            pixels, width, height = result
            if feature is not None:
                seen = used_archetypes.count(feature)
                used_archetypes.append(feature)
                if seen:
                    pixels = vary_palette(pixels, rng)
            write_png(pixels, width, height, target_dir / f"{slug}.png")
            emitted.add(slug)
            written += 1
            city_written += 1
            if city_written >= 5 and title not in CURATED_TITLES.get(city_id, []):
                break

        # curated bespoke sprites always export, csv coverage or not
        for slug, draw in bespoke.items():
            if slug in emitted:
                continue
            canvas = gen.Canvas()
            draw(canvas, gen.W // 2, gen.BASE_Y)
            result = trim(canvas)
            if result is None:
                continue
            target_dir.mkdir(parents=True, exist_ok=True)
            pixels, width, height = result
            write_png(pixels, width, height, target_dir / f"{slug}.png")
            written += 1
            city_written += 1
        stats[city_id] = city_written

    empty = [c for c, n in stats.items() if n == 0]
    print(f"landmark sprites: {written} written across {len(stats)} cities")
    print(f"unclassified titles skipped: {skipped_unclassified}")
    if empty:
        print(f"cities with zero sprites: {len(empty)} -> {empty[:8]}")


if __name__ == "__main__":
    main()
