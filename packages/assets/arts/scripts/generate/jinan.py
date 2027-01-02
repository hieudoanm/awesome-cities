"""Bespoke landmark portraits for jinan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    TEMPLE_GREEN,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_baotu_spring_pavilion(c, x, base):
    """Baotu Spring: the Number One Spring — three white jets boiling
    through the rectangular pool beside the double-eaved Guanlan pavilion."""
    water = rgb(64, 142, 164)
    foam = rgb(224, 244, 244)
    wood = rgb(148, 66, 44)
    roof = rgb(74, 94, 88)
    # rectangular stone-edged pool
    c.fill_rect(x - 11, base - 1, x + 11, base, water)
    c.line(x - 11, base - 2, x + 11, base - 2, rgb(170, 168, 154))
    # the three signature spring outlets
    for sx in (x - 4, x, x + 4):
        c.line(sx, base - 1, sx, base - 4, foam)
        c.set(sx - 1, base - 3, foam)
        c.set(sx + 1, base - 4, foam)
    # Guanlan pavilion behind the west edge
    for px in (x - 9, x - 6):
        c.line(px, base - 2, px, base - 7, wood)
    c.fill_poly([(x - 10, base - 7), (x - 7, base - 10), (x - 4, base - 7)], roof)
    c.fill_poly([(x - 9, base - 10), (x - 7, base - 12), (x - 5, base - 10)], roof)


def draw_daming_lake_pavilion(c, x, base):
    """Lixia Pavilion on Daming Lake: the octagonal red-pillared island
    pavilion — blue-grey double eaves lifting over open water."""
    water = rgb(68, 118, 150)
    red = rgb(164, 58, 40)
    roof = rgb(78, 102, 104)
    c.fill_rect(x - 10, base - 1, x + 10, base, water)
    # island footing
    c.fill_ellipse(x, base - 1, 7, 2, rgb(120, 132, 92))
    # open octagonal body: eight red posts and a rail
    for px in range(x - 4, x + 5, 2):
        c.line(px, base - 2, px, base - 7, red)
    c.line(x - 5, base - 4, x + 5, base - 4, rgb(178, 126, 82))
    # double-eaved pyramidal roof with pointed finial
    c.fill_poly([(x - 7, base - 7), (x, base - 10), (x + 7, base - 7)], roof)
    c.fill_poly([(x - 4, base - 10), (x, base - 13), (x + 4, base - 10)], roof)
    c.set(x, base - 14, rgb(198, 154, 56))


def draw_thousand_buddha_temple(c, x, base):
    """Thousand Buddha Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 14, rgb(186, 101, 69), rgb(151, 86, 50), roof_rise=4)


def draw_jinan_olympic_stadium(c, x, base):
    """Jinan Olympic Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 33, "partial", shell=rgb(202, 196, 213), band=rgb(120, 118, 126))


def draw_hongjialou_cathedral(c, x, base):
    """Hongjialou Cathedral: jinan's gothic revival — twin slender spires, grey
    brick with white trim, rose window."""
    brick = rgb(170, 164, 152)
    dark = rgb(130, 124, 112)
    c.fill_rect(x - 6, base - 7, x + 6, base, brick)
    for tx in (x - 6, x + 4):
        c.fill_rect(tx, base - 12, tx + 2, base, brick)
        c.fill_poly(
            [(tx - 1, base - 12), (tx + 1, base - 17), (tx + 3, base - 12)],
            dark,
        )
        c.set(tx + 1, base - 18, INK)
    c.fill_circle(x, base - 5, 1, INK)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


BESPOKE = {
    "jinan": [
        ("baotu-spring-pavilion", draw_baotu_spring_pavilion, 20),
        ("daming-lake-pavilion", draw_daming_lake_pavilion, 56),
        ("thousand-buddha-temple", draw_thousand_buddha_temple, 94),
        ("jinan-olympic-stadium", draw_jinan_olympic_stadium, 130),
        ("hongjialou-cathedral", draw_hongjialou_cathedral, 162),
    ]
}
