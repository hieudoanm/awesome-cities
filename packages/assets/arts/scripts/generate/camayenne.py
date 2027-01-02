"""Bespoke landmark portraits for Camayenne — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "camayenne"


def draw_camayenne_mosque(c, x, base):
    """Camayenne Mosque: the seaside white mosque — central dome, single
    tall minaret, arcaded front."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    c.fill_rect(x - 7, base - 5, x + 5, base, white)
    for ax in range(x - 5, x + 4, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(84, 72, 58))
    paint_dome(c, x - 1, base - 5, 3, white, dark)
    c.line(x - 1, base - 8, x - 1, base - 10, GOLD)
    tx = x + 8
    c.fill_rect(tx, base - 14, tx + 1, base, white)
    c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
    c.fill_poly([(tx - 1, base - 14), (tx, base - 17), (tx + 2, base - 14)], rgb(100, 104, 112))
    c.line(tx, base - 17, tx, base - 19, GOLD)


def draw_camayenne_lighthouse(c, x, base):
    """Camayenne Beach Lighthouse: the white coastal beacon — tapered
    shaft, black lantern, keeper's store at the foot."""
    white = rgb(240, 240, 236)
    dark = rgb(194, 194, 190)
    black = rgb(50, 54, 60)
    c.fill_poly([(x - 2, base), (x - 1, base - 12), (x + 1, base - 12), (x + 2, base)], white)
    c.line(x - 2, base, x - 1, base - 12, dark)
    c.line(x + 2, base, x + 1, base - 12, dark)
    c.fill_rect(x - 2, base - 14, x + 2, base - 12, white)
    c.fill_rect(x - 1, base - 16, x + 1, base - 14, black)
    c.fill_poly([(x - 1, base - 16), (x, base - 18), (x + 1, base - 16)], black)
    # small store building
    c.fill_rect(x + 4, base - 2, x + 8, base, white)
    c.fill_poly([(x + 4, base - 2), (x + 6, base - 4), (x + 8, base - 2)], rgb(150, 90, 64))


def draw_camayenne_cultural_centre(c, x, base):
    """Camayenne Cultural Centre: the modern hall — white block, wide
    overhanging roof, deep veranda."""
    white = rgb(232, 230, 224)
    dark = rgb(188, 186, 180)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, white)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    c.fill_rect(x0 - 2, base - 7, x0 + width + 2, base - 6, white)
    c.line(x0 - 2, base - 7, x0 + width + 2, base - 7, dark)


def draw_hotel_camayenne(c, x, base):
    """Hotel Camayenne Tower: the beachfront hotel slab — white concrete,
    balconied grid, small crown."""
    white = rgb(232, 232, 228)
    dark = rgb(186, 186, 182)
    glass = rgb(110, 146, 170)
    c.fill_rect(x - 4, base - 18, x + 4, base, white)
    c.line(x - 4, base - 18, x - 4, base, dark)
    c.line(x + 4, base - 18, x + 4, base, dark)
    for wy in range(base - 2, base - 17, -3):
        for wx in range(x - 3, x + 4, 2):
            c.set(wx, wy, glass)
    c.fill_rect(x - 3, base - 20, x + 3, base - 18, white)
    c.line(x - 3, base - 20, x + 3, base - 20, dark)


def draw_camayenne_stadium(c, x, base):
    """Camayenne Stadium: the seaside ground of the peninsula — low open ring
    a stone's throw from the surf, palm pairs behind the goals."""
    concrete = rgb(196, 192, 184)
    dark = rgb(152, 148, 142)
    palm = rgb(80, 120, 80)
    width = 22
    x0 = x - width // 2
    # low open ring — modest seaside concrete
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    # single small roof over the honour stand — centre only
    c.fill_rect(x - 3, base - 7, x + 3, base - 4, rgb(226, 228, 230))
    c.line(x - 3, base - 7, x + 3, base - 7, dark)
    # palm pairs behind the goals — leaning silhouettes
    for px in (x0 + 2, x0 + width - 2):
        c.line(px, base, px + 1, base - 6, rgb(120, 90, 60))
        c.fill_circle(px + 1, base - 7, 1, palm)



LANDMARKS = [
    ("camayenne-mosque", draw_camayenne_mosque, 20),
    ("camayenne-beach-lighthouse", draw_camayenne_lighthouse, 56),
    ("camayenne-cultural-centre", draw_camayenne_cultural_centre, 94),
    ("hotel-camayenne-tower", draw_hotel_camayenne, 130),
    ("camayenne-stadium", draw_camayenne_stadium, 162),
]
