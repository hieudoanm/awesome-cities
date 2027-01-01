"""Bespoke landmark portraits for Yangon."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import stadium
from generate.southeast_asia_kit import golden_stupa, tiered_roof

CITY_ID = "yangon"


def draw_shwedagon(c, x, base):
    """Shwedagon Pagoda: Myanmar's immense golden bell stupa ringed by a
    constellation of small spires."""
    for ox, h, w in ((-9, 11, 3), (9, 11, 3), (-5, 15, 4), (5, 15, 4)):
        golden_stupa(c, x + ox, base, rgb(214, 158, 45), height=h, width=w)
    golden_stupa(c, x, base, GOLD, height=30, width=8)


def draw_sule(c, x, base):
    """Sule Pagoda: compact octagonal golden stupa rising directly from the
    center of downtown Yangon."""
    c.fill_poly([(x - 6, base), (x - 4, base - 5), (x + 4, base - 5), (x + 6, base)], GOLD)
    golden_stupa(c, x, base - 3, GOLD, height=19, width=5)


def draw_chaukhtatgyi(c, x, base):
    """Chaukhtatgyi Buddha: the huge reclining Buddha, read as a long white
    horizontal figure with a golden head and robe edge."""
    robe = rgb(222, 210, 184)
    skin = rgb(222, 170, 116)
    dark = shade(robe, 0.56)
    c.fill_rect(x - 13, base - 6, x + 10, base, robe)
    c.line(x - 13, base - 6, x + 10, base - 6, GOLD)
    c.fill_circle(x + 10, base - 7, 4, skin)
    c.fill_rect(x + 7, base - 9, x + 12, base - 6, GOLD)
    c.line(x - 13, base, x + 12, base, dark)


def draw_karaweik(c, x, base):
    """Karaweik Palace: a gilded royal barge with layered roofs and the tall
    mythical bird prow floating on Kandawgyi Lake."""
    hull = rgb(150, 70, 44)
    gold = GOLD
    c.fill_poly([(x - 13, base - 2), (x - 10, base), (x + 10, base), (x + 13, base - 3)], hull)
    c.fill_rect(x - 8, base - 8, x + 7, base - 3, rgb(196, 126, 54))
    tiered_roof(c, x - 1, base - 8, 8, gold)
    tiered_roof(c, x - 1, base - 12, 6, gold)
    c.fill_poly([(x + 9, base - 3), (x + 13, base - 11), (x + 11, base - 3)], gold)
    c.set(x + 12, base - 10, INK)
    c.line(x - 13, base, x + 13, base, rgb(52, 112, 152))


def draw_thuwunna(c, x, base):
    """Thuwunna Stadium: low ringed concrete stadium bowl with dark open
    center."""
    stadium(c, x, base, rgb(172, 170, 150), fins=False)


BESPOKE = {
    CITY_ID: [
        ("shwedagon-pagoda", draw_shwedagon, 20),
        ("sule-pagoda", draw_sule, 56),
        ("chaukhtatgyi-buddha", draw_chaukhtatgyi, 94),
        ("karaweik-palace", draw_karaweik, 128),
        ("thuwunna-stadium", draw_thuwunna, 162),
    ]
}
