"""Bespoke landmark portraits for South Tangerang."""

from generate.landmark_kit import rgb
from generate.europe_kit import cathedral, mosque, stadium
from generate.southeast_asia_kit import colonial_block, government_hall

CITY_ID = "south-tangerang"


def draw_stadium(c, x, base):
    """South Tangerang Stadium: compact open municipal football bowl."""
    stadium(c, x, base, rgb(170, 172, 156), fins=False)


def draw_grand_mosque(c, x, base):
    """South Tangerang Grand Mosque: cream prayer hall with central dome and
    two pencil minarets."""
    mosque(c, x, base, rgb(208, 194, 156), minarets=2)


def draw_church(c, x, base):
    """South Tangerang Church: modest pale church front with a single spire."""
    cathedral(c, x, base, rgb(206, 198, 178), spires=1, height=14)


def draw_city_hall(c, x, base):
    """South Tangerang City Hall: modern horizontal municipal slab with flag."""
    government_hall(c, x, base, rgb(184, 180, 158), width=28)


def draw_museum(c, x, base):
    """South Tangerang Museum: low civic museum block with central pediment."""
    colonial_block(c, x, base, rgb(202, 188, 158), width=27, height=8)


BESPOKE = {
    CITY_ID: [
        ("south-tangerang-stadium", draw_stadium, 20),
        ("south-tangerang-grand-mosque", draw_grand_mosque, 56),
        ("south-tangerang-church", draw_church, 94),
        ("south-tangerang-city-hall", draw_city_hall, 128),
        ("south-tangerang-museum", draw_museum, 162),
    ]
}
