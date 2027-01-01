"""Bespoke landmark portraits for Guayaquil — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_guayaquil_cathedral(c, x, base):
    """Guayaquil Cathedral: the neo-gothic metropolitan cathedral on the
    Parque Seminario — twin tall spired towers, pointed portal, pale
    stone."""
    cream = rgb(232, 220, 198)
    dark = rgb(192, 178, 154)
    c.fill_rect(x - 9, base - 9, x + 9, base, cream)
    c.fill_poly(
        [(x - 9, base - 9), (x, base - 14), (x + 9, base - 9)],
        cream,
    )
    c.line(x - 9, base - 9, x, base - 14, dark)
    c.line(x, base - 14, x + 9, base - 9, dark)
    # twin tall spired towers
    for tx in (x - 9, x + 7):
        c.fill_rect(tx, base - 15, tx + 2, base, cream)
        c.fill_rect(tx, base - 12, tx + 1, base - 10, INK)
        c.fill_poly(
            [(tx - 1, base - 15), (tx + 1, base - 21), (tx + 3, base - 15)],
            rgb(120, 100, 76),
        )
        c.set(tx + 1, base - 22, GOLD)
    # pointed portal + rose window
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x, base - 5, INK)
    c.fill_circle(x, base - 10, 1, INK)


def draw_estadio_monumental(c, x, base):
    """Estadio Monumental Isidro Romero Carbo: Barcelona SC's vast
    concrete bowl — the biggest stadium in Ecuador, deep continuous
    tiers, sweeping roof ring."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 16, base - 8, x + 16, base, concrete)
    c.line(x - 16, base - 2, x + 16, base - 2, dark)
    c.line(x - 16, base - 4, x + 16, base - 4, dark)
    c.line(x - 16, base - 6, x + 16, base - 6, dark)
    # continuous roof ring floating over the rim
    c.fill_rect(x - 15, base - 10, x + 15, base - 8, rgb(220, 214, 202))
    c.line(x - 15, base - 10, x + 15, base - 10, dark)
    for fx in (x - 12, x + 12):
        c.line(fx, base - 10, fx, base - 12, dark)


def draw_faro_cerro_santa_ana(c, x, base):
    """Faro Cerro Santa Ana: the lighthouse atop Santa Ana hill at the
    head of the famous 444 painted steps — blue-white striped tower,
    lantern, the hill beneath."""
    blue = rgb(90, 130, 180)
    white = rgb(238, 236, 228)
    dark = rgb(140, 134, 126)
    green = rgb(96, 124, 78)
    # the hill shoulder
    c.fill_poly(
        [(x - 9, base), (x - 3, base - 3), (x + 4, base - 2), (x + 9, base)],
        green,
    )
    # striped tapered tower
    bands = [white, blue, white, blue]
    h = 3
    for i, col in enumerate(bands):
        spread = 2 if i < 2 else 1
        y0 = base - i * h - h - 2
        c.fill_rect(x - spread, y0, x + spread, y0 + h - 1, col)
    # gallery + lantern
    c.fill_rect(x - 2, base - 15, x + 2, base - 14, dark)
    c.fill_rect(x - 1, base - 17, x + 1, base - 15, INK)
    c.fill_poly(
        [(x - 2, base - 17), (x, base - 19), (x + 2, base - 17)],
        blue,
    )


def draw_teatro_centro_de_arte(c, x, base):
    """Teatro Centro de Arte: Guayaquil's playhouse — classical portico
    with arched windows, white render, low pedimented attic."""
    white = rgb(236, 232, 222)
    dark = rgb(194, 190, 178)
    c.fill_rect(x - 8, base - 8, x + 8, base, white)
    c.line(x - 8, base - 8, x + 8, base - 8, dark)
    c.line(x - 8, base, x + 8, base, dark)
    # arched windows upper
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
        c.set(wx, base - 7, INK)
    # columned portico
    c.fill_rect(x - 5, base - 3, x + 5, base, rgb(170, 164, 150))
    for cx in range(x - 4, x + 5, 2):
        c.line(cx, base - 3, cx, base, white)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    # low pedimented attic
    c.fill_poly(
        [(x - 4, base - 8), (x, base - 11), (x + 4, base - 8)],
        white,
    )
    c.line(x - 4, base - 8, x, base - 11, dark)
    c.line(x, base - 11, x + 4, base - 8, dark)


def draw_palacio_municipal_guayaquil(c, x, base):
    """Palacio Municipal de Guayaquil: the ornate eclectic city hall —
    arched bays, corner domelets, and the famous stained-glass lit
    central clock tower."""
    cream = rgb(234, 222, 196)
    dark = rgb(192, 178, 150)
    c.fill_rect(x - 10, base - 8, x + 10, base, cream)
    c.line(x - 10, base, x + 10, base, dark)
    # arched bays in two registers
    for wx in range(x - 8, x + 9, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
        c.fill_rect(wx, base - 3, wx + 1, base - 1, INK)
    c.line(x - 10, base - 4, x + 10, base - 4, dark)
    # central clock tower with domelet
    c.fill_rect(x - 1, base - 13, x + 1, base - 8, cream)
    c.fill_circle(x, base - 11, 1, INK)
    c.fill_circle(x, base - 15, 2, rgb(150, 128, 100))
    c.set(x, base - 17, GOLD)
    # corner domelets
    for tx in (x - 9, x + 8):
        c.fill_circle(tx, base - 9, 1, rgb(150, 128, 100))


BESPOKE = {
    "guayaquil": [
        ("guayaquil-cathedral", draw_guayaquil_cathedral, 20),
        ("estadio-monumental-isidro-romero-carbo", draw_estadio_monumental, 56),
        ("faro-cerro-santa-ana", draw_faro_cerro_santa_ana, 94),
        ("teatro-centro-de-arte", draw_teatro_centro_de_arte, 130),
        ("palacio-municipal-de-guayaquil", draw_palacio_municipal_guayaquil, 162),
    ]
}
