"""Bespoke landmark portraits for Montevideo — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_palacio_salvo(c, x, base):
    """Palacio Salvo: Montevideo's icon — the wildly eclectic 1920s tower,
    wedding-cake setbacks rising to the great cupola'd crown, for years
    the tallest in South America."""
    cream = rgb(222, 206, 184)
    dark = rgb(182, 164, 140)
    # broad base block
    c.fill_rect(x - 7, base - 8, x + 7, base, cream)
    c.line(x - 7, base, x + 7, base, dark)
    # window rows on the base
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 5, wx + 1, base - 3, INK)
        c.fill_rect(wx, base - 7, wx + 1, base - 6, INK)
    # wedding-cake setbacks stepping up
    c.fill_rect(x - 5, base - 13, x + 5, base - 8, cream)
    c.fill_rect(x - 3, base - 17, x + 3, base - 13, cream)
    # vertical fin strips on the upper tiers
    for fx in range(x - 4, x + 5, 2):
        c.line(fx, base - 12, fx, base - 9, dark)
    for fx in range(x - 2, x + 3, 2):
        c.line(fx, base - 16, fx, base - 13, dark)
    # the great crown: drum, dome and lantern
    c.fill_rect(x - 2, base - 19, x + 2, base - 17, cream)
    c.fill_circle(x, base - 21, 2, dark)
    c.set(x, base - 23, cream)
    c.set(x, base - 24, GOLD)


def draw_teatro_solis(c, x, base):
    """Teatro Solis: Montevideo's great opera house — severe neoclassical
    temple front, six-column portico, triangular pediment, attic with
    the sunburst crest."""
    cream = rgb(234, 224, 204)
    dark = rgb(194, 182, 160)
    c.fill_rect(x - 9, base - 8, x + 9, base, cream)
    c.line(x - 9, base, x + 9, base, dark)
    # recessed portico with tall columns
    c.fill_rect(x - 6, base - 7, x + 6, base, rgb(168, 156, 132))
    for cx in range(x - 5, x + 6, 2):
        c.line(cx, base - 7, cx, base, cream)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # triangular pediment across the whole portico width
    c.fill_poly(
        [(x - 7, base - 8), (x, base - 12), (x + 7, base - 8)],
        cream,
    )
    c.line(x - 7, base - 8, x, base - 12, dark)
    c.line(x, base - 12, x + 7, base - 8, dark)
    # attic block above the pediment crown
    c.fill_rect(x - 2, base - 14, x + 2, base - 12, cream)
    c.line(x - 2, base - 14, x + 2, base - 14, dark)


def draw_estadio_centenario(c, x, base):
    """Estadio Centenario: the stadium of the first World Cup — the great
    open bowl and the art deco OLYMPIC TOWER, the most historic mast in
    football."""
    concrete = rgb(188, 182, 170)
    dark = rgb(146, 140, 128)
    # the open bowl
    c.fill_rect(x - 15, base - 6, x + 15, base, concrete)
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    c.line(x - 15, base - 4, x + 15, base - 4, dark)
    # partial cover on the america stand
    c.fill_rect(x - 12, base - 9, x - 2, base - 8, rgb(220, 214, 202))
    c.line(x - 12, base - 9, x - 2, base - 9, dark)
    # THE olympic tower — stepped deco mast at the bowl's edge
    c.fill_rect(x + 10, base - 16, x + 13, base, concrete)
    c.fill_rect(x + 10, base - 19, x + 12, base - 16, concrete)
    c.set(x + 11, base - 20, dark)
    for fy in range(base - 14, base - 2, 4):
        c.line(x + 10, fy, x + 13, fy, dark)
    c.line(x + 10, base - 16, x + 13, base - 16, dark)


def draw_montevideo_cathedral(c, x, base):
    """Montevideo Cathedral: the neoclassical metropolitan cathedral —
    twin towers with domed belfries, columned portico, triangular
    pediment."""
    cream = rgb(230, 216, 192)
    dark = rgb(188, 172, 146)
    c.fill_rect(x - 9, base - 8, x + 9, base, cream)
    c.line(x - 9, base, x + 9, base, dark)
    # twin towers with domed belfry caps
    for tx in (x - 9, x + 7):
        c.fill_rect(tx, base - 13, tx + 2, base, cream)
        c.fill_rect(tx, base - 11, tx + 1, base - 9, INK)
        c.fill_circle(tx + 1, base - 15, 2, rgb(150, 128, 100))
        c.set(tx + 1, base - 17, GOLD)
    # portico + pediment
    c.fill_rect(x - 4, base - 6, x + 4, base, rgb(162, 146, 120))
    for cx in range(x - 3, x + 4, 2):
        c.line(cx, base - 6, cx, base, cream)
    c.fill_poly(
        [(x - 5, base - 8), (x, base - 12), (x + 5, base - 8)],
        cream,
    )
    c.line(x - 5, base - 8, x, base - 12, dark)
    c.line(x, base - 12, x + 5, base - 8, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_puerta_de_la_ciudadela(c, x, base):
    """Puerta de la Ciudadela: the last gate of colonial Montevideo — the
    great stone arch flanked by crenellated wall stubs, the citadel's
    surviving fragment."""
    stone = rgb(196, 184, 162)
    dark = rgb(158, 146, 124)
    # flanking wall stubs with crenellations
    for wx in (x - 10, x + 7):
        c.fill_rect(wx, base - 5, wx + 3, base, stone)
        for cx in range(wx, wx + 3):
            c.set(cx, base - 6, stone)
    # the great central arch — a thick rectangular frame with the arch
    # punched through
    c.fill_rect(x - 5, base - 10, x + 5, base, stone)
    c.line(x - 5, base - 10, x + 5, base - 10, dark)
    c.line(x - 5, base - 10, x - 5, base, dark)
    c.line(x + 5, base - 10, x + 5, base, dark)
    # arched opening
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.set(x - 2, base - 5, INK)
    c.set(x + 2, base - 5, INK)
    c.set(x - 1, base - 6, INK)
    c.set(x, base - 6, INK)
    c.set(x + 1, base - 6, INK)
    # cornice and low parapet over the arch
    c.line(x - 5, base - 8, x + 5, base - 8, dark)
    for cx in range(x - 4, x + 5, 2):
        c.set(cx, base - 11, stone)


BESPOKE = {
    "montevideo": [
        ("palacio-salvo", draw_palacio_salvo, 20),
        ("teatro-solis", draw_teatro_solis, 56),
        ("estadio-centenario", draw_estadio_centenario, 94),
        ("montevideo-cathedral", draw_montevideo_cathedral, 130),
        ("puerta-de-la-ciudadela", draw_puerta_de_la_ciudadela, 162),
    ]
}
