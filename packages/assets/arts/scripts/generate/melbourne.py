"""Bespoke landmark portraits for Melbourne — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "melbourne"


def draw_flinders_street(c, x, base):
    """Flinders Street Station: the Edwardian ochre facade — long arched
    frontage, the corner clock tower and the great green copper dome,
    row of clocks over the entry."""
    ochre = rgb(204, 166, 96)
    dark = rgb(164, 128, 70)
    copper = rgb(96, 146, 122)
    width = 32
    x0 = x - width // 2
    # long arched frontage
    c.fill_rect(x0, base - 7, x0 + width, base, ochre)
    for ax in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(78, 62, 44))
        c.set(ax, base - 5, rgb(78, 62, 44))
    # banded rustication
    c.line(x0, base - 2, x0 + width, base - 2, dark)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    # the corner dome — green copper on its octagonal drum
    c.fill_rect(x - 5, base - 10, x + 1, base - 7, ochre)
    c.fill_ellipse(x - 2, base - 10, 3, 3, copper)
    c.line(x - 2, base - 13, x - 2, base - 15, INK)
    c.set(x - 2, base - 16, GOLD)
    # small clock tower at the far end
    c.fill_rect(x0 + width - 4, base - 12, x0 + width - 1, base - 7, ochre)
    c.fill_circle(x0 + width - 2, base - 10, 1, rgb(240, 240, 230))
    c.fill_poly([(x0 + width - 5, base - 12), (x0 + width - 2, base - 15), (x0 + width, base - 12)], rgb(96, 92, 100))


def draw_eureka_tower(c, x, base):
    """Eureka Tower: the dark glass slab with the 24-carat gold crown —
    top floors plated in gold, split by the thin red accent line."""
    glass = rgb(64, 76, 92)
    dark = rgb(46, 56, 70)
    gold = rgb(226, 184, 84)
    gd = rgb(186, 146, 56)
    red = rgb(196, 52, 52)
    height = 44
    top = base - height
    # dark glass shaft, slight taper
    for i in range(height - 10):
        y = base - i
        half = 5 - i // 16
        c.line(x - half, y, x + half, y, glass)
        if i % 6 == 0:
            c.line(x - half, y, x + half, y, dark)
    # gold crown — the top ten floors plated
    c.fill_rect(x - 5, top + 4, x + 5, top + 10, gold)
    c.line(x - 5, top + 4, x + 5, top + 4, gd)
    # the red accent stripe cutting the gold zone
    c.line(x - 5, top + 7, x + 5, top + 7, red)
    # white edge fins
    c.line(x - 5, top + 4, x - 5, base, rgb(200, 204, 208))
    c.set(x, top + 2, INK)


def draw_shrine_of_remembrance(c, x, base):
    """Shrine of Remembrance: the classical memorial cube — Doric colonnade
    on a stepped podium, crowned by the stepped pyramid roof."""
    stone = rgb(216, 208, 188)
    dark = rgb(176, 168, 150)
    width = 24
    x0 = x - width // 2
    # stepped podium
    c.fill_rect(x0 - 2, base - 1, x0 + width + 2, base, stone)
    c.fill_rect(x0 - 1, base - 2, x0 + width + 1, base - 1, stone)
    # colonnade cube — pillars all around
    c.fill_rect(x0 + 1, base - 9, x0 + width - 1, base - 2, stone)
    for wx in range(x0 + 2, x0 + width - 2, 3):
        c.line(wx, base - 8, wx, base - 3, dark)
    # stepped pyramid roof — the ziggurat cap
    for i, half in enumerate((9, 7, 5, 3, 1)):
        y = base - 10 - i
        c.line(x - half, y, x + half, y, stone)
        c.line(x - half, y, x + half, y, dark if i % 2 else stone)


def draw_mcg(c, x, base):
    """Melbourne Cricket Ground: the colossal bowl — sweeping triple-deck
    stands ring, the great light towers on their distinctive angled
    lattice masts."""
    white = rgb(224, 226, 228)
    dark = rgb(180, 184, 190)
    steel = rgb(140, 144, 150)
    width = 34
    x0 = x - width // 2
    # tiered bowl — three stand bands stepping back
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, white)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 4, white)
    c.fill_rect(x0 + 6, base - 9, x0 + width - 6, base - 7, white)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 5, x0 + width - 4, base - 5, dark)
    # open pitch mouth
    c.fill_rect(x0 + 8, base - 11, x0 + width - 8, base - 9, rgb(78, 148, 82))
    # the light towers — tall lattice masts leaning over the rim
    for mx in (x0 + 3, x0 + width - 3):
        lean = 2 if mx < x else -2
        c.line(mx, base - 4, mx + lean, base - 18, steel)
        c.fill_rect(mx + lean - 1, base - 20, mx + lean + 2, base - 18, rgb(238, 240, 226))


def draw_st_pauls_melbourne(c, x, base):
    """St Paul's Cathedral, Melbourne: sandstone Gothic — the triple spires
    (great central spire flanked by western towers), banded polychrome
    stonework."""
    stone = rgb(200, 172, 128)
    dark = rgb(160, 134, 96)
    slate = rgb(100, 104, 112)
    # nave with banded stonework
    c.fill_rect(x - 9, base - 9, x + 9, base, stone)
    c.line(x - 9, base - 4, x + 9, base - 4, dark)
    c.line(x - 9, base - 7, x + 9, base - 7, dark)
    # lancet windows
    for wx in (x - 6, x, x + 6):
        c.line(wx, base - 2, wx, base - 5, INK)
    # western twin towers
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 13, tx + 3, base, stone)
        c.fill_poly([(tx - 1, base - 13), (tx + 1, base - 19), (tx + 4, base - 13)], slate)
    # the great central spire — tallest, octagonal
    c.fill_rect(x - 2, base - 15, x + 2, base - 9, stone)
    c.fill_poly([(x - 2, base - 15), (x, base - 26), (x + 2, base - 15)], slate)
    c.line(x, base - 26, x, base - 28, INK)


LANDMARKS = [
    ("flinders-street-railway-station", draw_flinders_street, 20),
    ("eureka-tower", draw_eureka_tower, 56),
    ("shrine-of-remembrance", draw_shrine_of_remembrance, 94),
    ("melbourne-cricket-ground", draw_mcg, 130),
    ("st-paul-s-cathedral-melbourne", draw_st_pauls_melbourne, 162),
]
