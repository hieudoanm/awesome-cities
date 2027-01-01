"""Bespoke landmark portraits for Adelaide — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "adelaide"


def draw_adelaide_oval(c, x, base):
    """Adelaide Oval: the reborn oval — white sweeping shell roofs over
    the stands, the heritage scoreboard hill end."""
    white = rgb(230, 232, 234)
    dark = rgb(184, 188, 194)
    width = 32
    x0 = x - width // 2
    # the two great shell roofs — sweeping arcs like wings
    c.fill_poly([(x0, base - 8), (x0 + 8, base - 11), (x - 1, base - 10), (x - 1, base - 8)], white)
    c.fill_poly([(x + 1, base - 8), (x + 1, base - 10), (x0 + width - 8, base - 11), (x0 + width, base - 8)], white)
    c.line(x0, base - 8, x0 + 8, base - 11, dark)
    c.line(x0 + width, base - 8, x0 + width - 8, base - 11, dark)
    # stands below
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base, rgb(120, 126, 136))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # heritage scoreboard at the hill end — small dark box
    c.fill_rect(x - 3, base - 13, x + 3, base - 11, rgb(60, 66, 74))
    c.fill_rect(x - 4, base - 11, x + 4, base - 10, rgb(90, 96, 104))


def draw_st_peters_adelaide(c, x, base):
    """St Peter's Cathedral, Adelaide: the French-gothic front — twin
    soaring spires over the twin towers, deep rose window between."""
    stone = rgb(214, 192, 156)
    dark = rgb(174, 154, 122)
    slate = rgb(98, 102, 110)
    # twin towers with tall broach spires
    for tx in (x - 9, x + 3):
        c.fill_rect(tx, base - 14, tx + 5, base, stone)
        c.line(tx, base - 14, tx, base, dark)
        c.line(tx + 5, base - 14, tx + 5, base, dark)
        c.fill_poly([(tx - 1, base - 14), (tx + 2, base - 27), (tx + 6, base - 14)], slate)
        c.line(tx - 1, base - 14, tx + 2, base - 27, dark)
        # lucarnes
        c.set(tx + 1, base - 18, INK)
        c.set(tx + 3, base - 16, INK)
    # west front between the towers — rose window
    c.fill_rect(x - 4, base - 10, x + 3, base, stone)
    c.fill_poly([(x - 4, base - 10), (x, base - 14), (x + 3, base - 10)], slate)
    c.fill_circle(x, base - 6, 2, rgb(100, 130, 168))
    c.line(x - 1, base - 6, x + 1, base - 6, INK)
    c.line(x, base - 7, x, base - 5, INK)
    # nave behind
    c.fill_rect(x - 4, base - 8, x + 12, base, stone)
    c.fill_poly([(x - 4, base - 8), (x + 4, base - 12), (x + 12, base - 8)], slate)


def draw_adelaide_town_hall(c, x, base):
    """Adelaide Town Hall: the Italianate Victorian — rendered facade,
    Corinthian pilasters and the landmark clock tower with its mansard
    cap."""
    cream = rgb(226, 212, 182)
    dark = rgb(186, 172, 144)
    slate = rgb(96, 100, 108)
    # main facade — pilastered piano nobile
    c.fill_rect(x - 8, base - 9, x + 4, base, cream)
    for px in range(x - 6, x + 4, 2):
        c.line(px, base - 7, px, base - 1, dark)
    c.line(x - 8, base - 9, x + 4, base - 9, dark)
    # clock tower — tall, with mansard cupola
    tx = x + 7
    c.fill_rect(tx - 2, base - 16, tx + 2, base, cream)
    c.line(tx - 2, base - 16, tx - 2, base, dark)
    c.line(tx + 2, base - 16, tx + 2, base, dark)
    c.fill_circle(tx, base - 11, 1, rgb(248, 244, 232))
    c.set(tx, base - 11, INK)
    c.fill_poly([(tx - 3, base - 16), (tx, base - 21), (tx + 3, base - 16)], slate)
    c.set(tx, base - 22, GOLD)


def draw_art_gallery_sa(c, x, base):
    """Art Gallery of South Australia: the neoclassical temple — pedimented
    portico on the colonnaded Elder wing, sandstone warmth."""
    stone = rgb(212, 190, 152)
    dark = rgb(172, 152, 118)
    width = 22
    x0 = x - width // 2
    # stylobate steps
    c.fill_rect(x0 - 1, base - 1, x0 + width + 1, base, stone)
    # colonnade across the full width
    c.fill_rect(x0, base - 9, x0 + width, base - 1, stone)
    for cx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(cx, base - 7, cx + 1, base - 2, rgb(74, 64, 52))
    # entablature + pediment
    c.fill_rect(x0 - 1, base - 11, x0 + width + 1, base - 9, stone)
    c.fill_poly([(x0 - 1, base - 11), (x, base - 16), (x0 + width + 1, base - 11)], stone)
    c.line(x0 - 1, base - 11, x, base - 16, dark)
    c.line(x, base - 16, x0 + width + 1, base - 11, dark)


def draw_sa_museum(c, x, base):
    """South Australian Museum: the Victorian museum block — sandstone
    facade with arcaded upper gallery and the central gabled entry."""
    stone = rgb(204, 180, 140)
    dark = rgb(164, 142, 106)
    slate = rgb(100, 104, 112)
    width = 24
    x0 = x - width // 2
    # main block — arcaded upper level
    c.fill_rect(x0, base - 10, x0 + width, base, stone)
    for ax in range(x0 + 1, x0 + width - 2, 4):
        c.fill_rect(ax, base - 8, ax + 2, base - 5, rgb(70, 60, 48))
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # ground floor doors
    for dx in range(x0 + 2, x0 + width - 2, 5):
        c.fill_rect(dx, base - 3, dx + 1, base, rgb(70, 60, 48))
    # central gabled entry projection
    c.fill_rect(x - 3, base - 12, x + 3, base - 10, stone)
    c.fill_poly([(x - 3, base - 12), (x, base - 15), (x + 3, base - 12)], slate)
    c.line(x0, base - 10, x0 + width, base - 10, dark)


LANDMARKS = [
    ("adelaide-oval", draw_adelaide_oval, 20),
    ("st-peter-s-cathedral-adelaide", draw_st_peters_adelaide, 56),
    ("adelaide-town-hall", draw_adelaide_town_hall, 94),
    ("art-gallery-of-south-australia", draw_art_gallery_sa, 130),
    ("south-australian-museum", draw_sa_museum, 162),
]
