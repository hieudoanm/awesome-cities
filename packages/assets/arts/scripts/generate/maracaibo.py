"""Bespoke landmark portraits for Maracaibo — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_basilica_chiquinquira(c, x, base):
    """Basilica de Nuestra Senora de Chiquinquira: Maracaibo's Marian
    basilica — twin substantial towers with arched belfry tiers, cream
    facade, central pediment."""
    cream = rgb(234, 220, 194)
    dark = rgb(192, 176, 148)
    c.fill_rect(x - 9, base - 9, x + 9, base, cream)
    c.line(x - 9, base, x + 9, base, dark)
    # twin towers, two arched tiers
    for tx in (x - 9, x + 7):
        c.fill_rect(tx, base - 15, tx + 2, base, cream)
        c.fill_rect(tx, base - 13, tx + 1, base - 11, INK)
        c.fill_rect(tx, base - 8, tx + 1, base - 6, INK)
        c.fill_poly(
            [(tx - 1, base - 15), (tx + 1, base - 18), (tx + 3, base - 15)],
            rgb(140, 112, 82),
        )
        c.set(tx + 1, base - 19, GOLD)
    # central pediment and deep portal
    c.fill_poly(
        [(x - 4, base - 9), (x, base - 12), (x + 4, base - 9)],
        cream,
    )
    c.line(x - 4, base - 9, x, base - 12, dark)
    c.line(x, base - 12, x + 4, base - 9, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_circle(x, base - 7, 1, INK)


def draw_ponte_urdaneta(c, x, base):
    """Puente General Rafael Urdaneta: the great lake crossing — five
    cable-stayed spans marching across Maracaibo's strait, the tall
    A-frame pylons and their fan cables."""
    water = rgb(64, 106, 142)
    concrete = rgb(204, 198, 186)
    dark = rgb(154, 148, 136)
    # the lake strip
    c.fill_rect(x - 16, base - 1, x + 16, base, water)
    # the deck
    c.fill_rect(x - 16, base - 4, x + 16, base - 3, concrete)
    c.line(x - 16, base - 4, x + 16, base - 4, dark)
    # repeated A-frame pylons with fan cables — the rhythm is the subject
    for px in (x - 12, x, x + 12):
        c.line(px - 1, base - 4, px, base - 12, concrete)
        c.line(px + 1, base - 4, px, base - 12, concrete)
        c.line(px, base - 12, px, base - 13, dark)
        for i in range(2):
            c.line(px, base - 11 + i * 2, px - 3 - i * 2, base - 4, dark)
            c.line(px, base - 11 + i * 2, px + 3 + i * 2, base - 4, dark)


def draw_teatro_baralt(c, x, base):
    """Teatro Baralt: Maracaibo's historic playhouse — republican facade
    with columned loggia, arched upper windows, triangular pediment."""
    cream = rgb(232, 220, 194)
    dark = rgb(190, 176, 148)
    c.fill_rect(x - 8, base - 9, x + 8, base, cream)
    c.line(x - 8, base - 9, x + 8, base - 9, dark)
    c.line(x - 8, base, x + 8, base, dark)
    # arched upper windows
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 7, wx + 1, base - 5, INK)
        c.set(wx, base - 8, INK)
    # columned loggia
    c.fill_rect(x - 6, base - 4, x + 6, base, rgb(162, 148, 120))
    for cx in range(x - 5, x + 6, 2):
        c.line(cx, base - 4, cx, base, cream)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # pediment
    c.fill_poly(
        [(x - 5, base - 9), (x, base - 13), (x + 5, base - 9)],
        cream,
    )
    c.line(x - 5, base - 9, x, base - 13, dark)
    c.line(x, base - 13, x + 5, base - 9, dark)


def draw_estadio_jose_romero(c, x, base):
    """Estadio Jose Encarnacion Romero: Maracaibo's big football bowl —
    continuous ring in the tropical heat, partial roof, pylons."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 14, base - 6, x + 14, base, concrete)
    c.line(x - 14, base - 2, x + 14, base - 2, dark)
    c.line(x - 14, base - 4, x + 14, base - 4, dark)
    c.fill_rect(x - 12, base - 9, x + 2, base - 8, rgb(216, 210, 198))
    c.line(x - 12, base - 9, x + 2, base - 9, dark)
    for fx in (x - 16, x + 16):
        c.line(fx, base, fx, base - 13, dark)
        c.fill_rect(fx - 1, base - 15, fx + 1, base - 13, rgb(240, 238, 230))


def draw_palacio_de_los_condores(c, x, base):
    """Palacio de los Condores: Maracaibo's government palace — ornate
    eclectic facade, arched entrance portico, corner cupolas."""
    cream = rgb(230, 214, 186)
    dark = rgb(188, 170, 140)
    c.fill_rect(x - 9, base - 8, x + 9, base, cream)
    c.line(x - 9, base, x + 9, base, dark)
    # two registers of arched windows
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
        c.fill_rect(wx, base - 3, wx + 1, base - 1, INK)
    c.line(x - 9, base - 4, x + 9, base - 4, dark)
    # corner cupolas
    for tx in (x - 8, x + 7):
        c.fill_circle(tx, base - 9, 2, rgb(150, 128, 100))
        c.set(tx, base - 11, GOLD)
    # central arched portico with small pediment
    c.fill_rect(x - 2, base - 4, x + 2, base, rgb(160, 142, 112))
    for cx in (x - 1, x + 1):
        c.line(cx, base - 4, cx, base, cream)
    c.fill_rect(x, base - 2, x, base, INK)
    c.fill_poly(
        [(x - 3, base - 8), (x, base - 11), (x + 3, base - 8)],
        cream,
    )
    c.line(x - 3, base - 8, x, base - 11, dark)
    c.line(x, base - 11, x + 3, base - 8, dark)


BESPOKE = {
    "maracaibo": [
        ("basilica-de-nuestra-senora-de-chiquinquira", draw_basilica_chiquinquira, 20),
        ("puente-general-rafael-urdaneta", draw_ponte_urdaneta, 56),
        ("teatro-baralt", draw_teatro_baralt, 94),
        ("estadio-jose-encarnacion-romero", draw_estadio_jose_romero, 130),
        ("palacio-de-los-condores", draw_palacio_de_los_condores, 162),
    ]
}
