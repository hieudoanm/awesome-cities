"""Bespoke landmark portraits for Nairobi — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, WHITE, GOLD, CONCRETE_DARK, rgb, paint_dome


CITY_ID = "nairobi"


def draw_times_tower(c, x, base):
    """Times Tower: tall slab office tower with the strong vertical striping
    and setback crown — Nairobi's clocktower-in-the-sky."""
    concrete = rgb(200, 188, 164)
    dark = rgb(154, 142, 120)
    glass = rgb(72, 110, 136)
    height = 30
    top = base - height
    # slab
    c.fill_rect(x - 5, top, x + 5, base, concrete)
    c.fill_rect(x + 3, top, x + 5, base, dark)
    # strong vertical striping
    for dx in (-4, -2, 0, 2):
        c.line(x + dx, top + 1, x + dx, base - 1, glass)
    # podium
    c.fill_rect(x - 8, base - 3, x + 8, base, concrete)
    c.fill_rect(x - 7, base - 2, x + 7, base - 1, glass)
    # crown band + mast
    c.fill_rect(x - 5, top - 1, x + 5, top + 1, dark)
    c.line(x, top - 1, x, top - 4, INK)

def draw_jamia_mosque(c, x, base):
    """Jamia Mosque Nairobi: white prayer hall with the silver central dome
    and twin striped minarets framing a recessed arched front."""
    white = rgb(240, 240, 232)
    dark = rgb(202, 202, 192)
    green = rgb(38, 122, 86)
    width = 22
    x0 = x - width // 2
    c.fill_rect(x0, base - 9, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # triple arched front
    for ax in range(x0 + 2, x0 + width - 4, 6):
        c.fill_rect(ax, base - 5, ax + 2, base, INK)
        c.set(ax + 1, base - 5, white)
    # green banding accent
    c.line(x0, base - 8, x0 + width, base - 8, green)
    # central silver dome
    c.fill_rect(x - 3, base - 11, x + 3, base - 9, white)
    paint_dome(c, x, base - 11, 3, rgb(196, 206, 212), CONCRETE_DARK)
    c.line(x, base - 14, x, base - 15, GOLD)
    # twin striped minarets
    for mx in (x0 - 2, x0 + width + 2):
        c.fill_rect(mx - 1, base - 20, mx + 1, base, white)
        for by in range(base - 17, base - 4, 5):
            c.line(mx - 1, by, mx + 1, by, green)
        c.line(mx - 2, base - 15, mx + 2, base - 15, white)
        paint_dome(c, mx, base - 20, 1, rgb(196, 206, 212))
        c.line(mx, base - 21, mx, base - 23, GOLD)

def draw_parliament_nairobi(c, x, base):
    """Parliament Buildings Nairobi: colonnaded civic block with a central
    clock tower in warm stone."""
    stone = rgb(214, 190, 150)
    dark = rgb(168, 144, 106)
    width = 26
    x0 = x - width // 2
    # main block
    c.fill_rect(x0, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # colonnade rhythm
    for cxn in range(x0 + 2, x0 + width - 2, 4):
        c.line(cxn, base - 6, cxn, base - 1, dark)
    # parapet
    c.line(x0, base - 9, x0 + width, base - 9, stone)
    # central clock tower
    c.fill_rect(x - 2, base - 17, x + 2, base - 8, stone)
    c.line(x + 2, base - 17, x + 2, base - 8, dark)
    c.fill_rect(x - 1, base - 15, x + 1, base - 13, WHITE)
    c.set(x, base - 14, INK)
    # pyramid cap + flag
    for i in range(3):
        c.line(x - 2 + i, base - 18 - i, x + 2 - i, base - 18 - i, rgb(104, 84, 60))
    c.line(x, base - 21, x, base - 24, INK)
    c.line(x, base - 24, x + 2, base - 23, rgb(26, 26, 26))

def draw_uhuru_monument(c, x, base):
    """Uhuru Gardens monument: the independence obelisk on broad ceremonial
    steps, a slim tapering needle."""
    stone = rgb(212, 204, 186)
    dark = rgb(166, 158, 140)
    # wide ceremonial steps
    c.fill_rect(x - 7, base - 1, x + 7, base, dark)
    c.fill_rect(x - 5, base - 2, x + 5, base - 1, stone)
    # tapering obelisk
    height = 20
    for i in range(height):
        y = base - 3 - i
        half = max(0, 2 - i // 8)
        c.line(x - half, y, x + half, y, stone)
        c.set(x + half, y, dark)
    c.line(x, base - 3 - height, x, base - 5 - height, stone)

def draw_kicc(c, x, base):
    """KICC Nairobi: the cylindrical drum tower capped by a wide saucer disc,
    on a flared cone plinth — Nairobi's unmistakable silhouette."""
    concrete = rgb(186, 172, 148)
    dark = rgb(142, 128, 106)
    glass = rgb(96, 130, 148)
    height = 26
    top = base - height
    # flared cone plinth
    for i in range(5):
        span = 4 + i
        y = base - 4 + i
        c.line(x - span, y, x + span, y, concrete)
    # cylindrical shaft
    c.fill_rect(x - 3, top + 5, x + 3, base - 5, concrete)
    c.fill_rect(x + 1, top + 5, x + 3, base - 5, dark)
    # vertical ribs
    for dx in (-2, 0):
        c.line(x + dx, top + 5, x + dx, base - 5, dark)
    # helipad saucer — the wide disc ring near the top
    c.fill_rect(x - 7, top + 2, x + 7, top + 4, concrete)
    c.line(x - 7, top + 4, x + 7, top + 4, dark)
    c.line(x - 6, top + 1, x + 6, top + 1, dark)
    # glazed lantern band above the disc
    c.fill_rect(x - 2, top - 1, x + 2, top + 1, glass)
    c.line(x, top - 2, x, top - 3, INK)

LANDMARKS = [
    ("times-tower", draw_times_tower, 24),
    ("jamia-mosque", draw_jamia_mosque, 62),
    ("parliament-buildings", draw_parliament_nairobi, 100),
    ("uhuru-gardens-monument", draw_uhuru_monument, 136),
    ("kenyatta-international-convention-centre", draw_kicc, 164),
]
