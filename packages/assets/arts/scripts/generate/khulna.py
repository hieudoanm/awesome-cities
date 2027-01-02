"""Bespoke landmark portraits for Khulna — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "khulna"


def draw_sixty_dome_mosque(c, x, base):
    """Sixty Dome Mosque — Shat Gombuj: khan jahan ali's masterpiece —
    the vast low fortress-mosque, seventy-seven domes in endless rows,
    massive tapering corner towers — the greatest mosque of bengal."""
    brick = rgb(184, 116, 70)
    dark = rgb(146, 86, 48)
    width = 20
    x0 = x - width // 2
    # the vast low fortress-mass
    c.fill_rect(x0, base - 5, x0 + width, base, brick)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # endless rows of small domes — the seventy-seven cap rhythm
    for dx in range(x0 + 1, x0 + width - 1, 2):
        c.fill_ellipse(dx, base - 5, 1, 1, rgb(158, 94, 54))
    # massive tapering corner towers — the bengal fortress style
    for tx in (x0 - 1, x0 + width - 1):
        c.fill_poly([(tx - 1, base), (tx, base - 8), (tx + 2, base - 8), (tx + 3, base)], brick)
        c.line(tx, base - 8, tx, base - 5, dark)
        c.fill_ellipse(tx + 1, base - 8, 1, 1, rgb(158, 94, 54))
    # arched openings — eleven across the front
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
        c.set(wx, base - 4, INK)


def draw_khan_jahan_shrine(c, x, base):
    """Khan Jahan Ali Shrine: the saint-builder's tomb — white domed
    shrine beside his sacred tank, where the crocodiles of legend were
    fed."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    teal = rgb(84, 140, 132)
    c.fill_rect(x - 4, base - 5, x + 4, base, white)
    c.line(x - 4, base - 5, x + 4, base - 5, dark)
    c.fill_rect(x - 1, base - 7, x + 1, base - 5, white)
    c.fill_ellipse(x, base - 7, 2, 2, rgb(216, 214, 208))
    c.line(x, base - 9, x, base - 11, GOLD)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # the sacred tank — water hint
    c.line(x - 6, base, x - 4, base, teal)
    c.line(x + 4, base, x + 6, base, teal)


def draw_circuit_house(c, x, base):
    """Khulna Circuit House Museum: the colonial dak bungalow — deep
    veranda, hipped roof, brick-and-plaster raj mass."""
    cream = rgb(230, 220, 198)
    dark = rgb(184, 174, 154)
    terra = rgb(168, 98, 66)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx + 1, base - 2, INK)
    c.fill_poly([(x0 - 1, base - 5), (x0 + 3, base - 8), (x0 + width - 3, base - 8), (x0 + width + 1, base - 5)], terra)


def draw_khulna_stadium(c, x, base):
    """Khulna Stadium: Bangladeshi cricket ground — wide green oval, low white
    boundary terraces and a compact raised scoreboard."""
    white = rgb(232, 230, 214)
    concrete = rgb(170, 166, 148)
    green = rgb(58, 132, 72)
    dark = rgb(78, 84, 80)
    c.fill_ellipse(x, base - 4, 15, 5, concrete)
    c.fill_ellipse(x, base - 4, 12, 4, white)
    c.fill_ellipse(x, base - 4, 9, 3, green)
    c.fill_rect(x - 9, base - 4, x + 9, base - 2, green)
    c.fill_rect(x - 4, base - 11, x + 4, base - 8, dark)
    c.fill_rect(x - 3, base - 10, x + 3, base - 9, rgb(220, 210, 160))
    c.line(x - 4, base - 8, x - 4, base - 5, dark)
    c.line(x + 4, base - 8, x + 4, base - 5, dark)

def draw_khulna_clock(c, x, base):
    """Khulna Clock Tower: the civic ghanta ghar — square brick shaft,
    clock crown, pyramid cap."""
    brick = rgb(180, 100, 62)
    dark = rgb(142, 76, 44)
    cream = rgb(232, 222, 200)
    c.fill_rect(x - 2, base - 4, x + 2, base, brick)
    c.fill_rect(x - 1, base - 10, x + 1, base - 4, brick)
    c.line(x - 2, base - 4, x - 2, base, dark)
    c.line(x - 1, base - 10, x - 1, base - 4, dark)
    c.line(x + 1, base - 10, x + 1, base - 4, dark)
    c.line(x - 1, base - 6, x + 1, base - 6, cream)
    c.fill_circle(x, base - 9, 1, INK)
    c.set(x, base - 9, cream)
    c.fill_poly([(x - 2, base - 11), (x, base - 14), (x + 2, base - 11)], rgb(100, 104, 112))


LANDMARKS = [
    ("sixty-dome-mosque", draw_sixty_dome_mosque, 20),
    ("khan-jahan-ali-shrine", draw_khan_jahan_shrine, 56),
    ("khulna-circuit-house-museum", draw_circuit_house, 94),
    ("khulna-stadium", draw_khulna_stadium, 130),
    ("khulna-clock-tower", draw_khulna_clock, 162),
]
