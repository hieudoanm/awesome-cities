"""Bespoke landmark portraits for fushun — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

import math

from _ealib import (
    GOLD,
    INK,
    GREY_TILE,
    hip_roof,
    STONE,
    TEMPLE_GREEN,
    mosque,
    museum_box,
    office_slab,
    rgb,
    stadium_bowl,
)


def draw_ring_of_life(c, x, base):
    """Ring of Life: the 157-metre steel torus of shenfu new town — a vast
    upright ring of lattice steel rising sheer from the lakeside park."""
    steel = rgb(196, 204, 214)
    dark = rgb(128, 138, 150)
    lake = rgb(88, 138, 168)
    cx, cy, r = x, base - 10, 8
    # the great ring — thick band of steel lattice
    for adeg in range(0, 360, 4):
        a = math.radians(adeg)
        for rr in (r - 1, r):
            px = round(cx + rr * math.cos(a))
            py = round(cy + rr * math.sin(a) * 0.92)
            c.set(px, py, steel)
        px = round(cx + (r + 1) * math.cos(a))
        py = round(cy + (r + 1) * math.sin(a) * 0.92)
        c.set(px, py, steel)
    # lattice shadow on the inner rim
    for adeg in range(0, 360, 12):
        a = math.radians(adeg)
        px = round(cx + (r - 1) * math.cos(a))
        py = round(cy + (r - 1) * math.sin(a) * 0.92)
        c.set(px, py, dark)
    # lakeshore beneath the ring
    c.fill_rect(x - 12, base - 1, x + 12, base, lake)
    c.set(x - 5, base - 1, rgb(120, 168, 196))
    c.set(x + 4, base - 1, rgb(120, 168, 196))


def draw_fushun_war_criminals_management_centre(c, x, base):
    """Fushun War Criminals Management Centre: the grey-brick prison — high
    blank perimeter walls, the corner watchtower, barred cellblock windows."""
    grey = rgb(150, 150, 146)
    dark = rgb(104, 104, 100)
    width = 20
    x0 = x - width // 2
    # high blank perimeter wall — the prison's first fact
    c.fill_rect(x0, base - 6, x0 + width, base, grey)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # brick courses
    for wy in range(base - 5, base, 2):
        c.line(x0, wy, x0 + width, wy, dark)
    # gate with heavy lintel
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # the corner watchtower — bracketed cabin on a slim shaft over the wall
    c.fill_rect(x0 + width - 3, base - 10, x0 + width - 1, base - 6, dark)
    c.fill_rect(x0 + width - 4, base - 12, x0 + width, base - 10, grey)
    c.line(x0 + width - 4, base - 12, x0 + width, base - 12, dark)
    hip_roof(c, x0 + width - 5, x0 + width + 1, base - 12, 2, rgb(96, 98, 96))
    # barred windows on the cellblock glimpsed behind the wall
    for wx in (x - 6, x - 3, x + 3, x + 6):
        c.fill_rect(wx, base - 9, wx + 1, base - 7, INK)
        c.set(wx, base - 8, grey)


def draw_fushun_museum(c, x, base):
    """Fushun Museum: the modern civic museum — broad stepped block, deep red
    accent band, glazed entry void."""
    stone = rgb(206, 200, 190)
    dark = rgb(150, 144, 134)
    red = rgb(168, 52, 40)
    glass = rgb(108, 142, 160)
    width = 18
    x0 = x - width // 2
    # stepped massing — two stacked slabs, upper set back
    c.fill_rect(x0, base - 4, x0 + width, base, stone)
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base - 4, stone)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    c.line(x0 + 2, base - 7, x0 + width - 2, base - 7, dark)
    # the deep red accent band wrapping the upper slab
    c.fill_rect(x0 + 2, base - 6, x0 + width - 2, base - 5, red)
    # glazed entry void cut into the base
    c.fill_rect(x - 3, base - 3, x + 3, base, glass)
    c.line(x - 3, base - 3, x + 3, base - 3, dark)
    c.line(x, base - 3, x, base, dark)


def draw_fushun_stadium(c, x, base):
    """Fushun Leifeng Stadium: the open athletics bowl of the coal city —
    rust-red running track ring, twin cantilever grandstand roofs."""
    concrete = rgb(200, 196, 188)
    dark = rgb(140, 140, 136)
    rust = rgb(188, 106, 62)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # the rust-red track around the green pitch
    c.fill_rect(x - 8, base - 4, x + 8, base - 1, rust)
    c.fill_rect(x - 5, base - 3, x + 5, base - 1, green)
    # twin small cantilever roofs over the main grandstand
    c.fill_poly([(x - 9, base - 6), (x - 4, base - 9), (x - 1, base - 6)], concrete)
    c.fill_poly([(x + 1, base - 6), (x + 4, base - 9), (x + 9, base - 6)], concrete)
    c.line(x - 4, base - 9, x - 1, base - 6, dark)
    c.line(x + 4, base - 9, x + 1, base - 6, dark)
    # floodlight pylons
    for fx in (x - 12, x + 12):
        c.line(fx, base - 4, fx, base - 11, dark)
        c.fill_rect(fx - 1, base - 12, fx + 1, base - 11, rgb(226, 226, 220))


def draw_fushun_mosque(c, x, base):
    """Fushun Mosque: northeast chinese-islamic prayer hall — grey brick walls,
    green dome rising behind a chinese-style curved gable, slender octagonal
    minaret."""
    grey = rgb(168, 168, 162)
    dark = rgb(118, 118, 112)
    green = rgb(84, 140, 110)
    width = 14
    x0 = x - width // 2
    # the brick prayer hall
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, grey)
    for wx in (x - 3, x + 3):
        c.fill_rect(wx - 1, base - 4, wx, base - 2, INK)
    # chinese curved gable over the entry — the hybrid silhouette
    hip_roof(c, x0 + 1, x0 + width - 1, base - 5, 2, dark)
    # green dome rising behind the gable
    c.fill_ellipse(x, base - 8, 3, 2, green)
    c.line(x, base - 10, x, base - 12, GOLD)
    # slender minaret at the corner
    c.fill_rect(x0 + width - 1, base - 9, x0 + width, base, grey)
    c.fill_poly([(x0 + width - 2, base - 9), (x0 + width, base - 12), (x0 + width + 1, base - 9)], green)


BESPOKE = {
    "fushun": [
        ("ring-of-life", draw_ring_of_life, 20),
        (
            "fushun-war-criminals-management-centre",
            draw_fushun_war_criminals_management_centre,
            56,
        ),
        ("fushun-museum", draw_fushun_museum, 94),
        ("fushun-stadium", draw_fushun_stadium, 130),
        ("fushun-mosque", draw_fushun_mosque, 162),
    ]
}
