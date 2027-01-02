"""Bespoke landmark portraits for Erbil — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "erbil"


def draw_erbil_citadel(c, x, base):
    """Erbil Citadel: the oldest continuously inhabited mound on earth —
    the great oval tell ringed by its wall of merged houses, rising
    sheer over the bazaar plain, the gate of the qaisari below."""
    earth = rgb(206, 172, 122)
    dark = rgb(166, 134, 90)
    house = rgb(226, 200, 156)
    # the great oval tell — broad sloping mound
    c.fill_poly([(x - 11, base), (x - 7, base - 7), (x + 6, base - 7), (x + 10, base)], rgb(178, 160, 128))
    # the ring of merged houses crowning the rim — continuous facade wall
    c.fill_rect(x - 7, base - 9, x + 6, base - 7, house)
    c.line(x - 7, base - 9, x + 6, base - 9, dark)
    # house window rows along the rim facade
    for wx in range(x - 6, x + 6, 3):
        c.set(wx, base - 8, INK)
    # inner rooftops hint — slight rises behind the rim
    c.set(x - 3, base - 10, house)
    c.set(x + 1, base - 10, house)
    c.fill_rect(x - 1, base - 10, x + 1, base - 9, house)
    # the citadel gate at the skirt — arched entry
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.set(x - 1, base - 4, INK)
    c.set(x + 1, base - 4, INK)


def draw_great_mosque_erbil(c, x, base):
    """Great Mosque of Erbil: the citadel-foot mosque — broad prayer
    hall, leaded dome cascade, twin kurdish minarets."""
    cream = rgb(232, 222, 200)
    dark = rgb(186, 176, 154)
    lead = rgb(110, 116, 124)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    c.fill_ellipse(x - 3, base - 5, 2, 2, lead)
    c.fill_ellipse(x + 3, base - 5, 2, 2, lead)
    c.fill_rect(x - 1, base - 7, x + 1, base - 5, cream)
    c.fill_ellipse(x, base - 7, 2, 2, lead)
    c.line(x, base - 9, x, base - 11, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 12, tx + 1, base, cream)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], lead)


def draw_qaysari_gate(c, x, base):
    """Qaysari Bazaar Gate: the vaulted portal of the ancient bazaar at
    the citadel's foot — arched brick entry into the covered lanes."""
    brick = rgb(186, 122, 76)
    dark = rgb(148, 92, 54)
    # the portal mass
    c.fill_rect(x - 4, base - 7, x + 4, base, brick)
    c.line(x - 4, base - 7, x + 4, base - 7, dark)
    # brick coursing
    c.line(x - 4, base - 4, x + 4, base - 4, dark)
    c.line(x - 4, base - 6, x + 4, base - 6, dark)
    # crenellated parapet
    for cx in range(x - 4, x + 5, 2):
        c.set(cx, base - 8, brick)
    # the vaulted arch void
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 1, base - 5, INK)
    c.set(x + 1, base - 5, INK)
    c.set(x, base - 6, INK)


def draw_erbil_stadium(c, x, base):
    """Erbil Stadium: the city's football ground — sand-colored concrete ring,
    warm amber seating and a broad partial roof in the dry Mesopotamian light."""
    sand = rgb(202, 172, 118)
    amber = rgb(210, 126, 48)
    white = rgb(232, 228, 210)
    green = rgb(58, 132, 72)
    c.fill_ellipse(x, base - 5, 13, 6, sand)
    c.fill_ellipse(x, base - 5, 10, 4, amber)
    c.fill_ellipse(x, base - 5, 7, 3, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    # long flat grandstand roof, open elsewhere
    c.fill_rect(x - 10, base - 11, x + 4, base - 9, white)
    c.line(x - 10, base - 11, x + 4, base - 11, INK)
    for px in range(x - 9, x + 4, 4):
        c.line(px, base - 9, px, base - 6, sand)

def draw_muzaffar_minaret(c, x, base):
    """Muzaffar Minaret — the minaret of the muzaffariya: the brick
    shaft with twin spiral staircases weaving its surface, banded
    ornament, khirbet stump of the ancient mosque."""
    brick = rgb(176, 106, 64)
    dark = rgb(138, 78, 44)
    # the twin-spiral shaft — stacked courses with diagonal weave hint
    c.fill_rect(x - 2, base - 14, x + 2, base, brick)
    c.line(x - 2, base - 14, x - 2, base, dark)
    c.line(x + 2, base - 14, x + 2, base, dark)
    # the woven spiral bands — alternating diagonals up the shaft
    for ly in range(base - 3, base - 13, -3):
        c.line(x - 2, ly, x + 2, ly - 2, dark)
    for ly in range(base - 4, base - 13, -3):
        c.line(x + 2, ly, x - 2, ly - 2, dark)
    # the cap stump — broken crown of the khirbet
    c.fill_rect(x - 1, base - 15, x + 1, base - 14, brick)
    c.line(x - 1, base - 15, x + 1, base - 15, dark)


LANDMARKS = [
    ("erbil-citadel", draw_erbil_citadel, 20),
    ("great-mosque-of-erbil", draw_great_mosque_erbil, 56),
    ("qaysari-bazaar-gate", draw_qaysari_gate, 94),
    ("erbil-stadium", draw_erbil_stadium, 130),
    ("muzaffar-minaret", draw_muzaffar_minaret, 162),
]
