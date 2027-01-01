"""Bespoke landmark portraits for London — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb


CITY_ID = "london"


def draw_big_ben(c, x, base):
    """Elizabeth Tower (Big Ben): the Gothic Revival clock tower — slender
    sandy shaft, the great white clock dial with gold surround, belfry
    openings above it, and the steep dark spire crowned by a finial."""
    stone = rgb(204, 186, 148)
    dark = rgb(166, 148, 112)
    slate = rgb(88, 92, 100)
    height = 42
    top = base - height
    # shaft — gothic panel tracery reads as paired verticals
    c.fill_rect(x - 3, top + 14, x + 3, base, stone)
    c.line(x - 3, top + 14, x - 3, base, dark)
    c.line(x + 3, top + 14, x + 3, base, dark)
    c.line(x - 1, top + 16, x - 1, base - 2, dark)
    c.line(x + 1, top + 16, x + 1, base - 2, dark)
    for wy in range(base - 6, top + 16, -6):
        c.set(x - 1, wy, INK)
        c.set(x + 1, wy, INK)
    # clock stage — the white dial with its gold rim, the tower's whole point
    c.fill_rect(x - 4, top + 8, x + 4, top + 13, dark)
    c.fill_circle(x, top + 10, 3, GOLD)
    c.fill_circle(x, top + 10, 2, rgb(240, 240, 234))
    c.set(x, top + 10, INK)  # hands
    c.line(x, top + 10, x, top + 8, INK)
    # belfry — paired openings above the dial
    c.fill_rect(x - 3, top + 4, x + 3, top + 7, stone)
    c.line(x - 1, top + 5, x - 1, top + 6, INK)
    c.line(x + 1, top + 5, x + 1, top + 6, INK)
    c.line(x - 4, top + 7, x + 4, top + 7, dark)
    # steep spire with corner pinnacles
    c.fill_poly([(x - 4, top + 4), (x, top - 4), (x + 4, top + 4)], slate)
    c.set(x, top - 5, GOLD)
    for px in (x - 4, x + 4):
        c.line(px, top + 4, px, top + 1, slate)

def draw_tower_bridge(c, x, base):
    """Tower Bridge: twin Gothic stone towers joined by the high-level
    walkways, light-blue steel suspension chains swooping down to the
    bascule deck at the water."""
    stone = rgb(206, 194, 166)
    dark = rgb(168, 156, 130)
    blue = rgb(114, 158, 196)
    # deck across the water
    c.fill_rect(x - 20, base - 2, x + 20, base, rgb(70, 76, 86))
    for tx in (x - 11, x + 11):
        # gothic tower — paired pilaster strips and pointed caps
        c.fill_rect(tx - 3, base - 22, tx + 3, base - 2, stone)
        c.line(tx - 3, base - 22, tx - 3, base - 2, dark)
        c.line(tx + 3, base - 22, tx + 3, base - 2, dark)
        c.line(tx, base - 20, tx, base - 4, dark)
        # pointed cap with small pinnacles
        c.fill_poly([(tx - 4, base - 22), (tx, base - 28), (tx + 4, base - 22)], rgb(96, 100, 108))
        for px in (tx - 3, tx + 3):
            c.line(px, base - 22, px, base - 25, stone)
        # tower window slits
        c.set(tx, base - 17, INK)
        c.set(tx, base - 12, INK)
    # high-level walkways linking the towers
    c.line(x - 8, base - 17, x + 8, base - 17, stone)
    c.line(x - 8, base - 16, x + 8, base - 16, blue)
    # suspension chains swooping from tower tops to the outer deck
    for sgn in (-1, 1):
        for i in range(9):
            cx = x + sgn * (11 + i)
            cy = base - 19 + i * i // 8
            c.set(cx, cy, blue)
        # inner dip toward mid-span
        for i in range(1, 8):
            cx = x + sgn * (11 - i)
            cy = base - 19 + i // 2
            c.set(cx, cy, blue)

def draw_wembley(c, x, base):
    """Wembley Stadium: the colossal white lattice arch soaring over the
    bowl — the arch is the entire identity, springing from the ground on
    one side, cresting high above the roof, landing beyond the far edge."""
    white = rgb(232, 234, 236)
    dark = rgb(186, 190, 196)
    # low drum bowl with horizontal banding
    c.fill_rect(x - 13, base - 6, x + 13, base, white)
    c.line(x - 13, base - 4, x + 13, base - 4, dark)
    c.line(x - 13, base - 2, x + 13, base - 2, dark)
    c.fill_rect(x - 11, base - 7, x + 11, base - 6, rgb(140, 146, 156))
    # the signature arch — a steep parabola cresting well above the bowl
    for i in range(25):
        t = i / 24.0
        ax = int(round(x - 14 + t * 30))
        ay = int(round(base - (2 + 26 * (1 - (2 * t - 1) ** 2))))
        c.set(ax, ay, white)
        c.set(ax + 1, ay, white)
        if i % 3 == 0:
            c.set(ax, ay + 1, dark)

def draw_westminster_abbey(c, x, base):
    """Westminster Abbey: twin western towers of honey stone flanking the
    great west window, crenellated parapets, the gothic nave roofline
    stepping down behind."""
    stone = rgb(212, 192, 150)
    dark = rgb(172, 152, 112)
    # nave body
    c.fill_rect(x - 11, base - 10, x + 11, base, stone)
    c.fill_poly([(x - 11, base - 10), (x, base - 15), (x + 11, base - 10)], dark)
    # twin western towers, crenellated
    for tx in (x - 9, x + 6):
        c.fill_rect(tx, base - 18, tx + 3, base, stone)
        c.line(tx, base - 18, tx, base, dark)
        # crenellation
        for bx in range(tx, tx + 4):
            if bx % 2 == 0:
                c.set(bx, base - 19, stone)
        c.set(tx + 1, base - 10, INK)
    # great west window between the towers
    c.fill_rect(x - 2, base - 16, x + 2, base - 8, rgb(72, 78, 92))
    c.line(x, base - 16, x, base - 8, stone)
    c.line(x - 2, base - 12, x + 2, base - 12, stone)
    # pointed west door
    c.line(x, base, x, base - 4, INK)
    c.set(x - 1, base - 4, INK)
    c.set(x + 1, base - 4, INK)
    # flying buttress hints along the nave
    for bx in (x - 11, x + 10):
        c.line(bx, base - 6, bx + (2 if bx < x else -2), base - 9, dark)

def draw_emirates_stadium(c, x, base):
    """Emirates Stadium: the modern elliptical bowl — sweeping cantilevered
    roof ring, translucent cladding bands, Arsenal-red panel accents at
    the entrances."""
    white = rgb(226, 228, 230)
    glass = rgb(148, 172, 188)
    red = rgb(168, 52, 46)
    dark = rgb(184, 188, 194)
    # elliptical drum
    c.fill_rect(x - 14, base - 8, x + 14, base, white)
    # cladding bands
    c.fill_rect(x - 14, base - 6, x + 14, base - 5, glass)
    c.line(x - 14, base - 3, x + 14, base - 3, dark)
    # sweeping cantilevered roof — the curved lip rising mid-span
    c.fill_rect(x - 15, base - 9, x + 15, base - 8, white)
    c.line(x - 15, base - 9, x + 15, base - 9, dark)
    for sx in (-14, -7, 0, 7, 14):
        c.set(x + sx, base - 10, white)
    c.set(x - 13, base - 10, white)
    c.set(x + 13, base - 10, white)
    # red panel accents flanking the glazed entrances
    c.fill_rect(x - 3, base - 4, x + 3, base, glass)
    c.fill_rect(x - 6, base - 4, x - 4, base, red)
    c.fill_rect(x + 4, base - 4, x + 6, base, red)

LANDMARKS = [
    ("big-ben", draw_big_ben, 22),
    ("tower-bridge", draw_tower_bridge, 58),
    ("wembley-stadium", draw_wembley, 95),
    ("westminster-abbey", draw_westminster_abbey, 130),
    ("emirates-stadium", draw_emirates_stadium, 162),
]
