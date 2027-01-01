"""Bespoke landmark portraits for Kigali — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "kigali"


def draw_genocide_memorial(c, x, base):
    """Kigali Genocide Memorial: the remembrance complex — long low
    stone mass graves canopy, peaceful horizontal concrete, the rose
    garden walls."""
    concrete = rgb(210, 204, 194)
    dark = rgb(168, 162, 152)
    width = 22
    x0 = x - width // 2
    # long horizontal memorial mass — calm, low
    c.fill_rect(x0, base - 5, x0 + width, base, concrete)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # the mass-grave canopy slabs — repetitive roof planes
    for sx in range(x0 + 1, x0 + width - 4, 6):
        c.fill_rect(sx, base - 6, sx + 4, base - 5, concrete)
        c.line(sx, base - 6, sx + 4, base - 6, dark)
    # small entry void
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_convention_centre(c, x, base):
    """Kigali Convention Centre: the glowing dome — the great white
    ribbed dome-shell on the glazed drum, nighttime beacon."""
    white = rgb(236, 238, 240)
    dark = rgb(190, 194, 198)
    glass = rgb(110, 146, 170)
    # glazed drum base
    c.fill_rect(x - 9, base - 3, x + 9, base, glass)
    c.line(x - 9, base - 3, x + 9, base - 3, dark)
    # the great ribbed dome — flattened hemisphere with vertical ribs
    c.fill_ellipse(x, base - 3, 9, 6, white)
    for rx in range(x - 7, x + 8, 2):
        c.line(rx, base - 3, rx, base - 8, dark)
    # flattened top
    c.fill_rect(x - 2, base - 9, x + 2, base - 8, white)


def draw_sainte_famille(c, x, base):
    """Sainte-Famille Cathedral: the old red-brick cathedral — gabled
    nave, small bell gable, the 1994 memory."""
    brick = rgb(162, 94, 66)
    dark = rgb(126, 72, 50)
    slate = rgb(96, 100, 108)
    c.fill_rect(x - 8, base - 8, x + 8, base, brick)
    c.fill_poly([(x - 8, base - 8), (x, base - 13), (x + 8, base - 8)], slate)
    for wx in range(x - 6, x + 7, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # small bell gable at the west front
    c.fill_rect(x - 1, base - 15, x + 1, base - 13, brick)
    c.fill_rect(x - 1, base - 14, x + 1, base - 13, INK)
    c.line(x, base - 15, x, base - 17, GOLD)


def draw_amahoro(c, x, base):
    """Amahoro Stadium: the national bowl — continuous ring, sweeping
    white cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_kigali_city_tower(c, x, base):
    """Kigali City Tower: the blue-glass landmark — curved glass slab,
    the city's only true skyscraper."""
    glass = rgb(96, 140, 172)
    dark = rgb(76, 116, 146)
    light = rgb(126, 166, 196)
    # curved glass slab — slightly bulging profile
    c.fill_poly([(x - 4, base), (x - 5, base - 10), (x - 3, base - 20), (x + 3, base - 20), (x + 5, base - 10), (x + 4, base)], glass)
    c.line(x - 4, base, x - 5, base - 10, dark)
    c.line(x + 4, base, x + 5, base - 10, dark)
    # horizontal floor bands
    for wy in range(base - 2, base - 19, -3):
        half = 4 if wy > base - 10 else 3
        c.line(x - half - 1, wy, x + half + 1, wy, dark)
    # crown highlight
    c.line(x - 3, base - 20, x + 3, base - 20, light)


LANDMARKS = [
    ("kigali-genocide-memorial", draw_genocide_memorial, 20),
    ("kigali-convention-centre", draw_convention_centre, 56),
    ("sainte-famille-cathedral", draw_sainte_famille, 94),
    ("amahoro-stadium", draw_amahoro, 130),
    ("kigali-city-tower", draw_kigali_city_tower, 162),
]
