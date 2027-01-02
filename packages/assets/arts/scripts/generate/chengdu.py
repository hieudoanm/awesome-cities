"""Bespoke landmark portraits for chengdu — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, INK, RED_WALL, city_wall,
    rgb, stadium_bowl, temple_hall, GOLD,
    hip_roof, shade,
)


def draw_wuhou_shrine(c, x, base):
    """Wuhou Shrine: Chengdu's memorial to Zhuge Liang — red walls and
    cypress shade around a grey-tiled, double-eaved sacrificial hall."""
    red = rgb(150, 52, 40)
    dark_red = rgb(108, 38, 32)
    tile = rgb(92, 92, 88)
    # enclosing red wall with the dark tiled coping seen along the shrine lanes
    c.fill_rect(x - 9, base - 3, x + 9, base, red)
    c.line(x - 9, base - 3, x + 9, base - 3, dark_red)
    # timber hall rising behind the wall
    c.fill_rect(x - 5, base - 7, x + 5, base - 3, red)
    for cx in range(x - 4, x + 5, 2):
        c.line(cx, base - 7, cx, base - 3, dark_red)
    hip_roof(c, x - 7, x + 7, base - 7, 2, tile)
    hip_roof(c, x - 5, x + 5, base - 9, 2, tile)
    # ancient cypresses framing the sanctuary
    for tx in (x - 10, x + 10):
        c.fill_circle(tx, base - 5, 2, rgb(38, 92, 54))
        c.line(tx, base - 4, tx, base, rgb(84, 58, 38))
    c.set(x, base - 11, GOLD)


def draw_kuanzhai_alley_gate(c, x, base):
    """Kuanzhai Alley gate: grey Qing brickwork, a dark tiled canopy and
    the hanging wooden signboard of Chengdu's historic lanes."""
    brick = rgb(132, 128, 118)
    dark = rgb(88, 86, 80)
    tile = rgb(66, 68, 66)
    timber = rgb(116, 72, 42)
    # grey-brick piers and arched lane entrance
    c.fill_rect(x - 7, base - 7, x - 4, base, brick)
    c.fill_rect(x + 4, base - 7, x + 7, base, brick)
    c.fill_rect(x - 5, base - 6, x + 5, base - 5, brick)
    c.fill_rect(x - 3, base - 4, x + 3, base, INK)
    c.set(x - 3, base - 5, INK)
    c.set(x + 3, base - 5, INK)
    # tiled gate roof with lifted ends
    hip_roof(c, x - 8, x + 8, base - 7, 2, tile)
    # wooden signboard and red lantern dots
    c.fill_rect(x - 2, base - 6, x + 2, base - 5, timber)
    c.set(x - 3, base - 4, rgb(190, 46, 38))
    c.set(x + 3, base - 4, rgb(190, 46, 38))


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
    """Phoenix Hill Stadium: the football ground's vast open cable-dome —
    a translucent elliptical ETFE ring with radial cables over red tiers."""
    white = rgb(226, 228, 224)
    cable = rgb(150, 154, 154)
    red = rgb(172, 56, 48)
    width = 29
    x0 = x - width // 2
    # steep football bowl
    c.fill_rect(x0 + 3, base - 6, x0 + width - 3, base, red)
    c.line(x0 + 3, base - 3, x0 + width - 3, base - 3, rgb(126, 44, 40))
    # open ring roof: broad rim, darker central opening, sunflower cables
    c.fill_ellipse(x, base - 8, 14, 3, white)
    c.fill_ellipse(x, base - 8, 8, 1, rgb(92, 98, 104))
    for rx in range(x0 + 2, x0 + width - 1, 3):
        c.line(rx, base - 9, x, base - 7, cable)
    c.line(x0 + 1, base - 8, x0 + width - 1, base - 8, cable)


BESPOKE = {
    "chengdu": [
        ("wuhou-shrine", draw_wuhou_shrine, 20),
        ("kuanzhai-alley-gate", draw_kuanzhai_alley_gate, 56),
        ("chengdu-tv-tower", draw_chengdu_tv_tower, 94),
        ("new-century-global-center", draw_new_century_global_center, 130),
        ("chengdu-phoenix-hill-stadium", draw_chengdu_phoenix_hill_stadium, 162),
    ]
}
