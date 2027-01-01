"""Bespoke landmark portraits for Lisbon — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, INK, rgb


CITY_ID = "lisbon"


def draw_jeronimos_monastery(c, x, base):
    """Jerónimos Monastery: the long Manueline limestone facade — repeating
    cloister arches, dense rows of windows, ornate central portal and a rhythm
    of little pinnacles along the parapet."""
    stone = rgb(224, 205, 164)
    dark = rgb(166, 144, 106)
    shade = rgb(116, 98, 72)
    width = 34
    x0 = x - width // 2
    # long low monastic body
    c.fill_rect(x0, base - 14, x0 + width, base, stone)
    # dark cloister arcade along the ground floor
    for ax in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(ax, base - 6, ax + 1, base - 1, INK)
        c.set(ax, base - 7, INK)
        c.set(ax + 1, base - 7, INK)
    # upper rectangular windows
    for wx in range(x0 + 2, x0 + width - 1, 5):
        c.fill_rect(wx, base - 12, wx + 1, base - 9, INK)
    # vertical buttress strips
    for bx in range(x0, x0 + width + 1, 6):
        c.line(bx, base - 14, bx, base, dark)
    # elaborate central south portal projection
    c.fill_rect(x - 3, base - 17, x + 3, base, stone)
    c.line(x - 3, base - 17, x - 3, base, dark)
    c.line(x + 3, base - 17, x + 3, base, dark)
    c.fill_rect(x - 1, base - 8, x + 1, base, INK)
    c.fill_circle(x, base - 8, 2, INK)
    c.fill_rect(x - 2, base - 20, x + 2, base - 17, stone)
    c.fill_poly([(x - 2, base - 20), (x, base - 23), (x + 2, base - 20)], stone)
    c.line(x - 2, base - 20, x, base - 23, dark)
    c.line(x, base - 23, x + 2, base - 20, dark)
    # parapet and dense manueline pinnacles
    c.fill_rect(x0 - 1, base - 15, x0 + width + 1, base - 14, dark)
    for px in range(x0 + 1, x0 + width, 4):
        c.fill_rect(px, base - 17, px, base - 15, stone)
        c.fill_poly([(px - 1, base - 17), (px, base - 19), (px + 1, base - 17)], stone)
    c.fill_poly([(x - 1, base - 23), (x, base - 25), (x + 1, base - 23)], GOLD)


def draw_belem_tower(c, x, base):
    """Belém Tower: the Manueline river fort — broad lower bastion with small
    domed bartizans, a slender crenellated keep and a tiny upper watchtower."""
    stone = rgb(218, 199, 158)
    dark = rgb(158, 136, 96)
    shade = rgb(108, 92, 70)
    # tagus waterline
    c.fill_rect(x - 14, base - 1, x + 14, base, rgb(55, 106, 142))
    c.line(x - 13, base - 1, x + 13, base - 1, rgb(96, 156, 184))
    # broad hexagonal bastion
    c.fill_poly([(x - 12, base), (x - 10, base - 8), (x + 10, base - 8), (x + 12, base)], stone)
    c.line(x - 10, base - 8, x + 10, base - 8, dark)
    # battlements on the bastion
    for bx in range(x - 9, x + 10, 4):
        c.fill_rect(bx, base - 10, bx + 1, base - 8, stone)
    # corner bartizans: little rounded sentry turrets
    for tx in (x - 9, x + 9):
        c.fill_rect(tx - 1, base - 13, tx + 1, base - 8, stone)
        c.fill_circle(tx, base - 13, 2, stone)
        c.set(tx, base - 15, GOLD)
        c.line(tx - 1, base - 11, tx + 1, base - 11, dark)
    # slender rectangular keep rising behind
    c.fill_rect(x - 5, base - 25, x + 5, base - 8, stone)
    c.line(x - 5, base - 25, x - 5, base - 8, dark)
    c.line(x + 5, base - 25, x + 5, base - 8, dark)
    # gothic windows and balcony slit
    c.fill_rect(x - 2, base - 15, x + 2, base - 12, INK)
    c.fill_rect(x - 1, base - 21, x + 1, base - 18, INK)
    c.line(x - 4, base - 16, x + 4, base - 16, shade)
    # keep battlements
    for bx in range(x - 5, x + 5, 3):
        c.fill_rect(bx, base - 27, bx + 1, base - 25, stone)
    # small upper watchtower with cupola
    c.fill_rect(x - 2, base - 31, x + 2, base - 27, stone)
    c.fill_circle(x, base - 31, 2, stone)
    c.set(x, base - 34, GOLD)
    c.set(x, base - 29, INK)


def draw_sao_jorge_castle(c, x, base):
    """São Jorge Castle: the hilltop moorish fortress — rugged crenellated
    walls climbing over a green mound, square towers of differing heights and
    a proud central keep."""
    stone = rgb(172, 126, 82)
    dark = rgb(116, 82, 56)
    green = rgb(78, 118, 66)
    # steep castle hill
    c.fill_poly([(x - 17, base), (x - 10, base - 7), (x, base - 9), (x + 12, base - 6), (x + 17, base)], green)
    c.line(x - 10, base - 7, x, base - 9, dark)
    # curtain wall following the slope
    c.fill_poly([(x - 13, base - 2), (x - 10, base - 13), (x + 9, base - 15), (x + 13, base - 3), (x + 10, base), (x - 10, base)], stone)
    # battlement teeth along irregular top
    for bx, by in ((-12, -13), (-9, -14), (-6, -14), (-3, -15), (0, -15), (3, -15), (6, -15), (9, -14)):
        c.fill_rect(x + bx, base + by - 2, x + bx + 1, base + by, stone)
    # left and right square towers
    for tx, h in ((x - 10, 20), (x + 8, 18)):
        c.fill_rect(tx - 3, base - h, tx + 3, base - 6, stone)
        c.line(tx - 3, base - h, tx - 3, base - 6, dark)
        c.line(tx + 3, base - h, tx + 3, base - 6, dark)
        for bx in range(tx - 3, tx + 3, 2):
            c.fill_rect(bx, base - h - 2, bx, base - h, stone)
        c.fill_rect(tx - 1, base - h + 5, tx, base - h + 8, INK)
    # taller central keep
    c.fill_rect(x - 4, base - 24, x + 4, base - 8, stone)
    c.line(x - 4, base - 24, x - 4, base - 8, dark)
    c.line(x + 4, base - 24, x + 4, base - 8, dark)
    for bx in range(x - 4, x + 4, 2):
        c.fill_rect(bx, base - 26, bx, base - 24, stone)
    c.fill_rect(x - 1, base - 18, x + 1, base - 15, INK)
    # main gate carved into the wall
    c.fill_rect(x - 2, base - 6, x + 2, base, INK)
    c.fill_circle(x, base - 6, 2, INK)


def draw_cristo_rei(c, x, base):
    """Cristo Rei: the monumental Christ figure across the Tagus — a tall
    tapered concrete pedestal carrying the small but unmistakable statue with
    arms stretched wide in a cross silhouette."""
    concrete = rgb(180, 174, 154)
    dark = rgb(122, 116, 100)
    statue = rgb(216, 210, 190)
    # broad stepped base and tall tapered pedestal
    c.fill_rect(x - 8, base - 2, x + 8, base, concrete)
    c.fill_poly([(x - 5, base - 2), (x - 3, base - 27), (x + 3, base - 27), (x + 5, base - 2)], concrete)
    c.line(x - 4, base - 3, x - 2, base - 27, dark)
    c.line(x + 4, base - 3, x + 2, base - 27, dark)
    # recessed vertical slit emphasizes the shaft's height
    c.fill_rect(x - 1, base - 22, x, base - 7, dark)
    # capital platform under the statue
    c.fill_rect(x - 5, base - 29, x + 5, base - 27, concrete)
    c.line(x - 5, base - 29, x + 5, base - 29, dark)
    # christ: tiny torso and head, arms held straight out horizontally
    c.fill_rect(x - 1, base - 36, x + 1, base - 29, statue)
    c.fill_circle(x, base - 37, 1, statue)
    c.fill_rect(x - 8, base - 35, x + 8, base - 34, statue)
    # slight drooping hands and robe shadow
    c.set(x - 8, base - 33, statue)
    c.set(x + 8, base - 33, statue)
    c.line(x, base - 35, x, base - 30, dark)

def draw_25_de_abril_bridge(c, x, base):
    """25 de Abril Bridge: Lisbon's red suspension bridge — two tall steel
    portals, sweeping main cables and a dense harp of vertical suspenders
    above the Tagus."""
    red = rgb(188, 62, 48)
    dark = rgb(120, 38, 32)
    water = rgb(55, 106, 142)
    # water and deck
    c.fill_rect(x - 18, base - 1, x + 18, base, water)
    c.line(x - 17, base - 1, x + 17, base - 1, rgb(96, 156, 184))
    c.fill_rect(x - 17, base - 7, x + 17, base - 5, red)
    c.line(x - 17, base - 7, x + 17, base - 7, dark)
    # two tall red portal towers with cross-bracing
    for tx in (x - 9, x + 9):
        c.fill_rect(tx - 2, base - 28, tx, base - 5, red)
        c.fill_rect(tx + 1, base - 28, tx + 2, base - 5, red)
        c.line(tx - 2, base - 20, tx + 2, base - 20, dark)
        c.line(tx - 2, base - 13, tx + 2, base - 13, dark)
        c.line(tx - 2, base - 28, tx + 2, base - 20, dark)
        c.line(tx + 2, base - 28, tx - 2, base - 20, dark)
    # suspension cable: pixel parabola dipping low at midspan
    for i in range(-17, 18):
        y = base - 18 - int((i * i) / 34)
        if y < base - 27:
            y = base - 27
        c.set(x + i, y, red)
        if i % 3 == 0:
            c.line(x + i, y, x + i, base - 7, red)
    # anchor side cables
    c.line(x - 17, base - 18, x - 13, base - 23, red)
    c.line(x + 17, base - 18, x + 13, base - 23, red)
    # tiny deck traffic
    for wx in range(x - 14, x + 15, 7):
        c.fill_rect(wx, base - 9, wx + 2, base - 8, INK)


LANDMARKS = [
    ("jeronimos-monastery", draw_jeronimos_monastery, 20),
    ("belem-tower", draw_belem_tower, 56),
    ("sao-jorge-castle", draw_sao_jorge_castle, 94),
    ("cristo-rei", draw_cristo_rei, 130),
    ("25-de-abril-bridge", draw_25_de_abril_bridge, 162),
]
