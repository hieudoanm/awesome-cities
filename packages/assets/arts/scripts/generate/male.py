"""Bespoke landmark portraits for Male — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "male"


def draw_hukuru_miskiy(c, x, base):
    """Hukuru Miskiy — the Old Friday Mosque: the coral-stone wonder of
    1658 — carved coral walls, tiered roof of the island style, the
    intricate coral-carved minaret — the oldest mosque of the atolls."""
    coral = rgb(238, 232, 216)
    dark = rgb(192, 186, 170)
    wood = rgb(140, 96, 60)
    width = 14
    x0 = x - width // 2
    # coral-stone mass
    c.fill_rect(x0, base - 5, x0 + width, base, coral)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # coral carving hint — fine banding courses
    c.line(x0, base - 3, x0 + width, base - 3, dark)
    # the tiered island roof — double-hipped stack
    c.fill_poly([(x0 - 1, base - 5), (x0 + 2, base - 8), (x0 + width - 2, base - 8), (x0 + width + 1, base - 5)], wood)
    c.fill_poly([(x0 + 2, base - 8), (x0 + 4, base - 10), (x0 + width - 4, base - 10), (x0 + width - 2, base - 8)], wood)
    c.line(x0 + 4, base - 10, x0 + width - 4, base - 10, dark)
    # arched coral windows
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # the coral-carved minaret — separate slender tower
    tx = x0 + width + 1
    c.fill_rect(tx, base - 11, tx + 1, base, coral)
    c.line(tx, base - 5, tx + 1, base - 5, dark)
    c.line(tx, base - 8, tx + 1, base - 8, dark)
    c.fill_poly([(tx - 1, base - 11), (tx, base - 13), (tx + 2, base - 11)], wood)


def draw_grand_friday(c, x, base):
    """Grand Friday Mosque Male: the golden dome of the islamic centre —
    the vast white mass crowned by the great gilded dome, the tallest
    structure of the island city."""
    white = rgb(244, 242, 236)
    dark = rgb(198, 196, 190)
    gold = rgb(228, 190, 84)
    width = 16
    x0 = x - width // 2
    # the vast white mass — the islamic centre block
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.line(x0, base - 8, x0 + width, base - 8, dark)
    c.line(x0, base - 8, x0, base, dark)
    c.line(x0 + width, base - 8, x0 + width, base, dark)
    # tall arched windows
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(wx, base - 5, wx, base - 2, INK)
        c.set(wx, base - 6, INK)
    # the great golden dome — dominating the island skyline
    c.fill_rect(x - 2, base - 10, x + 2, base - 8, white)
    c.fill_ellipse(x, base - 10, 3, 2, gold)
    c.line(x - 2, base - 10, x - 2, base - 11, rgb(196, 158, 60))
    c.line(x + 2, base - 10, x + 2, base - 11, rgb(196, 158, 60))
    c.line(x, base - 12, x, base - 14, GOLD)


def draw_tsunami_monument(c, x, base):
    """Tsunami Monument: the wave memorial of the 2004 ocean — steel
    spiraling ribbons rising like the wave itself, small spheres riding
    the curl."""
    steel = rgb(200, 206, 212)
    dark = rgb(162, 168, 174)
    sea = rgb(70, 110, 148)
    # sea base
    c.fill_rect(x - 5, base - 1, x + 5, base, sea)
    # the spiral ribbons — curling vertical bands twisting upward
    c.fill_poly([(x - 2, base - 1), (x - 3, base - 7), (x - 1, base - 12), (x, base - 7), (x, base - 1)], steel)
    c.fill_poly([(x + 1, base - 1), (x + 2, base - 6), (x + 1, base - 10), (x, base - 6), (x - 1, base - 1)], steel)
    c.line(x - 3, base - 7, x - 1, base - 12, dark)
    c.line(x + 2, base - 6, x + 1, base - 10, dark)
    # small spheres riding the spiral
    c.fill_circle(x - 1, base - 9, 0, steel)
    c.fill_circle(x + 1, base - 7, 0, steel)
    c.fill_circle(x, base - 12, 0, steel)


def draw_islamic_centre(c, x, base):
    """Male Islamic Centre: the ministry-and-mosque complex — white
    modernist mass, small dome, flag of the republic."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    for wx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    # small dome
    c.fill_ellipse(x, base - 6, 2, 1, rgb(216, 214, 208))
    c.line(x, base - 7, x, base - 9, GOLD)
    # the republic's flag
    fx = x0 + width - 1
    c.line(fx, base - 6, fx, base - 11, rgb(110, 110, 110))
    c.fill_rect(fx, base - 11, fx + 2, base - 9, rgb(200, 50, 50))
    c.set(fx, base - 10, rgb(60, 140, 90))


def draw_male_stadium(c, x, base):
    """Male National Stadium: Rasmee Dhandu boxed into the dense island city —
    faded compact concrete stands around one precious patch of grass."""
    concrete = rgb(174, 168, 154)
    dark = rgb(104, 102, 94)
    yellow = rgb(192, 150, 56)
    blue = rgb(64, 112, 150)
    grass = rgb(58, 128, 72)
    c.fill_rect(x - 13, base - 6, x + 13, base, concrete)
    c.fill_rect(x - 11, base - 5, x + 11, base - 1, dark)
    c.fill_rect(x - 9, base - 4, x + 9, base - 2, grass)
    c.line(x - 12, base - 5, x + 12, base - 5, yellow)
    c.line(x - 12, base - 3, x + 12, base - 3, blue)
    c.fill_rect(x - 7, base - 9, x + 7, base - 6, concrete)
    c.line(x - 7, base - 9, x + 7, base - 9, dark)
    for bx in (x - 15, x + 15):
        c.fill_rect(bx - 1, base - 12, bx + 1, base, rgb(132, 140, 146))
        c.line(bx - 1, base - 8, bx + 1, base - 8, dark)

LANDMARKS = [
    ("hukuru-miskiy-mosque", draw_hukuru_miskiy, 20),
    ("grand-friday-mosque-male", draw_grand_friday, 56),
    ("tsunami-monument", draw_tsunami_monument, 94),
    ("male-islamic-centre", draw_islamic_centre, 130),
    ("male-national-stadium", draw_male_stadium, 162),
]
