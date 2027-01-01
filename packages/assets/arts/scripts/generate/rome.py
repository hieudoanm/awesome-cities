"""Bespoke landmark portraits for Rome — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import W, INK, GOLD, rgb, paint_dome


CITY_ID = "rome"


def draw_colosseum(c, x, base):
    """Colosseum: the great ruin — three tiers of open arches in travertine,
    the broken upper ring ending in the jagged section."""
    stone = rgb(216, 190, 150)
    dark = rgb(170, 144, 106)
    width = 30
    x0 = x - width // 2
    tier_h = 5
    intact_right = x0 + int(width * 0.66)
    for tier in range(3):
        y1 = base - tier * tier_h
        y0 = y1 - tier_h + 1
        # intact portion rises full height; ruined portion shrinks per tier
        right = (
            x0 + width if tier == 0 else (intact_right if tier == 1 else intact_right)
        )
        if tier == 2:
            right = x0 + int(width * 0.5)
        if tier == 1:
            right = x0 + int(width * 0.75)
        c.fill_rect(x0, y0, right, y1, stone)
        c.line(right, y0, right, y1, dark)
        # punched arches — open voids with dark inner tops
        for ax in range(x0 + 1, right - 2, 5):
            for yy in range(y0 + 1, y1 + 1):
                for xx in (ax + 1, ax + 2):
                    if 0 <= xx < W:
                        i = (yy * W + xx) * 4
                        c.pixels[i : i + 4] = b"\x00\x00\x00\x00"
            c.set(ax + 1, y0 + 1, INK)
            c.set(ax + 2, y0 + 1, INK)
        # cornice line
        c.line(x0, y0, right, y0, dark)
    # jagged broken edge — crumbling profile where the ring collapses
    broken_x = x0 + int(width * 0.5)
    for i, bx in enumerate(range(broken_x, x0 + width, 2)):
        h = max(0, 10 - i * 2)
        if h:
            c.line(bx, base, bx, base - h, stone)
            c.set(bx, base - h, dark)
    # shadow face
    c.line(x0 + width - 1, base - 3, x0 + width - 1, base, dark)

def draw_st_peters(c, x, base):
    """St Peter's Basilica: Michelangelo's great dome on the double drum,
    the wide facade attic and the two lesser domes flanking it."""
    stone = rgb(226, 214, 190)
    dark = rgb(180, 166, 142)
    width = 30
    x0 = x - width // 2
    # wide facade with attic
    c.fill_rect(x0, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    c.fill_rect(x0 - 1, base - 10, x0 + width + 1, base - 8, stone)
    c.line(x0 - 1, base - 10, x0 + width + 1, base - 10, dark)
    # giant order columns
    for cxn in range(x0 + 2, x0 + width - 2, 4):
        c.line(cxn, base - 8, cxn, base - 1, dark)
    # lesser domes
    for dx in (-10, 10):
        paint_dome(c, x + dx, base - 10, 3, rgb(120, 158, 148), rgb(88, 122, 114))
    # double drum + the great ribbed dome
    c.fill_rect(x - 4, base - 15, x + 4, base - 10, stone)
    c.fill_rect(x - 3, base - 17, x + 3, base - 15, stone)
    c.line(x + 4, base - 15, x + 4, base - 10, dark)
    paint_dome(c, x, base - 17, 5, rgb(120, 158, 148), rgb(88, 122, 114))
    # ribs on the dome
    for dx in (-3, 0, 3):
        c.line(x + dx, base - 18, x + dx - 1, base - 21, rgb(88, 122, 114))
    # lantern
    c.fill_rect(x - 1, base - 23, x + 1, base - 22, stone)
    c.line(x, base - 24, x, base - 26, GOLD)

def draw_pantheon_rome(c, x, base):
    """Pantheon: the columned pedimented porch in front of the great
    cylindrical rotunda with its stepped shallow dome."""
    stone = rgb(210, 192, 164)
    dark = rgb(164, 146, 118)
    width = 22
    x0 = x - width // 2
    # rotunda drum behind — plain cylinder with shallow dome
    c.fill_rect(x0 + 2, base - 12, x0 + width - 2, base - 4, stone)
    c.line(x0 + width - 2, base - 12, x0 + width - 2, base - 4, dark)
    # stepped shallow dome
    for i, span in enumerate((7, 6, 5, 3, 1)):
        y = base - 13 - i
        c.line(x - span, y, x + span, y, rgb(172, 152, 120))
    # oculus ring hint at crown
    c.set(x, base - 17, dark)
    # columned porch in front
    c.fill_rect(x - 6, base - 6, x + 6, base, stone)
    for cxn in range(x - 5, x + 6, 2):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # pediment
    for i in range(4):
        span = 6 - i
        c.line(x - span, base - 7 - i, x + span, base - 7 - i, stone)
    c.line(x - 6, base - 7, x + 6, base - 7, dark)

def draw_castel_santangelo(c, x, base):
    """Castel Sant'Angelo: the massive cylindrical mausoleum — round drum of
    weathered brick, crenellated crown, bronze angel on the top."""
    brick = rgb(158, 106, 78)
    dark = rgb(120, 76, 54)
    width = 20
    x0 = x - width // 2
    # great drum
    c.fill_rect(x0, base - 10, x0 + width, base, brick)
    c.fill_rect(x0 + width - 4, base - 10, x0 + width, base, dark)
    # crenellated crown
    for bx in range(x0, x0 + width + 1, 3):
        c.line(bx, base - 10, bx, base - 12, brick)
    # square keep rising behind/above centre
    c.fill_rect(x - 4, base - 15, x + 4, base - 10, brick)
    c.line(x + 4, base - 15, x + 4, base - 10, dark)
    c.line(x - 4, base - 15, x + 4, base - 15, dark)
    # bronze angel statue — small winged figure
    ay = base - 16
    c.line(x, ay, x, ay - 3, rgb(96, 110, 96))
    c.line(x - 1, ay - 2, x - 2, ay - 4, rgb(96, 110, 96))
    c.line(x + 1, ay - 2, x + 2, ay - 4, rgb(96, 110, 96))
    # slit windows on the drum
    for wx in range(x0 + 2, x0 + width - 2, 5):
        c.set(wx, base - 5, INK)

def draw_vittoriano(c, x, base):
    """Vittoriano (Altare della Patria): dazzling white marble — long
    colonnaded upper tier, wide stair base, twin quadriga wings."""
    white = rgb(246, 244, 240)
    dark = rgb(204, 202, 196)
    width = 34
    x0 = x - width // 2
    # broad stair base stepping out
    c.fill_rect(x0 - 2, base - 2, x0 + width + 2, base, white)
    c.fill_rect(x0, base - 4, x0 + width, base - 2, white)
    c.line(x0 - 2, base - 2, x0 + width + 2, base - 2, dark)
    # upper colonnade tier
    c.fill_rect(x0 + 2, base - 10, x0 + width - 2, base - 4, white)
    for cxn in range(x0 + 3, x0 + width - 3, 3):
        c.line(cxn, base - 9, cxn, base - 5, dark)
    # entablature + attic
    c.fill_rect(x0 + 1, base - 12, x0 + width - 1, base - 10, white)
    c.line(x0 + 1, base - 12, x0 + width - 1, base - 12, dark)
    # central equestrian plinth hint
    c.fill_rect(x - 2, base - 14, x + 2, base - 12, white)
    # quadriga wings at both ends — small chariot silhouettes
    for qx in (x0 + 1, x0 + width - 3):
        c.line(qx, base - 13, qx + 2, base - 13, dark)
        c.set(qx + 1, base - 14, dark)
        c.set(qx, base - 12, INK)
        c.set(qx + 2, base - 12, INK)

LANDMARKS = [
    ("colosseum", draw_colosseum, 22),
    ("st-peter-s-basilica", draw_st_peters, 58),
    ("pantheon-rome", draw_pantheon_rome, 95),
    ("castel-sant-angelo", draw_castel_santangelo, 130),
    ("altare-della-patria", draw_vittoriano, 162),
]
