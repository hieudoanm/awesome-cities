"""Bespoke landmark portraits for Depok."""

from generate.landmark_kit import rgb
from generate.europe_kit import cathedral, mosque, stadium
from generate.southeast_asia_kit import colonial_block, government_hall

CITY_ID = "depok"


def draw_grand_mosque(c, x, base):
    """Depok Grand Mosque: broad sandstone prayer hall with central dome and
    paired minarets."""
    mosque(c, x, base, rgb(204, 188, 150), minarets=2)


def draw_depok_stadium(c, x, base):
    """Depok Stadium: low oval community football bowl."""
    stadium(c, x, base, rgb(168, 170, 156), fins=False)


def draw_depok_church(c, x, base):
    """Depok Church: simple pale church front with a single slender spire."""
    cathedral(c, x, base, rgb(206, 198, 178), spires=1, height=14)


def draw_city_hall(c, x, base):
    """Depok City Hall: rhythmic modern municipal slab with flag."""
    government_hall(c, x, base, rgb(180, 182, 164), width=28)


def draw_depok_museum(c, x, base):
    """Depok Museum: low colonial-style museum block with a central pediment."""
    colonial_block(c, x, base, rgb(210, 194, 160), width=27, height=8)


BESPOKE = {
    CITY_ID: [
        ("depok-grand-mosque", draw_grand_mosque, 20),
        ("depok-stadium", draw_depok_stadium, 56),
        ("depok-church", draw_depok_church, 94),
        ("depok-city-hall", draw_city_hall, 128),
        ("depok-museum", draw_depok_museum, 162),
    ]
}
