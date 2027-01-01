"""Bespoke landmark portraits for Recife — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_torre_malakoff(c, x, base):
    """Torre Malakoff: Recife's observatory tower — the ornate octagonal
    brick lookout with arched openings on every tier, balconies, and the
    domed crown."""
    brick = rgb(184, 128, 92)
    cream = rgb(228, 214, 192)
    # bottom tier
    c.fill_rect(x - 3, base - 8, x + 3, base, brick)
    c.line(x - 3, base - 8, x + 3, base - 8, cream)
    for wy in range(base - 6, base - 1, 3):
        c.fill_rect(x - 1, wy - 1, x + 1, wy, INK)
    # middle tier with balcony
    c.fill_rect(x - 4, base - 9, x + 4, base - 8, cream)
    c.fill_rect(x - 2, base - 13, x + 2, base - 8, brick)
    c.fill_rect(x - 1, base - 11, x + 1, base - 9, INK)
    c.line(x - 2, base - 13, x + 2, base - 13, cream)
    # top tier with arched lookout openings all round
    c.fill_rect(x - 2, base - 17, x + 2, base - 13, brick)
    c.fill_rect(x - 1, base - 16, x + 1, base - 14, INK)
    # domed crown
    c.fill_circle(x, base - 18, 2, cream)
    c.set(x, base - 20, GOLD)


def draw_teatro_santa_isabel(c, x, base):
    """Teatro Santa Isabel: Recife's pink neoclassical opera house —
    columned portico, triangular pediment, domelet behind."""
    pink = rgb(228, 190, 178)
    dark = rgb(188, 150, 138)
    c.fill_rect(x - 8, base - 8, x + 8, base, pink)
    c.line(x - 8, base, x + 8, base, dark)
    # columned portico
    c.fill_rect(x - 5, base - 7, x + 5, base, rgb(174, 136, 124))
    for cx in range(x - 4, x + 5, 2):
        c.line(cx, base - 7, cx, base, pink)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # pediment
    c.fill_poly(
        [(x - 6, base - 8), (x, base - 12), (x + 6, base - 8)],
        pink,
    )
    c.line(x - 6, base - 8, x, base - 12, dark)
    c.line(x, base - 12, x + 6, base - 8, dark)
    # domelet rising behind
    c.fill_circle(x + 5, base - 11, 2, rgb(150, 128, 110))
    c.set(x + 5, base - 13, GOLD)


def draw_sao_pedro_clerigos(c, x, base):
    """Catedral de Sao Pedro dos Clerigos: Recife's baroque cathedral —
    the concave curved facade, single heavy tower, ornate portal."""
    cream = rgb(232, 220, 198)
    dark = rgb(192, 178, 154)
    # the curved facade — stepped-in sides suggesting the concavity
    c.fill_rect(x - 7, base - 8, x + 7, base, cream)
    c.fill_rect(x - 9, base - 6, x - 7, base, cream)
    c.fill_rect(x + 7, base - 6, x + 9, base, cream)
    c.line(x - 9, base, x + 9, base, dark)
    # single heavy tower beside
    c.fill_rect(x + 8, base - 13, x + 11, base, cream)
    c.fill_rect(x + 9, base - 11, x + 10, base - 9, INK)
    c.fill_circle(x + 9, base - 15, 2, rgb(150, 128, 104))
    c.set(x + 9, base - 17, GOLD)
    # ornate portal with columns
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.line(x - 2, base - 4, x - 2, base, dark)
    c.line(x + 2, base - 4, x + 2, base, dark)
    # gable crest
    c.fill_poly(
        [(x - 4, base - 8), (x, base - 11), (x + 4, base - 8)],
        cream,
    )
    c.line(x - 4, base - 8, x, base - 11, dark)
    c.line(x, base - 11, x + 4, base - 8, dark)


def draw_ponte_mauricio_nassau(c, x, base):
    """Ponte Mauricio de Nassau: the long bridge over the Capibaribe —
    repeated low arches marching across the water on stone piers."""
    stone = rgb(200, 190, 172)
    dark = rgb(158, 148, 130)
    water = rgb(72, 116, 150)
    # the river
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    # the arch ring series — three low arches
    c.fill_rect(x - 14, base - 4, x + 14, base - 2, stone)
    for ax in (x - 9, x, x + 9):
        c.fill_rect(ax - 2, base - 2, ax + 2, base - 1, water)
        c.set(ax - 2, base - 3, water)
        c.set(ax + 2, base - 3, water)
    # deck parapet lines
    c.line(x - 14, base - 5, x + 14, base - 5, dark)
    c.fill_rect(x - 14, base - 5, x + 14, base - 4, stone)
    # lamp studs along the parapet
    for lx in range(x - 12, x + 13, 6):
        c.line(lx, base - 5, lx, base - 7, dark)
        c.set(lx, base - 8, GOLD)


def draw_estadio_do_arruda(c, x, base):
    """Estadio do Arruda: Santa Cruz's intimidating old ground — tight
    steep stands close to the pitch, partial roof, the cauldron."""
    concrete = rgb(184, 178, 166)
    dark = rgb(142, 136, 124)
    # tight steep bowl — taller than wide for its size
    c.fill_rect(x - 12, base - 8, x + 12, base, concrete)
    c.line(x - 12, base - 2, x + 12, base - 2, dark)
    c.line(x - 12, base - 4, x + 12, base - 4, dark)
    c.line(x - 12, base - 6, x + 12, base - 6, dark)
    # low roof over the main stand
    c.fill_rect(x - 11, base - 10, x + 1, base - 8, rgb(216, 210, 198))
    c.line(x - 11, base - 10, x + 1, base - 10, dark)
    for fx in (x - 14, x + 14):
        c.line(fx, base, fx, base - 12, dark)
        c.fill_rect(fx - 1, base - 14, fx + 1, base - 12, rgb(240, 238, 230))


BESPOKE = {
    "recife": [
        ("torre-malakoff", draw_torre_malakoff, 20),
        ("teatro-santa-isabel", draw_teatro_santa_isabel, 56),
        ("catedral-de-sao-pedro-dos-clerigos", draw_sao_pedro_clerigos, 94),
        ("ponte-mauricio-de-nassau", draw_ponte_mauricio_nassau, 130),
        ("estadio-do-arruda", draw_estadio_do_arruda, 162),
    ]
}
