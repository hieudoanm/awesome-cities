"""Bespoke landmark portraits for Beijing — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, rgb


CITY_ID = "beijing"


def draw_temple_of_heaven(c, x, base):
    """Temple of Heaven: the circular Hall of Prayer — three tiers of deep
    blue glazed umbrella roofs stacking to the gold finial, on the white
    marble terrace."""
    blue = rgb(64, 92, 158)
    dark = rgb(44, 66, 118)
    red = rgb(168, 64, 44)
    white = rgb(222, 218, 206)
    # triple marble terrace
    c.fill_rect(x - 12, base - 1, x + 12, base, white)
    c.fill_rect(x - 10, base - 3, x + 10, base - 1, white)
    c.fill_rect(x - 8, base - 4, x + 8, base - 3, white)
    # round hall — red columned drum, widest at the base eaves
    c.fill_rect(x - 6, base - 9, x + 6, base - 4, red)
    for wx in (x - 4, x - 1, x + 2):
        c.line(wx, base - 8, wx, base - 5, dark)
    # three umbrella roof tiers — blue cones stepping in and up
    c.fill_poly([(x - 10, base - 9), (x, base - 14), (x + 10, base - 9)], blue)
    c.line(x - 10, base - 9, x + 10, base - 9, dark)
    c.fill_poly([(x - 8, base - 13), (x, base - 18), (x + 8, base - 13)], blue)
    c.line(x - 8, base - 13, x + 8, base - 13, dark)
    c.fill_poly([(x - 5, base - 17), (x, base - 22), (x + 5, base - 17)], blue)
    c.line(x - 5, base - 17, x + 5, base - 17, dark)
    # gold finial
    c.line(x, base - 22, x, base - 25, GOLD)
    c.set(x, base - 26, GOLD)

def draw_forbidden_city_palace(c, x, base):
    """Hall of Supreme Harmony: the double-eaved vermilion hall — sweeping
    yellow glazed hip roofs with upturned eave corners, red colonnade,
    raised on the triple white marble balustrade."""
    yellow = rgb(216, 164, 64)
    dark = rgb(176, 128, 44)
    red = rgb(172, 62, 42)
    white = rgb(224, 220, 208)
    # marble terrace with balustrade lines
    c.fill_rect(x - 13, base - 1, x + 13, base, white)
    c.fill_rect(x - 11, base - 3, x + 11, base - 1, white)
    c.line(x - 11, base - 2, x + 11, base - 2, rgb(200, 196, 184))
    # red colonnade wall
    c.fill_rect(x - 9, base - 9, x + 9, base - 3, red)
    for wx in range(x - 7, x + 8, 3):
        c.line(wx, base - 8, wx, base - 4, rgb(120, 42, 30))
    # lower eave — wide, sweeping past the columns
    c.fill_rect(x - 12, base - 11, x + 12, base - 9, yellow)
    c.line(x - 13, base - 11, x - 11, base - 12, yellow)
    c.line(x + 13, base - 11, x + 11, base - 12, yellow)
    # upper hip roof with the main ridge
    c.fill_poly([(x - 10, base - 12), (x - 6, base - 17), (x + 6, base - 17), (x + 10, base - 12)], yellow)
    c.line(x - 6, base - 17, x + 6, base - 17, dark)
    # upturned eave corners — the swallow-tail lift
    c.set(x - 11, base - 13, yellow)
    c.set(x + 11, base - 13, yellow)
    c.set(x - 12, base - 14, yellow)
    c.set(x + 12, base - 14, yellow)
    # ridge ornaments
    c.set(x - 6, base - 18, dark)
    c.set(x + 6, base - 18, dark)

def draw_tiananmen_gate(c, x, base):
    """Tiananmen Gate: the rostrum of the Forbidden City — massive red
    bastion pierced by five arched gateways, the double-eaved yellow
    gatehouse above, central portrait panel."""
    red = rgb(158, 54, 40)
    dark = rgb(120, 40, 30)
    yellow = rgb(216, 164, 64)
    yd = rgb(176, 128, 44)
    # bastion wall with batter
    c.fill_poly([(x - 14, base), (x - 12, base - 10), (x + 12, base - 10), (x + 14, base)], red)
    # five arched gateways — center tallest
    for i, gx in enumerate((x - 8, x - 4, x, x + 4, x + 8)):
        h = 5 if gx == x else 3
        c.fill_rect(gx - 1, base - h, gx + 1, base, rgb(52, 40, 36))
    # parapet
    c.line(x - 12, base - 10, x + 12, base - 10, dark)
    # portrait panel
    c.fill_rect(x - 1, base - 9, x + 1, base - 7, rgb(230, 226, 216))
    # gatehouse — colonnade and double eaves
    c.fill_rect(x - 10, base - 15, x + 10, base - 11, red)
    for wx in range(x - 9, x + 10, 2):
        c.line(wx, base - 14, wx, base - 11, dark)
    c.fill_rect(x - 11, base - 17, x + 11, base - 15, yellow)
    c.fill_poly([(x - 9, base - 17), (x - 5, base - 21), (x + 5, base - 21), (x + 9, base - 17)], yellow)
    c.line(x - 5, base - 21, x + 5, base - 21, yd)
    c.set(x - 10, base - 18, yellow)
    c.set(x + 10, base - 18, yellow)

def draw_birds_nest(c, x, base):
    """Beijing National Stadium: the Bird's Nest — a bowl woven from random-
    looking crisscrossing steel twigs, the lattice IS the architecture."""
    steel = rgb(172, 174, 178)
    dark = rgb(120, 122, 128)
    # bowl silhouette first — low wide ellipse ring
    c.fill_ellipse(x, base - 4, 15, 4, rgb(96, 100, 106))
    c.fill_ellipse(x, base - 5, 12, 3, rgb(52, 56, 62))
    # the twig weave — crisscrossing diagonal strokes at varied angles
    import random as _r
    rng = _r.Random(61208427)  # fixed weave, deterministic
    for i in range(46):
        x0 = x - 15 + rng.randrange(30)
        y0 = base - 8 + rng.randrange(7)
        dx = rng.choice((-4, -3, 3, 4, 5, -5))
        dy = rng.choice((-2, -1, 1, 2))
        col = steel if i % 3 else dark
        c.line(x0, y0, x0 + dx, y0 + dy, col)
    # rim twigs cresting above the ellipse
    for i in range(14):
        x0 = x - 13 + rng.randrange(26)
        y0 = base - 8 - rng.randrange(3)
        c.line(x0, y0, x0 + rng.choice((-3, 3)), y0 - 1, steel)

def draw_cctv_headquarters(c, x, base):
    """CCTV Headquarters: the loop — two leaning towers joined top and
    bottom into a continuous overhanging Z-fold, the 'big pants' silhouette
    in gridded glass."""
    glass = rgb(150, 172, 188)
    dark = rgb(108, 130, 148)
    # leaning south tower — slopes inward as it rises
    for i in range(28):
        y = base - i
        sx = x - 10 + i // 5
        c.fill_rect(sx, y, sx + 5, y, glass if i % 4 else dark)
    # leaning north tower — mirror lean
    for i in range(24):
        y = base - i
        sx = x + 4 - i // 5
        c.fill_rect(sx, y, sx + 5, y, glass if i % 4 else dark)
    # the overhang — horizontal bridge wing joining the tops, cantilevered
    topy = base - 28
    c.fill_rect(x - 6, topy, x + 9, topy + 4, glass)
    c.line(x - 6, topy, x + 9, topy, dark)
    c.line(x - 6, topy + 4, x + 9, topy + 4, dark)
    # hanging return leg closing the loop
    c.fill_rect(x + 4, topy + 5, x + 9, base - 14, glass)
    # grid texture
    for wy in range(base - 2, topy - 1, -5):
        c.line(x - 9, wy, x + 9, wy, dark)

LANDMARKS = [
    ("temple-of-heaven", draw_temple_of_heaven, 20),
    ("forbidden-city-palace", draw_forbidden_city_palace, 56),
    ("tiananmen-gate", draw_tiananmen_gate, 94),
    ("beijing-national-stadium", draw_birds_nest, 130),
    ("cctv-headquarters", draw_cctv_headquarters, 162),
]
