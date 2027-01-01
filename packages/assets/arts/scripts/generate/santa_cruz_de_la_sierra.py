"""Bespoke landmark portraits for Santa Cruz de la Sierra — registered
into BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_santa_cruz_cathedral(c, x, base):
    """Santa Cruz de la Sierra Cathedral: the brick basilica on the
    Plaza 24 de Septiembre — twin heavy brick towers with arched tiers,
    tiled roofs."""
    brick = rgb(178, 120, 86)
    dark = rgb(140, 88, 60)
    c.fill_rect(x - 9, base - 9, x + 9, base, brick)
    c.line(x - 9, base, x + 9, base, dark)
    # twin heavy brick towers
    for tx in (x - 9, x + 7):
        c.fill_rect(tx, base - 14, tx + 2, base, brick)
        c.fill_rect(tx, base - 12, tx + 1, base - 10, INK)
        c.fill_rect(tx, base - 8, tx + 1, base - 6, INK)
        c.fill_poly(
            [(tx - 1, base - 14), (tx + 1, base - 17), (tx + 3, base - 14)],
            rgb(120, 96, 72),
        )
        c.set(tx + 1, base - 18, GOLD)
    # central gable and portal
    c.fill_poly(
        [(x - 5, base - 9), (x, base - 12), (x + 5, base - 9)],
        brick,
    )
    c.line(x - 5, base - 9, x, base - 12, dark)
    c.line(x, base - 12, x + 5, base - 9, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_circle(x, base - 7, 1, INK)


def draw_estadio_tahuichi(c, x, base):
    """Estadio Ramon Tahuichi Aguilera: Bolivia's big football bowl —
    continuous ring, covered main stand, tall pylons in the lowland
    heat."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 15, base - 7, x + 15, base, concrete)
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    c.line(x - 15, base - 4, x + 15, base - 4, dark)
    c.fill_rect(x - 13, base - 10, x + 3, base - 8, rgb(218, 212, 200))
    c.line(x - 13, base - 10, x + 3, base - 10, dark)
    for fx in (x - 17, x + 17):
        c.line(fx, base, fx, base - 14, dark)
        c.fill_rect(fx - 1, base - 16, fx + 1, base - 14, rgb(240, 238, 230))


def draw_teatro_municipal_scz(c, x, base):
    """Teatro Municipal de Santa Cruz: the small neoclassical playhouse —
    columned portico, triangular pediment, cream facade."""
    cream = rgb(232, 222, 200)
    dark = rgb(192, 180, 156)
    c.fill_rect(x - 8, base - 8, x + 8, base, cream)
    c.line(x - 8, base, x + 8, base, dark)
    c.fill_rect(x - 5, base - 6, x + 5, base, rgb(166, 152, 128))
    for cx in range(x - 4, x + 5, 2):
        c.line(cx, base - 6, cx, base, cream)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_poly(
        [(x - 6, base - 8), (x, base - 12), (x + 6, base - 8)],
        cream,
    )
    c.line(x - 6, base - 8, x, base - 12, dark)
    c.line(x, base - 12, x + 6, base - 8, dark)


def draw_palacio_prefectura(c, x, base):
    """Palacio de la Prefectura: the department government palace —
    arcaded two-story facade around the plaza, central balcony, warm
    render."""
    ochre = rgb(224, 184, 128)
    dark = rgb(184, 144, 94)
    c.fill_rect(x - 10, base - 8, x + 10, base, ochre)
    c.line(x - 10, base - 8, x + 10, base - 8, dark)
    c.line(x - 10, base, x + 10, base, dark)
    # two arcaded registers
    for wx in range(x - 8, x + 9, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
        c.set(wx, base - 7, INK)
        c.fill_rect(wx, base - 2, wx + 1, base, INK)
    c.line(x - 10, base - 4, x + 10, base - 4, dark)
    # central balcony emphasis
    c.fill_rect(x - 1, base - 6, x + 1, base - 4, INK)
    c.line(x - 2, base - 4, x + 2, base - 4, rgb(240, 226, 200))


def draw_monumento_bandera(c, x, base):
    """Monumento a la Bandera: Santa Cruz's flag monument — the tall
    tapered obelisk-pylon carrying the great flag, on its stepped
    circular base."""
    stone = rgb(212, 202, 184)
    dark = rgb(172, 162, 144)
    # stepped circular base
    c.fill_rect(x - 6, base - 1, x + 6, base, stone)
    c.fill_rect(x - 4, base - 2, x + 4, base - 1, stone)
    c.line(x - 6, base, x + 6, base, dark)
    # tapered pylon
    for dy in range(13):
        spread = 2 if dy < 4 else (1 if dy < 9 else 0)
        c.fill_rect(x - spread, base - 2 - dy, x + spread, base - 2 - dy, stone)
    # the great flag flying from the peak — rectangular field, Cruceno
    # green-white-green horizontal bands
    green = rgb(60, 130, 70)
    white = rgb(240, 238, 230)
    fx = x + 1
    fy = base - 15
    for i, col in enumerate((green, white, green)):
        c.fill_rect(fx, fy + i, fx + 5, fy + i, col)
    c.line(x, base - 15, x, base - 12, dark)


BESPOKE = {
    "santa-cruz-de-la-sierra": [
        ("santa-cruz-de-la-sierra-cathedral", draw_santa_cruz_cathedral, 20),
        ("estadio-ramon-tahuichi-aguilera", draw_estadio_tahuichi, 56),
        ("teatro-municipal-de-santa-cruz", draw_teatro_municipal_scz, 94),
        ("palacio-de-la-prefectura", draw_palacio_prefectura, 130),
        ("monumento-a-la-bandera-de-santa-cruz", draw_monumento_bandera, 162),
    ]
}
