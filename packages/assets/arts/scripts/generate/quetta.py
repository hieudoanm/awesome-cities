"""Bespoke landmark portraits for Quetta — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "quetta"


def draw_quetta_fort(c, x, base):
    """Quetta Fort — the Miri: the mud-brick stronghold on its mound
    above the bolan gateway, the british garrison's frontier anchor."""
    mud = rgb(198, 162, 114)
    dark = rgb(160, 126, 86)
    c.fill_poly([(x - 10, base), (x - 5, base - 3), (x + 4, base - 3), (x + 9, base)], rgb(172, 154, 124))
    c.fill_rect(x - 7, base - 6, x + 6, base - 3, mud)
    c.line(x - 7, base - 6, x + 6, base - 6, dark)
    for cx in range(x - 6, x + 6, 2):
        c.set(cx, base - 7, mud)
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 9, tx + 2, base - 3, mud)
        c.line(tx, base - 9, tx, base - 3, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 10, mud)


def draw_quetta_museum(c, x, base):
    """Quetta Museum: the frontier heritage hall — stone mass, arched
    entry, hipped roof."""
    stone = rgb(216, 200, 172)
    dark = rgb(174, 160, 134)
    terra = rgb(168, 98, 66)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, stone)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    c.fill_poly([(x0 - 1, base - 5), (x0 + 3, base - 8), (x0 + width - 3, base - 8), (x0 + width + 1, base - 5)], terra)


def draw_jinnah_clock(c, x, base):
    """Jinnah Road clock tower: a colonial bazaar timepiece — broad arched
    stone base, octagonal shaft, white clock face and little domed cupola."""
    stone = rgb(214, 192, 154)
    dark = rgb(160, 138, 104)
    white = rgb(238, 234, 218)
    # broad base with arched opening
    c.fill_rect(x - 3, base - 4, x + 3, base, stone)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.set(x - 1, base - 4, INK)
    c.set(x + 1, base - 4, INK)
    # tapering/octagonal upper shaft
    c.fill_poly([(x - 2, base - 4), (x - 1, base - 11), (x + 1, base - 11), (x + 2, base - 4)], stone)
    c.line(x - 1, base - 8, x + 1, base - 8, dark)
    c.fill_circle(x, base - 10, 1, white)
    c.set(x, base - 10, INK)
    # domed cupola rather than a plain pyramid
    c.fill_ellipse(x, base - 11, 2, 2, rgb(92, 116, 116))
    c.line(x, base - 13, x, base - 15, GOLD)


def draw_bugti_stadium(c, x, base):
    """Bugti Stadium: Quetta's mountain-ringed cricket ground — low sandstone
    terraces, white pavilion roof, stark floodlights."""
    sand = rgb(204, 186, 150)
    dark = rgb(150, 132, 100)
    width = 25
    x0 = x - width // 2
    # mountain silhouettes behind the compact ground
    c.fill_poly([(x0 - 1, base - 5), (x - 6, base - 10), (x - 1, base - 5)], rgb(132, 126, 112))
    c.fill_poly([(x - 1, base - 5), (x + 6, base - 11), (x0 + width + 1, base - 5)], rgb(148, 140, 124))
    c.fill_ellipse(x, base - 2, 12, 3, sand)
    c.fill_ellipse(x, base - 2, 8, 1, rgb(64, 128, 74))
    c.line(x0 + 1, base - 3, x0 + width - 1, base - 3, dark)
    # small white pavilion canopy
    c.fill_rect(x - 4, base - 7, x + 4, base - 6, rgb(232, 229, 218))
    c.line(x - 4, base - 7, x + 4, base - 7, dark)
    for fx in (x0 + 1, x0 + width - 1):
        c.line(fx, base, fx, base - 12, INK)
        c.fill_rect(fx - 1, base - 13, fx + 1, base - 12, rgb(236, 234, 224))


def draw_cantonment_church(c, x, base):
    """Quetta cantonment church: a stone Raj garrison church — grey gabled
    nave, lancets, squat castellated bell tower."""
    stone = rgb(184, 178, 164)
    dark = rgb(132, 126, 114)
    slate = rgb(88, 94, 102)
    c.fill_rect(x - 7, base - 5, x + 2, base, stone)
    c.fill_poly([(x - 7, base - 5), (x - 3, base - 9), (x + 2, base - 5)], slate)
    for wx in (x - 5, x - 2):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
        c.set(wx, base - 4, INK)
    # squat square tower with crenellated parapet
    tx = x + 4
    c.fill_rect(tx - 1, base - 8, tx + 2, base, stone)
    c.line(tx - 1, base - 8, tx - 1, base, dark)
    for mx in (tx - 1, tx, tx + 1, tx + 2):
        c.set(mx, base - 9, stone)
    c.fill_rect(tx, base - 5, tx + 1, base - 3, INK)
    c.line(tx, base - 9, tx, base - 11, GOLD)


LANDMARKS = [
    ("quetta-fort", draw_quetta_fort, 20),
    ("quetta-museum", draw_quetta_museum, 56),
    ("jinnah-road-clock-tower", draw_jinnah_clock, 94),
    ("bugti-stadium", draw_bugti_stadium, 130),
    ("quetta-cantonment-church", draw_cantonment_church, 162),
]
