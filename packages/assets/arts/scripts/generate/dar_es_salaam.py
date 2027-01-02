"""Bespoke landmark portraits for Dar es Salaam — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "dar-es-salaam"


def draw_askari(c, x, base):
    """Askari Monument: the bronze soldier — rifle-bearing askari figure
    on the tall stone pedestal at the harbor roundabout."""
    bronze = rgb(118, 94, 62)
    stone = rgb(208, 196, 172)
    dark = rgb(166, 154, 132)
    # tall pedestal — tapered stone pier
    c.fill_poly([(x - 3, base), (x - 2, base - 8), (x + 2, base - 8), (x + 3, base)], stone)
    c.line(x - 3, base, x - 2, base - 8, dark)
    c.line(x + 3, base, x + 2, base - 8, dark)
    c.fill_rect(x - 2, base - 10, x + 2, base - 8, stone)
    c.line(x - 2, base - 10, x + 2, base - 10, dark)
    # the soldier — small figure with sloped rifle
    c.fill_rect(x - 1, base - 14, x + 1, base - 10, bronze)
    c.set(x, base - 15, bronze)
    # rifle — diagonal line across
    c.line(x - 2, base - 11, x + 2, base - 14, bronze)


def draw_st_joseph_dar(c, x, base):
    """St Joseph's Cathedral, Dar es Salaam: the white gothic catholic
    cathedral — twin spired towers, rose window, harbor-front."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    slate = rgb(100, 104, 112)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 12, tx + 3, base, white)
        c.line(tx, base - 12, tx, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 7, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 18), (tx + 4, base - 12)], slate)
        c.line(tx - 1, base - 12, tx + 1, base - 18, dark)
    c.fill_rect(x - 5, base - 9, x + 4, base, white)
    c.fill_poly([(x - 5, base - 9), (x, base - 12), (x + 4, base - 9)], slate)
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(70, 58, 44))


def draw_azania_front(c, x, base):
    """Azania Front Church: the red-tiled lutheran landmark — white walls,
    red gothic roof, corner tower with red spire."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    red = rgb(176, 82, 58)
    # white nave with red roof
    c.fill_rect(x - 8, base - 7, x + 5, base, white)
    c.fill_poly([(x - 8, base - 7), (x - 1, base - 12), (x + 5, base - 7)], red)
    c.line(x - 8, base - 7, x - 1, base - 12, rgb(140, 62, 44))
    for wx in range(x - 6, x + 4, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # corner tower with red spire
    tx = x + 8
    c.fill_rect(tx - 2, base - 12, tx + 2, base, white)
    c.line(tx - 2, base - 12, tx - 2, base, dark)
    c.fill_rect(tx - 1, base - 9, tx + 1, base - 7, INK)
    c.fill_poly([(tx - 3, base - 12), (tx, base - 18), (tx + 3, base - 12)], red)
    c.line(tx, base - 18, tx, base - 20, GOLD)


def draw_mkapa_stadium(c, x, base):
    """Benjamin Mkapa Stadium: the national bowl — sweeping white ring over green-and-yellow seat tiers"""
    concrete = rgb(198, 194, 184)
    seat = rgb(54, 126, 80)
    shell = rgb(234, 234, 226)
    accent = rgb(214, 174, 48)
    dark = rgb(118, 122, 126)
    width = 29
    x0 = x - width // 2
    # stepped concrete bowl and colored seat tiers
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, concrete)
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 5, seat)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 4, x0 + width - 4, base - 4, dark)
    # continuous floating roof ring
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, shell)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)
    # identity stripe in the stadium livery
    c.line(x0 + 2, base - 6, x0 + width - 2, base - 6, accent)


def draw_ppf_tower(c, x, base):
    """PPF Tower: the Dar es Salaam skyscraper — glass-and-concrete slab,
    stepped upper setbacks, small crown."""
    glass = rgb(110, 146, 170)
    dark = rgb(90, 120, 142)
    white = rgb(230, 230, 226)
    # stepped slab — the main shaft
    c.fill_rect(x - 4, base - 18, x + 4, base, glass)
    c.line(x - 4, base - 18, x - 4, base, dark)
    c.line(x + 4, base - 18, x + 4, base, dark)
    # horizontal floor lines
    for wy in range(base - 2, base - 17, -3):
        c.line(x - 4, wy, x + 4, wy, dark)
    # stepped setback upper floors
    c.fill_rect(x - 3, base - 21, x + 3, base - 18, glass)
    c.fill_rect(x - 2, base - 24, x + 2, base - 21, white)
    c.line(x - 2, base - 24, x + 2, base - 24, dark)


LANDMARKS = [
    ("askari-monument-dar-es-salaam", draw_askari, 20),
    ("st-joseph-cathedral-dar-es-salaam", draw_st_joseph_dar, 56),
    ("azania-front-church", draw_azania_front, 94),
    ("benjamin-mkapa-stadium", draw_mkapa_stadium, 130),
    ("ppf-tower", draw_ppf_tower, 162),
]
