"""Bespoke landmark portraits for Porto Alegre — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_porto_alegre_cathedral(c, x, base):
    """Porto Alegre Cathedral: the baroque metropolitan cathedral —
    rose-cream facade, twin ornate towers with bulbous domed caps,
    columned centre."""
    rose = rgb(224, 186, 164)
    dark = rgb(184, 144, 122)
    c.fill_rect(x - 9, base - 9, x + 9, base, rose)
    c.line(x - 9, base, x + 9, base, dark)
    # twin ornate towers with bulbous caps
    for tx in (x - 9, x + 7):
        c.fill_rect(tx, base - 14, tx + 2, base, rose)
        c.fill_rect(tx, base - 12, tx + 1, base - 10, INK)
        c.fill_circle(tx + 1, base - 16, 2, rgb(120, 96, 76))
        c.set(tx + 1, base - 18, GOLD)
    # columned centre and pediment
    c.fill_rect(x - 4, base - 7, x + 4, base, rgb(168, 130, 108))
    for cx in range(x - 3, x + 4, 2):
        c.line(cx, base - 7, cx, base, rose)
    c.fill_poly(
        [(x - 5, base - 9), (x, base - 12), (x + 5, base - 9)],
        rose,
    )
    c.line(x - 5, base - 9, x, base - 12, dark)
    c.line(x, base - 12, x + 5, base - 9, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_estadio_beira_rio(c, x, base):
    """Estadio Beira-Rio: Internacional's riverside fortress — the vast
    ring wrapped in white vertical fin blades, roof ring over the whole
    rim, sitting on the Guaida waterfront."""
    white = rgb(226, 222, 212)
    dark = rgb(150, 144, 132)
    concrete = rgb(186, 180, 168)
    # continuous ring
    c.fill_rect(x - 15, base - 8, x + 15, base, concrete)
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    # the white fin-blade wrapper — dense vertical fins
    for fx in range(x - 14, x + 15, 2):
        c.line(fx, base - 8, fx, base, white)
    # full roof ring
    c.fill_rect(x - 14, base - 10, x + 14, base - 8, white)
    c.line(x - 14, base - 10, x + 14, base - 10, dark)


def draw_palacio_piratini(c, x, base):
    """Palacio Piratini: Rio Grande do Sul's government palace —
    neoclassical pink-cream facade, columned portico, small pediment,
    symmetrical wings."""
    pink = rgb(226, 192, 176)
    dark = rgb(186, 152, 136)
    c.fill_rect(x - 10, base - 8, x + 10, base, pink)
    c.line(x - 10, base - 8, x + 10, base - 8, dark)
    c.line(x - 10, base, x + 10, base, dark)
    # wing windows
    for wx in range(x - 8, x + 9, 4):
        if abs(wx - x) < 3:
            continue
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
        c.fill_rect(wx, base - 3, wx + 1, base - 1, INK)
    # columned central portico
    c.fill_rect(x - 3, base - 7, x + 3, base, rgb(170, 136, 120))
    for cx in range(x - 2, x + 3, 2):
        c.line(cx, base - 7, cx, base, pink)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_poly(
        [(x - 4, base - 8), (x, base - 11), (x + 4, base - 8)],
        pink,
    )
    c.line(x - 4, base - 8, x, base - 11, dark)
    c.line(x, base - 11, x + 4, base - 8, dark)


def draw_teatro_sao_pedro(c, x, base):
    """Teatro Sao Pedro: Porto Alegre's 1858 playhouse — the columned
    temple-front facade, six pillars under the triangular pediment,
    cream render."""
    cream = rgb(236, 226, 206)
    dark = rgb(196, 184, 162)
    c.fill_rect(x - 8, base - 8, x + 8, base, cream)
    c.line(x - 8, base, x + 8, base, dark)
    # the temple portico — tall columns the full facade height
    c.fill_rect(x - 6, base - 7, x + 6, base, rgb(170, 158, 134))
    for cx in range(x - 5, x + 6, 2):
        c.line(cx, base - 7, cx, base, cream)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # triangular pediment
    c.fill_poly(
        [(x - 7, base - 8), (x, base - 13), (x + 7, base - 8)],
        cream,
    )
    c.line(x - 7, base - 8, x, base - 13, dark)
    c.line(x, base - 13, x + 7, base - 8, dark)


def draw_usina_do_gasometro(c, x, base):
    """Usina do Gasometro: the decommissioned power plant on the
    waterfront — Porto Alegre's sunset postcard: the great brick hall
    and THE chimney, the tallest brick stack in the state."""
    brick = rgb(172, 112, 80)
    dark = rgb(132, 82, 56)
    cream = rgb(228, 220, 204)
    # the long brick hall with rhythmic pilaster bays
    c.fill_rect(x - 12, base - 6, x + 8, base, brick)
    c.line(x - 12, base - 6, x + 8, base - 6, dark)
    for wx in range(x - 11, x + 7, 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 1, INK)
        c.set(wx, base - 5, INK)
    # sawtooth-ish roofline hint
    c.fill_poly(
        [(x - 12, base - 6), (x - 8, base - 8), (x - 4, base - 6)],
        brick,
    )
    # THE chimney — tall tapered brick stack with cream crown band
    for dy in range(16):
        spread = 2 if dy < 5 else 1
        c.fill_rect(x + 11 - spread, base - dy, x + 11 + spread, base - dy, brick)
    c.fill_rect(x + 9, base - 16, x + 13, base - 14, cream)
    c.line(x + 9, base - 16, x + 13, base - 16, dark)


BESPOKE = {
    "porto-alegre": [
        ("porto-alegre-cathedral", draw_porto_alegre_cathedral, 20),
        ("estadio-beira-rio", draw_estadio_beira_rio, 56),
        ("palacio-piratini", draw_palacio_piratini, 94),
        ("teatro-sao-pedro", draw_teatro_sao_pedro, 130),
        ("usina-do-gasometro", draw_usina_do_gasometro, 162),
    ]
}
