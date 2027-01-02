"""Bespoke landmark portraits for Almaty — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "almaty"


def draw_zenkov(c, x, base):
    """Zenkov Cathedral — Ascension Cathedral: the all-timber orthodox
    cathedral of panfilov park, built entirely of wood without nails —
    five colorful onion domes of differing sizes, tallest wooden
    orthodox church on earth."""
    timber = rgb(210, 172, 118)
    dark = rgb(168, 132, 88)
    onion_green = rgb(96, 148, 100)
    onion_red = rgb(186, 96, 66)
    onion_blue = rgb(96, 130, 176)
    c.fill_rect(x - 8, base - 8, x + 8, base, timber)
    c.line(x - 8, base - 8, x + 8, base - 8, dark)
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 5, wx, base - 2, INK)
    c.fill_rect(x - 1, base - 11, x + 1, base - 8, timber)
    c.fill_ellipse(x, base - 12, 2, 2, onion_green)
    c.line(x, base - 14, x, base - 16, GOLD)
    for (tx, col) in ((x - 5, onion_red), (x + 5, onion_blue), (x - 7, onion_green), (x + 7, onion_red)):
        c.fill_rect(tx, base - 10, tx, base - 8, timber)
        c.fill_ellipse(tx, base - 11, 1, 1, col)
        c.line(tx, base - 12, tx, base - 13, GOLD)


def draw_kok_tobe(c, x, base):
    """Kok-Tobe TV Tower: the steel lattice needle on the green hill —
    tapering truss shaft, observation decks, antenna mast."""
    steel = rgb(150, 156, 164)
    dark = rgb(118, 124, 132)
    green = rgb(74, 122, 78)
    c.fill_ellipse(x, base - 1, 10, 2, green)
    c.fill_poly([(x - 3, base - 1), (x - 1, base - 16), (x + 1, base - 16), (x + 3, base - 1)], steel)
    for wy in range(base - 3, base - 15, -3):
        half = 3 - (base - wy) // 6
        c.line(x - half - 1, wy, x + half + 1, wy, dark)
        c.line(x - half - 1, wy, x + half + 1, wy - 2, dark)
    c.fill_rect(x - 3, base - 18, x + 3, base - 16, steel)
    c.line(x - 3, base - 18, x + 3, base - 18, dark)
    c.fill_rect(x - 2, base - 19, x + 2, base - 18, rgb(110, 146, 170))
    c.line(x, base - 19, x, base - 25, dark)
    c.line(x - 1, base - 22, x + 1, base - 22, dark)


def draw_almaty_mosque(c, x, base):
    """Central Mosque of Almaty: the white-and-gold grand mosque —
    huge gilded central dome, corner domelets, twin minarets."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    gold = rgb(206, 168, 88)
    c.fill_rect(x - 9, base - 6, x + 9, base, white)
    c.line(x - 9, base - 6, x + 9, base - 6, dark)
    c.fill_ellipse(x, base - 6, 4, 3, gold)
    c.line(x - 3, base - 8, x + 3, base - 8, rgb(168, 132, 66))
    c.line(x, base - 9, x, base - 12, GOLD)
    for dx in (x - 6, x + 6):
        c.fill_ellipse(dx, base - 6, 1, 1, gold)
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x - 11, x + 10):
        c.fill_rect(tx, base - 13, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
        c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], gold)


def draw_instruments_museum(c, x, base):
    """Kazakh Museum of Musical Instruments: the carved wooden hall —
    the ornate timber russian-colonial building, fretwork gables."""
    timber = rgb(172, 126, 82)
    dark = rgb(136, 96, 60)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, timber)
    c.fill_poly([(x - 3, base - 7), (x, base - 11), (x + 3, base - 7)], timber)
    c.line(x - 3, base - 7, x, base - 11, dark)
    c.line(x, base - 11, x, base - 13, dark)
    for fx in (x0, x0 + width):
        c.fill_poly([(fx - 1, base - 7), (fx, base - 9), (fx + 1, base - 7)], timber)
        c.line(fx, base - 9, fx, base - 10, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(70, 52, 34))


def draw_almaty_stadium(c, x, base):
    """Almaty Central Stadium: the soviet concrete bowl beneath the zailiyskiy
    alatau — steep cantilevered visor shell over the main stand, open ends,
    snow-peak backdrop."""
    concrete = rgb(196, 198, 200)
    dark = rgb(156, 158, 162)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # the great cantilevered visor — sloping shell over one side only
    c.fill_poly([(x0 + 4, base - 4), (x0 + width // 2 + 2, base - 9), (x0 + width - 2, base - 4)], rgb(218, 220, 222))
    c.line(x0 + 4, base - 4, x0 + width // 2 + 2, base - 9, dark)
    c.line(x0 + width // 2 + 2, base - 9, x0 + width - 2, base - 4, dark)
    # exposed concrete pylons under the shell
    for px in range(x0 + 6, x0 + width - 2, 5):
        c.line(px, base - 4, px + 1, base - 6, dark)

LANDMARKS = [
    ("zenkov-cathedral", draw_zenkov, 20),
    ("kok-tobe-tv-tower", draw_kok_tobe, 56),
    ("central-mosque-almaty", draw_almaty_mosque, 94),
    ("kazakh-museum-of-musical-instruments", draw_instruments_museum, 130),
    ("almaty-central-stadium", draw_almaty_stadium, 162),
]
