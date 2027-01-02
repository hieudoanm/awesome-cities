"""Bespoke landmark portraits for changshu — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    INK,
    GOLD,
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    church,
    monument_column,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_xingfu_temple_changshu(c, x, base):
    """Xingfu Temple: the broken-hill temple of the tang poem — ancient halls
    deep in bamboo, curved paths, yellow monastery walls glowing in green."""
    yellow = rgb(220, 180, 100)
    dark = rgb(172, 136, 66)
    roof = rgb(80, 82, 88)
    bamboo = rgb(90, 130, 84)
    # yellow monastery walls — the jiangnan buddhist colour
    c.fill_rect(x - 5, base - 4, x + 5, base, yellow)
    c.line(x - 5, base - 4, x + 5, base - 4, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # dark tiled roof with deep eaves
    c.fill_poly([(x - 7, base - 4), (x - 5, base - 7), (x + 5, base - 7), (x + 7, base - 4)], roof)
    c.line(x - 7, base - 4, x - 5, base - 7, INK)
    c.line(x + 5, base - 7, x + 7, base - 4, INK)
    # bamboo culms crowding the walls — thin green verticals
    for px in (x - 8, x - 7, x + 7, x + 8):
        c.line(px, base, px, base - 6, bamboo)
        c.set(px - 1, base - 5, bamboo)
        c.set(px + 1, base - 4, bamboo)


def draw_changshu_museum(c, x, base):
    """Changshu Museum: the jiangnan water-town museum — white plaster walls,
    dark grey tile roofs stepping down, courtyard lattice windows."""
    white = rgb(242, 240, 234)
    dark = rgb(192, 188, 180)
    tile = rgb(90, 92, 98)
    width = 16
    x0 = x - width // 2
    # white plaster mass — jiangnan vernacular
    c.fill_rect(x0, base - 5, x0 + width, base, white)
    # lattice windows — small dark squares in rhythm
    for px in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(px, base - 4, px + 1, base - 2, tile)
    # stepping dark tile roofs — two pitches at different heights
    c.fill_poly([(x0 - 1, base - 5), (x0 + 3, base - 9), (x0 + 8, base - 9), (x0 + 9, base - 5)], tile)
    c.fill_poly([(x0 + 9, base - 5), (x0 + 12, base - 8), (x0 + width - 1, base - 8), (x0 + width + 1, base - 5)], tile)
    c.line(x0 - 1, base - 5, x0 + 3, base - 9, INK)


def draw_changshu_christian_church(c, x, base):
    """Changshu Christian Church: the grey-brick jiangnan church — gabled
    nave with pointed windows, slim western steeple against tile roofs."""
    brick = rgb(170, 168, 162)
    dark = rgb(130, 128, 122)
    slate = rgb(80, 82, 88)
    # gabled nave — grey brick
    c.fill_rect(x - 4, base - 4, x + 4, base, brick)
    c.fill_poly([(x - 4, base - 4), (x, base - 7), (x + 4, base - 4)], brick)
    c.line(x - 4, base - 4, x, base - 7, dark)
    c.line(x, base - 7, x + 4, base - 4, dark)
    # pointed window
    c.fill_rect(x - 1, base - 3, x, base - 1, INK)
    # slim western steeple at the corner
    c.fill_rect(x + 5, base - 6, x + 7, base, brick)
    c.line(x + 5, base - 6, x + 5, base, dark)
    c.fill_poly([(x + 5, base - 6), (x + 6, base - 10), (x + 7, base - 6)], slate)
    c.line(x + 6, base - 10, x + 6, base - 12, INK)
    c.line(x + 5, base - 11, x + 7, base - 11, INK)


def draw_tomb_of_yanzi(c, x, base):
    """Tomb of Yanzi: the confucian sage's mound — grass-grown burial tumulus
    behind a stone memorial archway, ancient cypress sentinels."""
    grass = rgb(104, 140, 92)
    stone = rgb(200, 196, 188)
    dark = rgb(156, 152, 146)
    cypress = rgb(70, 110, 76)
    # the stone memorial archway — four posts three openings
    c.line(x - 5, base, x - 5, base - 6, stone)
    c.line(x - 1, base, x - 1, base - 6, stone)
    c.line(x + 1, base, x + 1, base - 6, stone)
    c.line(x + 5, base, x + 5, base - 6, stone)
    c.line(x - 6, base - 6, x + 6, base - 6, stone)
    c.line(x - 6, base - 6, x + 6, base - 6, dark)
    c.line(x - 5, base - 4, x + 5, base - 4, stone)
    # the burial mound behind — grass-grown tumulus
    c.fill_ellipse(x, base, 7, 3, grass)
    # cypress sentinels flanking
    c.fill_poly([(x - 9, base), (x - 8, base - 6), (x - 7, base)], cypress)
    c.fill_poly([(x + 7, base), (x + 8, base - 6), (x + 9, base)], cypress)


def draw_changshu_stadium(c, x, base):
    """Changshu Stadium: the yushan-foot arena — clean modern ring with a
    translucent saddle roof dipping at both ends."""
    white = rgb(232, 234, 236)
    dark = rgb(178, 180, 184)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(130, 136, 142))
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    # saddle roof — high over the sides, dipping low at the ends
    c.fill_poly([(x0 + 2, base - 5), (x0 + 4, base - 9), (x0 + width // 2, base - 7), (x0 + width - 4, base - 9), (x0 + width - 2, base - 5)], white)
    c.line(x0 + 4, base - 9, x0 + width // 2, base - 7, dark)
    c.line(x0 + width // 2, base - 7, x0 + width - 4, base - 9, dark)
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base - 4, rgb(32, 34, 42))
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, rgb(130, 136, 142))



BESPOKE = {
    "changshu": [
        ("xingfu-temple", draw_xingfu_temple_changshu, 20),
        ("changshu-museum", draw_changshu_museum, 56),
        ("changshu-christian-church", draw_changshu_christian_church, 94),
        ("tomb-of-yanzi", draw_tomb_of_yanzi, 130),
        ("changshu-stadium", draw_changshu_stadium, 162),
    ]
}
