"""Bespoke landmark portraits for Malabo — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "malabo"


def draw_malabo_cathedral(c, x, base):
    """Malabo Cathedral — Santa Isabel: the spanish gothic cathedral of
    bioko — twin towers, cream stone."""
    cream = rgb(232, 224, 204)
    dark = rgb(186, 178, 158)
    slate = rgb(96, 100, 108)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 11, tx + 3, base, cream)
        c.line(tx, base - 11, tx, base, dark)
        c.fill_rect(tx + 1, base - 8, tx + 2, base - 6, INK)
        c.fill_poly([(tx - 1, base - 11), (tx + 1, base - 14), (tx + 4, base - 11)], slate)
    c.fill_rect(x - 5, base - 8, x + 4, base, cream)
    c.fill_poly([(x - 5, base - 8), (x, base - 12), (x + 4, base - 8)], slate)
    c.fill_circle(x, base - 5, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(64, 48, 34))


def draw_malabo_mosque(c, x, base):
    """Central Mosque of Malabo: the 2015 neo-moorish city mosque —
    cream multi-story facade, emerald horseshoe arches, central cupola,
    one slender corner minaret."""
    cream = rgb(238, 228, 204)
    dark = rgb(188, 176, 150)
    green = rgb(38, 132, 96)
    goldtrim = rgb(206, 166, 72)
    c.fill_rect(x - 8, base - 8, x + 7, base, cream)
    c.line(x - 8, base - 4, x + 7, base - 4, dark)
    # two tiers of emerald horseshoe-arched windows
    for wy in (base - 6, base - 2):
        for wx in range(x - 6, x + 6, 3):
            c.fill_rect(wx, wy - 1, wx + 1, wy + 1, green)
            c.set(wx, wy - 2, green)
    c.line(x - 8, base - 8, x + 7, base - 8, goldtrim)
    # central cupola and crescent finial
    paint_dome(c, x - 1, base - 8, 3, green, rgb(28, 98, 72))
    c.line(x - 1, base - 11, x - 1, base - 14, GOLD)
    # slender corner minaret with balcony
    tx = x + 9
    c.fill_rect(tx, base - 15, tx + 1, base, cream)
    c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, green)
    c.fill_poly([(tx - 1, base - 15), (tx, base - 18), (tx + 2, base - 15)], green)
    c.line(tx, base - 18, tx, base - 20, GOLD)


def draw_estadio_malabo(c, x, base):
    """Estadio de Malabo: the compact island bowl — low concrete terraces, red seats, open corners"""
    concrete = rgb(196, 192, 182)
    seat = rgb(158, 58, 48)
    shell = rgb(230, 228, 218)
    accent = rgb(178, 54, 44)
    dark = rgb(118, 122, 126)
    width = 24
    x0 = x - width // 2
    # stepped concrete bowl and colored seat tiers
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, concrete)
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 5, seat)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 4, x0 + width - 4, base - 4, dark)
    # open bowl with tall corner floodlight pylons
    for fx in (x0 - 1, x0 + width + 1):
        c.line(fx, base, fx, base - 12, dark)
        c.fill_rect(fx - 1, base - 14, fx + 1, base - 12, shell)
        c.line(fx - 1, base - 13, fx + 1, base - 13, accent)
    # identity stripe in the stadium livery
    c.line(x0 + 2, base - 6, x0 + width - 2, base - 6, accent)


def draw_la_paz_tower(c, x, base):
    """La Paz Tower, Malabo: the modern tower — curved glass slab,
    stepped crown."""
    glass = rgb(110, 146, 170)
    dark = rgb(90, 120, 142)
    white = rgb(230, 230, 226)
    c.fill_poly([(x - 4, base), (x - 5, base - 9), (x - 3, base - 18), (x + 3, base - 18), (x + 5, base - 9), (x + 4, base)], glass)
    c.line(x - 4, base, x - 5, base - 9, dark)
    c.line(x + 4, base, x + 5, base - 9, dark)
    for wy in range(base - 2, base - 17, -3):
        half = 4 if wy > base - 9 else 3
        c.line(x - half - 1, wy, x + half + 1, wy, dark)
    c.fill_rect(x - 2, base - 20, x + 2, base - 18, white)
    c.line(x - 2, base - 20, x + 2, base - 20, dark)


def draw_independence_malabo(c, x, base):
    """Independence Monument, Malabo: the liberation marker — tall white
    stele, stepped base."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    c.fill_rect(x - 5, base - 1, x + 5, base, white)
    c.fill_rect(x - 3, base - 3, x + 3, base - 1, white)
    c.fill_poly([(x - 2, base - 3), (x - 1, base - 14), (x + 1, base - 14), (x + 2, base - 3)], white)
    c.line(x - 2, base - 3, x - 1, base - 14, dark)
    c.line(x + 2, base - 3, x + 1, base - 14, dark)
    c.fill_poly([(x - 1, base - 14), (x, base - 17), (x + 1, base - 14)], GOLD)


LANDMARKS = [
    ("malabo-cathedral", draw_malabo_cathedral, 20),
    ("malabo-grand-mosque", draw_malabo_mosque, 56),
    ("estadio-de-malabo", draw_estadio_malabo, 94),
    ("la-paz-tower-malabo", draw_la_paz_tower, 130),
    ("independence-monument-malabo", draw_independence_malabo, 162),
]
