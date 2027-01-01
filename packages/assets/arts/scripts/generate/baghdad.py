"""Bespoke landmark portraits for Baghdad — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, paint_dome, rgb


def draw_al_shaheed_monument(c, x, base):
    """Al-Shaheed Monument: Baghdad's split turquoise dome — two separated
    half-shells leaning apart over the eternal flame on the circular plaza."""
    turquoise = rgb(48, 154, 168)
    dark = rgb(30, 112, 128)
    light = rgb(116, 204, 208)
    stone = rgb(214, 210, 196)
    flame = rgb(238, 116, 46)
    # low circular memorial platform
    c.fill_ellipse(x, base - 1, 13, 2, stone)
    c.fill_rect(x - 10, base - 3, x + 10, base - 1, stone)
    c.line(x - 10, base - 3, x + 10, base - 3, rgb(176, 172, 158))
    # the two dome shells: each is a true half-dome in elevation, but the
    # vertical split is left open all the way down — that impossible broken
    # sphere is the monument's entire identity
    for dy in range(1, 10):
        span = int((9 * 9 - dy * dy) ** 0.5)
        y = base - 4 - dy
        left_c = x - 4
        right_c = x + 4
        c.line(left_c - span, y, min(x - 2, left_c + span), y, turquoise)
        c.line(max(x + 2, right_c - span), y, right_c + span, y, turquoise)
        c.set(left_c - span, y, dark)
        c.set(right_c + span, y, dark)
        if dy in (3, 6):
            c.set(left_c - span + 1, y, light)
            c.set(right_c + span - 1, y, light)
    # stepped shell feet resting on the platform
    c.line(x - 11, base - 4, x - 3, base - 4, dark)
    c.line(x + 3, base - 4, x + 11, base - 4, dark)
    # eternal flame in the void
    c.line(x, base - 5, x, base - 8, flame)
    c.set(x, base - 9, GOLD)
    c.set(x - 1, base - 7, rgb(244, 180, 60))
    c.set(x + 1, base - 6, flame)


def draw_baghdad_tower(c, x, base):
    """Baghdad (Al-Ma'mun) Tower: Rifat Chadirji's telecommunications tower —
    an Islamic-geometric lower shaft, cylindrical stem, and the stack of
    disk-shaped restaurant and observation platforms near the top."""
    concrete = rgb(190, 178, 158)
    dark = rgb(140, 128, 112)
    glass = rgb(70, 122, 150)
    # faceted geometric base: an octagonal foot narrowing into the stem
    c.fill_poly(
        [(x - 5, base), (x - 3, base - 5), (x + 3, base - 5), (x + 5, base)],
        concrete,
    )
    c.line(x - 5, base, x - 3, base - 5, dark)
    c.line(x + 5, base, x + 3, base - 5, dark)
    # cylindrical shaft with diagonal arabesque lattice hints
    for i in range(5, 30):
        y = base - i
        half = 2 if i < 23 else 1
        c.line(x - half, y, x + half, y, concrete)
        c.set(x - half, y, dark)
        c.set(x + half, y, dark)
    for yy in range(base - 8, base - 27, -5):
        c.line(x - 2, yy, x + 2, yy - 3, dark)
        c.line(x + 2, yy, x - 2, yy - 3, dark)
    # disk platforms stacked around the crown
    c.fill_rect(x - 5, base - 31, x + 5, base - 30, concrete)
    c.fill_rect(x - 7, base - 34, x + 7, base - 32, concrete)
    c.fill_rect(x - 6, base - 37, x + 6, base - 35, concrete)
    c.fill_rect(x - 4, base - 40, x + 4, base - 38, concrete)
    # dark revolving-restaurant glass bands
    c.line(x - 6, base - 33, x + 6, base - 33, glass)
    c.line(x - 5, base - 36, x + 5, base - 36, glass)
    c.line(x - 7, base - 32, x + 7, base - 32, dark)
    c.line(x - 4, base - 40, x + 4, base - 40, dark)
    # narrow equipment neck and antenna
    c.fill_rect(x - 1, base - 43, x + 1, base - 41, concrete)
    c.line(x, base - 43, x, base - 52, dark)
    c.set(x, base - 53, rgb(226, 96, 96))


def draw_al_kadhimiya_mosque(c, x, base):
    """Al-Kadhimiya Mosque: the twin golden domes of the two Imams, equal in
    size, glittering between four golden minarets over the shrine walls."""
    wall = rgb(204, 172, 124)
    dark = rgb(160, 128, 88)
    gold = rgb(232, 184, 54)
    gd = rgb(184, 132, 32)
    blue = rgb(54, 128, 156)
    # broad shrine enclosure and arched courtyard facade
    c.fill_rect(x - 11, base - 7, x + 11, base, wall)
    c.line(x - 11, base - 7, x + 11, base - 7, dark)
    for wx in (x - 8, x - 4, x, x + 4, x + 8):
        c.fill_rect(wx - 1, base - 4, wx, base, INK)
        c.set(wx - 1, base - 5, wall)
    # twin equal domes, slightly overlapping in elevation
    for dx in (-4, 4):
        c.fill_rect(x + dx - 3, base - 11, x + dx + 3, base - 7, wall)
        paint_dome(c, x + dx, base - 11, 4, gold, gd)
        c.line(x + dx, base - 16, x + dx, base - 18, GOLD)
    # blue tiled portal hint between the domes
    c.fill_rect(x - 1, base - 9, x + 1, base - 6, blue)
    # four minarets — taller outer pair, shorter inner pair, all capped gold
    for tx, height in ((x - 14, 23), (x + 14, 23), (x - 9, 19), (x + 9, 19)):
        top = base - height
        c.fill_rect(tx - 1, top + 4, tx + 1, base, gold)
        c.line(tx + 1, top + 4, tx + 1, base, gd)
        c.line(tx - 2, top + 10, tx + 2, top + 10, gd)
        c.fill_poly([(tx - 1, top + 4), (tx, top), (tx + 1, top + 4)], gold)
        c.set(tx, top - 1, GOLD)


def draw_mustansiriya_madrasa(c, x, base):
    """Mustansiriya Madrasa: the Abbasid brick riverfront school — a long
    two-storey arcaded facade dominated by the deep pointed monumental
    portal with layered geometric moldings."""
    brick = rgb(172, 108, 70)
    dark = rgb(126, 76, 48)
    light = rgb(202, 140, 92)
    recess = rgb(48, 40, 34)
    # long rectangular madrasa block
    c.fill_rect(x - 13, base - 10, x + 13, base, brick)
    c.line(x - 13, base - 10, x + 13, base - 10, dark)
    c.line(x - 13, base, x + 13, base, dark)
    # two floors of small pointed cells along the facade
    for wy in (base - 7, base - 3):
        for wx in (x - 11, x - 8, x + 7, x + 10):
            c.fill_rect(wx, wy - 1, wx + 1, wy + 1, INK)
            c.set(wx, wy - 1, light)
    # projecting monumental portal rising above the roofline
    c.fill_rect(x - 5, base - 15, x + 5, base, brick)
    c.line(x - 5, base - 15, x + 5, base - 15, dark)
    # three concentric pointed-arch moldings
    for inset, col in ((0, light), (1, dark), (2, light)):
        c.line(x - 4 + inset, base - 14 + inset, x - 4 + inset, base, col)
        c.line(x + 4 - inset, base - 14 + inset, x + 4 - inset, base, col)
        c.line(x - 4 + inset, base - 14 + inset, x, base - 18 + inset, col)
        c.line(x + 4 - inset, base - 14 + inset, x, base - 18 + inset, col)
    # small doorway deep inside the tall recessed point
    c.fill_rect(x - 1, base - 5, x + 1, base, recess)
    c.set(x, base - 6, recess)
    # inscription band across the main block
    c.line(x - 12, base - 9, x + 12, base - 9, light)
    for bx in range(x - 11, x + 12, 3):
        c.set(bx, base - 9, dark)


def draw_zawraa_stadium(c, x, base):
    """Al-Zawraa Stadium: the compact rectangular modern arena — continuous
    pale outer skin, four covered stands locked together by taller corner
    blocks, black-and-white seat mosaic inside."""
    skin = rgb(216, 214, 204)
    dark = rgb(164, 162, 152)
    shadow = rgb(44, 48, 54)
    white = rgb(238, 238, 232)
    # rectangular continuous facade rather than an open oval — the stadium's
    # European-style enclosed block is the distinguishing form
    c.fill_rect(x - 14, base - 9, x + 14, base, skin)
    c.line(x - 14, base - 9, x + 14, base - 9, dark)
    c.line(x - 14, base, x + 14, base, dark)
    # four squat corner blocks rising one storey above the skin
    for cx in (x - 14, x + 11):
        c.fill_rect(cx, base - 12, cx + 3, base, skin)
        c.line(cx, base - 12, cx + 3, base - 12, dark)
        c.line(cx + 3, base - 12, cx + 3, base, dark)
    # open horizontal mouth with the black-and-white mosaic seats
    c.fill_rect(x - 10, base - 7, x + 10, base - 5, shadow)
    for sx in range(x - 9, x + 10, 2):
        c.set(sx, base - 6, white if (sx - x) % 4 else rgb(20, 22, 26))
    # roof lip over the four stands
    c.line(x - 11, base - 8, x + 11, base - 8, white)
    c.line(x - 11, base - 4, x + 11, base - 4, dark)
    # regular shallow fins in the dust-proof outer skin
    for fx in range(x - 12, x + 13, 4):
        c.line(fx, base - 3, fx, base - 1, dark)


BESPOKE = {
    "baghdad": [
        ("al-shaheed-monument", draw_al_shaheed_monument, 20),
        ("baghdad-tower", draw_baghdad_tower, 56),
        ("al-kadhimiya-mosque", draw_al_kadhimiya_mosque, 92),
        ("mustansiriya-madrasa", draw_mustansiriya_madrasa, 126),
        ("zawraa-stadium", draw_zawraa_stadium, 162),
    ]
}
