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
    """Mosul Museum: the assyrian treasure house — modernist mass,
    deep shadowed entrance, canopy slab."""
    cream = rgb(228, 220, 200)
    dark = rgb(184, 176, 156)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    c.fill_rect(x0 - 1, base - 6, x0 + width + 1, base - 5, cream)
    c.line(x0 - 1, base - 6, x0 + width + 1, base - 6, dark)


def draw_mosul_stadium_new(c, x, base):
    """Mosul Stadium: the nineveh bowl — continuous ring, sweeping
    white cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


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
