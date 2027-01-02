"""Bespoke landmark portraits for gwangju — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    church,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_gwangju_world_cup_stadium(c, x, base):
    """Gwangju World Cup Stadium: the 2002 arena remembered for its sweeping
    wing-like roof floating over the oval bowl."""
    grey = rgb(160, 164, 158)
    blue = rgb(96, 142, 170)
    green = rgb(58, 132, 72)
    white = rgb(232, 234, 226)
    c.fill_ellipse(x, base - 4, 14, 6, grey)
    c.fill_ellipse(x, base - 4, 10, 4, blue)
    c.fill_ellipse(x, base - 4, 7, 2, green)
    c.fill_rect(x - 7, base - 4, x + 7, base - 2, green)
    # long asymmetric wing roof
    c.fill_poly([(x - 15, base - 8), (x - 4, base - 13), (x + 14, base - 10), (x + 10, base - 8)], white)
    c.line(x - 13, base - 8, x + 12, base - 9, rgb(112, 122, 126))

def draw_mudeungsan_tower(c, x, base):
    """Mudeungsan observation tower: slim lookout mast rising from the green
    bulk of Mudeung mountain rather than a downtown glass block."""
    green = rgb(70, 116, 66)
    darkgreen = rgb(48, 88, 50)
    steel = rgb(172, 178, 174)
    glass = rgb(104, 152, 176)
    ink = rgb(32, 28, 26)
    c.fill_poly([(x - 14, base), (x - 7, base - 8), (x, base - 5), (x + 8, base - 10), (x + 14, base)], green)
    c.fill_poly([(x + 1, base), (x + 8, base - 10), (x + 14, base)], darkgreen)
    c.line(x, base - 5, x, base - 22, steel)
    c.line(x - 2, base - 8, x + 2, base - 17, steel)
    c.line(x + 2, base - 8, x - 2, base - 17, steel)
    c.fill_rect(x - 4, base - 23, x + 4, base - 19, glass)
    c.line(x, base - 23, x, base - 28, ink)

def draw_gwangju_cathedral(c, x, base):
    """Gwangju Cathedral: red-brick Catholic basilica with a tall asymmetric
    bell tower and round rose window."""
    brick = rgb(154, 70, 48)
    stone = rgb(218, 204, 172)
    slate = rgb(78, 82, 84)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 10, base - 9, x + 7, base, brick)
    c.fill_poly([(x - 11, base - 9), (x - 2, base - 14), (x + 8, base - 9)], slate)
    c.fill_circle(x - 2, base - 7, 2, stone)
    c.set(x - 2, base - 7, ink)
    c.fill_rect(x - 4, base - 4, x, base, ink)
    c.fill_rect(x + 5, base - 21, x + 10, base, brick)
    c.fill_rect(x + 6, base - 15, x + 9, base - 12, ink)
    c.fill_poly([(x + 4, base - 21), (x + 7, base - 26), (x + 11, base - 21)], slate)
    c.line(x + 7, base - 26, x + 7, base - 29, ink)

def draw_may_18_memorial_tower(c, x, base):
    """May 18 Memorial Tower: modern high-rise — glass curtain tower with mullion
    rhythm."""
    tower_block(c, x, base, 6, 19, rgb(140, 170, 200), crown="spike")


def draw_wonhyosa_temple(c, x, base):
    """Wonhyosa Temple: small mountain temple hall reached by stone steps,
    folded into the forested slopes southwest of Gwangju."""
    red = rgb(154, 62, 44)
    tile = rgb(70, 72, 70)
    green = rgb(58, 104, 58)
    stone = rgb(150, 146, 134)
    c.fill_poly([(x - 14, base), (x - 7, base - 9), (x - 1, base - 4), (x + 5, base - 11), (x + 14, base)], green)
    # steps climbing to the hall
    for i in range(5):
        c.fill_rect(x - 2 - i, base - i, x + 2 + i, base - i, stone)
    c.fill_rect(x - 6, base - 11, x + 6, base - 5, red)
    c.fill_rect(x - 2, base - 8, x + 2, base - 5, rgb(32, 28, 26))
    c.fill_poly([(x - 9, base - 11), (x, base - 16), (x + 9, base - 11)], tile)
    c.set(x - 9, base - 12, tile)
    c.set(x + 9, base - 12, tile)

BESPOKE = {
    "gwangju": [
        ("gwangju-world-cup-stadium", draw_gwangju_world_cup_stadium, 20),
        ("mudeungsan-tower", draw_mudeungsan_tower, 56),
        ("gwangju-cathedral", draw_gwangju_cathedral, 94),
        ("may-18-memorial-tower", draw_may_18_memorial_tower, 130),
        ("wonhyosa-temple", draw_wonhyosa_temple, 162),
    ]
}
