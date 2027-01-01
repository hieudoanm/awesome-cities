"""Bespoke landmark portraits for Valencia, Venezuela — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_teatro_municipal_valencia(c, x, base):
    """Teatro Municipal de Valencia: Venezuela's great provincial opera
    house — columned loggia facade, arched upper windows, classical
    pediment."""
    cream = rgb(232, 220, 196)
    dark = rgb(190, 176, 150)
    c.fill_rect(x - 8, base - 9, x + 8, base, cream)
    c.line(x - 8, base - 9, x + 8, base - 9, dark)
    c.line(x - 8, base, x + 8, base, dark)
    # arched upper windows
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 7, wx + 1, base - 5, INK)
        c.set(wx, base - 8, INK)
    # columned ground loggia
    c.fill_rect(x - 7, base - 4, x + 7, base, rgb(164, 150, 124))
    for cx in range(x - 6, x + 7, 2):
        c.line(cx, base - 4, cx, base, cream)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # pediment crest
    c.fill_poly(
        [(x - 4, base - 9), (x, base - 12), (x + 4, base - 9)],
        cream,
    )
    c.line(x - 4, base - 9, x, base - 12, dark)
    c.line(x, base - 12, x + 4, base - 9, dark)


def draw_estadio_jose_perez(c, x, base):
    """Estadio Jose Bernardo Perez: Valencia's baseball cathedral — open
    bowl with the deep covered grandstand behind home plate, light
    pylons."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 14, base - 6, x + 14, base, concrete)
    c.line(x - 14, base - 2, x + 14, base - 2, dark)
    c.line(x - 14, base - 4, x + 14, base - 4, dark)
    c.fill_rect(x - 12, base - 9, x + 4, base - 8, rgb(218, 212, 200))
    c.line(x - 12, base - 9, x + 4, base - 9, dark)
    for fx in (x - 16, x + 16):
        c.line(fx, base, fx, base - 13, dark)
        c.fill_rect(fx - 1, base - 15, fx + 1, base - 13, rgb(240, 238, 230))


def draw_valencia_cathedral(c, x, base):
    """Valencia Cathedral: the colonial cathedral on the Plaza Bolivar —
    cream facade with twin towers, arched belfries, triangular pediment."""
    cream = rgb(234, 222, 198)
    dark = rgb(192, 178, 152)
    c.fill_rect(x - 9, base - 8, x + 9, base, cream)
    c.line(x - 9, base, x + 9, base, dark)
    # twin towers
    for tx in (x - 9, x + 7):
        c.fill_rect(tx, base - 13, tx + 2, base, cream)
        c.fill_rect(tx, base - 11, tx + 1, base - 9, INK)
        c.fill_poly(
            [(tx - 1, base - 13), (tx + 1, base - 16), (tx + 3, base - 13)],
            rgb(140, 112, 82),
        )
        c.set(tx + 1, base - 17, GOLD)
    # pediment and triple doors
    c.fill_poly(
        [(x - 5, base - 8), (x, base - 12), (x + 5, base - 8)],
        cream,
    )
    c.line(x - 5, base - 8, x, base - 12, dark)
    c.line(x, base - 12, x + 5, base - 8, dark)
    for px in (x - 4, x, x + 4):
        c.fill_rect(px - 1, base - 3, px, base, INK)


def draw_monumento_carabobo(c, x, base):
    """Monumento a la Batalla de Carabobo: the great triumphal arch of
    the independence battle — a massive stone arch on heavy pylons with
    relief panels and the crowning attic."""
    stone = rgb(206, 194, 172)
    dark = rgb(166, 154, 132)
    # heavy side pylons
    c.fill_rect(x - 8, base - 9, x - 4, base, stone)
    c.fill_rect(x + 4, base - 9, x + 8, base, stone)
    # relief panel shadows on the pylons
    c.fill_rect(x - 7, base - 6, x - 5, base - 3, dark)
    c.fill_rect(x + 5, base - 6, x + 7, base - 3, dark)
    # the architrave spanning the pylons
    c.fill_rect(x - 8, base - 11, x + 8, base - 9, stone)
    c.line(x - 8, base - 11, x + 8, base - 11, dark)
    # crowning attic with the inscription band
    c.fill_rect(x - 6, base - 13, x + 6, base - 11, stone)
    c.line(x - 6, base - 13, x + 6, base - 13, dark)
    c.line(x - 6, base - 12, x + 6, base - 12, dark)
    # small crowning sculpture studs
    c.set(x - 2, base - 14, dark)
    c.set(x, base - 15, dark)
    c.set(x + 2, base - 14, dark)
    # the arch opening between the pylons
    c.fill_rect(x - 3, base - 5, x + 3, base, INK)
    c.set(x - 3, base - 6, INK)
    c.set(x + 3, base - 6, INK)
    c.fill_rect(x - 1, base - 7, x + 1, base - 6, INK)


def draw_palacio_municipal_valencia(c, x, base):
    """Palacio Municipal de Valencia: the colonial city hall — arched
    two-story facade around the corner, yellow-cream render, small
    corner cupola."""
    cream = rgb(230, 204, 150)
    dark = rgb(190, 162, 112)
    c.fill_rect(x - 9, base - 8, x + 9, base, cream)
    c.line(x - 9, base, x + 9, base, dark)
    # two arched registers
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
        c.set(wx, base - 7, INK)
        c.fill_rect(wx, base - 2, wx + 1, base, INK)
    c.line(x - 9, base - 4, x + 9, base - 4, dark)
    # corner cupola on its little tower
    c.fill_rect(x - 9, base - 11, x - 6, base - 8, cream)
    c.fill_circle(x - 7, base - 13, 2, rgb(150, 120, 84))
    c.set(x - 7, base - 15, GOLD)


BESPOKE = {
    "valencia-ve": [
        ("teatro-municipal-de-valencia", draw_teatro_municipal_valencia, 20),
        ("estadio-jose-bernardo-perez", draw_estadio_jose_perez, 56),
        ("valencia-cathedral", draw_valencia_cathedral, 94),
        ("monumento-a-la-batalla-de-carabobo", draw_monumento_carabobo, 130),
        ("palacio-municipal-de-valencia", draw_palacio_municipal_valencia, 162),
    ]
}
