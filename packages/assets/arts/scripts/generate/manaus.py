"""Bespoke landmark portraits for Manaus — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_teatro_amazonas(c, x, base):
    """Teatro Amazonas: the rubber-boom opera house in the jungle —
    Renaissance revival facade in rose and cream, and THE dome: covered
    in 36,000 tiles in the colours of Brazil."""
    rose = rgb(216, 166, 156)
    cream = rgb(236, 228, 210)
    dark = rgb(176, 128, 118)
    # main facade
    c.fill_rect(x - 9, base - 8, x + 9, base, rose)
    c.line(x - 9, base - 8, x + 9, base - 8, dark)
    c.line(x - 9, base, x + 9, base, dark)
    # arched windows in cream surrounds
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
        c.set(wx, base - 7, cream)
    # columned entrance loggia
    c.fill_rect(x - 4, base - 3, x + 4, base, rgb(150, 110, 100))
    for cx in range(x - 3, x + 4, 2):
        c.line(cx, base - 3, cx, base, cream)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    # THE tile dome — a shallow ribbed half-dome over its drum, banded in
    # green and gold Brazilian tile colours, small enough to sit ON the
    # building rather than swallow it
    c.fill_rect(x - 2, base - 11, x + 2, base - 8, cream)
    green = rgb(90, 140, 90)
    gold_tiles = rgb(230, 200, 80)
    # dome silhouette: rows narrowing upward, alternating band colours
    rows = [
        (base - 11, 2, green),
        (base - 12, 2, green),
        (base - 13, 1, gold_tiles),
        (base - 14, 1, green),
        (base - 15, 0, gold_tiles),
    ]
    for ry, half_w, col in rows:
        c.fill_rect(x - half_w, ry, x + half_w, ry, col)
    # ribs
    c.line(x, base - 15, x, base - 11, cream)
    c.set(x, base - 16, GOLD)


def draw_rio_negro_bridge(c, x, base):
    """Rio Negro Bridge: the long cable-stayed crossing over the black
    river — twin diamond-shaped pylons, fan cables, the deck marching
    away over dark water."""
    water = rgb(52, 74, 96)
    concrete = rgb(200, 194, 182)
    dark = rgb(150, 144, 132)
    # dark river strip
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    # twin diamond pylons
    for px in (x - 6, x + 6):
        # diamond: wide in the middle, pinched top and bottom
        c.line(px, base - 2, px, base - 14, concrete)
        for dy, spread in ((6, 2), (7, 2), (9, 1), (10, 1)):
            c.line(px - spread, base - dy, px + spread, base - dy, concrete)
        c.line(px - 2, base - 6, px + 2, base - 9, concrete)
        c.line(px + 2, base - 6, px - 2, base - 9, concrete)
    # the deck on piers
    c.fill_rect(x - 15, base - 4, x + 15, base - 3, concrete)
    c.line(x - 15, base - 4, x + 15, base - 4, dark)
    for px in (x - 13, x - 1, x + 13):
        c.line(px, base - 3, px, base - 1, dark)
    # fan cables
    for px in (x - 6, x + 6):
        for i in range(3):
            c.line(px, base - 12 + i, px - 4 - i, base - 4, dark)
            c.line(px, base - 12 + i, px + 4 + i, base - 4, dark)


def draw_manaus_cathedral(c, x, base):
    """Catedral Metropolitana de Manaus: the sober white cathedral facing
    the opera square — plain pedimented facade, single tower with its
    small pyramid."""
    white = rgb(236, 232, 222)
    dark = rgb(194, 190, 178)
    c.fill_rect(x - 8, base - 8, x + 8, base, white)
    c.line(x - 8, base, x + 8, base, dark)
    # pedimented temple front
    c.fill_poly(
        [(x - 8, base - 8), (x, base - 12), (x + 8, base - 8)],
        white,
    )
    c.line(x - 8, base - 8, x, base - 12, dark)
    c.line(x, base - 12, x + 8, base - 8, dark)
    # single flank tower
    c.fill_rect(x + 6, base - 13, x + 9, base, white)
    c.fill_rect(x + 7, base - 11, x + 8, base - 9, INK)
    c.fill_poly(
        [(x + 5, base - 13), (x + 7, base - 16), (x + 10, base - 13)],
        rgb(140, 116, 86),
    )
    c.set(x + 7, base - 17, GOLD)
    # doors
    for px in (x - 4, x, x + 4):
        c.fill_rect(px - 1, base - 3, px, base, INK)


def draw_estadio_vivaldao(c, x, base):
    """Estadio Vivaldao: Manaus's classic municipal bowl — compact
    continuous ring, partial roof, tall light masts in the rainforest
    heat."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 13, base - 6, x + 13, base, concrete)
    c.line(x - 13, base - 2, x + 13, base - 2, dark)
    c.line(x - 13, base - 4, x + 13, base - 4, dark)
    c.fill_rect(x - 11, base - 9, x + 1, base - 8, rgb(218, 212, 200))
    c.line(x - 11, base - 9, x + 1, base - 9, dark)
    for fx in (x - 15, x + 15):
        c.line(fx, base, fx, base - 13, dark)
        c.fill_rect(fx - 1, base - 15, fx + 1, base - 13, rgb(240, 238, 230))


def draw_palacio_rio_negro(c, x, base):
    """Palacio Rio Negro: the rubber baron's riverside palace — eclectic
    two-story mansion, columned veranda, mansarded central block, ochre
    and white."""
    ochre = rgb(226, 188, 120)
    dark = rgb(186, 148, 88)
    slate = rgb(112, 106, 98)
    c.fill_rect(x - 9, base - 8, x + 9, base, ochre)
    c.line(x - 9, base, x + 9, base, dark)
    # columned veranda across the front
    for cx in range(x - 7, x + 8, 3):
        c.line(cx, base - 3, cx, base, rgb(240, 234, 220))
    c.line(x - 8, base - 3, x + 8, base - 3, dark)
    # upper windows
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
    # mansarded central crown
    c.fill_poly(
        [(x - 3, base - 8), (x - 1, base - 12), (x + 2, base - 12), (x + 3, base - 8)],
        slate,
    )
    c.set(x, base - 10, INK)
    c.set(x, base - 13, GOLD)


BESPOKE = {
    "manaus": [
        ("teatro-amazonas", draw_teatro_amazonas, 20),
        ("rio-negro-bridge", draw_rio_negro_bridge, 56),
        ("catedral-metropolitana-de-manaus", draw_manaus_cathedral, 94),
        ("estadio-vivaldao", draw_estadio_vivaldao, 130),
        ("palacio-rio-negro", draw_palacio_rio_negro, 162),
    ]
}
