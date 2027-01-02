"""Bespoke landmark portraits for Niamey — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "niamey"


def draw_niamey_grand_mosque(c, x, base):
    """Grand Mosque of Niamey: the vast white mosque — broad dome, twin
    towering minarets, endless arch colonnade along the front."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    # long colonnade
    c.fill_rect(x - 11, base - 5, x + 11, base, white)
    for ax in range(x - 10, x + 10, 2):
        c.fill_rect(ax, base - 3, ax, base, rgb(84, 72, 58))
    # broad central dome
    paint_dome(c, x, base - 5, 4, white, dark)
    c.line(x, base - 9, x, base - 11, GOLD)
    # twin towering minarets — tall square shafts
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 17, tx + 2, base - 5, white)
        c.line(tx, base - 17, tx, base - 5, dark)
        c.fill_rect(tx - 1, base - 19, tx + 3, base - 17, white)
        c.fill_poly([(tx - 1, base - 19), (tx + 1, base - 22), (tx + 3, base - 19)], rgb(100, 104, 112))
        c.line(tx + 1, base - 22, tx + 1, base - 24, GOLD)


def draw_perpetual_help(c, x, base):
    """Cathedral of Our Lady of Perpetual Help: the ochre mission church —
    gabled nave, single square tower with cross."""
    ochre = rgb(204, 164, 108)
    dark = rgb(162, 126, 78)
    slate = rgb(98, 102, 110)
    # nave
    c.fill_rect(x - 8, base - 7, x + 5, base, ochre)
    c.fill_poly([(x - 8, base - 7), (x - 1, base - 12), (x + 5, base - 7)], slate)
    for wx in range(x - 6, x + 4, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # single square tower
    tx = x + 8
    c.fill_rect(tx - 2, base - 12, tx + 2, base, ochre)
    c.line(tx - 2, base - 12, tx - 2, base, dark)
    c.line(tx + 2, base - 12, tx + 2, base, dark)
    c.fill_rect(tx - 1, base - 9, tx + 1, base - 7, INK)
    c.fill_poly([(tx - 3, base - 12), (tx, base - 15), (tx + 3, base - 12)], slate)
    c.line(tx, base - 15, tx, base - 17, GOLD)


def draw_niger_museum(c, x, base):
    """National Museum of Niger: the zoo-museum complex — low pavilions
    with wide overhanging roofs in the sahel manner."""
    white = rgb(230, 224, 210)
    dark = rgb(186, 178, 164)
    terra = rgb(170, 100, 70)
    width = 20
    x0 = x - width // 2
    # main pavilion
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, white)
    # wide overhanging hipped roof
    c.fill_poly([(x0, base - 5), (x0 + 3, base - 9), (x0 + width - 3, base - 9), (x0 + width, base - 5)], terra)
    c.line(x0, base - 5, x0 + 3, base - 9, dark)
    c.line(x0 + width, base - 5, x0 + width - 3, base - 9, dark)
    # openings
    for wx in range(x0 + 4, x0 + width - 3, 4):
        c.fill_rect(wx, base - 3, wx + 1, base, rgb(78, 64, 50))


def draw_seyni_kountche(c, x, base):
    """Stade Général Seyni Kountché: Niamey's 1989 Chinese-built national bowl —
    big functional concrete oval, tall lights and Niger-orange/green seat bands."""
    concrete = rgb(190, 184, 170)
    dark = rgb(126, 122, 112)
    orange = rgb(196, 106, 44)
    green = rgb(66, 132, 78)
    grass = rgb(62, 126, 70)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, dark)
    c.fill_ellipse(x - 4, base - 4, 5, 2, orange)
    c.fill_ellipse(x + 4, base - 4, 5, 2, green)
    c.fill_ellipse(x, base - 4, 6, 1, grass)
    c.fill_rect(x - 7, base - 10, x + 7, base - 8, concrete)
    c.line(x - 7, base - 10, x + 7, base - 10, dark)
    for px in (x - 15, x + 15):
        c.line(px, base, px, base - 13, dark)
        c.fill_rect(px - 2, base - 14, px + 2, base - 12, rgb(226, 224, 202))


def draw_kennedy_bridge(c, x, base):
    """Kennedy Bridge, Niamey: the Niger crossing — steel truss spans on
    concrete piers over the wide river."""
    steel = rgb(146, 100, 70)
    dark = rgb(112, 76, 52)
    concrete = rgb(196, 194, 188)
    width = 32
    x0 = x - width // 2
    # deck
    c.fill_rect(x0, base - 4, x0 + width, base - 2, concrete)
    # truss — zigzag lattice above the deck
    for i in range(8):
        dx = x0 + i * 4
        c.line(dx, base - 4, dx + 2, base - 8, steel)
        c.line(dx + 2, base - 8, dx + 4, base - 4, steel)
    c.line(x0, base - 8, x0 + width, base - 8, dark)
    # concrete piers
    for px in range(x0 + 4, x0 + width, 8):
        c.fill_rect(px, base - 2, px + 1, base, concrete)


LANDMARKS = [
    ("grand-mosque-of-niamey", draw_niamey_grand_mosque, 20),
    ("cathedral-of-our-lady-of-perpetual-help-niamey", draw_perpetual_help, 56),
    ("national-museum-of-niger", draw_niger_museum, 94),
    ("stade-general-seyni-kountche", draw_seyni_kountche, 130),
    ("kennedy-bridge-niamey", draw_kennedy_bridge, 162),
]
