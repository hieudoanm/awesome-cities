"""Bespoke landmark portraits for Victoria — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "victoria"


def draw_victoria_cathedral(c, x, base):
    """Immaculate Conception Cathedral, Victoria: the white colonial
    cathedral — twin small towers, gabled nave."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    slate = rgb(98, 102, 110)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 10, tx + 3, base, white)
        c.line(tx, base - 10, tx, base, dark)
        c.fill_rect(tx + 1, base - 7, tx + 2, base - 5, INK)
        c.fill_poly([(tx - 1, base - 10), (tx + 1, base - 13), (tx + 4, base - 10)], slate)
    c.fill_rect(x - 5, base - 8, x + 4, base, white)
    c.fill_poly([(x - 5, base - 8), (x, base - 11), (x + 4, base - 8)], slate)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(64, 48, 34))


def draw_victoria_clocktower(c, x, base):
    """Victoria Clocktower — Little Big Ben: the silver-painted miniature
    of london's clock tower at the central roundabout — the seychelles'
    most famous landmark."""
    silver = rgb(200, 202, 206)
    dark = rgb(158, 160, 164)
    # stepped tower shaft
    c.fill_rect(x - 1, base - 3, x + 1, base, silver)
    c.fill_rect(x - 1, base - 10, x + 1, base - 3, silver)
    c.line(x - 1, base - 10, x - 1, base, dark)
    c.line(x + 1, base - 10, x + 1, base, dark)
    # clock block
    c.fill_rect(x - 2, base - 13, x + 2, base - 10, silver)
    c.fill_circle(x, base - 11, 1, INK)
    c.set(x, base - 11, silver)
    # little ben spire cap
    c.fill_poly([(x - 2, base - 13), (x, base - 17), (x + 2, base - 13)], rgb(96, 100, 108))
    c.line(x, base - 17, x, base - 19, GOLD)
    # small base
    c.fill_rect(x - 2, base - 1, x + 2, base, silver)


def draw_seychelles_museum(c, x, base):
    """National Museum of Seychelles: the colonial cream hall — deep
    veranda, hipped corrugated roof."""
    cream = rgb(230, 220, 200)
    dark = rgb(184, 174, 154)
    iron = rgb(148, 128, 100)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    c.fill_poly([(x0 - 1, base - 6), (x0 + 3, base - 9), (x0 + width - 3, base - 9), (x0 + width + 1, base - 6)], iron)


def draw_stad_linite(c, x, base):
    """Stad Linite: Seychelles' island stadium — small green football ground
    framed by palms and steep granite-green island hills."""
    concrete = rgb(170, 166, 148)
    green = rgb(58, 132, 72)
    hills = rgb(58, 112, 62)
    trunk = rgb(104, 70, 42)
    c.fill_poly([(x - 16, base - 5), (x - 10, base - 14), (x - 3, base - 8), (x + 6, base - 15), (x + 15, base - 5)], hills)
    c.fill_ellipse(x, base - 3, 12, 4, concrete)
    c.fill_ellipse(x, base - 3, 8, 3, green)
    c.fill_rect(x - 8, base - 3, x + 8, base - 1, green)
    for px in (x - 14, x + 14):
        c.line(px, base, px, base - 9, trunk)
        for dx, dy in [(-3, -1), (3, -1), (-2, -3), (2, -3), (0, -2)]:
            c.line(px, base - 9, px + dx, base - 9 + dy, green)

def draw_navasakti_temple(c, x, base):
    """Arulmigu Navasakti Vinayagar Temple: the hindu temple of victoria —
    the colourful gopuram tower of stacked deities, the only hindu
    temple in the seychelles."""
    red = rgb(190, 92, 64)
    gold = rgb(210, 168, 84)
    white = rgb(238, 236, 230)
    teal = rgb(84, 140, 132)
    # temple hall behind
    c.fill_rect(x - 8, base - 5, x + 8, base, white)
    c.fill_poly([(x - 8, base - 5), (x + 2, base - 8), (x + 8, base - 5)], rgb(148, 128, 100))
    # the gopuram — stacked tapering tiers of colour
    c.fill_rect(x - 2, base - 8, x + 2, base - 5, red)
    c.fill_rect(x - 2, base - 11, x + 2, base - 8, gold)
    c.fill_rect(x - 1, base - 13, x + 1, base - 11, teal)
    c.fill_rect(x - 1, base - 15, x + 1, base - 13, red)
    # deity rows — dotted colour detail
    for dx in (x - 1, x + 1):
        c.set(dx, base - 9, white)
        c.set(dx, base - 12, red)
    # crown finial
    c.line(x, base - 15, x, base - 17, GOLD)


LANDMARKS = [
    ("immaculate-conception-cathedral-victoria", draw_victoria_cathedral, 20),
    ("victoria-clocktower", draw_victoria_clocktower, 56),
    ("national-museum-seychelles", draw_seychelles_museum, 94),
    ("stad-linite", draw_stad_linite, 130),
    ("arulmigu-navasakti-temple", draw_navasakti_temple, 162),
]
