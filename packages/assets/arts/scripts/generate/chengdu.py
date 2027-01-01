"""Bespoke landmark portraits for chengdu — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    INK,
    RED_WALL,
    city_wall,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_wuhou_shrine(c, x, base):
    """Wuhou Shrine: chengdu's temple of zhuge liang — red-walled halls behind the
    plaque gate, bamboo shadows."""
    temple_hall(c, x, base, 12, RED_WALL, GREY_TILE)


def draw_kuanzhai_alley_gate(c, x, base):
    """Kuanzhai Alley Gate: crenellated city wall section with arched gate tower."""
    city_wall(c, x, base, 15)


def draw_chengdu_tv_tower(c, x, base):
    """Chengdu TV Tower: the west-pearl tower — concrete shaft, the lantern-like
    observation crown of stacked discs."""
    shaft = rgb(190, 186, 178)
    for dy in range(13):
        spread = 2 if dy < 4 else 1
        c.fill_rect(x - spread, base - dy, x + spread, base - dy, shaft)
    # stacked disc crown
    c.fill_rect(x - 3, base - 14, x + 3, base - 13, shaft)
    c.fill_rect(x - 2, base - 15, x + 2, base - 15, INK)
    c.fill_rect(x - 3, base - 16, x + 3, base - 16, shaft)
    c.line(x, base - 16, x, base - 19, INK)


def draw_new_century_global_center(c, x, base):
    """New Century Global Center: chengdu's megastructure — the world's largest
    building by floor area, a vast low wave-roofed box."""
    glass = rgb(170, 196, 214)
    dark = rgb(128, 156, 176)
    # vast low horizontal wave — wider than tall
    for dx in range(-13, 14):
        rise = 2 + (dx * dx) // 60
        c.line(x + dx, base, x + dx, base - 6 + rise - 2, glass)
    c.line(x - 13, base - 4, x + 13, base - 4, dark)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def draw_chengdu_phoenix_hill_stadium(c, x, base):
    """Chengdu Phoenix Hill Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 25, "full")


BESPOKE = {
    "chengdu": [
        ("wuhou-shrine", draw_wuhou_shrine, 20),
        ("kuanzhai-alley-gate", draw_kuanzhai_alley_gate, 56),
        ("chengdu-tv-tower", draw_chengdu_tv_tower, 94),
        ("new-century-global-center", draw_new_century_global_center, 130),
        ("chengdu-phoenix-hill-stadium", draw_chengdu_phoenix_hill_stadium, 162),
    ]
}
