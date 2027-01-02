"""Bespoke landmark portraits for Nicosia — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "nicosia"


def draw_selimiye_nicosia(c, x, base):
    """Selimiye Mosque — the former St Sophia Cathedral: the gothic
    cathedral of the lusignans crowned with ottoman minarets — pointed
    gothic portals, flying buttresses, twin minarets at the west front —
    the most layered building in cyprus."""
    stone = rgb(228, 218, 196)
    dark = rgb(182, 172, 152)
    width = 16
    x0 = x - width // 2
    # the gothic nave mass — flat eastern choir end
    c.fill_rect(x0, base - 7, x0 + width, base, stone)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    # gabled west front — the gothic frontispiece
    c.fill_poly([(x0, base - 7), (x0 + 4, base - 10), (x0 + 8, base - 7)], stone)
    # pointed gothic portal
    c.fill_poly([(x0 + 3, base), (x0 + 4, base - 5), (x0 + 5, base)], INK)
    # flying buttress hints along the flank
    for bx in range(x0 + 9, x0 + width, 4):
        c.line(bx, base - 7, bx + 1, base - 4, dark)
        c.line(bx + 1, base - 4, bx + 1, base, stone)
    # lancet windows
    for wx in range(x0 + 10, x0 + width - 1, 3):
        c.fill_rect(wx, base - 5, wx, base - 3, INK)
    # the twin ottoman minarets — rising from the west front corners
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 14, tx + 1, base, stone)
        c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
        c.fill_poly([(tx - 1, base - 14), (tx, base - 17), (tx + 2, base - 14)], rgb(100, 104, 112))
        c.line(tx, base - 17, tx, base - 19, GOLD)


def draw_kyrenia_gate(c, x, base):
    """Kyrenia Gate: the venetian portal of the north wall — the arched
    stone gate in the circular bastion line, the ottoman arch within
    the venetian mass."""
    stone = rgb(214, 200, 172)
    dark = rgb(172, 158, 132)
    # the massive venetian bastion mass — broad low drum
    c.fill_rect(x - 6, base - 6, x + 6, base, stone)
    c.line(x - 6, base - 6, x + 6, base - 6, dark)
    # coursing — the venetian masonry
    c.line(x - 6, base - 3, x + 6, base - 3, dark)
    # stepped crest
    for cx in range(x - 5, x + 6, 2):
        c.set(cx, base - 7, stone)
    # the arched gate void — deep passage
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 1, base - 5, INK)
    c.set(x + 1, base - 5, INK)


def draw_shacolas(c, x, base):
    """Shacolas Tower: the modernist slab of ledra street — the tall
    concrete-and-glass office tower, observatory crown — nicosia's
    only skyscraper silhouette."""
    concrete = rgb(196, 196, 194)
    dark = rgb(158, 158, 156)
    glass = rgb(110, 146, 170)
    # the tall slab — narrow tower shaft
    c.fill_rect(x - 2, base - 16, x + 2, base, concrete)
    c.line(x - 2, base - 16, x - 2, base, dark)
    c.line(x + 2, base - 16, x + 2, base, dark)
    # glass floor bands
    for ly in range(base - 3, base - 15, -3):
        c.line(x - 2, ly, x + 2, ly, glass)
    # observatory crown — the widening cap
    c.fill_rect(x - 3, base - 18, x + 3, base - 16, concrete)
    c.line(x - 3, base - 18, x + 3, base - 18, dark)
    c.line(x - 3, base - 17, x + 3, base - 17, glass)
    c.line(x, base - 18, x, base - 20, dark)


def draw_nicosia_cathedral(c, x, base):
    """Nicosia Cathedral — St John's: the orthodox cathedral of the
    archbishopric — baroque facade, triple bell gable, red-tiled roof."""
    cream = rgb(236, 228, 210)
    dark = rgb(190, 182, 164)
    terra = rgb(168, 98, 66)
    width = 14
    x0 = x - width // 2
    # baroque facade mass
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # red-tiled roof slope
    c.fill_poly([(x0, base - 6), (x, base - 9), (x0 + width, base - 6)], terra)
    # the triple bell gable — three arched bells rising on the front
    c.fill_rect(x - 2, base - 10, x + 2, base - 9, cream)
    for bx in (x - 2, x, x + 2):
        c.set(bx, base - 10, INK)
    c.line(x - 2, base - 11, x + 2, base - 11, dark)
    c.line(x, base - 11, x, base - 13, GOLD)
    c.line(x - 1, base - 12, x + 1, base - 12, GOLD)
    # arched door
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_gsp_stadium(c, x, base):
    """GSP Stadium: the compact Cypriot national bowl, white grandstand roof curling over blue seats"""
    concrete = rgb(202, 198, 188)
    seat = rgb(54, 96, 150)
    shell = rgb(232, 232, 224)
    accent = rgb(46, 118, 174)
    dark = rgb(118, 122, 126)
    width = 25
    x0 = x - width // 2
    # stepped concrete bowl and colored seat tiers
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, concrete)
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 5, seat)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 4, x0 + width - 4, base - 4, dark)
    # deep cantilevered roof over the main grandstand
    c.fill_poly([(x0 + 3, base - 7), (x0 + width // 2 + 3, base - 11), (x0 + width - 2, base - 8), (x0 + width - 3, base - 7)], shell)
    c.line(x0 + 3, base - 7, x0 + width // 2 + 3, base - 11, dark)
    # identity stripe in the stadium livery
    c.line(x0 + 2, base - 6, x0 + width - 2, base - 6, accent)


LANDMARKS = [
    ("selimiye-mosque-nicosia", draw_selimiye_nicosia, 20),
    ("kyrenia-gate", draw_kyrenia_gate, 56),
    ("shacolas-tower", draw_shacolas, 94),
    ("nicosia-cathedral", draw_nicosia_cathedral, 130),
    ("gsp-stadium", draw_gsp_stadium, 162),
]
