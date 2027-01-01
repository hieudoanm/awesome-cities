"""Bespoke landmark portraits for Algiers — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "algiers"


def draw_maqam_echahid(c, x, base):
    """Maqam Echahid: the Martyr's Memorial — three vast concrete palm
    fronds curving together to meet 92m up, the eternal flame beneath."""
    concrete = rgb(212, 208, 200)
    dark = rgb(170, 166, 158)
    # three curving fronds — arcs leaning inward, meeting at the crown
    # left frond
    for t10 in range(21):
        t = t10 / 20.0
        fx = int(round(x - 8 + t * 7))
        fy = int(round(base - t * 24 + t * t * 3))
        c.set(fx, fy, concrete)
        c.set(fx - 1, fy, concrete)
        c.set(fx + 1, fy, concrete)
    # right frond — mirror
    for t10 in range(21):
        t = t10 / 20.0
        fx = int(round(x + 8 - t * 7))
        fy = int(round(base - t * 24 + t * t * 3))
        c.set(fx, fy, concrete)
        c.set(fx - 1, fy, concrete)
        c.set(fx + 1, fy, concrete)
    # center frond — straighter, rises between
    for t10 in range(21):
        t = t10 / 20.0
        fy = int(round(base - t * 24 + t * t * 3))
        c.set(x, fy, concrete)
        c.set(x - 1, fy, concrete)
        c.set(x + 1, fy, concrete)
    # the crown where they join
    c.fill_rect(x - 2, base - 21, x + 2, base - 19, concrete)
    # small dome + eternal flame at the heart beneath
    paint_dome(c, x, base - 6, 3, concrete, dark)
    c.set(x, base - 2, rgb(226, 130, 80))


def draw_notre_dame_afrique(c, x, base):
    """Notre-Dame d'Afrique: the hilltop basilica — neo-byzantine silver
    dome over the striped basilica body, campanile aside."""
    stone = rgb(216, 200, 168)
    dark = rgb(174, 158, 130)
    silver = rgb(188, 196, 204)
    # basilica body — striped horizontal banding
    c.fill_rect(x - 9, base - 7, x + 5, base, stone)
    c.line(x - 9, base - 3, x + 5, base - 3, dark)
    c.line(x - 9, base - 5, x + 5, base - 5, dark)
    # apse dome — the byzantine signature
    paint_dome(c, x - 2, base - 7, 4, silver, rgb(148, 156, 164))
    c.line(x - 2, base - 11, x - 2, base - 13, GOLD)
    # campanile
    tx = x + 7
    c.fill_rect(tx - 1, base - 13, tx + 1, base, stone)
    c.fill_rect(tx - 1, base - 11, tx + 1, base - 9, INK)
    c.fill_poly([(tx - 2, base - 13), (tx, base - 16), (tx + 2, base - 13)], silver)


def draw_ketchaoua(c, x, base):
    """Ketchaoua Mosque: the white Casbah hybrid — byzantine dome between
    twin octagonal minarets, grand staircase frontage."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    slate = rgb(100, 104, 112)
    # main body
    c.fill_rect(x - 7, base - 7, x + 7, base, white)
    for ax in range(x - 5, x + 6, 3):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(80, 70, 58))
    # central dome
    paint_dome(c, x, base - 7, 3, white, dark)
    c.line(x, base - 10, x, base - 12, GOLD)
    # twin octagonal minarets
    for tx in (x - 8, x + 6):
        c.fill_rect(tx, base - 13, tx + 2, base - 7, white)
        c.line(tx, base - 13, tx, base - 7, dark)
        c.fill_rect(tx - 1, base - 14, tx + 3, base - 13, dark)
        c.fill_poly([(tx - 1, base - 14), (tx + 1, base - 18), (tx + 3, base - 14)], slate)
        c.line(tx + 1, base - 18, tx + 1, base - 20, GOLD)


def draw_casbah_gate(c, x, base):
    """Casbah of Algiers: the white cascade — stacked cubic whitewashed
    houses tumbling down the hill, small flat roofs and tiny windows."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    # stacked cubic houses — terraced cascade
    c.fill_rect(x - 11, base - 4, x - 5, base, white)
    c.fill_rect(x - 7, base - 7, x - 1, base, white)
    c.fill_rect(x - 2, base - 5, x + 4, base, white)
    c.fill_rect(x + 2, base - 9, x + 8, base, white)
    c.fill_rect(x + 7, base - 6, x + 12, base, white)
    c.fill_rect(x + 4, base - 12, x + 9, base - 9, white)
    # tiny windows — dark pinholes scattered
    for wx, wy in ((-9, 1), (-6, 4), (0, 2), (3, 7), (6, 3), (9, 5), (6, 10)):
        c.set(x + wx, base - wy, INK)
    # roofline shadows
    c.line(x - 11, base - 4, x - 5, base - 4, dark)
    c.line(x - 7, base - 7, x - 1, base - 7, dark)
    c.line(x + 2, base - 9, x + 8, base - 9, dark)
    c.line(x + 4, base - 12, x + 9, base - 12, dark)


def draw_5_juillet(c, x, base):
    """Stade 5 Juillet: the Olympic bowl — vast continuous ring, white
    cantilevered canopy ring, corner floodlights."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 30
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)
    for px in (x0 + 3, x0 + width - 4):
        c.line(px, base - 8, px, base - 4, dark)


LANDMARKS = [
    ("maqam-echahid-monument", draw_maqam_echahid, 20),
    ("notre-dame-d-afrique-basilica", draw_notre_dame_afrique, 56),
    ("ketchaoua-mosque", draw_ketchaoua, 94),
    ("casbah-of-algiers-gate", draw_casbah_gate, 130),
    ("stade-5-juillet", draw_5_juillet, 162),
]
