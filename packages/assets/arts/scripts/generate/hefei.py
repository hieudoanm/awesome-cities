"""Bespoke landmark portraits for hefei — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    monument_column,
    stadium_bowl,
    temple_hall,
    tv_tower,
)


def draw_mingjiao_temple(c, x, base):
    """Mingjiao Temple: Hefei's old-city Buddhist temple — yellow walls and
    layered grey roofs crowded onto a high urban terrace."""
    yellow = rgb(204, 154, 62)
    red = rgb(150, 58, 42)
    tile = rgb(78, 78, 74)
    stone = rgb(142, 136, 122)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 11, base - 3, x + 11, base, stone)
    c.fill_rect(x - 9, base - 8, x + 9, base - 3, yellow)
    c.fill_rect(x - 2, base - 6, x + 2, base - 3, ink)
    c.fill_poly([(x - 12, base - 8), (x, base - 13), (x + 12, base - 8)], tile)
    c.fill_rect(x - 5, base - 15, x + 5, base - 12, red)
    c.fill_poly([(x - 8, base - 15), (x, base - 19), (x + 8, base - 15)], tile)
    c.line(x - 10, base - 3, x + 10, base - 3, ink)

def draw_bao_park_memorial_temple(c, x, base):
    """Bao Park Memorial Temple: austere Song-style memorial hall to Judge Bao,
    wide-eaved and symmetrical above the park water."""
    red = rgb(142, 58, 42)
    tile = rgb(70, 78, 72)
    water = rgb(72, 122, 154)
    gold = rgb(216, 178, 74)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 13, base - 1, x + 13, base, water)
    c.fill_rect(x - 10, base - 8, x + 10, base - 1, red)
    for px in range(x - 8, x + 9, 4):
        c.fill_rect(px, base - 7, px + 1, base - 1, ink)
    # exceptionally broad, low memorial roof
    c.fill_poly([(x - 14, base - 8), (x, base - 14), (x + 14, base - 8), (x + 12, base - 7), (x - 12, base - 7)], tile)
    c.fill_rect(x - 4, base - 10, x + 4, base - 8, gold)
    c.line(x - 13, base - 1, x + 13, base - 1, rgb(48, 88, 118))

def draw_hefei_tv_tower(c, x, base):
    """Hefei TV Tower: very slender broadcast needle with stacked circular
    observation pods high above the city."""
    steel = rgb(176, 182, 178)
    red = rgb(196, 72, 48)
    glass = rgb(96, 148, 174)
    ink = rgb(32, 28, 26)
    c.line(x, base, x, base - 25, steel)
    c.line(x - 3, base, x, base - 12, steel)
    c.line(x + 3, base, x, base - 12, steel)
    for yy in (base - 7, base - 13, base - 19):
        c.line(x - 2, yy, x + 2, yy, red)
    c.fill_circle(x, base - 18, 4, glass)
    c.fill_circle(x, base - 22, 3, steel)
    c.line(x, base - 25, x, base - 31, ink)
    c.set(x, base - 31, red)

def draw_hefei_olympic_sports_centre(c, x, base):
    """Hefei Olympic Sports Centre: flower-like stadium roof of pointed white
    petals around a vivid green field."""
    white = rgb(232, 234, 226)
    grey = rgb(148, 152, 148)
    blue = rgb(88, 138, 170)
    green = rgb(58, 132, 72)
    c.fill_ellipse(x, base - 5, 14, 6, grey)
    c.fill_ellipse(x, base - 5, 10, 4, blue)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    for px in range(x - 12, x + 13, 4):
        c.fill_poly([(px, base - 8), (px + 2, base - 14), (px + 4, base - 8)], white)

def draw_lord_bao_statue(c, x, base):
    """Lord Bao Statue: upright robed figure of the black-faced judge, official's
    winged hat and crescent-marked face on a stone plinth."""
    stone = rgb(150, 146, 134)
    bronze = rgb(82, 66, 52)
    dark = rgb(32, 28, 26)
    pale = rgb(190, 174, 132)
    c.fill_rect(x - 7, base - 3, x + 7, base, stone)
    c.fill_rect(x - 4, base - 10, x + 4, base - 3, bronze)
    c.fill_poly([(x - 6, base - 3), (x, base - 13), (x + 6, base - 3)], bronze)
    c.fill_circle(x, base - 14, 3, dark)
    # winged judge's hat and pale crescent on the dark face
    c.line(x - 6, base - 16, x + 6, base - 16, bronze)
    c.line(x - 5, base - 17, x + 5, base - 17, bronze)
    c.set(x + 1, base - 15, pale)
    c.line(x - 5, base - 3, x - 8, base, bronze)
    c.line(x + 5, base - 3, x + 8, base, bronze)

BESPOKE = {
    "hefei": [
        ("mingjiao-temple", draw_mingjiao_temple, 20),
        ("bao-park-memorial-temple", draw_bao_park_memorial_temple, 56),
        ("hefei-tv-tower", draw_hefei_tv_tower, 94),
        ("hefei-olympic-sports-centre", draw_hefei_olympic_sports_centre, 130),
        ("lord-bao-statue", draw_lord_bao_statue, 162),
    ]
}
