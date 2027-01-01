#!/usr/bin/env python3
"""Fetch notable-place landmarks for every corpus city from the English
Wikipedia API and write landmarks.csv.

Methodology, honestly stated. Three complementary candidate sources, because
each is structurally blind in a way the others cover:

1. geosearch — geo-tagged articles near the city centre; fine for ordinary
   cities but truncates at its result cap in dense cores, crowding the
   famous out-of-centre icons out of the pool;
2. human-curated categories — "Tourist attractions in X", "Landmarks in X",
   "Buildings and structures in X", with one level of subcategory expansion;
3. links from the city's own article (dense cities only) — the icons are
   always named there even when geosearch cannot reach them.

Candidates that are not places are filtered out — administrative regions,
events, noise articles ("Climate of X"), the city or country itself — and
survivors are ranked by Wikipedia sitelink count, the structural importance
measure that keeps transit niches and disaster-anniversary traffic from
outranking real landmarks (pageviews are only a tiebreak). Rows need primary
coordinates — fetched in the same batch — anything ungeotagged or further
than 25 km from the centre is dropped. Each city keeps up to five.

Wikimedia etiquette: requests are paced (~2.5/s), retried with exponential
backoff on 429s, and metadata lookups batch 50 titles per request across all
cities at once. A JSON cache in /tmp makes reruns incremental. Content is
Wikipedia data (CC BY-SA 4.0) — attribution lives in the repository README.
"""

import csv
import json
import random
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent
CSV_DIR = DATA / "csv"
OUT = CSV_DIR / "landmarks.csv"
CACHE = Path("/tmp/awesome_cities_geosearch_cache.json")
API = "https://en.wikipedia.org/w/api.php"
USER_AGENT = (
    "awesome-cities-landmark-fetch/1.0 (https://github.com/hieudoanm/awesome-cities)"
)
MIN_INTERVAL = 0.4  # seconds between requests — stay well under Wikimedia limits

ADMIN_TYPES = {"adm1st", "adm2nd", "adm3rd", "country", "city"}
EVENT_RE = re.compile(
    r"\b(championships?|olympics|world cup|elections?|festival|concerts?|"
    r" battle of|siege|exposition|grand prix|games|fire|attack|offensive|"
    r"bombing|massacre|riots?|protests?|crash|collision|murder of|"
    r"fall of|annexation|liberation of|capture of|evacuation)\b",
    re.IGNORECASE,
)
NOISE_RE = re.compile(
    r"^(Climate|Geography|History|Demographics|Culture|Cuisine|Economy|"
    r"Transport|Transportation|Education|Sports?|Media) of "
)
DATED_EVENT_RE = re.compile(r"^(19|20)\d\d\b|\b(19|20)\d\d\s+(in|at)\b", re.IGNORECASE)

_last_request = [0.0]


def get_json(params, retries=6):
    global _last_request
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(retries):
        gap = time.time() - _last_request[0]
        if gap < MIN_INTERVAL:
            time.sleep(MIN_INTERVAL - gap)
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                _last_request[0] = time.time()
                return json.load(resp)
        except urllib.error.HTTPError as exc:
            _last_request[0] = time.time()
            if exc.code == 429 and attempt < retries - 1:
                wait = (
                    float(exc.headers.get("Retry-After") or 0)
                    + 2**attempt
                    + random.random()
                )
                time.sleep(min(wait, 60))
                continue
            if exc.code in (500, 502, 503) and attempt < retries - 1:
                time.sleep(2**attempt)
                continue
            raise
        except Exception:
            if attempt < retries - 1:
                time.sleep(2**attempt)
                continue
            raise
    return {}


def load_cities():
    with open(CSV_DIR / "cities.csv", newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def load_countries():
    with open(CSV_DIR / "countries.csv", newline="", encoding="utf-8") as fh:
        return {row["code"]: row["name"] for row in csv.DictReader(fh)}


def geosearch(lat, lon, radius, limit):
    data = get_json(
        {
            "action": "query",
            "list": "geosearch",
            "gscoord": f"{lat}|{lon}",
            "gsradius": str(radius),
            "gslimit": str(limit),
            "gsprop": "type",
            "format": "json",
        }
    )
    return data.get("query", {}).get("geosearch", [])


def is_place(hit, city_name, country_name=""):
    title = hit["title"]
    if hit.get("type") in ADMIN_TYPES:
        return False
    if EVENT_RE.search(title) or DATED_EVENT_RE.search(title):
        return False
    lowered = title.lower()
    if title.startswith(("List of", "Timeline of")):
        return False
    if NOISE_RE.match(title):
        return False
    for banned in {
        city_name.lower(),
        country_name.lower(),
        city_name.lower() + " metropolitan area",
    }:
        if banned and lowered == banned:
            return False
    return not (
        "built-up area" in lowered
        or lowered.startswith("greater ")
        and "area" in lowered
    )


def category_members(cat, cmtype="page", limit=200):
    data = get_json(
        {
            "action": "query",
            "list": "categorymembers",
            "cmtitle": f"Category:{cat}",
            "cmlimit": str(limit),
            "cmtype": cmtype,
            "format": "json",
        }
    )
    return data.get("query", {}).get("categorymembers", [])


def category_titles(city_name):
    """Human-curated landmark categories ('Tourist attractions in X' etc.),
    expanding one level of subcategories when the top category is mostly
    organisational — the big-city pattern."""
    titles = []
    for stem in (
        f"Tourist attractions in {city_name}",
        f"Landmarks in {city_name}",
        f"Buildings and structures in {city_name}",
    ):
        pages = [
            m["title"]
            for m in category_members(stem, cmtype="page")
            if not m["title"].startswith(("List of", "Timeline of"))
        ]
        if len(pages) < 30:
            subs = [
                m["title"].removeprefix("Category:")
                for m in category_members(stem, cmtype="subcat", limit=40)
            ]
            for sub in subs[:25]:
                pages += [
                    m["title"]
                    for m in category_members(sub, cmtype="page", limit=100)
                    if not m["title"].startswith(("List of", "Timeline of"))
                ]
        titles += pages
    return titles


def city_article_links(city_name):
    """Titles linked from the city's own Wikipedia article — landmarks are
    always named there, even when dense-core geosearch truncates them out.
    Geotagging and importance are decided later by the metadata batch."""
    titles = []
    for plcontinue in (None, 0):  # first page plus at most one continuation
        params = {
            "action": "query",
            "titles": city_name,
            "prop": "links",
            "pllimit": "500",
            "plnamespace": "0",
            "redirects": "1",
            "format": "json",
        }
        if plcontinue:
            params["plcontinue"] = str(plcontinue)
        data = get_json(params)
        pages = data.get("query", {}).get("pages", {})
        for page in pages.values():
            titles += [link["title"] for link in page.get("links", [])]
        cont = data.get("continue", {}).get("plcontinue")
        if not cont or len(titles) >= 500:
            break
    return titles


def candidates_for(city, country_name):
    """Distance-ordered deduped candidates, cached per city."""
    name = city["name"]
    lat, lon = float(city["lat"]), float(city["lon"])
    hits = geosearch(lat, lon, 10000, limit=500)
    seen_ids = set()
    unique_hits = []
    for h in hits:
        if h.get("pageid") not in seen_ids:
            seen_ids.add(h.get("pageid"))
            unique_hits.append(h)
    places = [h for h in unique_hits if is_place(h, name, country_name)]
    if len(places) < 6:
        wide = [
            h
            for h in geosearch(lat, lon, 20000, limit=100)
            if is_place(h, name, country_name)
        ]
        seen = {h["pageid"] for h in places}
        places += [h for h in wide if h["pageid"] not in seen]
    deduped = []
    seen_titles = set()
    for h in places[:100]:
        if h["title"] not in seen_titles:
            seen_titles.add(h["title"])
            deduped.append(h)
    seen = {h["title"] for h in deduped}
    extra = category_titles(name)
    if len(hits) >= 400:
        # dense core — geosearch truncates, so the icons only surface through
        # the city article's own links
        extra += city_article_links(name)
    for title in extra:
        if (
            title not in seen
            and not EVENT_RE.search(title)
            and not DATED_EVENT_RE.search(title)
            and not NOISE_RE.match(title)
        ):
            deduped.append({"title": title, "dist": 0})
            seen.add(title)
    return deduped[:400]


def pageview_batches(titles):
    """30-day pageview totals + primary coordinates, batched 50 per request."""
    views = {}
    coords = {}
    sitelinks = {}
    unique = sorted(set(titles))
    for i in range(0, len(unique), 50):
        chunk = unique[i : i + 50]
        data = get_json(
            {
                "action": "query",
                "titles": "|".join(chunk),
                "prop": "pageviews|coordinates|langlinks",
                "pvipdays": "30",
                "coprimary": "primary",
                "lllimit": "500",
                "redirects": "1",
                "format": "json",
            }
        )
        for page in data.get("query", {}).get("pages", {}).values():
            if "title" in page:
                views[page["title"]] = sum(
                    v or 0 for v in page.get("pageviews", {}).values()
                )
                primary = (page.get("coordinates") or [{}])[0]
                if "lat" in primary:
                    coords[page["title"]] = (primary["lat"], primary["lon"])
                sitelinks[page["title"]] = len(page.get("langlinks", []))
        aliases = {}
        for red in data.get("query", {}).get("redirects", []):
            aliases[red["from"]] = red["to"]
        for norm in data.get("query", {}).get("normalized", []):
            aliases[norm["from"]] = norm["to"]
        for source, target in aliases.items():
            if target in views:
                views.setdefault(source, views[target])
                sitelinks.setdefault(source, sitelinks.get(target, 0))
                if target in coords:
                    coords.setdefault(source, coords[target])
        if (i // 50) % 10 == 9:
            print(f"  pageviews {i + 50}/{len(unique)}", flush=True)
    return views, coords, sitelinks


def haversine_m(lat1, lon1, lat2, lon2):
    from math import asin, cos, radians, sin, sqrt

    rlat1, rlat2 = radians(lat1), radians(lat2)
    dlat, dlon = radians(lat2 - lat1), radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(rlat1) * cos(rlat2) * sin(dlon / 2) ** 2
    return 2 * 6371000 * asin(sqrt(a))


def main():
    cities = load_cities()
    country_names = load_countries()
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    started = time.time()

    # phase 1 — geosearch candidates per city, cached for reruns
    pending = [c for c in cities if c["id"] not in cache]
    print(f"geosearch: {len(cache)} cached, {len(pending)} pending", flush=True)
    for index, city in enumerate(pending, start=1):
        try:
            cands = candidates_for(city, country_names.get(city["country_code"], ""))
            cache[city["id"]] = cands
        except Exception as exc:
            print(f"  {city['id']}: error {exc}", flush=True)
            cache[city["id"]] = []
        if index % 25 == 0:
            CACHE.write_text(json.dumps(cache))
            print(
                f"  geosearch {index}/{len(pending)} ({time.time() - started:.0f}s)",
                flush=True,
            )
    CACHE.write_text(json.dumps(cache))

    # phase 2 — global pageview ranking
    all_titles = [h["title"] for c in cities for h in cache.get(c["id"], [])]
    print(f"pageviews for {len(set(all_titles))} unique titles", flush=True)
    views, coords, sitelinks = pageview_batches(all_titles)

    rows = []
    counts = []
    for city in cities:
        cands = sorted(
            cache.get(city["id"], []),
            key=lambda h: (
                -sitelinks.get(h["title"], 0),
                -views.get(h["title"], 0),
            ),
        )
        top = cands[:12]
        written = 0
        for hit in top:
            if "lat" in hit:
                hlat, hlon = hit["lat"], hit["lon"]
                dist = haversine_m(float(city["lat"]), float(city["lon"]), hlat, hlon)
            elif hit["title"] in coords:
                hlat, hlon = coords[hit["title"]]
                dist = haversine_m(float(city["lat"]), float(city["lon"]), hlat, hlon)
            else:
                continue  # ungeotagged — cannot place it on the map
            if dist > 25000:
                continue  # outside the metro area
            written += 1
            rows.append(
                [
                    city["id"],
                    str(written),
                    hit["title"],
                    f"{hlat:.5f}",
                    f"{hlon:.5f}",
                    str(int(round(dist))),
                    "wikipedia",
                ]
            )
            if written == 5:
                break
        counts.append(written)

    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(
            ["city_id", "rank", "title", "lat", "lon", "distance_m", "source"]
        )
        writer.writerows(rows)

    full = sum(1 for c in counts if c == 5)
    partial = sum(1 for c in counts if 0 < c < 5)
    empty = sum(1 for c in counts if c == 0)
    print(
        f"landmarks.csv written: {len(rows)} rows — "
        f"{full} cities with 5, {partial} partial, {empty} empty "
        f"({time.time() - started:.0f}s)",
        flush=True,
    )


if __name__ == "__main__":
    main()
