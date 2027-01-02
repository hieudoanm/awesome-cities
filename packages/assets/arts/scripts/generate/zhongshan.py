"""Bespoke landmark portraits for zhongshan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    INK,
    GOLD,
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_sun_yat_sen_memorial_hall(c, x, base):
    """Sun Yat-sen Memorial Hall: the founder's memorial — blue-glazed
    octagonal pavilion roof over white walls, republican dignity."""
    white = rgb(240, 238, 232)
    dark = rgb(192, 188, 180)
    blue = rgb(70, 110, 170)
    blue_d = rgb(50, 84, 134)
    # white hall mass — symmetrical
    c.fill_rect(x - 6, base - 5, x + 6, base, white)
    for px in range(x - 5, x + 6, 2):
        c.line(px, base - 5, px, base, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # blue-glazed roof — the republican blue, octagonal hint with centre crown
    c.fill_poly([(x - 7, base - 5), (x - 5, base - 9), (x + 5, base - 9), (x + 7, base - 5)], blue)
    c.line(x - 7, base - 5, x - 5, base - 9, blue_d)
    c.line(x + 5, base - 9, x + 7, base - 5, blue_d)
    # small crown tier — the octagonal echo
    c.fill_rect(x - 2, base - 11, x + 2, base - 9, white)
    c.fill_poly([(x - 3, base - 11), (x, base - 13), (x + 3, base - 11)], blue)
    c.line(x, base - 13, x, base - 14, GOLD)


def draw_zhongshan_museum(c, x, base):
    """Zhongshan Museum: the pearl-delta museum — brick-red qilou arcade
    echoing the city's shophouse streets, modern glass behind."""
    brick = rgb(172, 88, 62)
    dark = rgb(132, 64, 46)
    glass = rgb(100, 140, 175)
    width = 16
    x0 = x - width // 2
    # glass modern mass behind
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base - 2, glass)
    # the qilou arcade — brick arches on the street face
    c.fill_rect(x0, base - 5, x0 + width, base, brick)
    for px in range(x0 + 1, x0 + width - 2, 4):
        c.fill_rect(px, base - 3, px + 2, base, INK)
        c.fill_ellipse(px + 1, base - 3, 1, 1, INK)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # tiled cap
    c.fill_poly([(x0 - 1, base - 5), (x0 + 1, base - 7), (x0 + width - 1, base - 7), (x0 + width + 1, base - 5)], rgb(84, 86, 92))


def draw_zhongshan_sports_center_stadium(c, x, base):
    """Zhongshan Sports Center Stadium: the pearl-delta arena — red-banded
    ring with sweeping white canopy, torch-red seat flash."""
    white = rgb(234, 236, 238)
    dark = rgb(180, 182, 186)
    red = rgb(200, 60, 50)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(130, 136, 142))
    # torch-red seat flash — continuous vivid band
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, red)
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, red)
    # sweeping white canopy — asymmetric full-side sweep
    c.fill_poly([(x0 + 2, base - 5), (x0 + 6, base - 10), (x0 + width - 4, base - 7), (x0 + width - 2, base - 5)], white)
    c.line(x0 + 6, base - 10, x0 + width - 4, base - 7, dark)
    c.line(x0 + 2, base - 5, x0 + 6, base - 10, dark)


def draw_qijiang_park_tower(c, x, base):
    """Qijiang Park Tower: the riverside pavilion tower — three-eaved
    viewing tower over the qijiang water, vermilion columns."""
    vermilion = rgb(190, 70, 50)
    dark = rgb(146, 50, 38)
    roof = rgb(84, 86, 92)
    water = rgb(96, 132, 164)
    # river strip
    c.fill_rect(x - 8, base - 1, x + 8, base, water)
    # three-eaved tower — stacked diminishing tiers
    for tier in range(3):
        tw = 4 - tier
        ty = base - 1 - tier * 4
        c.fill_rect(x - tw, ty - 3, x + tw, ty, vermilion)
        for px in range(x - tw + 1, x + tw, 2):
            c.line(px, ty - 3, px, ty, dark)
        c.fill_poly([(x - tw - 1, ty - 3), (x, ty - 6 - tier // 2), (x + tw + 1, ty - 3)], roof)
        c.line(x - tw - 1, ty - 3, x, ty - 6 - tier // 2, INK)
    # finial
    c.line(x, base - 13, x, base - 15, GOLD)


def draw_zhongshan_confucius_temple(c, x, base):
    """Zhongshan Confucius Temple: the delta wenmiao — vermilion walls with
    swallow-tail ridge, ceramic shiwan figurines along the spine."""
    red = rgb(160, 62, 46)
    dark = rgb(120, 44, 34)
    roof = rgb(80, 82, 88)
    # vermilion hall — deep walls
    c.fill_rect(x - 5, base - 5, x + 5, base, red)
    for px in range(x - 4, x + 5, 2):
        c.line(px, base - 5, px, base, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # swallow-tail ridge — cantonese roof craft
    c.fill_poly([(x - 7, base - 5), (x - 5, base - 8), (x + 5, base - 8), (x + 7, base - 5)], roof)
    c.line(x - 7, base - 5, x - 8, base - 8, INK)
    c.line(x + 7, base - 5, x + 8, base - 8, INK)
    # shiwan ceramic figurines — coloured dots along the spine
    for i, px in enumerate((x - 3, x - 1, x + 1, x + 3)):
        c.set(px, base - 8, (rgb(90, 140, 180), rgb(228, 175, 55), rgb(120, 170, 100), rgb(200, 90, 130))[i])



BESPOKE = {
    "zhongshan": [
        ("sun-yat-sen-memorial-hall", draw_sun_yat_sen_memorial_hall, 20),
        ("zhongshan-museum", draw_zhongshan_museum, 56),
        ("zhongshan-sports-center-stadium", draw_zhongshan_sports_center_stadium, 94),
        ("qijiang-park-tower", draw_qijiang_park_tower, 130),
        ("zhongshan-confucius-temple", draw_zhongshan_confucius_temple, 162),
    ]
}
