"""Bespoke landmark portraits for Mexico City — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb, paint_dome


CITY_ID = "mexico-city"


def draw_torre_latinoamericana(c, x, base):
    """Torre Latinoamericana: the slender 50s skyscraper — pale shaft with
    strong vertical lines tapering through setbacks to a lattice mast."""
    concrete = rgb(210, 206, 194)
    dark = rgb(164, 160, 148)
    glass = rgb(84, 116, 142)
    height = 34
    top = base - height
    # main shaft with setbacks
    c.fill_rect(x - 4, top + 10, x + 4, base, concrete)
    c.line(x + 4, top + 10, x + 4, base, dark)
    c.fill_rect(x - 3, top + 4, x + 3, top + 10, concrete)
    c.fill_rect(x - 2, top, x + 2, top + 4, concrete)
    c.line(x + 3, top + 4, x + 3, top + 10, dark)
    # strong vertical striping
    for dx in (-2, 0, 2):
        c.line(x + dx, top + 10, x + dx, base, glass)
    c.line(x - 1, top + 4, x - 1, top + 9, glass)
    c.line(x + 1, top + 4, x + 1, top + 9, glass)
    # lattice antenna mast
    c.line(x, top, x, top - 5, INK)
    c.line(x - 1, top - 2, x + 1, top - 2, INK)
    # wide podium
    c.fill_rect(x - 7, base - 2, x + 7, base, concrete)
    c.fill_rect(x - 6, base - 1, x + 6, base, glass)

def draw_bellas_artes(c, x, base):
    """Palacio de Bellas Artes: white Carrara marble — long art-nouveau mass,
    the great orange-yellow tiled dome and lesser domes behind."""
    white = rgb(240, 238, 230)
    dark = rgb(202, 200, 190)
    tile = rgb(222, 168, 64)
    tile_dk = rgb(186, 134, 40)
    width = 28
    x0 = x - width // 2
    # long marble palace block
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # arched entry rhythm + sculpture band
    for ax in range(x0 + 2, x0 + width - 3, 5):
        c.fill_rect(ax, base - 5, ax + 2, base, INK)
        c.set(ax + 1, base - 5, white)
    c.line(x0, base - 8, x0 + width, base - 8, dark)
    # corner cupolas
    for dx in (-11, 11):
        paint_dome(c, x + dx, base - 8, 2, tile, tile_dk)
    # the great tiled dome on drum — orange-yellow scales
    c.fill_rect(x - 4, base - 12, x + 4, base - 8, white)
    paint_dome(c, x, base - 12, 4, tile, tile_dk)
    # scale pattern
    for dx in (-2, 1):
        c.line(x + dx, base - 13, x + dx, base - 15, tile_dk)
    # lantern
    c.fill_rect(x - 1, base - 17, x + 1, base - 16, white)
    paint_dome(c, x, base - 17, 1, tile)
    c.line(x, base - 18, x, base - 19, GOLD)

def draw_basilica_guadalupe(c, x, base):
    """Basílica de Guadalupe: the sweeping hyperbolic tent-roof — a great
    green copper cone curved like a sheltering mantle over the round nave."""
    copper = rgb(96, 150, 118)
    dark = rgb(66, 112, 86)
    width = 26
    x0 = x - width // 2
    height = 12
    # round nave base
    c.fill_rect(x0 + 3, base - 3, x0 + width - 3, base, rgb(214, 208, 194))
    # sweeping curved tent roof — wider at base, curving to the crown
    # cone rows bottom-up with accelerating spread
    spans = [2, 3, 4, 6, 8, 9, 11, 12, 13, 13, 12, 12]
    for i, half in enumerate(spans):
        y = base - height + i
        c.line(x - half, y, x + half, y, copper)
        c.line(x + half - 2, y, x + half, y, dark)
    # crown cross rising off the apex
    c.line(x, base - height, x, base - height - 3, GOLD)
    c.line(x - 1, base - height - 2, x + 1, base - height - 2, GOLD)

def draw_angel_independencia(c, x, base):
    """Ángel de la Independencia: tall stone column on a stepped base, the
    golden winged victory statue catching light at the summit."""
    stone = rgb(216, 204, 180)
    dark = rgb(170, 158, 134)
    gold = rgb(232, 190, 84)
    # stepped circular base
    c.fill_rect(x - 6, base - 1, x + 6, base, dark)
    c.fill_rect(x - 5, base - 3, x + 5, base - 1, stone)
    c.fill_rect(x - 4, base - 5, x + 4, base - 3, stone)
    c.line(x - 5, base - 3, x + 5, base - 3, dark)
    # column shaft
    c.fill_rect(x - 2, base - 20, x + 2, base - 5, stone)
    c.line(x + 2, base - 20, x + 2, base - 5, dark)
    # capital + small platform
    c.fill_rect(x - 3, base - 21, x + 3, base - 20, stone)
    # winged victory — tiny gold figure with spread wings
    sy = base - 22
    c.line(x, sy, x, sy - 3, gold)
    c.line(x - 2, sy - 4, x + 2, sy - 4, gold)
    c.line(x - 1, sy - 3, x - 3, sy - 5, gold)
    c.line(x + 1, sy - 3, x + 3, sy - 5, gold)
    c.set(x, sy - 4, gold)

def draw_museo_soumaya(c, x, base):
    """Museo Soumaya: the shimmering hourglass — asymmetric twisting silvery
    mass sheathed in hexagonal aluminium scales."""
    silver = rgb(198, 206, 214)
    dark = rgb(156, 166, 176)
    light = rgb(228, 234, 240)
    height = 20
    # hourglass profile — narrow waist, flaring top wider than base
    profiles = [5, 4, 4, 3, 3, 2, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 6, 7, 7, 7]
    for i in range(height):
        y = base - i
        half = profiles[i]
        lean = i // 7  # the asymmetric twist
        c.line(x - half + lean, y, x + half + lean, y, silver)
        c.line(x + half + lean - 2, y, x + half + lean, y, dark)
        if i % 3 == 0:
            c.set(x - half + lean, y, light)
    # hexagonal scale texture — dotted offset grid
    for yy in range(base - height + 2, base, 3):
        for xx in range(x - 4, x + 8, 3):
            c.set(xx + (yy % 2), yy, dark)
    # crown rim
    c.line(x - 5 + height // 7, base - height, x + 7 + height // 7, base - height, dark)

LANDMARKS = [
    ("torre-latinoamericana", draw_torre_latinoamericana, 22),
    ("palacio-de-bellas-artes", draw_bellas_artes, 58),
    ("basilica-of-our-lady-of-guadalupe", draw_basilica_guadalupe, 95),
    ("angel-de-la-independencia", draw_angel_independencia, 130),
    ("museo-soumaya", draw_museo_soumaya, 162),
]
