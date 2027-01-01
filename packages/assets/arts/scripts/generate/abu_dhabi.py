"""Bespoke landmark portraits for Abu Dhabi — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "abu-dhabi"


def draw_sheikh_zayed_mosque(c, x, base):
    """Sheikh Zayed Grand Mosque: the white-marble wonder — eighty-two
    domes cascading across a vast field, four minarets at the corners,
    floral marble inlay — the grandest mosque of the emirates."""
    white = rgb(248, 246, 240)
    dark = rgb(200, 198, 192)
    width = 24
    x0 = x - width // 2
    # the vast white field of the prayer hall
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # the field of domes — rows of white onion-caps cascading
    for dx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_ellipse(dx, base - 6, 1, 1, white)
        c.line(dx, base - 7, dx, base - 8, GOLD)
    # the great central dome — broad white ribbed cap
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, white)
    c.fill_ellipse(x, base - 8, 4, 3, white)
    c.line(x - 3, base - 8, x - 3, base - 9, dark)
    c.line(x + 3, base - 8, x + 3, base - 9, dark)
    c.line(x, base - 11, x, base - 13, GOLD)
    # corner minarets — four slender white pencils
    for tx in (x0 - 2, x0, x0 + width - 1, x0 + width + 1):
        c.fill_rect(tx, base - 15, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 11, tx + 2, base - 10, dark)
        c.fill_rect(tx - 1, base - 7, tx + 2, base - 6, dark)
        c.fill_ellipse(tx, base - 15, 1, 1, white)
        c.line(tx, base - 16, tx, base - 18, GOLD)


def draw_emirates_palace(c, x, base):
    """Emirates Palace: the opulent palace hotel — the great central
    golden dome flanked by tiers of smaller domes, wings sweeping
    to each side."""
    sand = rgb(232, 208, 168)
    dark = rgb(186, 164, 128)
    width = 24
    x0 = x - width // 2
    # the sweeping wings
    c.fill_rect(x0, base - 5, x0 + width, base, sand)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # smaller domes stepping up toward the center
    c.fill_ellipse(x - 7, base - 5, 2, 1, rgb(206, 178, 132))
    c.fill_ellipse(x + 7, base - 5, 2, 1, rgb(206, 178, 132))
    c.fill_rect(x - 3, base - 7, x + 3, base - 5, sand)
    c.fill_ellipse(x - 3, base - 7, 1, 1, rgb(206, 178, 132))
    c.fill_ellipse(x + 3, base - 7, 1, 1, rgb(206, 178, 132))
    # the great golden central dome
    c.fill_rect(x - 2, base - 9, x + 2, base - 7, sand)
    c.fill_ellipse(x, base - 9, 3, 2, GOLD)
    c.line(x, base - 11, x, base - 13, GOLD)


def draw_etihad_towers(c, x, base):
    """Etihad Towers: the five glass towers of the corniche — curved
    blue-glass slabs stepping in height, the tallest crowned with an
    observation rim."""
    glass = rgb(110, 152, 182)
    dark = rgb(84, 120, 148)
    widths_heights = [(-10, 13), (-5, 15), (0, 18), (5, 14), (10, 11)]
    for off, h in widths_heights:
        tx = x + off - 1
        # curved glass slab — tapering top
        c.fill_rect(tx, base - h, tx + 2, base, glass)
        c.line(tx, base - h, tx, base, dark)
        c.line(tx + 2, base - h, tx + 2, base, dark)
        c.fill_poly([(tx, base - h), (tx + 1, base - h - 2), (tx + 2, base - h)], glass)
        # horizontal glass floor lines
        for ly in range(base - h + 2, base - 1, 3):
            c.line(tx, ly, tx + 2, ly, dark)


def draw_qasr_al_hosn(c, x, base):
    """Qasr Al Hosn: the white fort of abu dhabi's founding — coral-stone
    walls, the round watchtower, the square inner keep — the emirate's
    birthplace."""
    white = rgb(238, 234, 222)
    dark = rgb(192, 188, 176)
    # outer ramparts — low white walls
    c.fill_rect(x - 8, base - 4, x + 8, base, white)
    c.line(x - 8, base - 4, x + 8, base - 4, dark)
    for cx in range(x - 7, x + 8, 2):
        c.set(cx, base - 5, white)
    # the round watchtower — the original coral-stone tower
    tx = x - 7
    c.fill_rect(tx, base - 10, tx + 3, base, white)
    c.fill_ellipse(tx + 1, base - 10, 2, 1, white)
    c.line(tx, base - 10, tx, base, dark)
    c.line(tx + 3, base - 10, tx + 3, base, dark)
    for cx in range(tx, tx + 4, 2):
        c.set(cx, base - 12, white)
    # the square inner keep
    c.fill_rect(x + 1, base - 7, x + 6, base, white)
    c.line(x + 1, base - 7, x + 6, base - 7, dark)
    for cx in range(x + 2, x + 6, 2):
        c.set(cx, base - 8, white)
    # gate void
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def draw_zayed_stadium(c, x, base):
    """Zayed Sports City Stadium: the national bowl — continuous ring,
    sweeping cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


LANDMARKS = [
    ("sheikh-zayed-grand-mosque", draw_sheikh_zayed_mosque, 20),
    ("emirates-palace", draw_emirates_palace, 56),
    ("etihad-towers", draw_etihad_towers, 94),
    ("qasr-al-hosn-fort", draw_qasr_al_hosn, 130),
    ("zayed-sports-city-stadium", draw_zayed_stadium, 162),
]
