"""Bespoke landmark portraits for Sri Jayawardenepura Kotte — one file per
city so parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "sri-jayawardenepura-kotte"


def draw_parliament(c, x, base):
    """Sri Lankan Parliament: geoffrey bawa's masterpiece — the island
    complex floating on the diyawanna lake, copper-silver roofs rising
    in stepped terraces above the water, the great central pavilion."""
    copper = rgb(168, 110, 72)
    dark = rgb(134, 84, 54)
    water = rgb(96, 132, 164)
    cream = rgb(232, 224, 204)
    width = 22
    x0 = x - width // 2
    # the lake — water surrounding the island complex
    c.fill_rect(x0 - 1, base - 1, x0 + width + 1, base, water)
    # the island platform
    c.fill_rect(x0, base - 2, x0 + width, base - 1, cream)
    # stepped copper roofs — the floating pavilions
    c.fill_rect(x0 + 1, base - 4, x0 + 6, base - 2, cream)
    c.fill_poly([(x0, base - 4), (x0 + 3, base - 6), (x0 + 7, base - 4)], copper)
    c.fill_rect(x0 + width - 6, base - 4, x0 + width - 1, base - 2, cream)
    c.fill_poly([(x0 + width - 7, base - 4), (x0 + width - 3, base - 6), (x0 + width, base - 4)], copper)
    # the great central pavilion — tallest stepped roof
    c.fill_rect(x - 3, base - 6, x + 3, base - 2, cream)
    c.fill_poly([(x - 4, base - 6), (x, base - 10), (x + 4, base - 6)], copper)
    c.line(x - 4, base - 6, x, base - 10, dark)
    c.line(x, base - 10, x + 4, base - 6, dark)
    c.fill_poly([(x - 2, base - 10), (x, base - 12), (x + 2, base - 10)], copper)


def draw_diyatha_pagoda(c, x, base):
    """Diyatha Uyana Pagoda: the lakeside stupa — the white bubble-dome
    on its stepped terraces, the small spire umbrella, mirrored in the
    waters of the diyawanna."""
    white = rgb(244, 242, 236)
    dark = rgb(198, 196, 190)
    water = rgb(96, 132, 164)
    # water hint
    c.line(x - 7, base, x + 7, base, water)
    # stepped terraces
    c.fill_rect(x - 4, base - 1, x + 4, base, white)
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, white)
    # the white bubble dome — the hemispherical stupa
    c.fill_ellipse(x, base - 2, 3, 3, white)
    c.line(x - 3, base - 3, x + 3, base - 3, dark)
    # the harmika + umbrella spire
    c.fill_rect(x - 1, base - 6, x + 1, base - 5, white)
    c.line(x, base - 6, x, base - 10, dark)
    c.fill_ellipse(x, base - 9, 2, 0, white)
    c.fill_ellipse(x, base - 10, 1, 0, white)


def draw_dipendranatha(c, x, base):
    """Dipendranatha Temple: the hindu kovil of the capital fringe —
    the small gopuram tower, carved tiers of deities, sacred flag."""
    cream = rgb(232, 220, 196)
    dark = rgb(186, 176, 154)
    terra = rgb(168, 98, 66)
    accent = rgb(200, 90, 60)
    # temple mass
    c.fill_rect(x - 5, base - 4, x + 5, base, cream)
    c.line(x - 5, base - 4, x + 5, base - 4, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # the small gopuram — tapering carved tower
    for tier in range(3):
        ty = base - 4 - tier * 3
        w = 3 - tier
        c.fill_rect(x - w, ty - 2, x + w, ty, cream)
        c.line(x - w, ty - 2, x + w, ty - 2, dark)
        # deity row — colorful dots
        for dx in range(x - w + 1, x + w, 2):
            c.set(dx, ty - 1, accent)
    # sacred flag
    c.line(x, base - 10, x, base - 13, dark)
    c.fill_rect(x, base - 13, x + 2, base - 12, accent)


def draw_beddegana(c, x, base):
    """Beddegana Monument: the wetlands memorial — stone slab on its
    plinth amid the marsh boardwalk, ibis country."""
    stone = rgb(208, 196, 172)
    dark = rgb(166, 154, 132)
    green = rgb(104, 140, 92)
    # marsh grass base
    c.line(x - 6, base, x + 6, base, green)
    # plinth
    c.fill_rect(x - 2, base - 1, x + 2, base, stone)
    # the memorial slab — upright monolith
    c.fill_rect(x - 1, base - 7, x + 1, base - 1, stone)
    c.line(x - 1, base - 7, x - 1, base - 1, dark)
    c.line(x + 1, base - 7, x + 1, base - 1, dark)
    # inscription lines
    c.line(x - 1, base - 5, x + 1, base - 5, dark)
    c.line(x - 1, base - 4, x + 1, base - 4, dark)
    # small capstone
    c.fill_poly([(x - 1, base - 7), (x, base - 9), (x + 1, base - 7)], stone)


def draw_jayawardenepura_museum(c, x, base):
    """Jayawardenepura Museum: the capital heritage hall — modernist
    mass, deep entry, flat canopy."""
    cream = rgb(230, 222, 202)
    dark = rgb(184, 176, 156)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    c.fill_rect(x0 - 1, base - 6, x0 + width + 1, base - 5, cream)
    c.line(x0 - 1, base - 6, x0 + width + 1, base - 6, dark)


LANDMARKS = [
    ("sri-lankan-parliament", draw_parliament, 20),
    ("diyatha-uyana-pagoda", draw_diyatha_pagoda, 56),
    ("dipendranatha-temple", draw_dipendranatha, 94),
    ("beddegana-monument", draw_beddegana, 130),
    ("jayawardenepura-museum", draw_jayawardenepura_museum, 162),
]
