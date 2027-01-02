"""Bespoke landmark portraits for Kisangani — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "kisangani"


def draw_kisangani_cathedral(c, x, base):
    """Kisangani Cathedral: the cathedral of the congo river city —
    red-brick gabled nave, small twin towers."""
    brick = rgb(164, 96, 64)
    dark = rgb(128, 72, 48)
    slate = rgb(96, 100, 108)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 10, tx + 3, base, brick)
        c.line(tx, base - 10, tx, base, dark)
        c.fill_rect(tx + 1, base - 7, tx + 2, base - 5, INK)
        c.fill_poly([(tx - 1, base - 10), (tx + 1, base - 13), (tx + 4, base - 10)], slate)
    c.fill_rect(x - 5, base - 8, x + 4, base, brick)
    c.fill_poly([(x - 5, base - 8), (x, base - 11), (x + 4, base - 8)], slate)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(64, 48, 34))


def draw_kisangani_mosque(c, x, base):
    """Kisangani Central Mosque: the grande mosquee of boyoma — broad white
    prayer hall, large green dome over the mihrab axis, twin square
    minarets with green pyramid caps."""
    white = rgb(236, 234, 226)
    dark = rgb(170, 168, 160)
    green = rgb(74, 132, 96)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, white)
    for ax in range(x0 + 3, x0 + width - 3, 3):
        c.fill_rect(ax, base - 3, ax + 1, base - 1, INK)
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    c.fill_ellipse(x, base - 5, 4, 3, green)
    c.line(x, base - 8, x, base - 10, GOLD)
    for mx in (x0, x0 + width - 2):
        c.fill_rect(mx, base - 8, mx + 1, base, white)
        c.fill_poly([(mx - 1, base - 8), (mx, base - 11), (mx + 2, base - 8)], green)
        c.set(mx + 1, base - 11, GOLD)


def draw_tshopo_bridge(c, x, base):
    """Tshopo River Bridge: the congo tributary crossing — beam deck on
    piers over the rapids' reach."""
    concrete = rgb(206, 204, 198)
    dark = rgb(162, 160, 154)
    water = rgb(96, 132, 164)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0, base - 1, x0 + width, base, water)
    c.fill_rect(x0, base - 5, x0 + width, base - 3, concrete)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    for px in range(x0 + 3, x0 + width - 2, 6):
        c.fill_rect(px, base - 3, px + 1, base - 1, concrete)
    for rx in range(x0, x0 + width, 4):
        c.set(rx, base - 6, dark)


def draw_kisangani_stadium(c, x, base):
    """Stade Lumumba: kisangani's river-city ground — weathered concrete
    terraces, small central covered tribune, the tall light pylons rising
    over the congo canopy."""
    concrete = rgb(190, 186, 178)
    dark = rgb(140, 138, 132)
    green = rgb(90, 148, 88)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 3, x0 + width - 2, base, concrete)
    for bx in range(x0 + 3, x0 + width - 3, 4):
        c.line(bx, base - 3, bx, base, dark)
    c.fill_rect(x - 6, base - 2, x + 6, base, green)
    c.fill_rect(x - 3, base - 6, x + 3, base - 4, concrete)
    c.fill_poly([(x - 4, base - 6), (x, base - 8), (x + 4, base - 6)], rgb(170, 120, 84))
    c.line(x - 4, base - 6, x, base - 8, dark)
    for fx in (x - 10, x + 10):
        c.line(fx, base - 3, fx, base - 11, dark)
        c.fill_rect(fx - 1, base - 12, fx + 1, base - 11, rgb(226, 226, 220))


def draw_wagenia(c, x, base):
    """Wagenia Falls: the fishermen's wooden scaffolds — timber frames
    lashed into the rapids, conical traps hanging beneath, a centuries-
    old fishing architecture unique to the congo."""
    timber = rgb(126, 96, 64)
    dark = rgb(96, 72, 48)
    water = rgb(96, 132, 164)
    foam = rgb(200, 214, 224)
    # the rapids — foam-streaked water
    c.fill_rect(x - 10, base - 1, x + 10, base, water)
    c.line(x - 9, base - 1, x - 5, base - 1, foam)
    c.line(x + 2, base - 1, x + 7, base - 1, foam)
    # timber scaffolds — angled poles lashed into the current
    c.line(x - 6, base, x - 4, base - 7, timber)
    c.line(x - 2, base, x - 4, base - 7, timber)
    c.line(x - 5, base - 6, x - 2, base - 4, dark)
    c.line(x + 3, base, x + 5, base - 8, timber)
    c.line(x + 7, base, x + 5, base - 8, timber)
    c.line(x + 4, base - 7, x + 7, base - 5, dark)
    # horizontal platform poles
    c.line(x - 5, base - 7, x - 2, base - 7, timber)
    c.line(x + 4, base - 8, x + 7, base - 8, timber)
    # the hanging conical trap
    c.fill_poly([(x + 5, base - 8), (x + 4, base - 4), (x + 6, base - 4)], dark)


LANDMARKS = [
    ("kisangani-cathedral", draw_kisangani_cathedral, 20),
    ("kisangani-central-mosque", draw_kisangani_mosque, 56),
    ("tshopo-river-bridge", draw_tshopo_bridge, 94),
    ("kisangani-stadium", draw_kisangani_stadium, 130),
    ("wagenia-falls-monument", draw_wagenia, 162),
]
