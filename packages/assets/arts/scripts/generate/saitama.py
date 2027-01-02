"""Bespoke landmark portraits for saitama — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    INK,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_saitama_super_arena(c, x, base):
    """Saitama Super Arena: the converting mega-arena — smooth titanium shell with
    the great curved flank."""
    shell = rgb(206, 210, 216)
    dark = rgb(162, 168, 176)
    half = 11
    for dx in range(-half, half + 1):
        rise = 8 - abs(dx) * 5 // half
        c.line(x + dx, base, x + dx, base - rise, shell)
    c.line(x - half, base - 3, x + half, base - 3, dark)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def draw_hikawa_shrine(c, x, base):
    """Musashi Ichinomiya Hikawa Shrine: the brilliant vermilion two-storey
    romon gate beyond the pond bridge, copper roofs curving forward."""
    vermilion = rgb(190, 56, 34)
    darkred = rgb(138, 42, 28)
    copper = rgb(62, 112, 96)
    # pond and red approach bridge at the foot
    c.fill_rect(x - 10, base - 1, x + 10, base, rgb(72, 116, 150))
    c.line(x - 8, base - 1, x + 8, base - 3, vermilion)
    # paired gate columns and lower lintel
    for px in (x - 6, x + 5):
        c.fill_rect(px, base - 9, px + 1, base - 2, vermilion)
    c.fill_rect(x - 6, base - 6, x + 6, base - 5, darkred)
    # upper chamber and two sweeping copper roofs
    c.fill_rect(x - 5, base - 10, x + 5, base - 7, vermilion)
    for wx in (-3, 0, 3):
        c.set(x + wx, base - 8, INK)
    c.fill_poly([(x - 8, base - 10), (x, base - 13), (x + 8, base - 10), (x + 7, base - 9), (x - 7, base - 9)], copper)
    c.set(x - 8, base - 11, copper)
    c.set(x + 8, base - 11, copper)
    c.line(x - 5, base - 13, x + 5, base - 13, rgb(42, 82, 70))


def draw_omiya_bonsai_museum(c, x, base):
    """Omiya Bonsai Museum: civic museum — bold horizontal slab, slit windows,
    plinth."""
    museum_box(c, x, base, 14, rgb(174, 160, 137), rgb(116, 111, 104), "flat")


def draw_saitama_stadium_2002(c, x, base):
    """Saitama Stadium 2002: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 30, "partial", shell=rgb(209, 197, 185), band=rgb(74, 132, 92))


def draw_tobu_zoo_tower(c, x, base):
    """Tobu Zoo G-Max: the 50-meter drop tower — lattice mast crowned by
    the circular gondola ring, a thrill-ride silhouette over the park lakes."""
    steel = rgb(150, 164, 176)
    dark = rgb(94, 108, 120)
    accent = rgb(210, 74, 54)
    # lattice shaft
    c.fill_poly([(x - 2, base), (x - 1, base - 18), (x + 1, base - 18), (x + 2, base)], steel)
    for yy in range(base - 2, base - 17, -3):
        c.line(x - 2, yy, x + 2, yy - 1, dark)
        c.line(x + 2, yy, x - 2, yy - 1, dark)
    # round passenger ring clamped near the crown
    c.fill_rect(x - 5, base - 16, x + 5, base - 15, accent)
    for sx in range(x - 4, x + 5, 2):
        c.line(sx, base - 15, sx, base - 13, dark)
    # needle cap
    c.line(x, base - 18, x, base - 22, dark)
    c.set(x, base - 23, rgb(228, 175, 55))
    # park lake footing
    c.fill_rect(x - 6, base, x + 6, base, rgb(72, 116, 150))


BESPOKE = {
    "saitama": [
        ("saitama-super-arena", draw_saitama_super_arena, 20),
        ("hikawa-shrine", draw_hikawa_shrine, 56),
        ("omiya-bonsai-museum", draw_omiya_bonsai_museum, 94),
        ("saitama-stadium-2002", draw_saitama_stadium_2002, 130),
        ("tobu-zoo-tower", draw_tobu_zoo_tower, 162),
    ]
}
