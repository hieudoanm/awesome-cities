"""Bespoke landmark portraits for Asuncion — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_palacio_de_los_lopez(c, x, base):
    """Palacio de los Lopez: Paraguay's white seat of government —
    neoclassical body with the columned central portico, corner quoins
    and the small mansarded central tower."""
    white = rgb(238, 234, 224)
    dark = rgb(196, 190, 178)
    slate = rgb(110, 104, 96)
    c.fill_rect(x - 11, base - 8, x + 11, base, white)
    c.line(x - 11, base - 8, x + 11, base - 8, dark)
    c.line(x - 11, base, x + 11, base, dark)
    # window rows
    for wx in range(x - 9, x + 10, 4):
        if abs(wx - x) < 2:
            continue
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
        c.fill_rect(wx, base - 3, wx + 1, base - 1, INK)
    # central columned portico projecting forward
    c.fill_rect(x - 3, base - 9, x + 3, base, white)
    for cx in (x - 2, x, x + 2):
        c.line(cx, base - 5, cx, base, rgb(248, 246, 238))
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # mansarded central tower above the portico
    c.fill_rect(x - 2, base - 12, x + 2, base - 9, white)
    c.fill_poly(
        [
            (x - 3, base - 12),
            (x - 1, base - 15),
            (x + 2, base - 15),
            (x + 3, base - 12),
        ],
        slate,
    )
    c.set(x, base - 16, dark)


def draw_panteon_nacional_heroes(c, x, base):
    """Panteon Nacional de los Heroes: the domed heroes' chapel — an
    ornate little Les Invalides: arched portico below, great ribbed dome
    on its drum above, corner finials."""
    cream = rgb(230, 216, 190)
    dark = rgb(188, 172, 144)
    # body with deep arched portico
    c.fill_rect(x - 7, base - 7, x + 7, base, cream)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.set(x - 2, base - 5, INK)
    c.set(x + 2, base - 5, INK)
    c.fill_rect(x - 5, base - 4, x - 4, base - 2, INK)
    c.fill_rect(x + 4, base - 4, x + 5, base - 2, INK)
    # drum with ribs
    c.fill_rect(x - 3, base - 10, x + 3, base - 7, cream)
    for rx in (x - 2, x, x + 2):
        c.line(rx, base - 10, rx, base - 7, dark)
    # the great ribbed dome
    c.fill_circle(x, base - 12, 3, rgb(178, 158, 128))
    c.line(x, base - 15, x, base - 12, cream)
    c.set(x, base - 16, GOLD)
    # corner finial urns
    c.set(x - 6, base - 8, dark)
    c.set(x + 6, base - 8, dark)


def draw_asuncion_cathedral(c, x, base):
    """Asuncion Cathedral: the neoclassical metropolitan cathedral —
    columned portico under a triangular pediment, plain cream body,
    small bell turret at the flank."""
    cream = rgb(234, 222, 198)
    dark = rgb(192, 178, 152)
    c.fill_rect(x - 9, base - 8, x + 9, base, cream)
    c.line(x - 9, base, x + 9, base, dark)
    # deep portico with column lines
    c.fill_rect(x - 5, base - 7, x + 5, base, rgb(160, 142, 112))
    for cx in range(x - 4, x + 5, 2):
        c.line(cx, base - 7, cx, base, cream)
    c.fill_poly(
        [(x - 6, base - 8), (x, base - 13), (x + 6, base - 8)],
        cream,
    )
    c.line(x - 6, base - 8, x, base - 13, dark)
    c.line(x, base - 13, x + 6, base - 8, dark)
    # doorways behind the columns
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # flank bell turret
    c.fill_rect(x + 6, base - 12, x + 9, base - 8, cream)
    c.fill_rect(x + 7, base - 11, x + 8, base - 9, INK)
    c.fill_poly(
        [(x + 5, base - 12), (x + 7, base - 15), (x + 10, base - 12)],
        rgb(140, 116, 86),
    )
    c.set(x + 7, base - 16, GOLD)


def draw_estadio_defensores(c, x, base):
    """Estadio Defensores del Chaco: Paraguay's national stadium — the
    deep continuous bowl with the long west-stand roof and its forest of
    tall floodlight pylons."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 15, base - 7, x + 15, base, concrete)
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    c.line(x - 15, base - 4, x + 15, base - 4, dark)
    # long shallow roof over the main stand
    c.fill_rect(x - 14, base - 10, x + 4, base - 8, rgb(218, 212, 200))
    c.line(x - 14, base - 10, x + 4, base - 10, dark)
    # opposing rim left open and low
    c.fill_rect(x + 8, base - 8, x + 15, base - 7, rgb(218, 212, 200))
    # four tall pylons — the stadium's skyline signature
    for fx in (x - 17, x - 6, x + 6, x + 17):
        c.line(fx, base, fx, base - 16, dark)
        c.fill_rect(fx - 1, base - 18, fx + 1, base - 16, rgb(240, 238, 230))


def draw_teatro_municipal_asuncion(c, x, base):
    """Teatro Municipal de Asuncion: the intimate neoclassical playhouse —
    columned loggia over the entrance, triangular pediment, pale yellow
    render."""
    yellow = rgb(232, 204, 150)
    dark = rgb(192, 162, 108)
    c.fill_rect(x - 9, base - 8, x + 9, base, yellow)
    c.line(x - 9, base - 8, x + 9, base - 8, dark)
    c.line(x - 9, base, x + 9, base, dark)
    # entrance loggia: recessed shadow with columns
    c.fill_rect(x - 4, base - 5, x + 4, base, rgb(150, 122, 76))
    for cx in (x - 3, x - 1, x + 1, x + 3):
        c.line(cx, base - 5, cx, base, yellow)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # pediment
    c.fill_poly(
        [(x - 5, base - 8), (x, base - 12), (x + 5, base - 8)],
        yellow,
    )
    c.line(x - 5, base - 8, x, base - 12, dark)
    c.line(x, base - 12, x + 5, base - 8, dark)
    # flanking upper windows
    for wx in (x - 7, x - 6, x + 5, x + 6):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)


BESPOKE = {
    "asuncion": [
        ("palacio-de-los-lopez", draw_palacio_de_los_lopez, 20),
        ("panteon-nacional-de-los-heroes", draw_panteon_nacional_heroes, 56),
        ("asuncion-cathedral", draw_asuncion_cathedral, 94),
        ("estadio-defensores-del-chaco", draw_estadio_defensores, 130),
        ("teatro-municipal-de-asuncion", draw_teatro_municipal_asuncion, 162),
    ]
}
