"""Bespoke landmark portraits for lianyungang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    INK,
    GOLD,
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_huaguo_mountain_temple(c, x, base):
    """Huaguo Mountain Temple: the monkey king's home peak — summit temple
    halls above the clouds, the great stone ape-mountain crags."""
    ochre = rgb(200, 150, 90)
    dark = rgb(156, 110, 62)
    roof = rgb(88, 90, 96)
    crag = rgb(150, 146, 140)
    cloud = rgb(210, 214, 218)
    # the craggy peak — jumbled stone masses
    c.fill_poly([(x - 8, base), (x - 4, base - 6), (x, base - 4), (x + 4, base - 7), (x + 8, base)], crag)
    c.line(x - 4, base - 6, x, base - 4, rgb(110, 106, 100))
    # cloud wisps wrapping the slopes
    c.line(x - 7, base - 3, x - 2, base - 3, cloud)
    c.line(x + 1, base - 2, x + 6, base - 2, cloud)
    # summit temple hall — highest point
    c.fill_rect(x - 1, base - 10, x + 3, base - 7, ochre)
    c.fill_poly([(x - 2, base - 10), (x + 1, base - 12), (x + 4, base - 10)], roof)
    c.line(x - 2, base - 10, x + 1, base - 12, INK)


def draw_lianyungang_museum(c, x, base):
    """Lianyungang Museum: the port-city museum — wave-crested roofline
    rolling like the yellow sea, blue glass face."""
    white = rgb(234, 236, 238)
    dark = rgb(180, 182, 186)
    glass = rgb(100, 150, 190)
    width = 18
    x0 = x - width // 2
    # blue glass face — the sea-mirror facade
    c.fill_rect(x0, base - 5, x0 + width, base, glass)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 5, px, base, rgb(80, 124, 160))
    # wave-crested roofline — three rolling crests
    for cx in (x0 + 3, x0 + 9, x0 + 15):
        c.fill_ellipse(cx, base - 6, 3, 1, white)
    c.fill_rect(x0, base - 6, x0 + width, base - 5, white)
    c.line(x0, base - 7, x0 + width, base - 7, dark)


def draw_lianyungang_sports_center_stadium(c, x, base):
    """Lianyungang Sports Center Stadium: the harbour arena — sail-form
    canopy rising over the west stand like a cargo ship's canvas."""
    white = rgb(236, 238, 240)
    dark = rgb(180, 182, 186)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, rgb(130, 136, 142))
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    # the sail canopy — tall curved triangle over the west
    c.fill_poly([(x0 + 3, base - 4), (x0 + 4, base - 12), (x0 + 12, base - 4)], white)
    c.line(x0 + 4, base - 12, x0 + 12, base - 4, dark)
    c.line(x0 + 3, base - 4, x0 + 4, base - 12, dark)
    # mast line holding the sail
    c.line(x0 + 4, base - 12, x0 + 4, base - 4, dark)


def draw_haiwei_temple(c, x, base):
    """Haiwei Temple: the sea-guarding monastery — grey halls under deep
    eaves facing the yellow sea, stone lion pair at the gate."""
    grey = rgb(168, 166, 160)
    dark = rgb(128, 126, 120)
    roof = rgb(80, 82, 88)
    sea = rgb(70, 110, 148)
    # the hall — sea-grey mass
    c.fill_rect(x - 5, base - 4, x + 5, base, grey)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # deep-eaved roof — wide sombre sweep
    c.fill_poly([(x - 7, base - 4), (x - 5, base - 8), (x + 5, base - 8), (x + 7, base - 4)], roof)
    c.line(x - 7, base - 4, x - 5, base - 8, INK)
    c.line(x + 5, base - 8, x + 7, base - 4, INK)
    # stone lion pair at the gate — small guardian lumps
    c.fill_circle(x - 3, base - 1, 1, grey)
    c.fill_circle(x + 3, base - 1, 1, grey)
    # the sea beyond — water strip
    c.line(x - 8, base, x + 8, base, sea)


def draw_lianyungang_tower(c, x, base):
    """Lianyungang Tower: the coastal observation needle — tapered white
    shaft, double-deck pod, harbour-facing antenna."""
    white = rgb(236, 238, 240)
    dark = rgb(180, 182, 186)
    glass = rgb(120, 170, 200)
    # tapered shaft
    c.fill_poly([(x - 2, base), (x - 1, base - 12), (x + 1, base - 12), (x + 2, base)], white)
    c.line(x - 2, base, x - 1, base - 12, dark)
    c.line(x + 1, base - 12, x + 2, base, dark)
    # double-deck pod — two glass rings
    c.fill_rect(x - 3, base - 14, x + 3, base - 12, glass)
    c.line(x - 3, base - 14, x + 3, base - 14, dark)
    c.fill_rect(x - 2, base - 16, x + 2, base - 14, glass)
    c.line(x - 2, base - 16, x + 2, base - 16, dark)
    # antenna needle
    c.line(x, base - 16, x, base - 20, dark)
    c.set(x, base - 21, rgb(220, 80, 70))



BESPOKE = {
    "lianyungang": [
        ("huaguo-mountain-temple", draw_huaguo_mountain_temple, 20),
        ("lianyungang-museum", draw_lianyungang_museum, 56),
        (
            "lianyungang-sports-center-stadium",
            draw_lianyungang_sports_center_stadium,
            94,
        ),
        ("haiwei-temple", draw_haiwei_temple, 130),
        ("lianyungang-tower", draw_lianyungang_tower, 162),
    ]
}
