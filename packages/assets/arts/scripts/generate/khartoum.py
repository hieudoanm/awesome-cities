"""Bespoke landmark portraits for Khartoum — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "khartoum"


def draw_republican_palace(c, x, base):
    """Republican Palace, Khartoum: the colonial riverfront palace —
    white arcaded wings, central pedimented block, the flag tower."""
    white = rgb(236, 232, 222)
    dark = rgb(190, 186, 176)
    slate = rgb(100, 104, 112)
    width = 24
    x0 = x - width // 2
    # arcaded wings
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    for ax in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(ax, base - 4, ax + 1, base - 1, rgb(78, 66, 52))
    # central pedimented block
    c.fill_rect(x - 4, base - 9, x + 4, base - 7, white)
    c.fill_poly([(x - 4, base - 9), (x, base - 12), (x + 4, base - 9)], slate)
    c.line(x - 4, base - 9, x, base - 12, dark)
    # flag tower over the entrance
    c.line(x, base - 12, x, base - 17, dark)
    c.fill_rect(x, base - 17, x + 3, base - 16, rgb(60, 90, 60))


def draw_khartoum_cathedral(c, x, base):
    """St Matthew's Cathedral, Khartoum: the red-brick gothic Catholic
    cathedral — twin spired western towers, rose window."""
    brick = rgb(158, 88, 62)
    dark = rgb(124, 66, 46)
    slate = rgb(92, 96, 104)
    # nave
    c.fill_rect(x - 7, base - 8, x + 7, base, brick)
    c.fill_poly([(x - 7, base - 8), (x, base - 13), (x + 7, base - 8)], slate)
    # lancets
    for wx in range(x - 5, x + 6, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # twin spired towers
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 12, tx + 3, base, brick)
        c.line(tx, base - 12, tx, base, dark)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 20), (tx + 4, base - 12)], slate)
        c.line(tx - 1, base - 12, tx + 1, base - 20, dark)
    # rose window
    c.fill_circle(x, base - 5, 1, rgb(100, 130, 168))


def draw_nilian_mosque(c, x, base):
    """Al-Nilian Mosque: the confluence mosque — white domes and twin
    slender minarets at the meeting of the two Niles."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    # prayer hall
    c.fill_rect(x - 7, base - 5, x + 5, base, white)
    for ax in range(x - 5, x + 4, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(84, 72, 58))
    # big white dome
    paint_dome(c, x - 1, base - 5, 3, white, dark)
    c.line(x - 1, base - 8, x - 1, base - 10, GOLD)
    # twin slender minarets
    for tx in (x - 9, x + 7):
        c.fill_rect(tx, base - 13, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], rgb(100, 104, 112))
        c.line(tx, base - 16, tx, base - 18, GOLD)


def draw_sudan_museum(c, x, base):
    """National Museum of Sudan: the colonial museum — long arcaded
    sandstone facade, flat roof, garden-fronted."""
    stone = rgb(212, 188, 146)
    dark = rgb(170, 148, 110)
    width = 22
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, stone)
    for ax in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(ax, base - 4, ax + 1, base - 1, rgb(82, 68, 52))
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # flat roof + clerestory
    c.fill_rect(x0 - 1, base - 8, x0 + width + 1, base - 7, stone)
    c.line(x0 - 1, base - 8, x0 + width + 1, base - 8, dark)
    # entrance porch
    c.fill_rect(x - 2, base - 3, x + 2, base, stone)
    c.fill_poly([(x - 2, base - 3), (x, base - 5), (x + 2, base - 3)], stone)


def draw_khartoum_stadium(c, x, base):
    """Khartoum Stadium: the national bowl — continuous ring, open
    concrete tiers, corner floodlight towers."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    for px in (x0 + 2, x0 + width - 3):
        c.line(px, base - 5, px, base - 12, dark)
        c.fill_rect(px - 1, base - 13, px + 1, base - 12, concrete)


LANDMARKS = [
    ("republican-palace-khartoum", draw_republican_palace, 20),
    ("khartoum-cathedral", draw_khartoum_cathedral, 56),
    ("nilian-mosque", draw_nilian_mosque, 94),
    ("national-museum-of-sudan", draw_sudan_museum, 130),
    ("khartoum-stadium", draw_khartoum_stadium, 162),
]
