"""Bespoke landmark portraits for bao-an — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    INK,
    GOLD,
    hip_roof,
    IMPERIAL_YELLOW,
    RED_WALL,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_fenghuang_temple(c, x, base):
    """Fengyan Ancient Temple: the yuan-dynasty guanyin temple folded into
    phoenix mountain's shoulder — feldspar walls and glazed tiles on the
    forest slope, peaks rising behind."""
    green = rgb(96, 128, 78)
    stone = rgb(196, 190, 178)
    red = rgb(178, 60, 42)
    roof = rgb(214, 172, 60)
    dark = rgb(120, 90, 30)
    # the crescent ridge of phoenix mountain rising behind
    c.fill_poly([(x - 12, base), (x - 6, base - 8), (x - 1, base - 5), (x + 4, base - 9), (x + 12, base)], green)
    # temple terraces cut into the slope
    c.fill_rect(x - 7, base - 4, x + 7, base, stone)
    # red hall walls and the golden glazed roof — mountain temple colors
    c.fill_rect(x - 4, base - 6, x + 4, base - 4, red)
    c.fill_rect(x - 1, base - 5, x + 1, base - 4, INK)
    hip_roof(c, x - 5, x + 5, base - 6, 2, roof)
    # small upper hall on the higher terrace
    c.fill_rect(x + 6, base - 7, x + 10, base - 4, red)
    hip_roof(c, x + 5, x + 11, base - 7, 2, roof)
    c.line(x, base - 9, x, base - 10, dark)


def draw_bao_an_stadium(c, x, base):
    """Bao'an Stadium: the district arena — blue seat bowl under a ring of
    cantilevered white panels, triangular truss rhythm on the rim."""
    concrete = rgb(200, 196, 188)
    dark = rgb(140, 140, 136)
    blue = rgb(90, 120, 178)
    shell = rgb(238, 238, 232)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 3, base - 5, x0 + width - 3, base - 4, blue)
    c.fill_rect(x - 6, base - 3, x + 6, base - 1, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # ring of white cantilever panels with triangular truss gaps
    for px in range(x0 + 3, x0 + width - 4, 4):
        c.fill_poly([(px, base - 6), (px + 1, base - 8), (px + 4, base - 6)], shell)
        c.line(px, base - 6, px + 1, base - 8, dark)
    # four corner light masts
    for fx in (x - 12, x + 12):
        c.line(fx, base - 4, fx, base - 11, dark)
        c.set(fx, base - 11, rgb(255, 240, 180))


def draw_shenzhen_bay_sports_center(c, x, base):
    """Shenzhen Bay Sports Center: the spring cocoon — one continuous
    white lattice grid shell wrapping stadium, arena and natatorium,
    the woven diagrid skin reading as a silkworm cocoon."""
    shell = rgb(228, 230, 232)
    dark = rgb(150, 154, 158)
    glass = rgb(108, 142, 160)
    width = 28
    x0 = x - width // 2
    # the long low cocoon mass — glass base glimpsed under the shell
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, glass)
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    # the great woven shell — elliptical lattice skin over the whole complex
    for px in range(x0 + 1, x0 + width - 1):
        lift = round(3 * (1 - ((px - x) / (width / 2)) ** 2))
        c.set(px, base - 6 - lift, shell)
        if px % 2 == 0:
            c.set(px, base - 5 - lift, shell)
    # diagonal weave crossing the shell — the cocoon's texture
    for i in range(-width // 2, width // 2, 3):
        c.line(x + i, base - 9, x + i + 2, base - 5, dark)
    for i in range(-width // 2, width // 2, 3):
        c.line(x + i, base - 5, x + i + 2, base - 9, shell)
    # shell rim grounded at both ends
    c.line(x0 + 1, base - 5, x0 + 1, base - 7, shell)
    c.line(x0 + width - 1, base - 5, x0 + width - 1, base - 7, shell)


def draw_xixiang_temple(c, x, base):
    """Xixiang Temple: the cantonese neighbourhood temple — grey brick and
    granite base, green glazed roof tiles, ceramic figurine ridge of the
    pearl river delta tradition."""
    grey = rgb(158, 156, 150)
    dark = rgb(112, 110, 104)
    green_tile = rgb(84, 140, 110)
    width = 15
    x0 = x - width // 2
    # granite base and grey brick wall
    c.fill_rect(x0 + 1, base - 1, x0 + width - 1, base, rgb(178, 174, 166))
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base - 1, grey)
    for wy in range(base - 4, base - 1, 2):
        c.line(x0 + 1, wy, x0 + width - 1, wy, dark)
    # doorway with granite frame
    c.fill_rect(x - 1, base - 3, x + 1, base - 1, INK)
    # green glazed roof with heavy cantonese ridge
    hip_roof(c, x0, x0 + width, base - 5, 2, green_tile)
    # ceramic figurines riding the ridge — pearl delta signature
    c.fill_rect(x0 + 2, base - 8, x0 + width - 2, base - 7, rgb(214, 172, 60))
    for fx in range(x0 + 3, x0 + width - 2, 3):
        c.set(fx, base - 9, GOLD)
    # swallowtail ridge ends lifting
    c.set(x0 + 1, base - 8, green_tile)
    c.set(x0 + width - 1, base - 8, green_tile)


def draw_bao_an_library_tower(c, x, base):
    """Bao'an Library: the district library — white slab tower wrapped in
    horizontal louvre bands, the open book metaphor of its split crown."""
    white = rgb(232, 230, 224)
    dark = rgb(150, 150, 144)
    glass = rgb(108, 142, 160)
    # glass base podium
    c.fill_rect(x - 7, base - 2, x + 7, base, glass)
    c.line(x - 7, base - 2, x + 7, base - 2, dark)
    # white slab tower with horizontal louvre stripes
    c.fill_rect(x - 4, base - 14, x + 4, base - 2, white)
    for ly in range(base - 13, base - 2, 2):
        c.line(x - 4, ly, x + 4, ly, dark)
    # split crown — two angled planes opening like a book
    c.fill_poly([(x - 4, base - 14), (x - 1, base - 16), (x - 1, base - 14)], white)
    c.fill_poly([(x + 4, base - 14), (x + 1, base - 16), (x + 1, base - 14)], white)
    c.line(x - 4, base - 14, x - 1, base - 16, dark)
    c.line(x + 4, base - 14, x + 1, base - 16, dark)


BESPOKE = {
    "bao-an": [
        ("fenghuang-temple", draw_fenghuang_temple, 20),
        ("bao-an-stadium", draw_bao_an_stadium, 56),
        ("shenzhen-bay-sports-center", draw_shenzhen_bay_sports_center, 94),
        ("xixiang-temple", draw_xixiang_temple, 130),
        ("bao-an-library-tower", draw_bao_an_library_tower, 162),
    ]
}
