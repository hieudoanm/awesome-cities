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
    """Kisangani Central Mosque: the green-domed central mosque — white
    prayer hall, pencil minaret."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 7, base - 5, x + 7, base, white)
    c.line(x - 7, base - 5, x + 7, base - 5, dark)
    paint_dome(c, x, base - 5, 3, green)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    tx = x + 9
    c.fill_rect(tx, base - 11, tx + 1, base, white)
    c.fill_rect(tx - 1, base - 8, tx + 2, base - 7, dark)
    c.fill_poly([(tx - 1, base - 11), (tx, base - 14), (tx + 2, base - 11)], green)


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
    """Kisangani Stadium: the riverside bowl — continuous ring, simple
    cantilevered main-stand roof."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 6, base - 9, x + 6, base - 8, concrete)
    c.line(x - 6, base - 9, x + 6, base - 9, dark)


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
