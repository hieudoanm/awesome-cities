"""Bespoke landmark portraits for Tashkent — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, paint_dome, rgb


def draw_tashkent_tv_tower(c, x, base):
    """Tashkent TV Tower: Central Asia's 375m lattice needle — three great
    conical tripod legs, a panjara-like cylindrical trunk, small service
    decks and a long antenna."""
    steel = rgb(154, 168, 172)
    dark = rgb(92, 106, 112)
    light = rgb(196, 206, 208)
    glass = rgb(62, 126, 154)
    # three seismic tripod legs, seen as two strong outer slopes and a
    # central post, bound by horizontal collars
    c.line(x - 11, base, x - 3, base - 17, steel)
    c.line(x + 11, base, x + 3, base - 17, steel)
    c.line(x, base, x, base - 17, dark)
    for y in (base - 5, base - 10, base - 15):
        half = max(2, (base - y) * 2 // 3)
        c.line(x - half, y, x + half, y, dark)
    # lattice tripod cross-bracing
    for i in range(3, 16, 4):
        c.line(x - 10 + i // 2, base - i, x + 8 - i // 3, base - i - 3, dark)
        c.line(x + 10 - i // 2, base - i, x - 8 + i // 3, base - i - 3, dark)
    # cylindrical lattice trunk with alternating bright and dark verticals
    c.fill_rect(x - 4, base - 37, x + 4, base - 17, steel)
    c.line(x - 4, base - 37, x - 4, base - 17, dark)
    c.line(x + 4, base - 37, x + 4, base - 17, dark)
    for wx in (x - 2, x, x + 2):
        c.line(wx, base - 36, wx, base - 18, light if wx == x else dark)
    for y in range(base - 34, base - 18, 4):
        c.line(x - 4, y, x + 4, y, dark)
        c.line(x - 4, y, x + 4, y + 2, dark)
    # small observation/service swelling and upper equipment neck
    c.fill_rect(x - 6, base - 41, x + 6, base - 38, steel)
    c.fill_rect(x - 5, base - 40, x + 5, base - 39, glass)
    c.fill_rect(x - 2, base - 45, x + 2, base - 42, steel)
    c.line(x, base - 45, x, base - 54, dark)
    c.set(x, base - 55, rgb(226, 88, 78))


def draw_amir_timur_monument(c, x, base):
    """Amir Timur Monument: Tashkent's bronze equestrian statue on the high
    granite pedestal — horse in profile, rider upright, right hand raised."""
    granite = rgb(104, 88, 78)
    darkstone = rgb(68, 58, 52)
    bronze = rgb(72, 82, 62)
    highlight = rgb(118, 112, 76)
    # high stepped granite plinth
    c.fill_rect(x - 7, base - 10, x + 7, base, granite)
    c.fill_rect(x - 9, base - 3, x + 9, base, darkstone)
    c.fill_rect(x - 8, base - 12, x + 8, base - 10, granite)
    c.line(x - 7, base - 7, x + 7, base - 7, darkstone)
    # bronze horse body, neck, head and tail in profile
    c.fill_rect(x - 6, base - 17, x + 3, base - 14, bronze)
    c.line(x + 2, base - 16, x + 6, base - 20, bronze)
    c.set(x + 7, base - 20, bronze)
    c.line(x - 6, base - 16, x - 9, base - 13, bronze)
    # legs planted on the plinth, with the foreleg slightly lifted
    c.line(x - 5, base - 14, x - 5, base - 11, bronze)
    c.line(x - 1, base - 14, x - 1, base - 11, bronze)
    c.line(x + 3, base - 14, x + 4, base - 11, bronze)
    c.line(x - 6, base - 14, x - 8, base - 12, bronze)
    # rider torso, crowned helmet, raised right arm and reins
    c.fill_rect(x - 2, base - 22, x, base - 17, bronze)
    c.set(x - 1, base - 23, bronze)
    c.set(x - 1, base - 24, highlight)
    c.line(x, base - 21, x + 4, base - 24, bronze)
    c.set(x + 5, base - 25, highlight)
    c.line(x - 2, base - 20, x - 4, base - 16, darkstone)
    # gold inscription glint on the pedestal face
    c.line(x - 4, base - 5, x + 4, base - 5, GOLD)


def draw_minor_mosque(c, x, base):
    """Minor Mosque: Tashkent's white marble mosque — a luminous symmetrical
    prayer hall, single sky-blue dome, flanking portals and two slender
    38m minarets."""
    marble = rgb(238, 238, 228)
    shade = rgb(192, 194, 188)
    blue = rgb(72, 166, 194)
    bd = rgb(42, 120, 154)
    # broad white prayer hall and shallow front terrace
    c.fill_rect(x - 13, base - 8, x + 13, base, marble)
    c.line(x - 13, base - 8, x + 13, base - 8, shade)
    c.line(x - 11, base - 2, x + 11, base - 2, shade)
    # central two-storey portal with deep arched entry
    c.fill_rect(x - 4, base - 13, x + 4, base, marble)
    c.line(x - 4, base - 13, x + 4, base - 13, bd)
    c.fill_rect(x - 2, base - 6, x + 2, base, INK)
    c.set(x - 1, base - 7, INK)
    c.set(x + 1, base - 7, INK)
    c.set(x, base - 8, INK)
    # turquoise dome floating over the white hall
    c.fill_rect(x - 4, base - 16, x + 4, base - 13, marble)
    paint_dome(c, x, base - 16, 5, blue, bd)
    c.line(x, base - 22, x, base - 25, GOLD)
    # paired tall white minarets at the facade corners, each with balcony
    # ring and tiny blue cap
    for tx in (x - 13, x + 13):
        c.fill_rect(tx - 1, base - 25, tx + 1, base, marble)
        c.line(tx + 1, base - 25, tx + 1, base, shade)
        c.line(tx - 2, base - 14, tx + 2, base - 14, bd)
        c.fill_poly([(tx - 1, base - 25), (tx, base - 29), (tx + 1, base - 25)], blue)
        c.set(tx, base - 30, GOLD)
    # restrained arched marble windows
    for wx in (x - 9, x + 8):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)
        c.set(wx, base - 6, shade)


def draw_hazrati_imam_mosque(c, x, base):
    """Hazrati Imam Mosque: the 2007 cathedral mosque — a long columned
    terrace, twin blue domes and two exceptionally tall 53m minarets."""
    cream = rgb(226, 204, 160)
    shade = rgb(170, 142, 102)
    blue = rgb(42, 142, 184)
    bd = rgb(28, 100, 142)
    wood = rgb(112, 72, 44)
    # long prayer hall and the carved sandalwood-columned aivan across the
    # front, represented by repeated dark vertical posts
    c.fill_rect(x - 13, base - 8, x + 13, base, cream)
    c.line(x - 13, base - 8, x + 13, base - 8, shade)
    for wx in range(x - 11, x + 12, 2):
        c.line(wx, base - 7, wx, base, wood)
    c.line(x - 13, base - 7, x + 13, base - 7, shade)
    # two prominent blue domes behind the terrace
    for dx in (-5, 5):
        c.fill_rect(x + dx - 3, base - 12, x + dx + 3, base - 8, cream)
        paint_dome(c, x + dx, base - 12, 4, blue, bd)
        c.line(x + dx, base - 17, x + dx, base - 19, GOLD)
    # central portal and dark entry beneath the paired domes
    c.fill_rect(x - 3, base - 11, x + 3, base, cream)
    c.line(x - 3, base - 11, x + 3, base - 11, bd)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    # very tall paired minarets at the outer corners, with twin balconies
    for tx in (x - 14, x + 14):
        c.fill_rect(tx - 1, base - 30, tx + 1, base, cream)
        c.line(tx + 1, base - 30, tx + 1, base, shade)
        c.line(tx - 2, base - 21, tx + 2, base - 21, bd)
        c.line(tx - 2, base - 15, tx + 2, base - 15, bd)
        c.fill_poly([(tx - 1, base - 30), (tx, base - 34), (tx + 1, base - 30)], blue)
        c.set(tx, base - 35, GOLD)


def draw_bunyodkor_stadium(c, x, base):
    """Bunyodkor Stadium: the 34,000-seat bowl ringed by slender sail-like
    canopies — repeating rhomboid fabric fins and a continuous textile roof."""
    concrete = rgb(156, 154, 146)
    dark = rgb(94, 94, 90)
    fabric = rgb(224, 222, 204)
    glass = rgb(70, 126, 156)
    seat = rgb(42, 100, 148)
    # compact football bowl and open dark seating mouth
    c.fill_rect(x - 14, base - 8, x + 14, base, concrete)
    c.fill_rect(x - 12, base - 10, x + 12, base - 8, concrete)
    c.fill_rect(x - 11, base - 8, x + 11, base - 6, INK)
    c.line(x - 10, base - 6, x + 10, base - 6, seat)
    # scalloped textile roof lip — broad shallow arcs rather than a flat lid
    for fx in range(x - 12, x + 12, 4):
        c.line(fx, base - 10, fx + 2, base - 12, fabric)
        c.line(fx + 2, base - 12, fx + 4, base - 10, fabric)
    c.line(x - 13, base - 10, x + 13, base - 10, dark)
    # facade of repeated inclined sail panels: narrow triangular fins whose
    # alternating gaps produce the stadium's petal-like perimeter
    for fx in range(x - 13, x + 14, 3):
        c.line(fx, base - 1, fx + 2, base - 8, fabric)
        c.line(fx + 2, base - 8, fx + 2, base - 1, dark)
    # glass entrance slots below the sails
    for wx in (x - 9, x - 2, x + 5):
        c.fill_rect(wx, base - 4, wx + 2, base, glass)
    c.line(x - 14, base, x + 14, base, dark)


BESPOKE = {
    "tashkent": [
        ("tashkent-tv-tower", draw_tashkent_tv_tower, 20),
        ("amir-timur-monument", draw_amir_timur_monument, 56),
        ("minor-mosque-tashkent", draw_minor_mosque, 94),
        ("hazrati-imam-mosque", draw_hazrati_imam_mosque, 128),
        ("bunyodkor-stadium", draw_bunyodkor_stadium, 162),
    ]
}
