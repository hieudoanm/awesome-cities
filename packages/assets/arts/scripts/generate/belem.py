"""Bespoke landmark portraits for Belem — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_basilica_de_nazare(c, x, base):
    """Basilica de Nazare: the great pilgrimage basilica of the Cirio —
    neoclassical front with twin square towers flanking a columned
    portico, all in cream with a small central dome."""
    cream = rgb(238, 226, 200)
    dark = rgb(198, 184, 156)
    c.fill_rect(x - 10, base - 8, x + 10, base, cream)
    c.line(x - 10, base, x + 10, base, dark)
    # twin square towers with arched belfries and small pyramids
    for tx in (x - 10, x + 7):
        c.fill_rect(tx, base - 13, tx + 3, base, cream)
        c.fill_rect(tx, base - 11, tx + 1, base - 9, INK)
        c.fill_poly(
            [(tx - 1, base - 13), (tx + 1, base - 16), (tx + 4, base - 13)],
            rgb(150, 128, 100),
        )
        c.set(tx + 1, base - 17, GOLD)
    # columned portico and pediment between the towers
    c.fill_rect(x - 4, base - 7, x + 4, base, rgb(168, 150, 120))
    for cx in range(x - 3, x + 4, 2):
        c.line(cx, base - 7, cx, base, cream)
    c.fill_poly(
        [(x - 5, base - 8), (x, base - 12), (x + 5, base - 8)],
        cream,
    )
    c.line(x - 5, base - 8, x, base - 12, dark)
    c.line(x, base - 12, x + 5, base - 8, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # small central dome rising behind the pediment
    c.fill_circle(x, base - 14, 2, rgb(172, 150, 118))
    c.set(x, base - 16, GOLD)


def draw_teatro_da_paz(c, x, base):
    """Teatro da Paz: Belem's rubber-boom opera house — neoclassical front
    with columned loggia, arched windows and the cream-white facade."""
    cream = rgb(240, 232, 214)
    dark = rgb(200, 190, 170)
    c.fill_rect(x - 9, base - 8, x + 9, base, cream)
    c.line(x - 9, base - 8, x + 9, base - 8, dark)
    c.line(x - 9, base, x + 9, base, dark)
    # arched windows in the upper register
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
        c.set(wx, base - 7, INK)
    # ground floor loggia columns
    c.fill_rect(x - 8, base - 3, x + 8, base, rgb(170, 158, 136))
    for cx in range(x - 7, x + 8, 2):
        c.line(cx, base - 3, cx, base, cream)
    # low attic with balustrade studs
    for wx in range(x - 8, x + 9, 3):
        c.set(wx, base - 9, dark)


def draw_forte_do_presepio(c, x, base):
    """Forte do Presepio: the little river-fort at Belem's founding site —
    low whitewashed ramparts with angled corner bastions and the small
    chapel-like casa inside."""
    white = rgb(234, 230, 218)
    dark = rgb(192, 186, 172)
    # low rampart with sloped stepped profile
    c.fill_rect(x - 10, base - 4, x + 10, base, white)
    c.fill_rect(x - 12, base - 2, x - 10, base, white)
    c.fill_rect(x + 10, base - 2, x + 12, base, white)
    c.line(x - 10, base - 4, x + 10, base - 4, dark)
    # crenellation studs along the parapet
    for wx in range(x - 9, x + 10, 3):
        c.set(wx, base - 5, white)
        c.set(wx, base - 5, dark)
    # the small garrison house inside with its pitched roof
    c.fill_rect(x - 3, base - 8, x + 3, base - 4, white)
    c.fill_poly(
        [(x - 4, base - 8), (x, base - 11), (x + 4, base - 8)],
        rgb(150, 96, 64),
    )
    c.set(x, base - 6, INK)
    # gate
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def draw_belem_cathedral(c, x, base):
    """Belem Cathedral: the plain colonial cathedral on the old square —
    simple whitewashed facade, triangular pediment, paired corner bell
    turrets with cupolas."""
    white = rgb(236, 232, 222)
    dark = rgb(194, 188, 176)
    c.fill_rect(x - 9, base - 8, x + 9, base, white)
    c.line(x - 9, base, x + 9, base, dark)
    # corner turrets with small cupolas
    for tx in (x - 9, x + 6):
        c.fill_rect(tx, base - 11, tx + 3, base, white)
        c.fill_rect(tx, base - 10, tx + 1, base - 8, INK)
        c.fill_circle(tx + 1, base - 13, 2, rgb(160, 140, 112))
        c.set(tx + 1, base - 15, GOLD)
    # pedimented centre
    c.fill_poly(
        [(x - 5, base - 8), (x, base - 12), (x + 5, base - 8)],
        white,
    )
    c.line(x - 5, base - 8, x, base - 12, dark)
    c.line(x, base - 12, x + 5, base - 8, dark)
    # three doorways
    for px in (x - 4, x, x + 4):
        c.fill_rect(px - 1, base - 3, px, base, INK)
    c.fill_rect(x - 1, base - 6, x + 1, base - 5, INK)


def draw_estadio_mangueirao(c, x, base):
    """Mangueirao: Belem's great oval bowl — continuous curving stands
    under a light rim roof, floodlight pylons at the rim."""
    concrete = rgb(184, 178, 166)
    dark = rgb(142, 136, 124)
    # the oval ring
    c.fill_rect(x - 15, base - 7, x + 15, base, concrete)
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    c.line(x - 15, base - 4, x + 15, base - 4, dark)
    c.fill_rect(x - 16, base - 5, x - 15, base - 3, concrete)
    c.fill_rect(x + 15, base - 5, x + 16, base - 3, concrete)
    # continuous light rim roof
    c.fill_rect(x - 14, base - 9, x + 14, base - 8, rgb(218, 212, 200))
    c.line(x - 14, base - 9, x + 14, base - 9, dark)
    # rim floodlights
    for fx in (x - 12, x - 4, x + 4, x + 12):
        c.set(fx, base - 10, rgb(240, 238, 230))


BESPOKE = {
    "belem": [
        ("basilica-de-nazare", draw_basilica_de_nazare, 20),
        ("teatro-da-paz", draw_teatro_da_paz, 56),
        ("forte-do-presepio", draw_forte_do_presepio, 94),
        ("belem-cathedral", draw_belem_cathedral, 130),
        ("estadio-mangueirao", draw_estadio_mangueirao, 162),
    ]
}
