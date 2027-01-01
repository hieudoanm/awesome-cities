"""Bespoke landmark portraits for Sucre — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_sucre_cathedral(c, x, base):
    """Sucre Cathedral: the white cathedral of the constitutional
    capital — baroque facade with twin towers, the clock of the
    independence era, tiled dome hints."""
    white = rgb(240, 238, 230)
    dark = rgb(198, 194, 184)
    c.fill_rect(x - 9, base - 9, x + 9, base, white)
    c.line(x - 9, base, x + 9, base, dark)
    # twin towers with tiled pyramid caps
    for tx in (x - 9, x + 7):
        c.fill_rect(tx, base - 14, tx + 2, base, white)
        c.fill_rect(tx, base - 12, tx + 1, base - 10, INK)
        c.fill_poly(
            [(tx - 1, base - 14), (tx + 1, base - 17), (tx + 3, base - 14)],
            rgb(150, 96, 64),
        )
        c.set(tx + 1, base - 18, GOLD)
    # central clock face and gable
    c.fill_circle(x, base - 11, 1, INK)
    c.fill_poly(
        [(x - 4, base - 9), (x, base - 13), (x + 4, base - 9)],
        white,
    )
    c.line(x - 4, base - 9, x, base - 13, dark)
    c.line(x, base - 13, x + 4, base - 9, dark)
    # triple arched doors
    for px in (x - 4, x, x + 4):
        c.fill_rect(px - 1, base - 3, px, base, INK)


def draw_convento_recoleta(c, x, base):
    """Convento de la Recoleta: the franciscan convent overlooking Sucre —
    the long white arched colonnade of the mirador cloister, tiled roof,
    bell gable."""
    white = rgb(240, 238, 230)
    dark = rgb(198, 194, 184)
    tile = rgb(158, 92, 60)
    # long low colonnade wing
    c.fill_rect(x - 11, base - 5, x + 11, base, white)
    c.line(x - 11, base, x + 11, base, dark)
    # the arched mirador colonnade — repeated arches
    for wx in range(x - 10, x + 10, 3):
        c.fill_rect(wx, base - 3, wx + 1, base, INK)
        c.set(wx, base - 4, INK)
    # tiled roof line
    c.fill_rect(x - 12, base - 6, x + 12, base - 5, tile)
    # small bell gable at the centre
    c.fill_rect(x - 1, base - 10, x + 1, base - 6, white)
    c.fill_rect(x, base - 9, x, base - 8, INK)
    c.fill_poly(
        [(x - 2, base - 10), (x, base - 12), (x + 2, base - 10)],
        tile,
    )
    c.set(x, base - 13, GOLD)


def draw_palacio_de_la_glorieta(c, x, base):
    """Palacio de la Glorieta: the eclectic fairy-tale villa of Sucre —
    a riot of little towers and turrets, pink render, the miniature
    castle of the prince and princess."""
    pink = rgb(222, 160, 140)
    dark = rgb(182, 120, 100)
    slate = rgb(110, 104, 96)
    # main villa body
    c.fill_rect(x - 8, base - 7, x + 8, base, pink)
    c.line(x - 8, base, x + 8, base, dark)
    # the riot of turrets — three little towers at different heights
    c.fill_rect(x - 8, base - 11, x - 6, base, pink)
    c.fill_poly(
        [(x - 9, base - 11), (x - 7, base - 15), (x - 5, base - 11)],
        slate,
    )
    c.fill_rect(x - 1, base - 13, x + 1, base, pink)
    c.fill_poly(
        [(x - 2, base - 13), (x, base - 18), (x + 2, base - 13)],
        slate,
    )
    c.set(x, base - 19, GOLD)
    c.fill_rect(x + 6, base - 10, x + 8, base, pink)
    c.fill_poly(
        [(x + 5, base - 10), (x + 7, base - 14), (x + 9, base - 10)],
        slate,
    )
    # arched windows and door
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)
        c.set(wx, base - 6, INK)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_casa_de_la_libertad(c, x, base):
    """Casa de la Libertad: the house of Bolivian independence — the
    white colonial facade on the plaza, arched entrance, small balcony,
    restrained and historic."""
    white = rgb(238, 236, 228)
    dark = rgb(196, 192, 182)
    c.fill_rect(x - 9, base - 8, x + 9, base, white)
    c.line(x - 9, base, x + 9, base, dark)
    # upper windows with small iron balconies
    for wx in range(x - 7, x + 8, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
        c.line(wx - 1, base - 4, wx + 2, base - 4, dark)
    # arched entrance and flanking doors
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.set(x - 1, base - 4, INK)
    c.set(x + 1, base - 4, INK)
    for px in (x - 6, x + 5):
        c.fill_rect(px, base - 2, px + 1, base, INK)
    # low parapet and central crest
    c.line(x - 9, base - 8, x + 9, base - 8, dark)
    c.set(x, base - 9, GOLD)


def draw_estadio_olimpico_patria(c, x, base):
    """Estadio Olimpico Patria: Sucre's stadium in the thin air — open
    concrete ring, covered west stand, pylons."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 14, base - 6, x + 14, base, concrete)
    c.line(x - 14, base - 2, x + 14, base - 2, dark)
    c.line(x - 14, base - 4, x + 14, base - 4, dark)
    c.fill_rect(x - 12, base - 9, x + 2, base - 8, rgb(218, 212, 200))
    c.line(x - 12, base - 9, x + 2, base - 9, dark)
    for fx in (x - 16, x + 16):
        c.line(fx, base, fx, base - 13, dark)
        c.fill_rect(fx - 1, base - 15, fx + 1, base - 13, rgb(240, 238, 230))


BESPOKE = {
    "sucre": [
        ("sucre-cathedral", draw_sucre_cathedral, 20),
        ("convento-de-la-recoleta", draw_convento_recoleta, 56),
        ("palacio-de-la-glorieta", draw_palacio_de_la_glorieta, 94),
        ("casa-de-la-libertad", draw_casa_de_la_libertad, 130),
        ("estadio-olimpico-patria", draw_estadio_olimpico_patria, 162),
    ]
}
