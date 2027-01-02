"""Bespoke landmark portraits for Abidjan — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "abidjan"


def draw_st_pauls_abidjan(c, x, base):
    """St Paul's Cathedral, Abidjan: the hypermodern masterpiece — vast
    sweeping concrete sail of the nave, the great external cross-beam
    structure rising beside."""
    concrete = rgb(214, 210, 202)
    dark = rgb(172, 168, 160)
    # the sweeping sail — curved triangular plane
    c.fill_poly([(x - 8, base), (x - 2, base - 18), (x + 2, base - 18), (x + 8, base)], concrete)
    c.fill_poly([(x - 6, base), (x - 1, base - 16), (x + 6, base)], dark)
    # the separate campanile cross — tall mast with crossarm
    tx = x + 11
    c.line(tx, base, tx, base - 22, concrete)
    c.line(tx - 2, base - 17, tx + 2, base - 17, concrete)
    c.line(tx - 1, base, tx - 3, base, dark)


def draw_houphouet_boigny_bridge(c, x, base):
    """Félix Houphouët-Boigny Bridge: the lagoon crossing — prestressed
    concrete box girder on slim piers, gentle profile."""
    concrete = rgb(200, 198, 194)
    dark = rgb(160, 158, 154)
    width = 32
    x0 = x - width // 2
    # box girder deck — continuous clean line
    c.fill_rect(x0, base - 5, x0 + width, base - 3, concrete)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    c.line(x0, base - 3, x0 + width, base - 3, dark)
    # slim piers — regularly spaced
    for px in range(x0 + 3, x0 + width, 6):
        c.fill_rect(px, base - 3, px, base, concrete)
    # vehicle hints
    for vx in range(x0 + 2, x0 + width - 1, 7):
        c.set(vx, base - 6, INK)


def draw_grand_mosque_abidjan(c, x, base):
    """Grand Mosque of Abidjan: the modern white mosque — vast central
    dome, twin slim minarets, pointed-arch colonnade."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(70, 126, 96)
    # colonnaded prayer hall
    c.fill_rect(x - 9, base - 6, x + 9, base, white)
    for ax in range(x - 8, x + 8, 2):
        c.fill_rect(ax, base - 4, ax, base, rgb(80, 68, 54))
    # vast central dome
    paint_dome(c, x, base - 6, 4, white, dark)
    c.line(x, base - 10, x, base - 12, GOLD)
    # twin slim minarets
    for tx in (x - 11, x + 10):
        c.fill_rect(tx, base - 14, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
        c.fill_poly([(tx - 1, base - 14), (tx, base - 17), (tx + 2, base - 14)], green)
        c.line(tx, base - 17, tx, base - 19, GOLD)


def draw_la_pyramide(c, x, base):
    """La Pyramide: the brutalist icon — the great concrete A-frame tower,
    its sloped sides stepped with cantilevered floor plates."""
    concrete = rgb(186, 184, 178)
    dark = rgb(146, 144, 138)
    # the great triangular mass — sloped stepped sides
    height = 22
    for row in range(height):
        y = base - row
        half = 7 - int(round(row * 0.32))
        if half < 1:
            half = 1
        c.fill_rect(x - half, y, x + half, y, concrete)
        # cantilevered floor plate edges — horizontal stripes
        if row % 2 == 0:
            c.line(x - half, y, x + half, y, dark)
    # hollow notch near the top — the pyramid's void
    c.fill_rect(x - 1, base - 19, x + 1, base - 16, INK)
    # summit cap
    c.fill_rect(x - 1, base - height - 1, x + 1, base - height, concrete)


def draw_fhb_stadium(c, x, base):
    """Félix Houphouët-Boigny Stadium: the renovated ivorian national bowl —
    sweeping orange ring canopy over all four stands, white bowl, the
    elephants' home in ebimpé."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    orange = rgb(232, 126, 40)
    orange_d = rgb(196, 96, 26)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    # the orange ring canopy — continuous elliptical sweep in the national colour
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, orange)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, orange_d)
    # thin white rim flashing under the canopy
    c.line(x0 + 3, base - 6, x0 + width - 3, base - 6, dark)
    # corner floodlight pylons
    for px in (x0 + 2, x0 + width - 2):
        c.line(px, base - 8, px, base - 12, dark)
        c.set(px, base - 13, INK)

LANDMARKS = [
    ("st-paul-s-cathedral-abidjan", draw_st_pauls_abidjan, 20),
    ("houphouet-boigny-bridge", draw_houphouet_boigny_bridge, 56),
    ("grand-mosque-of-abidjan", draw_grand_mosque_abidjan, 94),
    ("la-pyramide-abidjan", draw_la_pyramide, 130),
    ("felix-houphouet-boigny-stadium", draw_fhb_stadium, 162),
]
