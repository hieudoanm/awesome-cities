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
    """Hikawa Shrine: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, TEMPLE_GREEN)


def draw_omiya_bonsai_museum(c, x, base):
    """Omiya Bonsai Museum: civic museum — bold horizontal slab, slit windows,
    plinth."""
    museum_box(c, x, base, 14, STONE, GREY_TILE, "flat")


def draw_saitama_stadium_2002(c, x, base):
    """Saitama Stadium 2002: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 31, "full")


def draw_tobu_zoo_tower(c, x, base):
    """Tobu Zoo Tower: modern high-rise — glass curtain tower with mullion rhythm."""
    tower_block(c, x, base, 5, 15, rgb(140, 170, 200), crown="spike")


BESPOKE = {
    "saitama": [
        ("saitama-super-arena", draw_saitama_super_arena, 20),
        ("hikawa-shrine", draw_hikawa_shrine, 56),
        ("omiya-bonsai-museum", draw_omiya_bonsai_museum, 94),
        ("saitama-stadium-2002", draw_saitama_stadium_2002, 130),
        ("tobu-zoo-tower", draw_tobu_zoo_tower, 162),
    ]
}
