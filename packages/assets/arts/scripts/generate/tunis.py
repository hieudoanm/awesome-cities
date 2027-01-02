"""Bespoke landmark portraits for Tunis — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "tunis"


def draw_zitouna(c, x, base):
    """Zitouna Mosque: the heart of the medina — ancient arcaded prayer
    hall, the square Almohad minaret in carved sandstone."""
    stone = rgb(214, 192, 154)
    dark = rgb(172, 150, 116)
    green = rgb(70, 130, 96)
    # arcaded prayer hall — low wide mass with white dome row
    c.fill_rect(x - 12, base - 5, x + 4, base, stone)
    for ax in range(x - 11, x + 3, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(84, 70, 54))
    # small white domes along the roofline
    for dx in range(x - 10, x + 2, 5):
        paint_dome(c, dx, base - 5, 1, rgb(236, 234, 228), dark)
    # the square minaret — Almohad style, carved panels
    tx = x + 7
    c.fill_rect(tx - 2, base - 16, tx + 2, base, stone)
    c.line(tx - 2, base - 16, tx - 2, base, dark)
    c.line(tx + 2, base - 16, tx + 2, base, dark)
    # carved panel bands
    for py in range(base - 6, base - 14, -4):
        c.fill_rect(tx - 1, py, tx + 1, py + 1, dark)
    # green tiled lantern + finial
    c.fill_rect(tx - 2, base - 19, tx + 2, base - 16, green)
    c.line(tx, base - 19, tx, base - 21, GOLD)


def draw_st_vincent_de_paul(c, x, base):
    """Cathedral of St Vincent de Paul: the striped moorish-gothic
    basilica — yellow and white banded facade, twin crenellated towers."""
    yellow = rgb(226, 196, 120)
    cream = rgb(240, 234, 214)
    dark = rgb(182, 152, 92)
    # striped facade — alternating bands
    c.fill_rect(x - 7, base - 10, x + 7, base, cream)
    for band in range(base - 2, base - 10, -2):
        c.line(x - 7, band, x + 7, band, yellow)
    # twin crenellated towers
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 13, tx + 3, base, cream)
        c.line(tx, base - 13, tx, base, dark)
        c.line(tx + 3, base - 13, tx + 3, base, dark)
        for cx in range(tx, tx + 4, 2):
            c.set(cx, base - 14, cream)
    # central gable + rose
    c.fill_poly([(x - 4, base - 10), (x, base - 14), (x + 4, base - 10)], cream)
    c.fill_circle(x, base - 7, 1, rgb(100, 130, 168))
    # horseshoe-arch portal
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(80, 66, 50))


def draw_bab_el_bahr(c, x, base):
    """Bab el Bahr: the sea gate — cream-coloured triumphal city gate,
    three arches, crenellated parapet, small green dome lookouts."""
    cream = rgb(232, 222, 198)
    dark = rgb(188, 176, 152)
    green = rgb(70, 130, 96)
    width = 18
    x0 = x - width // 2
    # gate mass
    c.fill_rect(x0, base - 9, x0 + width, base, cream)
    # three arches — tall center, lower sides
    c.fill_rect(x - 1, base - 5, x + 1, base, rgb(72, 58, 44))
    c.fill_circle(x, base - 5, 1, rgb(72, 58, 44))
    for ax in (x0 + 2, x0 + width - 4):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(72, 58, 44))
    # crenellated parapet
    for cx in range(x0, x0 + width + 1, 2):
        c.set(cx, base - 10, cream)
    # small green cupolas at the corners
    for tx in (x0 + 1, x0 + width - 2):
        paint_dome(c, tx, base - 9, 1, green, rgb(50, 100, 74))


def draw_bardo(c, x, base):
    """Bardo National Museum: the beylical palace — long white arcaded
    facade, central pedimented court entrance, tiled roof."""
    white = rgb(236, 230, 216)
    dark = rgb(190, 184, 170)
    terra = rgb(170, 96, 70)
    width = 24
    x0 = x - width // 2
    # long facade — two-storey arcade
    c.fill_rect(x0, base - 9, x0 + width, base, white)
    for ax in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(ax, base - 4, ax + 1, base - 1, rgb(80, 68, 54))
        c.fill_rect(ax, base - 8, ax + 1, base - 6, rgb(80, 68, 54))
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # central pediment entrance
    c.fill_poly([(x - 3, base - 9), (x, base - 12), (x + 3, base - 9)], white)
    c.line(x - 3, base - 9, x, base - 12, dark)
    # tiled roofline
    c.line(x0, base - 9, x0 + width, base - 9, terra)


def draw_rades(c, x, base):
    """Stade Olympique de Radès: the vast Olympic oval — blue seating
    tiers and the sweeping white roof carried on external cantilever arms."""
    concrete = rgb(204, 202, 194)
    blue = rgb(52, 100, 176)
    white = rgb(232, 232, 226)
    dark = rgb(150, 150, 144)
    width = 30
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 6, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 5, x0 + width - 4, base - 3, blue)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # the elliptical floating roof ribbon
    c.fill_ellipse(x, base - 9, 14, 2, white)
    c.line(x0 + 1, base - 9, x0 + width - 1, base - 9, dark)
    # repeated cantilever ribs outside the drum
    for rx in range(x0 + 3, x0 + width - 2, 3):
        c.line(rx, base - 9, rx + 1, base - 6, dark)


LANDMARKS = [
    ("zitouna-mosque", draw_zitouna, 20),
    ("cathedral-of-st-vincent-de-paul", draw_st_vincent_de_paul, 56),
    ("bab-el-bahr-gate", draw_bab_el_bahr, 94),
    ("bardo-national-museum", draw_bardo, 130),
    ("stade-olympique-rades", draw_rades, 162),
]
