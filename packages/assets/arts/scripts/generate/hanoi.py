"""Bespoke landmark portraits for Hanoi — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, INK, rgb


CITY_ID = "hanoi"


def draw_ho_chi_minh_mausoleum(c, x, base):
    """Ho Chi Minh Mausoleum: the severe gray granite cube — massive stepped
    roof terraces, deep square colonnade and stark ceremonial symmetry."""
    stone = rgb(154, 154, 142)
    light = rgb(194, 192, 176)
    dark = rgb(86, 88, 82)
    # wide ceremonial plinth
    c.fill_rect(x - 16, base - 1, x + 16, base, dark)
    c.fill_rect(x - 14, base - 3, x + 14, base - 1, stone)
    # monumental cuboid body — broad and low, the severe horizontal massing
    c.fill_rect(x - 14, base - 15, x + 14, base - 3, stone)
    c.line(x - 14, base - 15, x - 14, base - 3, dark)
    c.line(x + 14, base - 15, x + 14, base - 3, dark)
    # recessed colonnade across the front: deep shadow, bright square pillars
    c.fill_rect(x - 10, base - 12, x + 10, base - 3, INK)
    for cx in range(x - 9, x + 10, 4):
        c.fill_rect(cx, base - 12, cx + 1, base - 3, light)
    # thin wide roof slabs stepping up — flat terraces, never a pediment
    c.fill_rect(x - 15, base - 17, x + 15, base - 15, light)
    c.line(x - 15, base - 17, x + 15, base - 17, dark)
    c.fill_rect(x - 11, base - 20, x + 11, base - 17, stone)
    c.line(x - 11, base - 20, x + 11, base - 20, dark)
    c.fill_rect(x - 7, base - 23, x + 7, base - 20, light)
    c.line(x - 7, base - 23, x + 7, base - 23, dark)
    c.fill_rect(x - 4, base - 24, x + 4, base - 23, dark)
    # small central inscription mark
    c.fill_rect(x - 2, base - 18, x + 2, base - 17, dark)


def draw_temple_of_literature(c, x, base):
    """Temple of Literature: the Khue Van pavilion ideal — red lacquered wooden
    columns, four arched openings, layered tiled roofs with gracefully lifted
    corners and a small upper attic."""
    red = rgb(164, 52, 38)
    cream = rgb(210, 184, 134)
    roof = rgb(62, 78, 72)
    dark = rgb(38, 46, 42)
    # low platform
    c.fill_rect(x - 14, base - 1, x + 14, base, cream)
    # four red pillars and open dark bays
    for px in (x - 11, x - 4, x + 4, x + 11):
        c.fill_rect(px - 1, base - 13, px + 1, base, red)
    for px in (x - 7, x, x + 7):
        c.fill_rect(px - 2, base - 8, px + 2, base - 1, INK)
        c.fill_circle(px, base - 8, 2, INK)
    # broad lower roof: concave sweep with hard-lifted eave corners — the
    # curved tile silhouette that makes it vietnamese, not a generic shed
    c.fill_poly([(x - 15, base - 13), (x - 7, base - 18), (x + 7, base - 18), (x + 15, base - 13)], roof)
    c.line(x - 15, base - 13, x - 7, base - 18, dark)
    c.line(x + 7, base - 18, x + 15, base - 13, dark)
    for sx in (-1, 1):
        c.set(x + sx * 15, base - 14, roof)
        c.set(x + sx * 16, base - 15, roof)
        c.set(x + sx * 16, base - 16, roof)
        c.set(x + sx * 17, base - 17, dark)
    # tile course shadow lines following the roof slope
    c.line(x - 13, base - 14, x - 7, base - 17, dark)
    c.line(x + 7, base - 17, x + 13, base - 14, dark)
    # upper attic and second curved roof
    c.fill_rect(x - 6, base - 24, x + 6, base - 18, cream)
    c.fill_rect(x - 2, base - 23, x + 2, base - 19, INK)
    c.fill_poly([(x - 9, base - 24), (x, base - 30), (x + 9, base - 24)], roof)
    c.line(x - 9, base - 24, x, base - 30, dark)
    c.line(x, base - 30, x + 9, base - 24, dark)
    for sx in (-1, 1):
        c.set(x + sx * 9, base - 25, roof)
        c.set(x + sx * 10, base - 26, roof)
        c.set(x + sx * 10, base - 27, roof)
        c.set(x + sx * 11, base - 28, dark)
    c.line(x, base - 30, x, base - 33, GOLD)


def draw_turtle_tower(c, x, base):
    """Turtle Tower: the tiny tiered tower on Hoan Kiem Lake — island mound,
    arched lower openings, stacked shrinking rooms and curved tiled roofs."""
    stone = rgb(178, 156, 112)
    dark = rgb(104, 82, 58)
    roof = rgb(62, 82, 70)
    water = rgb(48, 100, 128)
    # lake and little island
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    c.line(x - 14, base - 1, x + 14, base - 1, rgb(94, 150, 174))
    c.fill_ellipse(x, base - 2, 10, 3, rgb(88, 104, 62))
    # lower square tower storey with three arches
    c.fill_rect(x - 7, base - 12, x + 7, base - 2, stone)
    for ax in (x - 5, x, x + 5):
        c.fill_rect(ax - 1, base - 8, ax + 1, base - 2, INK)
        c.fill_circle(ax, base - 8, 1, INK)
    # three shrinking tiers and flaring curved roofs
    for tier in range(3):
        bottom = base - 12 - tier * 7
        top = bottom - 5
        half = 6 - tier
        c.fill_rect(x - half, top, x + half, bottom, stone)
        c.fill_rect(x - 1, top + 2, x + 1, bottom - 1, INK)
        rw = half + 3
        c.fill_poly([(x - rw, top), (x, top - 3), (x + rw, top)], roof)
        c.line(x - rw, top, x, top - 3, dark)
        c.line(x, top - 3, x + rw, top, dark)
        c.set(x - rw - 1, top - 1, roof)
        c.set(x + rw + 1, top - 1, roof)
    c.line(x, base - 32, x, base - 35, GOLD)


def draw_long_bien_bridge(c, x, base):
    """Long Bien Bridge: the historic rusty steel cantilever bridge — repeated
    triangular truss spans, riveted red-brown ironwork and a narrow deck above
    the Red River."""
    rust = rgb(148, 72, 44)
    dark = rgb(88, 44, 32)
    water = rgb(52, 98, 122)
    # broad river strip
    c.fill_rect(x - 18, base - 1, x + 18, base, water)
    c.line(x - 17, base - 1, x + 17, base - 1, rgb(92, 146, 170))
    # low narrow deck and stone piers
    c.fill_rect(x - 17, base - 8, x + 17, base - 6, rust)
    for px in (x - 12, x, x + 12):
        c.fill_rect(px - 1, base - 6, px + 1, base, dark)
    # warren truss: alternating triangles sharing vertices, single-weight
    # ironwork with open sky inside the lattice — the doubled-stroke version
    # read as a solid band
    for sx in range(x - 16, x + 12, 8):
        peak = sx + 4
        c.line(sx, base - 8, peak, base - 16, rust)
        c.line(peak, base - 16, sx + 8, base - 8, rust)
        # verticals at the peaks — the riveted posts
        c.line(peak, base - 16, peak, base - 8, dark)
    # top chord ties the peaks; single mid chord is enough structure
    c.line(x - 16, base - 16, x + 16, base - 16, dark)
    c.line(x - 16, base - 17, x + 16, base - 17, rust)
    # tiny train silhouette on deck
    c.fill_rect(x - 3, base - 10, x + 6, base - 8, INK)
    c.fill_circle(x + 5, base - 10, 1, INK)


def draw_thang_long_citadel(c, x, base):
    """Thang Long Citadel: the imperial citadel's signature flag tower — broad
    stepped brick pyramid, arched openings, upper lookout tier and red flag —
    anchored by a crenellated fortress wall."""
    brick = rgb(158, 86, 54)
    dark = rgb(98, 54, 38)
    red = rgb(204, 42, 34)
    # fortress wall across the bottom
    c.fill_rect(x - 14, base - 6, x + 14, base, brick)
    for bx in range(x - 14, x + 14, 4):
        c.fill_rect(bx, base - 8, bx + 1, base - 6, brick)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    # stepped pyramid stages of the flag tower
    c.fill_rect(x - 9, base - 12, x + 9, base - 6, brick)
    c.fill_rect(x - 7, base - 18, x + 7, base - 12, brick)
    c.fill_rect(x - 5, base - 24, x + 5, base - 18, brick)
    for yy in (base - 12, base - 18, base - 24):
        c.line(x - 8, yy, x + 8, yy, dark)
    # small arched niches in each stage
    for yy, half in ((base - 9, 1), (base - 15, 1), (base - 21, 1)):
        c.fill_rect(x - half, yy, x + half, yy + 2, INK)
    # octagonal lookout/upper tower and flag mast
    c.fill_rect(x - 3, base - 31, x + 3, base - 24, brick)
    c.line(x - 3, base - 31, x - 3, base - 24, dark)
    c.line(x + 3, base - 31, x + 3, base - 24, dark)
    c.fill_rect(x - 4, base - 33, x + 4, base - 31, dark)
    c.line(x, base - 33, x, base - 43, dark)
    # red vietnamese flag streaming right
    c.fill_poly([(x, base - 42), (x + 8, base - 40), (x, base - 37)], red)
    c.set(x + 3, base - 40, GOLD)


LANDMARKS = [
    ("ho-chi-minh-mausoleum", draw_ho_chi_minh_mausoleum, 20),
    ("temple-of-literature", draw_temple_of_literature, 56),
    ("turtle-tower", draw_turtle_tower, 94),
    ("long-bien-bridge", draw_long_bien_bridge, 130),
    ("thang-long-citadel", draw_thang_long_citadel, 164),
]
