"""Bespoke landmark portraits for Lagos — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "lagos"


def draw_national_theatre(c, x, base):
    """National Theatre, Lagos: the upturned white saucer — the vast
    curved bowl-roof lifted on the glazed drum, inspired by a general's
    cap."""
    white = rgb(234, 234, 232)
    dark = rgb(188, 188, 184)
    glass = rgb(110, 146, 170)
    # glazed drum base
    c.fill_rect(x - 9, base - 4, x + 9, base, glass)
    c.line(x - 9, base - 4, x + 9, base - 4, dark)
    # the great upturned saucer — sweeping curved roof
    c.fill_ellipse(x, base - 8, 12, 4, white)
    # hollow center — the saucer's dip
    c.fill_ellipse(x, base - 9, 8, 2, rgb(148, 152, 158))
    c.fill_ellipse(x, base - 9, 6, 1, white)
    # rim highlight
    for i in range(-11, 12):
        ry = base - 5 - int(round(abs(i) * 0.4))
        c.set(x + i, ry, white)


def draw_christ_church_lagos(c, x, base):
    """Cathedral Church of Christ, Lagos: the white colonial gothic —
    nave with lancets, square tower with spirelet at the marina."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    slate = rgb(100, 104, 112)
    # nave
    c.fill_rect(x - 8, base - 8, x + 4, base, white)
    c.fill_poly([(x - 8, base - 8), (x - 2, base - 13), (x + 4, base - 8)], slate)
    for wx in range(x - 6, x + 3, 3):
        c.line(wx, base - 2, wx, base - 6, INK)
    # square tower + spirelet
    tx = x + 7
    c.fill_rect(tx - 2, base - 14, tx + 2, base, white)
    c.line(tx - 2, base - 14, tx - 2, base, dark)
    c.line(tx + 2, base - 14, tx + 2, base, dark)
    c.fill_rect(tx - 1, base - 11, tx + 1, base - 8, INK)
    c.fill_poly([(tx - 3, base - 14), (tx, base - 20), (tx + 3, base - 14)], slate)
    c.line(tx, base - 20, tx, base - 22, GOLD)


def draw_national_stadium_lagos(c, x, base):
    """National Stadium, Surulere: the great concrete ring — sweeping
    two-tier bowl, the iconic scoreboard end."""
    concrete = rgb(196, 194, 188)
    dark = rgb(156, 154, 148)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base - 5, rgb(92, 98, 108))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # scoreboard block at one end
    c.fill_rect(x - 4, base - 11, x + 4, base - 8, rgb(64, 70, 78))
    c.line(x - 4, base - 11, x + 4, base - 11, dark)


def draw_third_mainland(c, x, base):
    """Third Mainland Bridge: the lagoon crossing — long low causeway on
    repetitive pile bents, gentle humps at the navigation spans."""
    concrete = rgb(196, 194, 188)
    dark = rgb(156, 154, 148)
    width = 36
    x0 = x - width // 2
    # long low deck with gentle humps
    for i in range(width + 1):
        # two gentle navigation humps along the length
        hump = 0
        for center in (width // 3, 2 * width // 3):
            d = abs(i - center)
            if d < 5:
                hump = max(hump, 3 - d // 2)
        y = base - 4 - hump
        c.set(x0 + i, y, concrete)
        c.set(x0 + i, y + 1, concrete)
        # pile bents — verticals to the water
        if i % 4 == 0:
            c.line(x0 + i, y + 1, x0 + i, base, dark)
    # vehicle dots
    for vx in range(x0 + 3, x0 + width - 2, 7):
        c.set(vx, base - 5, INK)


def draw_tinubu_fountain(c, x, base):
    """Tinubu Square Fountain: the Lagos island landmark — tiered white
    fountain basin, central jet column, low surrounding balustrade."""
    white = rgb(236, 236, 232)
    dark = rgb(190, 190, 186)
    water = rgb(130, 170, 200)
    # outer basin
    c.fill_ellipse(x, base - 1, 8, 2, white)
    c.fill_ellipse(x, base - 2, 7, 1, water)
    # inner tier
    c.fill_rect(x - 3, base - 4, x + 3, base - 2, white)
    c.fill_ellipse(x, base - 4, 4, 1, water)
    # central jet column — rising spray
    c.fill_rect(x - 1, base - 7, x + 1, base - 4, white)
    c.line(x, base - 7, x, base - 10, water)
    c.line(x - 1, base - 9, x + 1, base - 9, water)
    # balustrade hints
    for bx in (x - 10, x + 9):
        c.fill_rect(bx, base - 1, bx + 1, base, white)


LANDMARKS = [
    ("national-theatre-lagos", draw_national_theatre, 20),
    ("cathedral-church-of-christ-lagos", draw_christ_church_lagos, 56),
    ("national-stadium-lagos", draw_national_stadium_lagos, 94),
    ("third-mainland-bridge", draw_third_mainland, 130),
    ("tinubu-square-fountain", draw_tinubu_fountain, 162),
]
