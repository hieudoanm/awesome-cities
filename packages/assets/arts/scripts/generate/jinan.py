"""Bespoke landmark portraits for jinan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    TEMPLE_GREEN,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_baotu_spring_pavilion(c, x, base):
    """Baotu Spring Pavilion: open pavilion form — compact columned hall under a
    tiled hip roof."""
    temple_hall(c, x, base, 8, RED_WALL, TEMPLE_GREEN, roof_rise=2)


def draw_daming_lake_pavilion(c, x, base):
    """Daming Lake Pavilion: open pavilion form — compact columned hall under a
    tiled hip roof."""
    temple_hall(c, x, base, 8, RED_WALL, IMPERIAL_YELLOW, roof_rise=2)


def draw_thousand_buddha_temple(c, x, base):
    """Thousand Buddha Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, TEMPLE_GREEN)


def draw_jinan_olympic_stadium(c, x, base):
    """Jinan Olympic Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 30, "partial")


def draw_hongjialou_cathedral(c, x, base):
    """Hongjialou Cathedral: jinan's gothic revival — twin slender spires, grey
    brick with white trim, rose window."""
    brick = rgb(170, 164, 152)
    dark = rgb(130, 124, 112)
    c.fill_rect(x - 6, base - 7, x + 6, base, brick)
    for tx in (x - 6, x + 4):
        c.fill_rect(tx, base - 12, tx + 2, base, brick)
        c.fill_poly(
            [(tx - 1, base - 12), (tx + 1, base - 17), (tx + 3, base - 12)],
            dark,
        )
        c.set(tx + 1, base - 18, INK)
    c.fill_circle(x, base - 5, 1, INK)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


BESPOKE = {
    "jinan": [
        ("baotu-spring-pavilion", draw_baotu_spring_pavilion, 20),
        ("daming-lake-pavilion", draw_daming_lake_pavilion, 56),
        ("thousand-buddha-temple", draw_thousand_buddha_temple, 94),
        ("jinan-olympic-stadium", draw_jinan_olympic_stadium, 130),
        ("hongjialou-cathedral", draw_hongjialou_cathedral, 162),
    ]
}
