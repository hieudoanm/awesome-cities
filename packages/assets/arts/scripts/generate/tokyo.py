"""Bespoke landmark portraits for Tokyo — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb


CITY_ID = "tokyo"


def draw_tokyo_tower(c, x, base):
    """Tokyo Tower: orange-and-white lattice Eiffel derivative — splayed legs,
    cross-braced lattice, two observatory decks."""
    orange = rgb(226, 88, 40)
    white = rgb(240, 240, 232)
    dark = rgb(180, 62, 26)
    height = 32
    top = base - height
    # splayed lattice legs
    for i in range(10):
        y = base - i
        spread = 8 - int(i * 0.6)
        c.set(x - spread, y, orange)
        c.set(x + spread, y, orange)
    # leg cross-bracing
    c.line(x - 7, base - 2, x + 7, base - 8, dark)
    c.line(x + 7, base - 2, x - 7, base - 8, dark)
    # main observatory deck — the wide band
    c.fill_rect(x - 6, base - 12, x + 6, base - 10, orange)
    c.line(x - 6, base - 12, x + 6, base - 12, white)
    # tapering lattice shaft in alternating bands
    band = True
    for i in range(13, height - 4):
        y = base - i
        half = max(1, 4 - (i - 13) // 5)
        col = orange if band else white
        c.line(x - half, y, x + half, y, col)
        band = not band if i % 2 == 0 else band
    # upper deck + antenna
    c.fill_rect(x - 3, base - height + 4, x + 3, base - height + 5, white)
    c.line(x, base - height + 3, x, top - 2, orange)
    c.line(x, top - 2, x, top - 3, INK)

def draw_tokyo_skytree(c, x, base):
    """Tokyo Skytree: the slender lattice needle — tripod base flowing into
    a silvery tapering lattice with two ring observatories."""
    steel = rgb(200, 212, 222)
    dark = rgb(152, 166, 180)
    height = 44
    top = base - height
    # tripod splay at the base
    for i in range(8):
        y = base - i
        spread = 6 - int(i * 0.7)
        c.set(x - spread, y, dark)
        c.set(x + spread, y, dark)
    # lattice shaft — verticals + cross ties, gently tapering
    for i in range(8, height - 10):
        y = base - i
        half = max(1, 2 - (i - 8) // 14)
        c.line(x - half, y, x + half, y, steel)
        if i % 3 == 0:
            c.line(x - half, y, x + half, y - 2, dark)
            c.line(x + half, y, x - half, y - 2, dark)
    # lower observatory ring — the wide band
    c.fill_rect(x - 4, base - height + 8, x + 4, base - height + 10, steel)
    c.line(x - 4, base - height + 10, x + 4, base - height + 10, dark)
    # upper observatory ring
    c.fill_rect(x - 2, base - height + 4, x + 2, base - height + 5, steel)
    c.line(x - 2, base - height + 5, x + 2, base - height + 5, dark)
    # gain antenna mast
    c.line(x, base - height + 3, x, top - 2, dark)

def draw_sensoji_pagoda(c, x, base):
    """Senso-ji five-storey pagoda: vermilion tiers, deep flaring eaves at
    every level, the long spire of rings on top."""
    vermilion = rgb(196, 68, 44)
    dark = rgb(148, 46, 30)
    eaves = rgb(64, 74, 78)
    width = 16
    x0 = x - width // 2
    tier_h = 5
    for tier in range(5):
        y_base = base - tier * tier_h
        inset = tier
        # storey body
        c.fill_rect(x0 + inset, y_base - 2, x0 + width - inset, y_base, vermilion)
        c.line(x0 + width - inset, y_base - 2, x0 + width - inset, y_base, dark)
        # deep flaring eaves overhanging widely
        c.fill_rect(
            x0 + inset - 2, y_base - 3, x0 + width - inset + 2, y_base - 2, eaves
        )
        c.line(x0 + inset - 2, y_base - 3, x0 + inset - 2, y_base - 4, eaves)
        c.line(
            x0 + width - inset + 2,
            y_base - 3,
            x0 + width - inset + 2,
            y_base - 4,
            eaves,
        )
    # spire of stacked rings — the sorin
    sy = base - 5 * tier_h - 3
    for i in range(5):
        c.line(x - 1, sy - i, x + 1, sy - i, GOLD if i % 2 == 0 else dark)
    c.line(x, sy - 5, x, sy - 7, INK)

def draw_cocoon_tower(c, x, base):
    """Mode Gakuen Cocoon Tower: curved cocoon shell wrapped in a diagonal
    white criss-cross web over dark glass."""
    glass = rgb(70, 96, 118)
    web = rgb(224, 228, 232)
    dark = rgb(50, 70, 88)
    height = 30
    top = base - height
    # cocoon body — elliptical profile
    for i in range(height):
        y = base - i
        t = i / height
        half = int(5 * (0.6 + 0.4 * (1 - abs(2 * t - 1))))
        half = max(2, min(5, half))
        c.line(x - half, y, x + half, y, glass)
        c.set(x + half, y, dark)
    # diagonal criss-cross web
    for yy in range(top, base, 4):
        c.line(x - 5, yy, x + 5, yy - 3, web)
        c.line(x + 5, yy, x - 5, yy - 3, web)
    # crown ring
    c.fill_rect(x - 2, top - 1, x + 2, top, dark)

def draw_metropolitan_government(c, x, base):
    """Tokyo Metropolitan Government: twin granite-clad slab towers joined at
    the base, dense gridded facades, twin notched crowns."""
    stone = rgb(160, 162, 168)
    dark = rgb(118, 120, 128)
    glass = rgb(64, 88, 110)
    height = 24
    top = base - height
    # twin towers
    for tx0 in (x - 9, x + 2):
        c.fill_rect(tx0, top, tx0 + 7, base, stone)
        c.line(tx0 + 6, top, tx0 + 6, base, dark)
        # dense grid
        for wy in range(top + 2, base, 3):
            c.line(tx0, wy, tx0 + 6, wy, glass)
        for wx in range(tx0 + 2, tx0 + 6, 2):
            c.line(wx, top + 1, wx, base, dark)
        # notched crown
        c.fill_rect(tx0 + 1, top - 2, tx0 + 5, top, stone)
        c.fill_rect(tx0 + 3, top - 2, tx0 + 5, top, dark)
    # low joining podium with the assembly hall arch
    c.fill_rect(x - 3, base - 3, x + 3, base, stone)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)

LANDMARKS = [
    ("tokyo-tower", draw_tokyo_tower, 20),
    ("tokyo-skytree", draw_tokyo_skytree, 56),
    ("senso-ji-pagoda", draw_sensoji_pagoda, 94),
    ("mode-gakuen-cocoon-tower", draw_cocoon_tower, 130),
    ("tokyo-metropolitan-government-building", draw_metropolitan_government, 162),
]
