"""Bespoke landmark portraits for Cali — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_cristo_rey(c, x, base):
    """Cristo Rey of Cali: the great standing Christ on the western hill —
    arms spread wide, simplified blocky robes, on its pedestal above the
    city."""
    stone = rgb(222, 216, 204)
    dark = rgb(180, 174, 162)
    green = rgb(90, 122, 74)
    # the hill mound
    c.fill_poly(
        [(x - 8, base), (x - 3, base - 2), (x + 4, base - 2), (x + 8, base)],
        green,
    )
    # pedestal
    c.fill_rect(x - 2, base - 5, x + 2, base - 2, dark)
    # robed body: a tapering column
    c.fill_rect(x - 1, base - 10, x + 1, base - 5, stone)
    # the wide outstretched arms — the whole point of the figure
    c.line(x - 5, base - 9, x + 5, base - 9, stone)
    c.line(x - 5, base - 9, x - 5, base - 8, stone)
    c.line(x + 5, base - 9, x + 5, base - 8, stone)
    # head
    c.set(x, base - 11, stone)
    c.set(x, base - 12, stone)


def draw_pascual_guerrero(c, x, base):
    """Estadio Olimpico Pascual Guerrero: Cali's classic Olympic stadium —
    concrete bowl with the distinctive sweeping roof over the main stand
    on its exposed cantilever ribs."""
    concrete = rgb(184, 178, 166)
    dark = rgb(142, 136, 124)
    c.fill_rect(x - 14, base - 6, x + 14, base, concrete)
    c.line(x - 14, base - 2, x + 14, base - 2, dark)
    c.line(x - 14, base - 4, x + 14, base - 4, dark)
    # the sweeping curved cover over the west stand
    c.fill_rect(x - 13, base - 10, x + 1, base - 8, rgb(216, 210, 198))
    c.line(x - 13, base - 10, x + 1, base - 10, dark)
    # exposed cantilever ribs under the roof lip
    for rx in range(x - 12, x + 1, 3):
        c.line(rx, base - 10, rx + 1, base - 7, dark)
    # floodlight masts
    for fx in (x - 16, x + 16):
        c.line(fx, base, fx, base - 15, dark)
        c.fill_rect(fx - 1, base - 17, fx + 1, base - 15, rgb(240, 238, 230))


def draw_cali_cathedral(c, x, base):
    """Cali Cathedral: the neoclassical cathedral on the Plaza de
    Caicedo — columned portico, triangular pediment, the single central
    bell tower rising behind."""
    cream = rgb(232, 218, 192)
    dark = rgb(190, 174, 146)
    c.fill_rect(x - 9, base - 8, x + 9, base, cream)
    c.line(x - 9, base, x + 9, base, dark)
    # portico columns
    c.fill_rect(x - 5, base - 7, x + 5, base, rgb(162, 146, 118))
    for cx in range(x - 4, x + 5, 2):
        c.line(cx, base - 7, cx, base, cream)
    c.fill_poly(
        [(x - 6, base - 8), (x, base - 12), (x + 6, base - 8)],
        cream,
    )
    c.line(x - 6, base - 8, x, base - 12, dark)
    c.line(x, base - 12, x + 6, base - 8, dark)
    # central bell tower rising behind the pediment
    c.fill_rect(x - 1, base - 16, x + 1, base - 12, cream)
    c.fill_rect(x - 1, base - 15, x, base - 13, INK)
    c.fill_poly(
        [(x - 2, base - 16), (x, base - 19), (x + 2, base - 16)],
        rgb(140, 116, 86),
    )
    c.set(x, base - 20, GOLD)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_san_antonio_cali(c, x, base):
    """Iglesia de San Antonio: the little white colonial chapel on its
    hill above west Cali — plain facade, open arched belfry, red tile
    roof."""
    white = rgb(238, 234, 224)
    dark = rgb(196, 190, 178)
    red = rgb(158, 84, 56)
    # simple hall body
    c.fill_rect(x - 6, base - 6, x + 6, base, white)
    c.line(x - 6, base, x + 6, base, dark)
    # red tile roof pitch
    c.fill_poly(
        [(x - 7, base - 6), (x, base - 9), (x + 7, base - 6)],
        red,
    )
    # open arched belfry astride the front gable
    c.fill_rect(x - 1, base - 12, x + 1, base - 9, white)
    c.fill_rect(x, base - 11, x, base - 10, INK)
    c.fill_poly(
        [(x - 2, base - 12), (x, base - 14), (x + 2, base - 12)],
        red,
    )
    c.set(x, base - 15, GOLD)
    # single arched doorway
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.set(x - 1, base - 4, INK)
    c.set(x + 1, base - 4, INK)


def draw_teatro_jorge_isaacs(c, x, base):
    """Teatro Jorge Isaacs: Cali's republican-era playhouse — sober
    arched facade with the central loggia and low pedimented crown."""
    rose = rgb(222, 190, 160)
    dark = rgb(182, 148, 118)
    c.fill_rect(x - 8, base - 8, x + 8, base, rose)
    c.line(x - 8, base - 8, x + 8, base - 8, dark)
    c.line(x - 8, base, x + 8, base, dark)
    # arched central loggia over the entrance
    c.fill_rect(x - 2, base - 6, x + 2, base - 3, INK)
    c.set(x - 2, base - 7, INK)
    c.set(x + 2, base - 7, INK)
    # flanking arches
    for wx in (x - 6, x + 4):
        c.fill_rect(wx, base - 5, wx + 2, base - 3, INK)
        c.set(wx, base - 6, INK)
    # ground floor doors
    for px in (x - 5, x, x + 5):
        c.fill_rect(px - 1, base - 2, px, base, INK)
    # low pedimented crown
    c.fill_poly(
        [(x - 4, base - 8), (x, base - 11), (x + 4, base - 8)],
        rose,
    )
    c.line(x - 4, base - 8, x, base - 11, dark)
    c.line(x, base - 11, x + 4, base - 8, dark)


BESPOKE = {
    "cali": [
        ("cristo-rey", draw_cristo_rey, 20),
        ("estadio-olimpico-pascual-guerrero", draw_pascual_guerrero, 56),
        ("cali-cathedral", draw_cali_cathedral, 94),
        ("iglesia-de-san-antonio", draw_san_antonio_cali, 130),
        ("teatro-jorge-isaacs", draw_teatro_jorge_isaacs, 162),
    ]
}
