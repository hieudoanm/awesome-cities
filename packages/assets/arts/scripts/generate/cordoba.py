"""Bespoke landmark portraits for Cordoba — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_iglesia_capuchinos(c, x, base):
    """Iglesia de los Capuchinos: Cordoba's neo-gothic fantasy — twin
    asymmetric spires, one tall one short, striped masonry and pointed
    gothic openings everywhere."""
    brick = rgb(196, 148, 112)
    cream = rgb(228, 208, 178)
    dark = rgb(158, 112, 80)
    # main gabled nave front
    c.fill_rect(x - 8, base - 8, x + 8, base, brick)
    c.fill_poly(
        [(x - 8, base - 8), (x, base - 14), (x + 8, base - 8)],
        brick,
    )
    c.line(x - 8, base - 8, x, base - 14, dark)
    c.line(x, base - 14, x + 8, base - 8, dark)
    # striped masonry bands — the signature polychromy
    for fy in range(base - 6, base - 1, 3):
        c.line(x - 8, fy, x + 8, fy, cream)
    # tall spire on the left — the great landmark finger
    c.fill_rect(x - 10, base - 12, x - 7, base, cream)
    for fy in range(base - 11, base - 1, 3):
        c.line(x - 10, fy, x - 7, fy, brick)
    c.fill_rect(x - 9, base - 10, x - 8, base - 8, INK)
    c.fill_poly(
        [(x - 11, base - 12), (x - 8, base - 20), (x - 6, base - 12)],
        dark,
    )
    c.set(x - 8, base - 21, GOLD)
    # deliberately shorter right spire — the famous asymmetry
    c.fill_rect(x + 6, base - 11, x + 9, base, cream)
    c.fill_rect(x + 7, base - 9, x + 8, base - 7, INK)
    c.fill_poly(
        [(x + 5, base - 11), (x + 7, base - 15), (x + 10, base - 11)],
        dark,
    )
    # pointed gothic portal
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x, base - 5, INK)
    c.fill_circle(x, base - 10, 1, INK)


def draw_estadio_kempes(c, x, base):
    """Estadio Mario Alberto Kempes: Cordoba's World Cup stadium — the
    great open bowl with the distinctive perimeter of X-braced concrete
    fins and sweeping roof over the main stand."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 15, base - 7, x + 15, base, concrete)
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    c.line(x - 15, base - 4, x + 15, base - 4, dark)
    # braced perimeter fins — diagonal cross hints
    for fx in range(x - 13, x + 14, 4):
        c.line(fx, base - 7, fx + 2, base, dark)
    # the sweeping grandstand roof
    c.fill_rect(x - 13, base - 10, x + 3, base - 8, rgb(218, 212, 200))
    c.line(x - 13, base - 10, x + 3, base - 10, dark)
    for mx in range(x - 12, x + 3, 4):
        c.line(mx, base - 10, mx, base - 12, dark)
    # floodlight pylons
    for fx in (x - 17, x + 17):
        c.line(fx, base, fx, base - 14, dark)
        c.fill_rect(fx - 1, base - 16, fx + 1, base - 14, rgb(240, 238, 230))


def draw_palacio_ferreyra(c, x, base):
    """Palacio Ferreyra: Cordoba's French-style mansion — cream rendered
    facades, mansard roofs with oval dormers, corner pavilions, grand
    classical entrance."""
    cream = rgb(236, 224, 200)
    dark = rgb(194, 180, 154)
    slate = rgb(112, 106, 98)
    c.fill_rect(x - 10, base - 8, x + 10, base, cream)
    c.line(x - 10, base, x + 10, base, dark)
    # mansard corner pavilions
    for rx in (x - 10, x + 6):
        c.fill_poly(
            [
                (rx, base - 8),
                (rx + 1, base - 12),
                (rx + 3, base - 12),
                (rx + 4, base - 8),
            ],
            slate,
        )
        c.set(rx + 2, base - 13, dark)
    # central mansard
    c.fill_poly(
        [(x - 2, base - 8), (x - 1, base - 11), (x + 1, base - 11), (x + 2, base - 8)],
        slate,
    )
    # window rows with light surrounds
    for wx in range(x - 8, x + 9, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
        c.fill_rect(wx, base - 3, wx + 1, base - 1, INK)
    # grand entrance
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.line(x - 2, base - 3, x + 2, base - 3, dark)


def draw_teatro_libertador(c, x, base):
    """Teatro del Libertador San Martin: Cordoba's great Italianate opera
    house — columned loggia facade, arched windows, crowning balustrade
    with statue studs."""
    cream = rgb(232, 220, 196)
    dark = rgb(190, 176, 150)
    c.fill_rect(x - 9, base - 9, x + 9, base, cream)
    c.line(x - 9, base - 9, x + 9, base - 9, dark)
    c.line(x - 9, base, x + 9, base, dark)
    # arched window register
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 7, wx + 1, base - 4, INK)
        c.set(wx, base - 8, INK)
    # columned ground loggia
    c.fill_rect(x - 8, base - 3, x + 8, base, rgb(164, 148, 122))
    for cx in range(x - 7, x + 8, 2):
        c.line(cx, base - 3, cx, base, cream)
    # crowning balustrade statues
    for wx in range(x - 8, x + 9, 4):
        c.set(wx, base - 10, dark)


def draw_cordoba_cathedral(c, x, base):
    """Cordoba Cathedral: the oldest cathedral in continuous service in
    Argentina — baroque twin towers and the great central dome over the
    crossing, columned portico."""
    cream = rgb(230, 214, 186)
    dark = rgb(188, 170, 140)
    c.fill_rect(x - 10, base - 8, x + 10, base, cream)
    c.line(x - 10, base, x + 10, base, dark)
    # twin baroque towers
    for tx in (x - 10, x + 7):
        c.fill_rect(tx, base - 13, tx + 3, base, cream)
        c.fill_rect(tx, base - 11, tx + 1, base - 9, INK)
        c.fill_circle(tx + 1, base - 15, 2, rgb(150, 130, 104))
        c.set(tx + 1, base - 17, GOLD)
    # central dome behind the facade — the largest of the ensemble
    c.fill_circle(x, base - 12, 3, rgb(158, 138, 110))
    c.set(x, base - 15, GOLD)
    # columned portico
    c.fill_rect(x - 4, base - 5, x + 4, base, rgb(158, 140, 110))
    for cx in range(x - 3, x + 4, 2):
        c.line(cx, base - 5, cx, base, cream)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


BESPOKE = {
    "cordoba": [
        ("iglesia-de-los-capuchinos", draw_iglesia_capuchinos, 20),
        ("estadio-mario-alberto-kempes", draw_estadio_kempes, 56),
        ("palacio-ferreyra", draw_palacio_ferreyra, 94),
        ("teatro-del-libertador-san-martin", draw_teatro_libertador, 130),
        ("cordoba-cathedral", draw_cordoba_cathedral, 162),
    ]
}
