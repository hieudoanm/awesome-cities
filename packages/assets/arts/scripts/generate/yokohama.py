"""Bespoke landmark portraits for yokohama — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    rgb,
    stadium_bowl,
    temple_hall,
    tv_tower,
)


def draw_yokohama_landmark_tower(c, x, base):
    """Yokohama Landmark Tower: the minato-mirai supertall — wide shaft with flared
    setbacks at mid-height, the skyline anchor."""
    glass = rgb(150, 176, 200)
    dark = rgb(110, 138, 164)
    widths = [4, 4, 4, 4, 5, 4, 4, 4, 3, 3, 3, 2]
    y = base
    for i, w in enumerate(widths):
        c.fill_rect(x - w, y - 1, x + w, y - 1, glass)
        if i % 3 == 0:
            c.line(x - w, y - 1, x + w, y - 1, dark)
        y -= 1
    c.line(x, y, x, y - 2, dark)


def draw_yokohama_marine_tower(c, x, base):
    """Yokohama Marine Tower: lattice tv tower — tapering shaft, observation pod,
    antenna."""
    tv_tower(c, x, base, 16, GREY_TILE)


def draw_kanteibyo_temple_yokohama(c, x, base):
    """Kanteibyo Temple Yokohama: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, IMPERIAL_YELLOW)


def draw_nissan_stadium(c, x, base):
    """Nissan Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 27, "full")


def draw_yokohama_bay_bridge(c, x, base):
    """Yokohama Bay Bridge: the harbor suspension span — H-frame towers, double-
    deck carrying the bayshore route."""
    steel = rgb(210, 210, 214)
    cable = rgb(150, 152, 158)
    water = rgb(60, 110, 155)
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    c.fill_rect(x - 14, base - 3, x + 14, base - 2, steel)
    for tx in (x - 8, x + 8):
        c.line(tx, base - 3, tx, base - 12, steel)
        c.line(tx + 1, base - 3, tx + 1, base - 12, steel)
        c.line(tx - 1, base - 8, tx + 2, base - 8, steel)
    for dx in range(-8, 9):
        sag = 3 - (dx * dx) * 2 // 64
        c.set(x + dx, base - 8 + sag, cable)


BESPOKE = {
    "yokohama": [
        ("yokohama-landmark-tower", draw_yokohama_landmark_tower, 20),
        ("yokohama-marine-tower", draw_yokohama_marine_tower, 56),
        ("kanteibyo-temple-yokohama", draw_kanteibyo_temple_yokohama, 94),
        ("nissan-stadium", draw_nissan_stadium, 130),
        ("yokohama-bay-bridge", draw_yokohama_bay_bridge, 162),
    ]
}
