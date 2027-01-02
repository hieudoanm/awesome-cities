"""Bespoke landmark portraits for cixi — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    INK,
    RED_WALL,
    ancient_town,
    hip_roof,
    museum_box,
    rgb,
    temple_hall,
)


def draw_hangzhou_bay_bridge_cixi(c, x, base):
    """Hangzhou Bay Bridge at Cixi: the sea crossing — low causeway and
    twin A-frame cable towers marching across the bay."""
    water = rgb(70, 116, 154)
    deck = rgb(172, 174, 170)
    cable = rgb(226, 226, 218)
    c.fill_rect(x - 14, base - 1, x + 14, base, water)
    c.fill_rect(x - 13, base - 3, x + 13, base - 2, deck)
    for tx in (x - 7, x + 7):
        c.line(tx - 2, base - 3, tx, base - 13, cable)
        c.line(tx + 2, base - 3, tx, base - 13, cable)
        c.line(tx - 1, base - 8, tx + 1, base - 8, cable)
        for spread in (3, 5):
            c.line(tx, base - 10, tx - spread, base - 3, rgb(122, 124, 122))
            c.line(tx, base - 10, tx + spread, base - 3, rgb(122, 124, 122))


def draw_shanglin_yue_kiln(c, x, base):
    """Shanglin Lake Yue Kiln Sites: the long stepped dragon kiln
    climbing the wooded lakeside slope."""
    earth = rgb(154, 112, 74)
    roof = rgb(92, 78, 58)
    celadon = rgb(112, 154, 126)
    # slope and segmented ascending kiln tube
    c.fill_poly([(x - 11, base), (x + 10, base), (x + 3, base - 8), (x - 10, base - 2)], earth)
    for i in range(6):
        xx = x - 8 + i * 3
        yy = base - 2 - i
        c.fill_rect(xx, yy - 2, xx + 2, yy, roof)
        c.set(xx + 1, yy - 1, celadon)
    c.fill_rect(x - 11, base - 1, x + 11, base, rgb(72, 116, 150))


def draw_minghe_ancient_town(c, x, base):
    """Minghe Ancient Town: whitewashed merchant houses and dark tiled
    roofs packed along the narrow waterway."""
    ancient_town(c, x, base, 21)
    # the canal threading the town edge
    c.fill_rect(x - 10, base, x + 10, base, rgb(72, 116, 150))
    c.line(x - 7, base - 1, x + 7, base - 1, rgb(176, 168, 148))


def draw_cixi_museum(c, x, base):
    """Cixi Museum: the 2019 culture-district building — broad pale slab
    with a pitched ceramic-dark roof plane."""
    museum_box(c, x, base, 17, rgb(202, 194, 176), rgb(94, 96, 92), "pitch")


def draw_wulei_temple(c, x, base):
    """Wulei Temple: the mountain monastery above Minghe — red hall
    under a deep grey hip roof."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE, roof_rise=4)


BESPOKE = {
    "cixi": [
        ("hangzhou-bay-bridge-cixi", draw_hangzhou_bay_bridge_cixi, 20),
        ("shanglin-lake-yue-kiln-sites", draw_shanglin_yue_kiln, 56),
        ("minghe-ancient-town", draw_minghe_ancient_town, 94),
        ("cixi-museum", draw_cixi_museum, 130),
        ("wulei-temple", draw_wulei_temple, 162),
    ]
}
