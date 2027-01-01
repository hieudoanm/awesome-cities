"""Bespoke landmark portraits for Madrid — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, rgb


CITY_ID = "madrid"


def draw_royal_palace_madrid(c, x, base):
    """Royal Palace of Madrid: the colossal white baroque block — rusticated
    stone basement, giant order pilasters above, balustraded roofline
    crowded with statues of the kings."""
    stone = rgb(226, 220, 206)
    dark = rgb(186, 180, 166)
    width = 32
    x0 = x - width // 2
    # rusticated basement — deeply banded
    c.fill_rect(x0, base - 3, x0 + width, base, stone)
    c.line(x0, base - 1, x0 + width, base - 1, dark)
    c.line(x0, base - 3, x0 + width, base - 3, dark)
    # piano nobile with giant pilasters
    c.fill_rect(x0 + 1, base - 9, x0 + width - 1, base - 3, stone)
    for wx in range(x0 + 3, x0 + width - 2, 4):
        c.line(wx, base - 8, wx, base - 4, dark)
    # entablature + statue balustrade
    c.fill_rect(x0, base - 11, x0 + width, base - 9, stone)
    c.line(x0, base - 11, x0 + width, base - 11, dark)
    for sx in range(x0 + 1, x0 + width, 3):
        c.set(sx, base - 12, stone)  # the kings on the skyline
    # central pediment accent
    c.fill_poly([(x - 4, base - 11), (x, base - 14), (x + 4, base - 11)], stone)

def draw_prado(c, x, base):
    """Museo del Prado: Villanueva's neoclassical temple — long low
    brick-ended wings flanking the columned central portico with its
    sculptural pediment."""
    brick = rgb(178, 110, 84)
    stone = rgb(222, 214, 196)
    dark = rgb(150, 142, 126)
    width = 30
    x0 = x - width // 2
    # brick end wings — low and long
    c.fill_rect(x0, base - 5, x + 8 - 1, base, brick)
    c.fill_rect(x + 8, base - 5, x0 + width, base, brick)
    for wx in (x0 + 3, x0 + width - 5):
        c.fill_rect(wx, base - 4, wx + 2, base - 1, rgb(90, 74, 62))
    # stone central portico — six columns under the pediment
    c.fill_rect(x - 7, base - 7, x + 8, base, stone)
    for cx in range(x - 5, x + 7, 2):
        c.line(cx, base - 6, cx, base, rgb(120, 112, 96))
    # pediment
    c.fill_poly([(x - 8, base - 7), (x, base - 12), (x + 9, base - 7)], stone)
    c.line(x - 8, base - 7, x, base - 12, dark)
    c.line(x + 9, base - 7, x, base - 12, dark)

def draw_bernabeu(c, x, base):
    """Santiago Bernabeu: the renovated steel whale — seamless curving
    metallic shell wrapping the bowl, rounded corners catching light."""
    steel = rgb(190, 198, 206)
    dark = rgb(150, 158, 168)
    light = rgb(220, 226, 232)
    width = 30
    x0 = x - width // 2
    # the continuous shell — rounded silhouette, smooth bands
    c.fill_rect(x0 + 2, base - 10, x0 + width - 2, base, steel)
    c.fill_poly([(x0, base - 3), (x0 + 2, base - 5), (x0 + 2, base), (x0, base)], steel)
    c.fill_poly([(x0 + width, base - 3), (x0 + width - 2, base - 5), (x0 + width - 2, base), (x0 + width, base)], steel)
    # curved shoulders
    c.fill_poly([(x0 + 2, base - 10), (x0 + 5, base - 12), (x0 + width - 5, base - 12), (x0 + width - 2, base - 10)], steel)
    # light-catching horizontal louvers
    for wy in range(base - 10, base - 1, 3):
        c.line(x0 + 3, wy, x0 + width - 3, wy, light if (wy // 3) % 2 else dark)
    # the curved crown rim
    c.line(x0 + 5, base - 12, x0 + width - 5, base - 12, light)

def draw_almudena(c, x, base):
    """Almudena Cathedral: the neoclassical-baroque facade — twin square
    bell towers flanking the columned portico, grey dome over the
    crossing, white limestone throughout."""
    stone = rgb(228, 224, 212)
    dark = rgb(188, 184, 172)
    slate = rgb(110, 116, 124)
    # nave facade
    c.fill_rect(x - 8, base - 11, x + 8, base, stone)
    # twin towers
    for tx in (x - 9, x + 5):
        c.fill_rect(tx, base - 16, tx + 4, base, stone)
        c.line(tx, base - 16, tx, base, dark)
        # open belfry
        c.fill_rect(tx + 1, base - 14, tx + 3, base - 11, rgb(70, 72, 80))
        # small spirelet
        c.fill_poly([(tx - 1, base - 16), (tx + 2, base - 20), (tx + 5, base - 16)], slate)
        c.set(tx + 2, base - 21, GOLD)
    # columned portico
    for cx in range(x - 5, x + 6, 2):
        c.line(cx, base - 8, cx, base, dark)
    c.fill_poly([(x - 6, base - 8), (x, base - 12), (x + 6, base - 8)], stone)
    # crossing dome behind
    c.fill_ellipse(x, base - 13, 4, 3, slate)
    c.line(x, base - 16, x, base - 18, GOLD)

def draw_puerta_de_alcala(c, x, base):
    """Puerta de Alcala: the granite triumphal gate — five openings: three
    round arches in the center flanked by two square-headed portals,
    sculptured attic over the middle."""
    stone = rgb(206, 196, 178)
    dark = rgb(166, 156, 138)
    width = 24
    x0 = x - width // 2
    # mass
    c.fill_rect(x0, base - 10, x0 + width, base, stone)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    # three round arches — center tallest
    c.fill_rect(x - 1, base - 6, x + 1, base, rgb(58, 54, 50))
    c.set(x, base - 7, rgb(58, 54, 50))
    for ax in (x - 7, x + 7):
        c.fill_rect(ax - 1, base - 5, ax + 1, base, rgb(58, 54, 50))
        c.set(ax, base - 6, rgb(58, 54, 50))
    # outer square portals
    for ax in (x0 + 2, x0 + width - 3):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(58, 54, 50))
    # attic with the central pediment crown
    c.fill_rect(x0 - 1, base - 12, x0 + width + 1, base - 10, stone)
    c.fill_poly([(x - 3, base - 12), (x, base - 15), (x + 3, base - 12)], stone)
    c.line(x0 - 1, base - 12, x0 + width + 1, base - 12, dark)
    # statuary hints on the attic
    c.set(x - 5, base - 13, stone)
    c.set(x + 5, base - 13, stone)

LANDMARKS = [
    ("royal-palace-of-madrid", draw_royal_palace_madrid, 20),
    ("museo-del-prado", draw_prado, 56),
    ("santiago-bernabeu-stadium", draw_bernabeu, 94),
    ("almudena-cathedral", draw_almudena, 130),
    ("puerta-de-alcala", draw_puerta_de_alcala, 162),
]
