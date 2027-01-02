"""Bespoke landmark portraits for Al-Mawsil al-Jadidah — one file per
city so parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "al-mawsil-al-jadidah"


def draw_mosul_grand_mosque(c, x, base):
    """Mosul Grand Mosque: the new city's congregational mosque —
    broad domed hall, twin pencil minarets."""
    cream = rgb(238, 232, 216)
    dark = rgb(192, 186, 172)
    lead = rgb(110, 116, 124)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    c.fill_ellipse(x - 4, base - 6, 2, 2, lead)
    c.fill_ellipse(x + 4, base - 6, 2, 2, lead)
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, cream)
    c.fill_ellipse(x, base - 8, 3, 2, lead)
    c.line(x, base - 10, x, base - 12, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 13, tx + 1, base, cream)
        c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
        c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], lead)


def draw_mosul_museum_new(c, x, base):
    """Mosul Museum: mohamed makiya's modernist masterwork — the long
    horizontal hall of 1974, pointed islamic arch screen on the entrance
    facade, deep shadow reveals."""
    stone = rgb(214, 202, 180)
    dark = rgb(160, 148, 128)
    width = 20
    x0 = x - width // 2
    # long horizontal modernist slab
    c.fill_rect(x0, base - 5, x0 + width, base, stone)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # makiya's pointed-arch screen across the facade
    for ax in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(ax, base - 4, ax + 1, base - 2, INK)
        c.set(ax, base - 5, INK)
        c.set(ax + 1, base - 5, INK)
    # deep entrance portal — taller pointed arch
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.fill_poly([(x - 2, base - 5), (x, base - 7), (x + 2, base - 5)], INK)
    # roofline parapet band
    c.line(x0, base - 6, x0 + width, base - 6, stone)
    c.line(x0, base - 6, x0 + width, base - 6, dark)


def draw_mosul_stadium_new(c, x, base):
    """Mosul Stadium: the tigris-side olympic bowl — bare concrete ring of
    open tiers, simple cantilever cover on the west stand, tall lattice
    floodlight masts."""
    concrete = rgb(196, 192, 184)
    dark = rgb(146, 144, 138)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    for bx in range(x0 + 3, x0 + width - 3, 4):
        c.line(bx, base - 4, bx, base, dark)
    c.fill_rect(x - 6, base - 3, x + 6, base - 1, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # simple flat cantilever cover — west stand only
    c.fill_rect(x - 5, base - 8, x + 5, base - 7, concrete)
    c.line(x - 5, base - 8, x + 5, base - 8, dark)
    c.line(x - 5, base - 7, x - 5, base - 4, dark)
    c.line(x + 5, base - 7, x + 5, base - 4, dark)
    # lattice floodlight masts — crossed steel texture
    for fx in (x - 12, x + 12):
        c.line(fx, base - 4, fx, base - 12, dark)
        c.line(fx - 1, base - 6, fx + 1, base - 9, dark)
        c.fill_rect(fx - 1, base - 13, fx + 1, base - 12, rgb(226, 226, 220))


def draw_old_city_wall(c, x, base):
    """Mosul Old City Wall: the surviving rampart fragment — stone
    curtain with drum tower, the river-side watch of nineveh's heirs."""
    stone = rgb(204, 190, 162)
    dark = rgb(164, 150, 124)
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, stone)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    for cx in range(x0 + 1, x0 + width, 2):
        c.set(cx, base - 6, stone)
    # drum tower
    tx = x0 + width - 3
    c.fill_rect(tx, base - 8, tx + 2, base, stone)
    c.fill_ellipse(tx + 1, base - 8, 1, 1, stone)
    c.line(tx, base - 8, tx, base, dark)
    for cx in range(tx, tx + 3, 2):
        c.set(cx, base - 9, stone)
    c.fill_rect(x0 + 2, base - 3, x0 + 3, base - 1, INK)


def draw_mosul_church(c, x, base):
    """Mosul Church — the syriac stone church of the old city: the
    ancient nave, detached belfry with dome cap, arched east windows."""
    stone = rgb(214, 198, 168)
    dark = rgb(172, 158, 130)
    # the ancient nave
    c.fill_rect(x - 6, base - 5, x + 2, base, stone)
    c.line(x - 6, base - 5, x + 2, base - 5, dark)
    # gabled roof
    c.fill_poly([(x - 6, base - 5), (x - 2, base - 7), (x + 2, base - 5)], rgb(150, 92, 62))
    # arched east windows
    for wx in (x - 4, x - 1):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # detached belfry — dome-capped tower
    tx = x + 4
    c.fill_rect(tx, base - 9, tx + 2, base, stone)
    c.line(tx, base - 9, tx, base, dark)
    c.fill_rect(tx - 1, base - 7, tx + 3, base - 6, dark)
    c.fill_ellipse(tx + 1, base - 9, 1, 1, rgb(100, 104, 112))
    c.line(tx + 1, base - 10, tx + 1, base - 12, GOLD)


LANDMARKS = [
    ("mosul-grand-mosque", draw_mosul_grand_mosque, 20),
    ("mosul-museum", draw_mosul_museum_new, 56),
    ("mosul-stadium", draw_mosul_stadium_new, 94),
    ("mosul-old-city-wall", draw_old_city_wall, 130),
    ("mosul-church", draw_mosul_church, 162),
]
