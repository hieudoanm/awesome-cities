"""Bespoke landmark portraits for Tangerang."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import stadium
from generate.southeast_asia_kit import chinese_temple, colonial_block, government_hall

CITY_ID = "tangerang"


def draw_benteng_heritage(c, x, base):
    """Benteng Heritage Museum: narrow red Chinese-Indonesian shophouse museum
    with ornate tiled roof."""
    chinese_temple(c, x, base, rgb(164, 62, 46), rgb(72, 108, 82))


def draw_boen_tek_bio(c, x, base):
    """Boen Tek Bio Temple: red Chinese temple front with sweeping dark-green
    ceramic roof."""
    chinese_temple(c, x, base, rgb(178, 48, 40), rgb(52, 118, 78))


def draw_al_azhom(c, x, base):
    """Al-Azhom Grand Mosque: monumental mosque mass dominated by one very
    broad central dome with smaller satellite domes."""
    stone = rgb(216, 208, 184)
    dark = shade(stone, 0.56)
    c.fill_rect(x - 11, base - 9, x + 11, base, stone)
    c.fill_rect(x - 5, base - 14, x + 5, base - 9, stone)
    paint_dome(c, x, base - 14, 6, rgb(112, 122, 116), rgb(72, 82, 78))
    for ox in (-7, 7):
        paint_dome(c, x + ox, base - 9, 3, rgb(112, 122, 116), rgb(72, 82, 78))
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 11, base, x + 11, base, dark)


def draw_tangerang_stadium(c, x, base):
    """Tangerang Stadium: low oval civic stadium bowl."""
    stadium(c, x, base, rgb(168, 170, 154), fins=True)


def draw_city_hall(c, x, base):
    """Tangerang City Hall: horizontal municipal office slab with flagpole."""
    government_hall(c, x, base, rgb(184, 178, 154), width=28)


BESPOKE = {
    CITY_ID: [
        ("benteng-heritage-museum", draw_benteng_heritage, 20),
        ("boen-tek-bio-temple", draw_boen_tek_bio, 56),
        ("al-azhom-grand-mosque", draw_al_azhom, 94),
        ("tangerang-stadium", draw_tangerang_stadium, 128),
        ("tangerang-city-hall", draw_city_hall, 162),
    ]
}
