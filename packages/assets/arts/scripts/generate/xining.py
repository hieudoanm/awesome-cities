"""Bespoke landmark portraits for xining — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,
    INK,
    GOLD,
    GREY_TILE,
    RED_WALL,
    TEMPLE_GREEN,
    mosque,
    stadium_bowl,
    temple_hall,
    tv_tower,
)


def draw_dongguan_mosque_xining(c, x, base):
    """Dongguan Mosque: xining's great mosque — vast green-domed prayer hall
    behind the arched screen wall, twin towering minarets in chinese-islamic
    brick."""
    white = rgb(238, 236, 230)
    dark = rgb(190, 188, 180)
    green = rgb(70, 140, 90)
    brick = rgb(180, 150, 120)
    # the great dome — wide green onion over the hall
    c.fill_rect(x - 5, base - 5, x + 5, base, white)
    c.line(x - 5, base - 5, x + 5, base - 5, dark)
    c.fill_ellipse(x, base - 5, 4, 3, green)
    c.fill_circle(x, base - 8, 1, green)
    c.line(x, base - 9, x, base - 10, GOLD)
    # arched screen wall openings
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # twin towering brick minarets — tall slender chinese-islamic shafts
    for mx in (x - 8, x + 8):
        c.fill_rect(mx - 1, base - 12, mx + 1, base, brick)
        c.line(mx - 1, base - 12, mx - 1, base, dark)
        c.fill_rect(mx - 1, base - 12, mx + 1, base - 11, rgb(150, 120, 94))
        c.fill_poly([(mx - 1, base - 12), (mx, base - 14), (mx + 1, base - 12)], green)


def draw_ta_er_monastery(c, x, base):
    """Ta'er Monastery: kumbum's golden roof — the gilded temple roof blazing
    over white tibetan walls, row of eight white chorten stupas."""
    white = rgb(240, 238, 232)
    dark = rgb(192, 188, 180)
    red = rgb(150, 60, 46)
    # white tibetan wall mass — battered inward slope
    c.fill_poly([(x - 8, base), (x - 6, base - 5), (x + 6, base - 5), (x + 8, base)], white)
    c.line(x - 6, base - 5, x + 6, base - 5, dark)
    # red frieze band — the maroon pembe stripe
    c.fill_rect(x - 6, base - 6, x + 6, base - 5, red)
    # the golden roof — blazing gilded hip
    c.fill_poly([(x - 7, base - 6), (x - 5, base - 10), (x + 5, base - 10), (x + 7, base - 6)], GOLD)
    c.line(x - 5, base - 10, x + 5, base - 10, rgb(180, 134, 36))
    # chorten stupas in a row — small white spired mounds
    for sx in (x - 10, x - 8, x + 8, x + 10):
        c.fill_ellipse(sx, base, 1, 1, white)
        c.line(sx, base - 1, sx, base - 3, white)
        c.set(sx, base - 3, GOLD)


def draw_north_mountain_temple_xining(c, x, base):
    """North Mountain Temple: the tulou cliff monastery — shrine niches and
    plank walkways hanging on the red sandstone cliff face."""
    cliff = rgb(178, 110, 80)
    dark = rgb(136, 80, 58)
    timber = rgb(150, 100, 60)
    roof = rgb(84, 86, 92)
    # the red sandstone cliff — sheer slab
    c.fill_poly([(x - 8, base), (x - 6, base - 11), (x + 5, base - 10), (x + 8, base)], cliff)
    c.line(x - 6, base - 11, x + 5, base - 10, dark)
    # strata lines down the rock
    c.line(x - 6, base - 7, x + 6, base - 6, dark)
    c.line(x - 7, base - 4, x + 7, base - 3, dark)
    # shrine niches — dark caves with tiny roofs
    c.fill_rect(x - 3, base - 6, x - 1, base - 4, INK)
    c.fill_poly([(x - 4, base - 6), (x - 2, base - 7), (x, base - 6)], roof)
    c.fill_rect(x + 2, base - 8, x + 4, base - 6, INK)
    c.fill_poly([(x + 1, base - 8), (x + 3, base - 9), (x + 5, base - 8)], roof)
    # plank walkway — horizontal timber ledge
    c.line(x - 5, base - 3, x + 3, base - 3, timber)


def draw_xining_tv_tower(c, x, base):
    """Xining TV Tower: the plateau needle — lattice steel shaft with a
    stacked double lantern pod, high over the huangshui valley."""
    steel = rgb(140, 146, 152)
    dark = rgb(104, 110, 116)
    red = rgb(200, 60, 50)
    # lattice shaft — crisscross open frame
    c.line(x - 2, base, x - 1, base - 12, steel)
    c.line(x + 2, base, x + 1, base - 12, steel)
    for yy in range(base - 2, base - 12, 3):
        c.line(x - 2, yy + 2, x + 1, yy, dark)
        c.line(x + 2, yy + 2, x - 1, yy, dark)
    # stacked double lantern pods
    c.fill_rect(x - 3, base - 14, x + 3, base - 12, steel)
    c.line(x - 3, base - 14, x + 3, base - 14, dark)
    c.fill_rect(x - 2, base - 16, x + 2, base - 14, steel)
    # antenna with aircraft warning dot
    c.line(x, base - 16, x, base - 20, dark)
    c.set(x, base - 21, red)


def draw_xining_stadium(c, x, base):
    """Xining Stadium: the high-plateau arena — white ring with red seat band
    and slim altitude-training floodlight masts."""
    white = rgb(234, 236, 238)
    dark = rgb(180, 182, 186)
    red = rgb(200, 60, 50)
    width = 22
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, white)
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    # red seat band
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, red)
    # low partial canopy — centre strip only
    c.fill_rect(x0 + 7, base - 8, x0 + width - 7, base - 5, white)
    c.line(x0 + 7, base - 8, x0 + width - 7, base - 8, dark)
    # slim floodlight masts — four high-altitude pylons
    for px in (x0 + 2, x0 + width - 2):
        c.line(px, base - 5, px, base - 12, dark)
        c.line(px - 1, base - 12, px + 1, base - 12, INK)



BESPOKE = {
    "xining": [
        ("dongguan-mosque-xining", draw_dongguan_mosque_xining, 20),
        ("ta-er-monastery", draw_ta_er_monastery, 56),
        ("north-mountain-temple-xining", draw_north_mountain_temple_xining, 94),
        ("xining-tv-tower", draw_xining_tv_tower, 130),
        ("xining-stadium", draw_xining_stadium, 162),
    ]
}
