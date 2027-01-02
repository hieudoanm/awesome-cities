"""Bespoke landmark portraits for Faisalabad — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "faisalabad"


def draw_gumti_fountain(c, x, base):
    """Gumti Water Fountain: the roundabout monument of the old city —
    the stone gumti canopy, the little domed kiosk where eight bazaars
    radiate from the clock tower's plan."""
    stone = rgb(212, 196, 168)
    dark = rgb(170, 156, 130)
    # the domed kiosk — small canopy on pillars
    for px in (x - 2, x + 2):
        c.fill_rect(px - 1, base - 4, px, base, stone)
    # entablature + little dome
    c.fill_rect(x - 3, base - 5, x + 3, base - 4, stone)
    c.line(x - 3, base - 5, x + 3, base - 5, dark)
    c.fill_ellipse(x, base - 5, 2, 2, rgb(168, 96, 64))
    c.line(x, base - 7, x, base - 9, GOLD)
    # fountain basin + spray at its heart
    c.fill_rect(x - 1, base - 3, x + 1, base - 2, stone)
    c.line(x, base - 3, x, base - 4, rgb(150, 190, 220))


def draw_faisalabad_clock(c, x, base):
    """Clock Tower Faisalabad: the ghanta ghar — the red-brick tower at
    the center of the union-jack city plan, eight bazaars radiating
    from its base."""
    brick = rgb(180, 100, 62)
    dark = rgb(142, 76, 44)
    cream = rgb(232, 222, 200)
    # square brick shaft — staged
    c.fill_rect(x - 2, base - 5, x + 2, base, brick)
    c.fill_rect(x - 1, base - 11, x + 1, base - 5, brick)
    c.line(x - 2, base - 5, x - 2, base, dark)
    c.line(x - 1, base - 11, x - 1, base - 5, dark)
    c.line(x + 1, base - 11, x + 1, base - 5, dark)
    # cream banding
    c.line(x - 1, base - 7, x + 1, base - 7, cream)
    c.line(x - 1, base - 9, x + 1, base - 9, cream)
    # clock face
    c.fill_circle(x, base - 10, 1, INK)
    c.set(x, base - 10, cream)
    # crown — small dome cap
    c.fill_rect(x - 1, base - 12, x + 1, base - 11, brick)
    c.fill_ellipse(x, base - 12, 1, 1, rgb(100, 104, 112))
    c.line(x, base - 13, x, base - 15, GOLD)


def draw_lyallpur_museum(c, x, base):
    """Lyallpur Museum: the district heritage museum — modern brick
    mass, arched entry, flat canopy."""
    brick = rgb(188, 118, 76)
    dark = rgb(150, 88, 54)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, brick)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    c.fill_rect(x0 - 1, base - 6, x0 + width + 1, base - 5, brick)
    c.line(x0 - 1, base - 6, x0 + width + 1, base - 6, dark)


def draw_iqbal_stadium(c, x, base):
    """Iqbal Stadium: Faisalabad's cricket ground — circular concrete
    terraces, the little white pavilion, and very tall floodlight masts."""
    concrete = rgb(204, 199, 188)
    dark = rgb(150, 146, 136)
    white = rgb(232, 229, 218)
    width = 27
    x0 = x - width // 2
    c.fill_ellipse(x, base - 3, 13, 4, concrete)
    c.fill_ellipse(x, base - 3, 9, 2, rgb(72, 132, 76))
    c.line(x0 + 1, base - 3, x0 + width - 1, base - 3, dark)
    # pavilion with pitched roof at the back of the ring
    c.fill_rect(x - 5, base - 8, x + 5, base - 5, white)
    c.fill_poly([(x - 6, base - 8), (x, base - 11), (x + 6, base - 8)], rgb(120, 96, 72))
    c.fill_rect(x - 1, base - 7, x + 1, base - 5, INK)
    # cricket floodlights — four slender lattice poles
    for fx in (x0 + 1, x0 + 5, x0 + width - 6, x0 + width - 1):
        c.line(fx, base, fx, base - 13, dark)
        c.fill_rect(fx - 1, base - 14, fx + 1, base - 13, rgb(238, 236, 224))


def draw_st_thomas(c, x, base):
    """St Thomas Church Faisalabad: the brick gothic parish church —
    pointed windows, small bell gable, cross."""
    brick = rgb(186, 112, 70)
    dark = rgb(148, 84, 50)
    # nave mass
    c.fill_rect(x - 5, base - 5, x + 4, base, brick)
    c.line(x - 5, base - 5, x + 4, base - 5, dark)
    # pitched roof
    c.fill_poly([(x - 5, base - 5), (x - 1, base - 8), (x + 4, base - 5)], rgb(150, 92, 62))
    # pointed gothic windows
    for wx in (x - 3, x + 1):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
        c.set(wx, base - 4, INK)
    # bell gable + cross
    c.fill_rect(x - 1, base - 9, x + 1, base - 8, brick)
    c.set(x, base - 9, INK)
    c.line(x, base - 9, x, base - 12, GOLD)
    c.line(x - 1, base - 11, x + 1, base - 11, GOLD)


LANDMARKS = [
    ("gumti-water-fountain", draw_gumti_fountain, 20),
    ("clock-tower-faisalabad", draw_faisalabad_clock, 56),
    ("lyallpur-museum", draw_lyallpur_museum, 94),
    ("iqbal-stadium", draw_iqbal_stadium, 130),
    ("st-thomas-church-faisalabad", draw_st_thomas, 162),
]
