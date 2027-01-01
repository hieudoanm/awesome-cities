"""Bespoke landmark portraits for Fortaleza — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_fortaleza_cathedral(c, x, base):
    """Catedral Metropolitana de Fortaleza: the great brick gothic
    revival cathedral — twin towers with pointed caps, rose window,
    lancet arcading across the broad facade."""
    brick = rgb(180, 132, 100)
    dark = rgb(142, 98, 70)
    c.fill_rect(x - 10, base - 9, x + 10, base, brick)
    c.line(x - 10, base, x + 10, base, dark)
    # twin towers
    for tx in (x - 10, x + 7):
        c.fill_rect(tx, base - 14, tx + 3, base, brick)
        c.fill_rect(tx, base - 12, tx + 1, base - 10, INK)
        c.fill_poly(
            [(tx - 1, base - 14), (tx + 1, base - 18), (tx + 4, base - 14)],
            dark,
        )
        c.set(tx + 1, base - 19, GOLD)
    # rose window over the central portal
    c.fill_circle(x, base - 11, 2, INK)
    c.set(x, base - 11, rgb(150, 172, 198))
    # lancet arcading
    for wx in range(x - 6, x + 7, 3):
        if abs(wx - x) < 2:
            continue
        c.fill_rect(wx, base - 6, wx + 1, base - 3, INK)
        c.set(wx, base - 7, INK)
    # central pointed portal
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x, base - 5, INK)


def draw_theatro_jose_de_alencar(c, x, base):
    """Theatro Jose de Alencar: Fortaleza's art nouveau jewel — iron
    lattice facade painted in soft green, arched openings, the ornate
    crown crest over the entrance."""
    green = rgb(128, 160, 128)
    dark = rgb(92, 122, 92)
    cream = rgb(232, 226, 210)
    c.fill_rect(x - 8, base - 9, x + 8, base, cream)
    c.line(x - 8, base, x + 8, base, dark)
    # iron lattice skin over the upper facade — fine crosshatch
    for wx in range(x - 7, x + 8, 2):
        c.line(wx, base - 8, wx, base - 4, green)
    c.line(x - 7, base - 6, x + 7, base - 6, green)
    # arched openings cut through
    for wx in range(x - 6, x + 7, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 4, INK)
        c.set(wx, base - 8, INK)
    # the ornate crown crest
    c.fill_poly(
        [(x - 3, base - 9), (x, base - 13), (x + 3, base - 9)],
        green,
    )
    c.set(x, base - 12, cream)
    # ground floor arcade
    for px in (x - 5, x, x + 5):
        c.fill_rect(px - 1, base - 2, px, base, INK)


def draw_estadio_castelao(c, x, base):
    """Castelao: Fortaleza's giant World Cup bowl — vast continuous ring
    under the sweeping partial roof, ramparts of access stairs outside."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 16, base - 7, x + 16, base, concrete)
    c.line(x - 16, base - 2, x + 16, base - 2, dark)
    c.line(x - 16, base - 4, x + 16, base - 4, dark)
    # external access stair zigzags — the rampart look
    for fx in range(x - 14, x + 15, 6):
        c.line(fx, base - 7, fx + 2, base, dark)
    # wide flat roof over the main ring
    c.fill_rect(x - 14, base - 10, x + 10, base - 8, rgb(220, 214, 202))
    c.line(x - 14, base - 10, x + 10, base - 10, dark)
    # pylons
    for fx in (x - 18, x + 18):
        c.line(fx, base, fx, base - 13, dark)
        c.fill_rect(fx - 1, base - 15, fx + 1, base - 13, rgb(240, 238, 230))


def draw_ponte_dos_ingleses(c, x, base):
    """Ponte dos Ingleses: the Englishmen's pier — the old iron pile pier
    reaching into the sea, open truss railings, small hexagonal shelter
    at the far end."""
    iron = rgb(122, 116, 108)
    dark = rgb(92, 86, 78)
    sea = rgb(72, 120, 158)
    # the sea strip at the bottom
    c.fill_rect(x - 14, base - 1, x + 14, base, sea)
    # pile legs marching out
    for px in range(x - 12, x + 13, 4):
        c.line(px, base - 3, px, base - 1, dark)
    # the pier deck
    c.fill_rect(x - 12, base - 4, x + 12, base - 3, iron)
    # truss railings — little x bracing along the deck
    for px in range(x - 11, x + 11, 3):
        c.line(px, base - 6, px + 2, base - 4, iron)
        c.line(px + 2, base - 6, px, base - 4, iron)
    c.line(x - 12, base - 6, x + 12, base - 6, iron)
    # the end shelter
    c.fill_rect(x + 10, base - 8, x + 13, base - 6, iron)
    c.fill_poly(
        [(x + 9, base - 8), (x + 11, base - 10), (x + 14, base - 8)],
        dark,
    )


def draw_farol_do_mucuripe(c, x, base):
    """Farol do Mucuripe: Fortaleza's white lighthouse — simple tapered
    white tower with gallery and lantern, small service buildings at the
    base."""
    white = rgb(238, 236, 228)
    dark = rgb(196, 194, 186)
    # tapered white tower
    for dy in range(14):
        spread = 2 if dy < 5 else (1 if dy < 10 else 0)
        c.fill_rect(x - spread - 1, base - dy, x + spread + 1, base - dy, white)
    # gallery rail and lantern room
    c.fill_rect(x - 2, base - 15, x + 2, base - 14, dark)
    c.fill_rect(x - 1, base - 17, x + 1, base - 15, INK)
    c.fill_poly(
        [(x - 2, base - 17), (x, base - 19), (x + 2, base - 17)],
        dark,
    )
    # base service block
    c.fill_rect(x - 6, base - 2, x - 3, base, white)
    c.fill_rect(x + 3, base - 2, x + 6, base, white)
    c.line(x - 6, base - 2, x - 3, base - 2, dark)
    c.line(x + 3, base - 2, x + 6, base - 2, dark)


BESPOKE = {
    "fortaleza": [
        ("catedral-metropolitana-de-fortaleza", draw_fortaleza_cathedral, 20),
        ("theatro-jose-de-alencar", draw_theatro_jose_de_alencar, 56),
        ("estadio-castelao", draw_estadio_castelao, 94),
        ("ponte-dos-ingleses", draw_ponte_dos_ingleses, 130),
        ("farol-do-mucuripe", draw_farol_do_mucuripe, 162),
    ]
}
