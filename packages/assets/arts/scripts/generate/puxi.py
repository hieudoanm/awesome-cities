"""Bespoke landmark portraits for puxi — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    ancient_town,
    museum_box,
    office_slab,
    rgb,
    temple_hall,
)


def draw_yu_garden(c, x, base):
    """Yu Garden: the old-city garden — undulating dragon walls, black tile
    roofs, rockery and a tiny pond pavilion."""
    white = rgb(238, 236, 228)
    tile = rgb(82, 80, 76)
    water = rgb(72, 116, 150)
    rock = rgb(128, 118, 104)
    # serpentine dragon-wall top, deliberately uneven
    pts = [(x - 14, base - 5), (x - 10, base - 8), (x - 6, base - 5), (x - 2, base - 9), (x + 3, base - 6), (x + 8, base - 10), (x + 14, base - 6)]
    for i in range(len(pts) - 1):
        x1, y1 = pts[i]
        x2, y2 = pts[i + 1]
        c.line(x1, y1, x2, y2, tile)
        c.line(x1, y1 + 1, x2, y2 + 1, tile)
    c.fill_rect(x - 14, base - 5, x + 14, base, white)
    # central curved-roof pavilion
    c.fill_rect(x - 3, base - 10, x + 3, base - 5, rgb(160, 62, 46))
    c.fill_poly([(x - 6, base - 10), (x, base - 14), (x + 6, base - 10)], tile)
    c.fill_rect(x - 12, base - 1, x + 12, base, water)
    c.fill_poly([(x + 7, base), (x + 9, base - 5), (x + 12, base)], rock)

def draw_jing_an_temple(c, x, base):
    """Jing'an Temple: Shanghai's golden temple — brilliant gilded hip roofs
    stacked above vermilion walls in the modern city."""
    red = rgb(160, 62, 46)
    gold = rgb(216, 168, 52)
    dark = rgb(96, 58, 34)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 9, base - 8, x + 9, base, red)
    for px in range(x - 7, x + 8, 4):
        c.fill_rect(px, base - 6, px + 1, base - 2, ink)
    # two conspicuous gilt roof tiers with lifted corners
    c.fill_poly([(x - 12, base - 8), (x, base - 13), (x + 12, base - 8), (x + 10, base - 7), (x - 10, base - 7)], gold)
    c.set(x - 12, base - 9, gold)
    c.set(x + 12, base - 9, gold)
    c.fill_rect(x - 5, base - 16, x + 5, base - 12, red)
    c.fill_poly([(x - 8, base - 16), (x, base - 21), (x + 8, base - 16), (x + 7, base - 15), (x - 7, base - 15)], gold)
    c.line(x, base - 21, x, base - 24, dark)

def draw_shanghai_museum(c, x, base):
    """Shanghai Museum: the bronze-ding building — square stone base carrying
    a great circular upper vessel form."""
    stone = rgb(198, 190, 172)
    bronze = rgb(132, 118, 88)
    dark = rgb(76, 68, 54)
    ink = rgb(32, 28, 26)
    # square earth base
    c.fill_rect(x - 11, base - 6, x + 11, base, stone)
    for px in range(x - 9, x + 10, 4):
        c.fill_rect(px, base - 4, px + 1, base - 2, ink)
    # round heaven/ding body above, wider than the base
    c.fill_ellipse(x, base - 9, 11, 5, bronze)
    c.fill_rect(x - 11, base - 9, x + 11, base - 6, bronze)
    c.fill_ellipse(x, base - 12, 6, 3, dark)
    # tiny lug handles and central opening echo the ancient vessel silhouette
    c.line(x - 9, base - 12, x - 9, base - 15, bronze)
    c.line(x + 9, base - 12, x + 9, base - 15, bronze)
    c.fill_rect(x - 2, base - 4, x + 2, base, ink)

def draw_shanghai_customs_house(c, x, base):
    """Shanghai Customs House: Bund landmark — granite neoclassical facade and
    the tall central clock tower known as Big Ching."""
    stone = rgb(214, 202, 176)
    dark = rgb(112, 100, 82)
    ink = rgb(32, 28, 26)
    # columned Bund facade
    c.fill_rect(x - 10, base - 9, x + 10, base, stone)
    for px in range(x - 8, x + 9, 3):
        c.line(px, base - 8, px, base - 1, dark)
    c.fill_rect(x - 10, base - 10, x + 10, base - 9, dark)
    # signature clock tower rising from the centre
    c.fill_rect(x - 3, base - 22, x + 3, base - 9, stone)
    c.fill_rect(x - 4, base - 17, x + 4, base - 15, dark)
    c.fill_circle(x, base - 19, 2, ink)
    c.set(x, base - 19, stone)
    c.line(x, base - 19, x, base - 21, ink)
    c.fill_poly([(x - 4, base - 22), (x, base - 27), (x + 4, base - 22)], dark)
    c.line(x, base - 27, x, base - 30, ink)

def draw_longhua_temple(c, x, base):
    """Longhua Temple: Shanghai's ancient brick pagoda — seven narrow octagonal
    storeys with flying eaves tapering to a finial."""
    brick = rgb(154, 82, 52)
    roof = rgb(92, 82, 72)
    gold = rgb(216, 178, 74)
    ink = rgb(32, 28, 26)
    y = base
    w = 10
    for tier in range(7):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, brick)
        c.set(x, y - 1, ink)
        rw = w // 2 + 2
        c.fill_poly([(x - rw, y - 2), (x, y - 4), (x + rw, y - 2)], roof)
        c.set(x - rw, y - 3, roof)
        c.set(x + rw, y - 3, roof)
        y -= 4
        w = max(3, w - 1)
    c.line(x, y + 1, x, y - 3, roof)
    c.set(x, y - 4, gold)
    # low temple hall at the foot
    c.fill_rect(x - 10, base - 3, x - 6, base, brick)
    c.fill_rect(x + 6, base - 3, x + 10, base, brick)

BESPOKE = {
    "puxi": [
        ("yu-garden", draw_yu_garden, 20),
        ("jing-an-temple", draw_jing_an_temple, 56),
        ("shanghai-museum", draw_shanghai_museum, 94),
        ("shanghai-customs-house", draw_shanghai_customs_house, 130),
        ("longhua-temple", draw_longhua_temple, 162),
    ]
}
