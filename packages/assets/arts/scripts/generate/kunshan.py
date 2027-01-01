"""Bespoke landmark portraits for kunshan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    ancient_town,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_tinglin_park_pavilion(c, x, base):
    """Tinglin Park Pavilion: open pavilion form — compact columned hall under a
    tiled hip roof."""
    temple_hall(c, x, base, 7, RED_WALL, GREY_TILE, roof_rise=2)


def draw_kunshan_museum(c, x, base):
    """Kunshan Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_kunshan_sports_center_stadium(c, x, base):
    """Kunshan Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 24, "partial")


def draw_jinxi_ancient_town(c, x, base):
    """Jinxi Ancient Town: ancient-town skyline — whitewashed walls, stepping dark
    tile roofs."""
    ancient_town(c, x, base, 18)


def draw_huiju_temple(c, x, base):
    """Huiju Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, TEMPLE_GREEN)


BESPOKE = {
    "kunshan": [
        ("tinglin-park-pavilion", draw_tinglin_park_pavilion, 20),
        ("kunshan-museum", draw_kunshan_museum, 56),
        ("kunshan-sports-center-stadium", draw_kunshan_sports_center_stadium, 94),
        ("jinxi-ancient-town", draw_jinxi_ancient_town, 130),
        ("huiju-temple", draw_huiju_temple, 162),
    ]
}
