"""Bespoke landmark portraits for Monrovia — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "monrovia"


def draw_monrovia_cathedral(c, x, base):
    """Monrovia Cathedral — Sacred Heart: the white gothic revival —
    gabled nave, single tall spire at the corner."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    slate = rgb(100, 104, 112)
    # gabled nave
    c.fill_rect(x - 8, base - 8, x + 5, base, white)
    c.fill_poly([(x - 8, base - 8), (x - 1, base - 13), (x + 5, base - 8)], slate)
    for wx in range(x - 6, x + 4, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # corner spire — tall slim
    tx = x + 8
    c.fill_rect(tx - 2, base - 13, tx + 2, base, white)
    c.line(tx - 2, base - 13, tx - 2, base, dark)
    c.fill_rect(tx - 1, base - 10, tx + 1, base - 8, INK)
    c.fill_poly([(tx - 3, base - 13), (tx, base - 20), (tx + 3, base - 13)], slate)
    c.line(tx, base - 20, tx, base - 22, GOLD)


def draw_providence_baptist(c, x, base):
    """Providence Baptist Church: the historic white clapboard church —
    steep gable, small tower with the founders' bell."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    slate = rgb(102, 106, 114)
    # clapboard nave — horizontal siding texture
    c.fill_rect(x - 7, base - 7, x + 5, base, white)
    for ly in range(base - 1, base - 7, -2):
        c.line(x - 7, ly, x + 5, ly, dark)
    c.fill_poly([(x - 7, base - 7), (x - 1, base - 12), (x + 5, base - 7)], slate)
    # small tower with open belfry
    tx = x - 8
    c.fill_rect(tx, base - 11, tx + 3, base, white)
    c.fill_rect(tx + 1, base - 10, tx + 2, base - 8, INK)
    c.fill_poly([(tx - 1, base - 11), (tx + 1, base - 15), (tx + 4, base - 11)], slate)
    c.line(tx + 1, base - 15, tx + 1, base - 17, GOLD)


def draw_monrovia_grand_mosque(c, x, base):
    """Monrovia's central mosque: the emerald-and-white Benson Street
    facade, pointed arcade, one slender crescent-crowned minaret."""
    white = rgb(238, 238, 226)
    green = rgb(36, 132, 82)
    dark = rgb(166, 170, 156)
    # multi-storey city facade with green horizontal trim
    c.fill_rect(x - 8, base - 7, x + 5, base, white)
    c.line(x - 8, base - 4, x + 5, base - 4, green)
    c.line(x - 8, base - 7, x + 5, base - 7, green)
    for ax in range(x - 6, x + 4, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, INK)
        c.set(ax, base - 4, INK)
        c.set(ax + 1, base - 4, INK)
    # slim minaret at the corner, banded green and white
    tx = x + 8
    c.fill_rect(tx - 1, base - 14, tx + 1, base, white)
    c.line(tx - 1, base - 9, tx + 1, base - 9, green)
    c.line(tx - 1, base - 5, tx + 1, base - 5, green)
    c.fill_poly([(tx - 2, base - 14), (tx, base - 17), (tx + 2, base - 14)], green)
    c.line(tx, base - 17, tx, base - 19, GOLD)
    c.set(tx + 1, base - 20, GOLD)


def draw_tubman_stadium(c, x, base):
    """Antoinette Tubman Stadium: compact downtown football ground —
    rectangular stands, reddish running track, tiny covered grandstand."""
    concrete = rgb(198, 194, 184)
    dark = rgb(148, 144, 136)
    clay = rgb(170, 92, 56)
    width = 24
    x0 = x - width // 2
    # compact rectangular ground rather than a continuous Olympic ring
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 4, x0 + width - 4, base - 1, clay)
    c.fill_rect(x0 + 6, base - 3, x0 + width - 6, base - 2, rgb(60, 126, 72))
    c.fill_rect(x - 5, base - 8, x + 5, base - 7, rgb(226, 222, 210))
    c.line(x - 5, base - 8, x + 5, base - 8, dark)
    for px in range(x0 + 3, x0 + width - 2, 4):
        c.line(px, base - 5, px, base - 4, dark)


def draw_executive_mansion(c, x, base):
    """Executive Mansion, Liberia: the white state house — columned
    portico, central pediment, long symmetric wings."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    slate = rgb(100, 104, 112)
    width = 22
    x0 = x - width // 2
    # symmetric wings
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    for wx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    # central portico — columns + pediment
    c.fill_rect(x - 4, base - 9, x + 4, base - 7, white)
    for cx in range(x - 3, x + 4, 2):
        c.line(cx, base - 7, cx, base - 1, dark)
    c.fill_poly([(x - 4, base - 9), (x, base - 12), (x + 4, base - 9)], slate)
    c.line(x - 4, base - 9, x, base - 12, dark)
    # rooftop flag
    c.line(x, base - 12, x, base - 15, dark)


LANDMARKS = [
    ("monrovia-cathedral", draw_monrovia_cathedral, 20),
    ("providence-baptist-church", draw_providence_baptist, 56),
    ("monrovia-grand-mosque", draw_monrovia_grand_mosque, 94),
    ("antoinette-tubman-stadium", draw_tubman_stadium, 130),
    ("executive-mansion-liberia", draw_executive_mansion, 162),
]
