"""Bespoke landmark portraits for Bangui — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "bangui"


def draw_bangui_cathedral(c, x, base):
    """Bangui Cathedral — Notre-Dame: the red-brick cathedral of the
    oubangui — twin towers, gabled nave."""
    brick = rgb(164, 96, 64)
    dark = rgb(128, 72, 48)
    slate = rgb(98, 102, 110)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 11, tx + 3, base, brick)
        c.line(tx, base - 11, tx, base, dark)
        c.fill_rect(tx + 1, base - 8, tx + 2, base - 6, INK)
        c.fill_poly([(tx - 1, base - 11), (tx + 1, base - 14), (tx + 4, base - 11)], slate)
    c.fill_rect(x - 5, base - 8, x + 4, base, brick)
    c.fill_poly([(x - 5, base - 8), (x, base - 12), (x + 4, base - 8)], slate)
    c.fill_circle(x, base - 5, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(64, 48, 34))


def draw_bangui_mosque(c, x, base):
    """Central Mosque, Bangui: the green-domed central mosque — white
    prayer hall, pencil minaret."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 7, base - 5, x + 7, base, white)
    c.line(x - 7, base - 5, x + 7, base - 5, dark)
    paint_dome(c, x, base - 5, 3, green)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    tx = x + 9
    c.fill_rect(tx, base - 12, tx + 1, base, white)
    c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
    c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], green)


def draw_independence_monument(c, x, base):
    """Monument of Independence, Bangui: the liberation marker — tall
    white stele, stepped plaza base, flame relief."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    c.fill_rect(x - 6, base - 1, x + 6, base, white)
    c.fill_rect(x - 4, base - 3, x + 4, base - 1, white)
    c.fill_poly([(x - 2, base - 3), (x - 1, base - 15), (x + 1, base - 15), (x + 2, base - 3)], white)
    c.line(x - 2, base - 3, x - 1, base - 15, dark)
    c.line(x + 2, base - 3, x + 1, base - 15, dark)
    c.fill_poly([(x - 1, base - 13), (x, base - 16), (x + 1, base - 13)], GOLD)


def draw_boganda_stadium(c, x, base):
    """Barthélemy Boganda Stadium: Bangui's open national bowl — uncovered
    terraces with one small covered main stand and tall corner pylons."""
    concrete = rgb(204, 198, 184)
    dark = rgb(150, 144, 132)
    green = rgb(62, 128, 76)
    width = 25
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 5, base - 4, x0 + width - 5, base - 2, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # compact flat canopy only over the central grandstand
    c.fill_rect(x - 5, base - 9, x + 5, base - 8, rgb(224, 220, 208))
    c.line(x - 5, base - 9, x + 5, base - 9, dark)
    for sx in (x - 5, x + 5):
        c.line(sx, base - 8, sx, base - 5, dark)
    # slender corner floodlights
    for fx in (x0, x0 + width):
        c.line(fx, base, fx, base - 11, dark)
        c.line(fx - 1, base - 11, fx + 1, base - 11, rgb(236, 232, 218))


def draw_notre_dame_fatima(c, x, base):
    """Notre-Dame of Fatima Church, Bangui: the modern parish church —
    angular concrete nave, small detached bell tower."""
    concrete = rgb(216, 210, 200)
    dark = rgb(172, 166, 156)
    slate = rgb(98, 102, 110)
    c.fill_poly([(x - 7, base), (x - 6, base - 8), (x, base - 13), (x + 6, base - 8), (x + 7, base)], concrete)
    c.line(x - 6, base - 8, x, base - 13, dark)
    c.line(x, base - 13, x + 6, base - 8, dark)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(66, 54, 42))
    # detached bell tower
    tx = x + 10
    c.fill_rect(tx - 1, base - 10, tx + 1, base, concrete)
    c.fill_rect(tx - 1, base - 8, tx + 1, base - 6, INK)
    c.fill_poly([(tx - 2, base - 10), (tx, base - 13), (tx + 2, base - 10)], slate)


LANDMARKS = [
    ("bangui-cathedral", draw_bangui_cathedral, 20),
    ("central-mosque-bangui", draw_bangui_mosque, 56),
    ("monument-of-independence-bangui", draw_independence_monument, 94),
    ("barthelemy-boganda-stadium", draw_boganda_stadium, 130),
    ("notre-dame-of-fatima-church", draw_notre_dame_fatima, 162),
]
