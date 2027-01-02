"""Bespoke landmark portraits for Jeddah — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "jeddah"


def draw_fahd_fountain(c, x, base):
    """King Fahd Fountain: the tallest fountain in the world — a single
    immense plume of water soaring over the red sea, white against the
    corniche sky."""
    sea = rgb(70, 110, 148)
    water = rgb(228, 240, 248)
    spray = rgb(196, 224, 238)
    # sea strip
    c.fill_rect(x - 8, base - 1, x + 8, base, sea)
    # the immense plume — tapering white jet soaring the full height
    c.line(x, base - 1, x, base - 18, water)
    c.line(x - 1, base - 1, x - 1, base - 14, water)
    c.line(x + 1, base - 1, x + 1, base - 14, water)
    # spray dispersion at the crown
    c.set(x - 1, base - 16, spray)
    c.set(x + 1, base - 17, spray)
    c.set(x, base - 20, spray)
    c.set(x - 2, base - 12, spray)
    c.set(x + 2, base - 11, spray)
    # base spray ring at the sea surface
    c.set(x - 2, base - 2, water)
    c.set(x + 2, base - 2, water)
    c.set(x - 3, base - 1, water)
    c.set(x + 3, base - 1, water)


def draw_jeddah_tower(c, x, base):
    """Jeddah Tower: the unfinished kilometre-high giant — the tapering
    three-winged spire rising toward its impossible summit, cranes
    still perched at the crown."""
    glass = rgb(140, 158, 170)
    dark = rgb(112, 128, 140)
    # the tapering three-winged shaft — narrowing triangles in stages
    c.fill_poly([(x - 4, base), (x - 3, base - 8), (x + 3, base - 8), (x + 4, base)], glass)
    c.fill_poly([(x - 3, base - 8), (x - 2, base - 14), (x + 2, base - 14), (x + 3, base - 8)], glass)
    c.fill_poly([(x - 2, base - 14), (x - 1, base - 20), (x + 1, base - 20), (x + 2, base - 14)], glass)
    c.line(x - 4, base, x - 3, base - 8, dark)
    c.line(x + 4, base, x + 3, base - 8, dark)
    c.line(x - 3, base - 8, x - 2, base - 14, dark)
    c.line(x + 3, base - 8, x + 2, base - 14, dark)
    c.line(x - 2, base - 14, x - 1, base - 20, dark)
    c.line(x + 2, base - 14, x + 1, base - 20, dark)
    # floor lines up the shaft
    for ly in range(base - 4, base - 18, -4):
        c.line(x - 2, ly, x + 2, ly, dark)
    # construction crane at the crown — the unfinished signature
    c.line(x + 1, base - 20, x + 1, base - 22, dark)
    c.line(x - 1, base - 22, x + 3, base - 22, dark)


def draw_floating_mosque(c, x, base):
    """Al-Rahmah Floating Mosque: the white mosque standing on stilts
    in the red sea — single dome, minaret, tide flowing beneath."""
    white = rgb(248, 246, 240)
    dark = rgb(200, 198, 192)
    sea = rgb(70, 110, 148)
    # stilts over the tide
    for sx in range(x - 5, x + 6, 2):
        c.line(sx, base - 2, sx, base, white)
    c.fill_rect(x - 6, base - 1, x + 6, base, sea)
    # platform
    c.fill_rect(x - 6, base - 3, x + 6, base - 2, white)
    # the white prayer hall
    c.fill_rect(x - 4, base - 7, x + 2, base - 3, white)
    c.line(x - 4, base - 7, x + 2, base - 7, dark)
    # single dome
    c.fill_ellipse(x - 1, base - 7, 2, 2, white)
    c.line(x - 1, base - 9, x - 1, base - 11, GOLD)
    # minaret
    tx = x + 4
    c.fill_rect(tx, base - 13, tx + 1, base - 3, white)
    c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
    c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], rgb(100, 104, 112))


def draw_king_abdullah_stadium(c, x, base):
    """King Abdullah Sports City: Jeddah's Jewel — a gleaming circular bowl
    wrapped by a sweeping white-and-gold roof in the Red Sea desert."""
    white = rgb(236, 234, 218)
    gold = rgb(210, 168, 72)
    concrete = rgb(176, 174, 160)
    green = rgb(58, 132, 72)
    # near-perfect circular jewel bowl
    c.fill_ellipse(x, base - 5, 14, 7, white)
    c.fill_ellipse(x, base - 5, 11, 5, gold)
    c.fill_ellipse(x, base - 5, 8, 3, green)
    c.fill_rect(x - 8, base - 5, x + 8, base - 3, green)
    # sweeping overlapping shell arcs
    c.line(x - 13, base - 11, x + 13, base - 11, white)
    c.line(x - 10, base - 13, x + 10, base - 13, white)
    for ax in (x - 10, x + 10):
        c.line(ax, base - 11, ax + (3 if ax < x else -3), base - 6, concrete)

def draw_historic_gate(c, x, base):
    """Historic Jeddah Gate — Bab Makkah / the coral gate of al-balad:
    the arched stone portal into the old town of coral houses and
    rawashin lattices."""
    coral = rgb(232, 216, 186)
    dark = rgb(186, 172, 144)
    teak = rgb(140, 96, 62)
    # the gate mass — twin flanks joined over the arch
    c.fill_rect(x - 6, base - 8, x - 2, base, coral)
    c.fill_rect(x + 2, base - 8, x + 6, base, coral)
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, coral)
    c.line(x - 6, base - 8, x + 6, base - 8, dark)
    # crenellation
    for cx in range(x - 6, x + 7, 2):
        c.set(cx, base - 9, coral)
    # the great arch opening
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.set(x - 1, base - 6, INK)
    c.set(x + 1, base - 6, INK)
    # rawashin lattice accents — the teak bay windows
    c.fill_rect(x - 5, base - 6, x - 4, base - 4, teak)
    c.fill_rect(x + 3, base - 6, x + 4, base - 4, teak)


LANDMARKS = [
    ("king-fahd-fountain-monument", draw_fahd_fountain, 20),
    ("jeddah-tower-construction", draw_jeddah_tower, 56),
    ("al-rahmah-floating-mosque", draw_floating_mosque, 94),
    ("king-abdullah-sports-city", draw_king_abdullah_stadium, 130),
    ("historic-jeddah-gate", draw_historic_gate, 162),
]
