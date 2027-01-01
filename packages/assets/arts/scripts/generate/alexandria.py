"""Bespoke landmark portraits for Alexandria — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "alexandria"


def draw_bibliotheca(c, x, base):
    """Bibliotheca Alexandrina: the great tilted disc — a vast cylindrical
    drum sliced at an angle, its glass and granite face catching the sun."""
    granite = rgb(196, 188, 172)
    dark = rgb(156, 148, 134)
    glass = rgb(110, 148, 172)
    # the tilted disc — a wide ellipse sheared against the sky
    c.fill_ellipse(x, base - 8, 13, 7, granite)
    # the slanted cut face — diagonal glass band
    for i in range(20):
        t = i / 19.0
        fx = x - 10 + int(round(t * 20))
        fy = base - 13 + int(round(t * 6))
        c.line(fx, fy, fx, base - 5, glass if i % 2 else rgb(96, 132, 156))
    # curved roof edge highlight
    for i in range(-12, 13):
        ry = base - 14 + int(round(1.2 * abs(i) / 3))
        c.set(x + i, ry, dark)
    # low plinth
    c.fill_rect(x - 12, base - 3, x + 12, base, granite)
    c.line(x - 12, base - 3, x + 12, base - 3, dark)


def draw_qaitbay(c, x, base):
    """Citadel of Qaitbay: the Mamluk sea fortress — crenellated sandstone
    walls, the square keep tower at the harbor mouth."""
    stone = rgb(210, 190, 150)
    dark = rgb(168, 148, 112)
    width = 24
    x0 = x - width // 2
    # massive sea walls — stepped rustication
    c.fill_rect(x0, base - 6, x0 + width, base, stone)
    for ry in range(base - 1, base - 6, -2):
        c.line(x0, ry, x0 + width, ry, dark)
    # crenellations
    for cx in range(x0, x0 + width + 1, 2):
        c.set(cx, base - 7, stone)
    # the keep — tall square tower
    tx = x + 3
    c.fill_rect(tx - 3, base - 13, tx + 3, base - 6, stone)
    c.line(tx - 3, base - 13, tx - 3, base - 6, dark)
    c.line(tx + 3, base - 13, tx + 3, base - 6, dark)
    for cx in range(tx - 3, tx + 4, 2):
        c.set(cx, base - 14, stone)
    c.fill_rect(tx - 1, base - 10, tx + 1, base - 8, INK)


def draw_pompeys_pillar(c, x, base):
    """Pompey's Pillar: the monolithic Roman column — tall granite shaft
    on its stepped base, small sphinxes at the foot."""
    granite = rgb(196, 158, 128)
    dark = rgb(158, 124, 98)
    # stepped base
    c.fill_rect(x - 4, base - 1, x + 4, base, granite)
    c.fill_rect(x - 3, base - 3, x + 3, base - 1, granite)
    c.line(x - 4, base - 1, x + 4, base - 1, dark)
    # the great monolith shaft — slightly tapered
    c.fill_rect(x - 1, base - 19, x + 1, base - 3, granite)
    c.line(x - 1, base - 19, x - 1, base - 3, dark)
    c.line(x + 1, base - 19, x + 1, base - 3, dark)
    # capital + abacus
    c.fill_rect(x - 2, base - 21, x + 2, base - 19, granite)
    c.line(x - 2, base - 21, x + 2, base - 21, dark)
    # sphinx hints at the foot
    for sx in (x - 6, x + 5):
        c.fill_rect(sx, base - 2, sx + 2, base, granite)
        c.set(sx, base - 3, granite)


def draw_montaza_palace(c, x, base):
    """Montaza Palace: the Florentine-Ottoman fantasy — ornate white and
    terracotta massing, the tall slender tower with its open loggia."""
    white = rgb(232, 224, 208)
    terra = rgb(176, 96, 70)
    dark = rgb(186, 176, 160)
    slate = rgb(98, 102, 110)
    # palace massing — horizontal wings
    c.fill_rect(x - 11, base - 6, x + 7, base, white)
    c.line(x - 11, base - 6, x + 7, base - 6, terra)
    c.line(x - 11, base - 3, x + 7, base - 3, dark)
    for wx in range(x - 9, x + 6, 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, INK)
    # the tower — tall, slender, open loggia top
    tx = x + 9
    c.fill_rect(tx - 2, base - 17, tx + 2, base, white)
    c.line(tx - 2, base - 17, tx - 2, base, dark)
    c.line(tx + 2, base - 17, tx + 2, base, terra)
    # open loggia — arched gaps
    c.fill_rect(tx - 2, base - 21, tx + 2, base - 17, white)
    for lx in (tx - 1, tx + 1):
        c.fill_rect(lx, base - 20, lx, base - 18, INK)
    # pyramidal cap
    c.fill_poly([(tx - 3, base - 21), (tx, base - 25), (tx + 3, base - 21)], terra)
    c.set(tx, base - 26, GOLD)


def draw_alex_stadium(c, x, base):
    """Alexandria Stadium: the historic bowl — continuous concrete ring,
    tall floodlight pylons at the corners."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 28
    x0 = x - width // 2
    # continuous ring
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # floodlight pylons — four thin towers with head frames
    for px in (x0 + 2, x0 + width - 3):
        c.line(px, base - 5, px, base - 13, dark)
        c.fill_rect(px - 1, base - 15, px + 1, base - 13, concrete)
        for lx in range(px - 1, px + 2):
            c.set(lx, base - 14, rgb(240, 240, 220))


LANDMARKS = [
    ("bibliotheca-alexandrina", draw_bibliotheca, 20),
    ("citadel-of-qaitbay", draw_qaitbay, 56),
    ("pompey-pillar", draw_pompeys_pillar, 94),
    ("montaza-palace", draw_montaza_palace, 130),
    ("alexandria-stadium", draw_alex_stadium, 162),
]
