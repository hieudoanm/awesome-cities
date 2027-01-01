"""Bespoke landmark portraits for Bridgetown — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, WHITE, GOLD, GLASS_DARK, rgb, paint_dome


CITY_ID = "bridgetown"


def draw_parliament_barbados(c, x, base):
    """Parliament Buildings, Bridgetown: coral limestone gothic — twin towers
    with open belfries, crenellated ranges, the east wing clock."""
    coral = rgb(214, 196, 168)
    dark = rgb(168, 150, 124)
    width = 24
    x0 = x - width // 2
    # crenellated range
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base, coral)
    c.fill_rect(x0 + width - 7, base - 7, x0 + width - 4, base, dark)
    for bx in range(x0 + 4, x0 + width - 3, 3):
        c.line(bx, base - 7, bx, base - 9, coral)
    # lancet windows
    for wx in range(x0 + 6, x0 + width - 5, 5):
        c.line(wx, base - 5, wx, base - 2, INK)
    # twin gothic towers
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 15, tx + 5, base, coral)
        c.line(tx + 4, base - 15, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 13, tx + 3, base - 10, INK)
        c.line(tx + 2, base - 13, tx + 2, base - 10, coral)
        # crenellated crown — flat, no spire
        for bx in range(tx, tx + 6, 2):
            c.line(bx, base - 15, bx, base - 17, coral)

def draw_st_michaels_bb(c, x, base):
    """St. Michael's Cathedral: coral-stone georgian gothic — square crenellated
    tower with corner pinnacles, pointed windows along the nave."""
    coral = rgb(210, 192, 164)
    dark = rgb(164, 146, 118)
    width = 20
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 5, base - 8, x0 + width, base, coral)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # pointed lancet rhythm
    for wx in range(x0 + 7, x0 + width - 2, 4):
        c.line(wx, base - 6, wx, base - 2, INK)
        c.set(wx, base - 7, INK)
    # square west tower with pinnacles
    tx = x0
    c.fill_rect(tx, base - 16, tx + 6, base, coral)
    c.line(tx + 5, base - 16, tx + 5, base, dark)
    c.fill_rect(tx + 2, base - 14, tx + 4, base - 10, INK)
    # crenellations + corner pinnacles
    for bx in range(tx, tx + 7, 2):
        c.line(bx, base - 16, bx, base - 18, coral)
    for px in (tx, tx + 5):
        c.line(px, base - 18, px, base - 21, coral)

def draw_independence_arch_bb(c, x, base):
    """Independence Arch, Bridgetown: the coral-limestone arch marking 1966 —
    twin columns carrying the national colors, wide central span."""
    coral = rgb(216, 198, 170)
    dark = rgb(170, 152, 126)
    width = 20
    x0 = x - width // 2
    # twin column piers
    c.fill_rect(x0, base - 11, x0 + 4, base, coral)
    c.fill_rect(x0 + width - 4, base - 11, x0 + width, base, coral)
    c.line(x0 + 3, base - 11, x0 + 3, base, dark)
    c.line(x0 + width - 1, base - 11, x0 + width - 1, base, dark)
    # arch span between
    c.fill_rect(x0, base - 13, x0 + width, base - 11, coral)
    c.line(x0, base - 13, x0 + width, base - 13, dark)
    # arch curve biting the span corners
    c.set(x0 + 4, base - 10, coral)
    c.set(x0 + width - 4, base - 10, coral)
    c.set(x0 + 5, base - 10, coral)
    c.set(x0 + width - 5, base - 10, coral)
    # trident emblem at the crown — the barbados mark
    c.line(x, base - 13, x, base - 15, INK)
    c.line(x - 1, base - 14, x - 1, base - 15, INK)
    c.line(x + 1, base - 14, x + 1, base - 15, INK)

def draw_chamberlain_bridge_bb(c, x, base):
    """Chamberlain Bridge: the swing bridge over the careenage — low steel
    span with lattice railings, small operator cabin at the pivot."""
    steel = rgb(110, 118, 126)
    dark = rgb(78, 86, 94)
    width = 28
    x0 = x - width // 2
    # low deck
    c.fill_rect(x0, base - 2, x0 + width, base, steel)
    c.line(x0, base - 2, x0 + width, base - 2, dark)
    # lattice railing truss
    for rx in range(x0, x0 + width, 3):
        c.line(rx, base - 3, rx + 2, base - 4, dark)
        c.line(rx + 2, base - 3, rx, base - 4, dark)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    # pivot pier + operator cabin mid-span
    c.fill_rect(x - 1, base, x + 1, base, dark)
    c.fill_rect(x - 2, base - 7, x + 2, base - 5, rgb(226, 214, 192))
    c.fill_rect(x - 1, base - 6, x + 1, base - 5, GLASS_DARK)
    c.line(x - 2, base - 7, x + 2, base - 7, rgb(148, 88, 56))

def draw_garrison_clocktower_bb(c, x, base):
    """Garrison Savannah clock tower: coral-stone georgian barracks tower —
    square shaft, clock face, white belfry and green copper cupola."""
    coral = rgb(212, 194, 166)
    dark = rgb(166, 148, 122)
    white = rgb(242, 240, 234)
    green = rgb(110, 152, 120)
    # stepped stone base
    c.fill_rect(x - 4, base - 1, x + 4, base, coral)
    c.line(x - 4, base - 1, x + 4, base - 1, dark)
    # square shaft
    c.fill_rect(x - 2, base - 12, x + 2, base - 1, coral)
    c.line(x + 2, base - 12, x + 2, base - 1, dark)
    # slit windows
    c.line(x, base - 4, x, base - 2, INK)
    c.line(x, base - 8, x, base - 6, INK)
    # clock face
    c.fill_rect(x - 1, base - 11, x + 1, base - 9, WHITE)
    c.set(x, base - 10, INK)
    # white belfry
    c.fill_rect(x - 2, base - 15, x + 2, base - 12, white)
    c.fill_rect(x - 1, base - 14, x + 1, base - 12, INK)
    # green copper cupola
    paint_dome(c, x, base - 15, 2, green, rgb(80, 118, 90))
    c.line(x, base - 17, x, base - 18, GOLD)

LANDMARKS = [
    ("parliament-buildings-barbados", draw_parliament_barbados, 20),
    ("st-michael-s-cathedral-barbados", draw_st_michaels_bb, 56),
    ("independence-arch-bridgetown", draw_independence_arch_bb, 92),
    ("chamberlain-bridge", draw_chamberlain_bridge_bb, 128),
    ("garrison-savannah-clock-tower", draw_garrison_clocktower_bb, 160),
]
