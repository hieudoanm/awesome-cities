"""Bespoke landmark portraits for Kingstown — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, rgb


CITY_ID = "kingstown"


def draw_st_georges_kingstown(c, x, base):
    """St. George's Cathedral, Kingstown: the georgian gothic cathedral —
    pale stone, slender crenellated tower with tall octagonal spire."""
    stone = rgb(206, 198, 184)
    dark = rgb(160, 152, 138)
    width = 20
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 5, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    for wx in range(x0 + 7, x0 + width - 2, 4):
        c.line(wx, base - 6, wx, base - 2, INK)
        c.set(wx, base - 7, INK)
    # tower + tall octagonal spire — the kingstown skyline mark
    tx = x0
    c.fill_rect(tx, base - 13, tx + 5, base, stone)
    c.line(tx + 4, base - 13, tx + 4, base, dark)
    c.fill_rect(tx + 1, base - 11, tx + 3, base - 8, INK)
    for bx in range(tx, tx + 6, 2):
        c.line(bx, base - 13, bx, base - 15, stone)
    # spire
    for i in range(7):
        span = max(0, 1 - i // 4)
        y = base - 16 - i
        c.line(tx + 2 - span, y, tx + 2 + span, y, rgb(106, 116, 126))
    c.line(tx + 2, base - 23, tx + 2, base - 24, INK)

def draw_cathedral_assumption_vc(c, x, base):
    """Cathedral of the Assumption, Kingstown: the dark volcanic-stone
    romanesque-moorish hybrid — twin crenellated towers, striped arch voussoirs."""
    stone = rgb(108, 104, 100)
    dark = rgb(78, 74, 70)
    white = rgb(226, 222, 214)
    width = 22
    x0 = x - width // 2
    # dark nave mass
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    # striped moorish arch portal — alternating light voussoirs
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 2, base - 5, white)
    c.set(x - 1, base - 6, stone)
    c.set(x, base - 5, white)
    c.set(x + 1, base - 6, stone)
    c.set(x + 2, base - 5, white)
    # central gable
    for i in range(3):
        span = 3 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, stone)
    # twin crenellated towers — fortress-dark
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 14, tx + 5, base, stone)
        c.line(tx + 4, base - 14, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 12, tx + 3, base - 9, INK)
        for bx in range(tx, tx + 6, 2):
            c.line(bx, base - 14, bx, base - 16, white)

def draw_kingstown_market_vc(c, x, base):
    """Kingstown Market building: the arched colonial market house — ground
    floor arcade open to the street, upper jalousied timber tier."""
    stone = rgb(188, 176, 156)
    timber = rgb(150, 110, 70)
    width = 20
    x0 = x - width // 2
    # stone arcade ground floor — open arches
    c.fill_rect(x0, base - 4, x0 + width, base, stone)
    for ax in range(x0 + 1, x0 + width - 2, 4):
        c.fill_rect(ax, base - 3, ax + 2, base, INK)
        c.set(ax + 1, base - 3, stone)
    # produce color hints in the arcades
    c.set(x0 + 2, base, rgb(240, 190, 60))
    c.set(x0 + 9, base, rgb(190, 80, 60))
    c.set(x0 + 14, base, rgb(90, 150, 80))
    # timber upper tier with jalousies
    c.fill_rect(x0, base - 8, x0 + width, base - 4, timber)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base - 4, rgb(110, 80, 48))
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 5, INK)
    # gabled roof
    for i in range(3):
        span = width // 2 + 1 - i * 3
        y = base - 9 - i
        c.line(x - span, y, x + span, y, rgb(118, 86, 54))

def draw_methodist_kingstown(c, x, base):
    """Kingstown Methodist Church: the red brick georgian chapel — white
    quoined corners, round-arched windows, small white belfry."""
    brick = rgb(164, 88, 64)
    white = rgb(242, 240, 234)
    dark = rgb(126, 62, 44)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 9, x0 + width, base, brick)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # white quoined corners — alternating blocks
    for wy in range(base - 8, base, 2):
        c.set(x0, wy, white)
        c.set(x0 + width - 1, wy, white)
    # round arched windows with white trim
    for wx in range(x0 + 2, x0 + width - 2, 5):
        c.fill_rect(wx, base - 7, wx + 2, base - 3, INK)
        c.set(wx + 1, base - 7, white)
        c.fill_rect(wx, base - 2, wx + 2, base - 1, INK)
    # gable + small white belfry
    for i in range(3):
        span = width // 2 - i * 2
        y = base - 10 - i
        c.line(x - span, y, x + span, y, brick)
    c.fill_rect(x - 1, base - 14, x + 1, base - 12, white)
    c.fill_rect(x, base - 13, x, base - 12, INK)
    c.line(x, base - 15, x, base - 16, INK)

def draw_botanic_gatehouse_vc(c, x, base):
    """Botanic Gardens gatehouse: the white stone entry lodge to the oldest
    botanical gardens in the western hemisphere — arch + flanking wall."""
    white = rgb(238, 236, 230)
    dark = rgb(198, 196, 190)
    green = rgb(88, 132, 84)
    width = 18
    x0 = x - width // 2
    # flanking walls with greenery spilling over
    c.fill_rect(x0, base - 5, x0 + 5, base, white)
    c.fill_rect(x0 + width - 5, base - 5, x0 + width, base, white)
    c.line(x0, base - 5, x0 + 5, base - 5, dark)
    c.line(x0 + width - 5, base - 5, x0 + width, base - 5, dark)
    for gx in range(x0, x0 + 5, 2):
        c.set(gx, base - 6, green)
    for gx in range(x0 + width - 5, x0 + width, 2):
        c.set(gx, base - 6, green)
    # central entry arch lodge
    c.fill_rect(x0 + 5, base - 7, x0 + width - 5, base, white)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.set(x, base - 5, white)
    # pediment cap
    for i in range(2):
        span = 4 - i * 2
        y = base - 8 - i
        c.line(x - span, y, x + span, y, white)
    # tropical foliage hints behind the walls
    c.set(x0 - 1, base - 7, green)
    c.set(x0 + width, base - 8, rgb(70, 116, 66))
    c.set(x0 + width + 1, base - 6, green)

LANDMARKS = [
    ("st-george-s-cathedral-kingstown", draw_st_georges_kingstown, 20),
    ("cathedral-of-the-assumption-kingstown", draw_cathedral_assumption_vc, 56),
    ("kingstown-market-building", draw_kingstown_market_vc, 92),
    ("kingstown-methodist-church", draw_methodist_kingstown, 128),
    ("botanic-gardens-gatehouse-kingstown", draw_botanic_gatehouse_vc, 160),
]
