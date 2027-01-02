"""Bespoke landmark portraits for Freetown — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "freetown"


def draw_st_georges(c, x, base):
    """St George's Cathedral, Freetown: the great red-brick gothic
    cathedral — massive square tower, lanceted nave."""
    brick = rgb(158, 90, 62)
    dark = rgb(124, 68, 46)
    slate = rgb(96, 100, 108)
    # lanceted nave
    c.fill_rect(x - 8, base - 8, x + 4, base, brick)
    c.fill_poly([(x - 8, base - 8), (x - 2, base - 12), (x + 4, base - 8)], slate)
    for wx in range(x - 6, x + 3, 3):
        c.line(wx, base - 2, wx, base - 6, INK)
    # massive square tower — the dominant feature
    tx = x + 7
    c.fill_rect(tx - 2, base - 15, tx + 2, base, brick)
    c.line(tx - 2, base - 15, tx - 2, base, dark)
    c.line(tx + 2, base - 15, tx + 2, base, dark)
    c.fill_rect(tx - 1, base - 12, tx + 1, base - 9, INK)
    # crenellated cap
    for cx in range(tx - 2, tx + 3, 2):
        c.set(cx, base - 16, brick)


def draw_freetown_central_mosque(c, x, base):
    """Freetown Central Mosque: the white-and-green jami'ul atiq —
    large green dome and two solid square-to-octagonal minarets."""
    white = rgb(240, 238, 230)
    dark = rgb(190, 188, 180)
    green = rgb(46, 126, 82)
    c.fill_rect(x - 8, base - 5, x + 8, base, white)
    c.line(x - 8, base - 5, x + 8, base - 5, green)
    for ax in range(x - 6, x + 7, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(72, 82, 72))
        c.set(ax, base - 4, rgb(72, 82, 72))
    # dominant green central dome
    paint_dome(c, x, base - 5, 4, green, rgb(34, 98, 64))
    c.line(x, base - 9, x, base - 12, GOLD)
    # solid masonry minarets — not pencil slim
    for tx in (x - 10, x + 9):
        c.fill_rect(tx - 1, base - 11, tx + 2, base, white)
        c.line(tx + 2, base - 11, tx + 2, base, dark)
        c.fill_rect(tx - 2, base - 8, tx + 3, base - 7, green)
        c.fill_poly([(tx - 1, base - 11), (tx, base - 14), (tx + 2, base - 11)], green)
        c.line(tx, base - 14, tx, base - 16, GOLD)


def draw_cotton_tree(c, x, base):
    """The Cotton Tree: the ancient ceiba at the city's heart — vast
    horizontal limbs, dense umbrella canopy, buttressed trunk."""
    trunk = rgb(110, 88, 66)
    leaf = rgb(72, 118, 64)
    leafdark = rgb(56, 98, 50)
    # buttressed trunk — flaring base
    c.fill_poly([(x - 2, base), (x - 1, base - 7), (x + 1, base - 7), (x + 2, base)], trunk)
    c.set(x - 3, base, trunk)
    c.set(x + 3, base, trunk)
    # the great horizontal limbs
    c.line(x - 1, base - 7, x - 7, base - 9, trunk)
    c.line(x + 1, base - 7, x + 7, base - 9, trunk)
    c.line(x, base - 7, x, base - 10, trunk)
    # dense umbrella canopy — overlapping leaf masses
    c.fill_ellipse(x - 5, base - 10, 5, 2, leaf)
    c.fill_ellipse(x + 5, base - 10, 5, 2, leaf)
    c.fill_ellipse(x, base - 12, 6, 3, leaf)
    c.fill_ellipse(x - 2, base - 11, 3, 1, leafdark)
    c.fill_ellipse(x + 3, base - 12, 2, 1, leafdark)


def draw_sierra_leone_stadium(c, x, base):
    """Sierra Leone National Stadium: the Freetown bowl — green seating ring with a compact cantilevered grandstand roof"""
    concrete = rgb(196, 192, 184)
    seat = rgb(58, 124, 82)
    shell = rgb(228, 226, 218)
    accent = rgb(44, 130, 82)
    dark = rgb(118, 122, 126)
    width = 25
    x0 = x - width // 2
    # stepped concrete bowl and colored seat tiers
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, concrete)
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 5, seat)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 4, x0 + width - 4, base - 4, dark)
    # deep cantilevered roof over the main grandstand
    c.fill_poly([(x0 + 3, base - 7), (x0 + width // 2 + 3, base - 11), (x0 + width - 2, base - 8), (x0 + width - 3, base - 7)], shell)
    c.line(x0 + 3, base - 7, x0 + width // 2 + 3, base - 11, dark)
    # identity stripe in the stadium livery
    c.line(x0 + 2, base - 6, x0 + width - 2, base - 6, accent)


def draw_cape_lighthouse(c, x, base):
    """Cape Sierra Leone Lighthouse: the white tapered tower — black
    lantern room, gallery rail, keeper's cottage at the foot."""
    white = rgb(240, 240, 236)
    dark = rgb(194, 194, 190)
    black = rgb(50, 54, 60)
    # tapered white shaft
    c.fill_poly([(x - 2, base), (x - 1, base - 12), (x + 1, base - 12), (x + 2, base)], white)
    c.line(x - 2, base, x - 1, base - 12, dark)
    c.line(x + 2, base, x + 1, base - 12, dark)
    # gallery + black lantern
    c.fill_rect(x - 2, base - 14, x + 2, base - 12, white)
    c.fill_rect(x - 1, base - 16, x + 1, base - 14, black)
    c.fill_poly([(x - 1, base - 16), (x, base - 18), (x + 1, base - 16)], black)
    # keeper's cottage
    c.fill_rect(x - 8, base - 3, x - 4, base, white)
    c.fill_poly([(x - 8, base - 3), (x - 6, base - 5), (x - 4, base - 3)], rgb(150, 90, 64))


LANDMARKS = [
    ("st-george-cathedral-freetown", draw_st_georges, 20),
    ("freetown-central-mosque", draw_freetown_central_mosque, 56),
    ("cotton-tree-monument", draw_cotton_tree, 94),
    ("national-stadium-sierra-leone", draw_sierra_leone_stadium, 130),
    ("cape-sierra-leone-lighthouse", draw_cape_lighthouse, 162),
]
