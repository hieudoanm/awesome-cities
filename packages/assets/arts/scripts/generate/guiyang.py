"""Bespoke landmark portraits for guiyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    RED_WALL,
    TEMPLE_GREEN,
    cable_bridge,
    church,
    hip_roof,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_jiaxiu_tower(c, x, base):
    """Jiaxiu Tower: guiyang's riverside pavilion — the triple-eaved tower on its
    stone base astride the nanming river."""
    stone = rgb(200, 192, 176)
    water = rgb(72, 116, 150)
    c.fill_rect(x - 8, base - 1, x + 8, base, water)
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, stone)
    y = base - 2
    for w in (7, 5, 3):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, RED_WALL)
        hip_roof(c, x - w // 2 - 1, x + w // 2 + 1, y - 2, 2, GREY_TILE, ridge=False)
        y -= 4
    c.set(x, y - 1, GOLD)


def draw_qianling_temple(c, x, base):
    """Qianling Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, TEMPLE_GREEN)


def draw_guiyang_cathedral(c, x, base):
    """Guiyang Cathedral: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 13)


def draw_guiyang_olympic_stadium(c, x, base):
    """Guiyang Olympic Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 29, "partial")


def draw_nanming_river_bridge(c, x, base):
    """Nanming River Bridge: modern cable-stayed bridge — towers, fan cables, low
    deck."""
    cable_bridge(c, x, base, 26, 12)


BESPOKE = {
    "guiyang": [
        ("jiaxiu-tower", draw_jiaxiu_tower, 20),
        ("qianling-temple", draw_qianling_temple, 56),
        ("guiyang-cathedral", draw_guiyang_cathedral, 94),
        ("guiyang-olympic-stadium", draw_guiyang_olympic_stadium, 130),
        ("nanming-river-bridge", draw_nanming_river_bridge, 162),
    ]
}
