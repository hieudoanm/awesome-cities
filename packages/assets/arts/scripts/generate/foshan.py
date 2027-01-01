"""Bespoke landmark portraits for foshan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    IMPERIAL_YELLOW,
    RED_WALL,
    TEMPLE_GREEN,
    ancient_town,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_foshan_ancestral_temple(c, x, base):
    """Foshan Ancestral Temple: the beidi temple — ornate cantonese roofs with
    ceramic figurine ridges, red walls, the famous pottery ridge."""
    temple_hall(c, x, base, 12, RED_WALL, TEMPLE_GREEN)
    # pottery figurine studs along the ridge
    c.set(x - 3, base - 9, GOLD)
    c.set(x, base - 11, GOLD)
    c.set(x + 3, base - 9, GOLD)


def draw_nanfeng_ancient_kiln(c, x, base):
    """Nanfeng Ancient Kiln: heritage waterside scene — whitewashed walls, dark
    tiled roofs."""
    ancient_town(c, x, base, 16)


def draw_century_lotus_stadium(c, x, base):
    """Century Lotus Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 28, "partial")


def draw_foshan_tower(c, x, base):
    """Foshan Tower: modern high-rise — glass curtain tower with mullion rhythm."""
    tower_block(c, x, base, 6, 16, rgb(140, 170, 200), crown="spike")


def draw_xiqiao_mountain_temple(c, x, base):
    """Xiqiao Mountain Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "foshan": [
        ("foshan-ancestral-temple", draw_foshan_ancestral_temple, 20),
        ("nanfeng-ancient-kiln", draw_nanfeng_ancient_kiln, 56),
        ("century-lotus-stadium", draw_century_lotus_stadium, 94),
        ("foshan-tower", draw_foshan_tower, 130),
        ("xiqiao-mountain-temple", draw_xiqiao_mountain_temple, 162),
    ]
}
