"""Bespoke landmark portraits for Surabaya."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import mosque, obelisk, stadium
from generate.southeast_asia_kit import chinese_temple, tiered_roof

CITY_ID = "surabaya"


def draw_heroes_monument(c, x, base):
    """Heroes Monument Surabaya: tall pale inverted-flame obelisk, fluted and
    tapering over a small ceremonial plinth."""
    obelisk(c, x, base, rgb(218, 210, 188), height=29, plinth=True)
    for ox in (-2, 2):
        c.line(x + ox, base - 5, x + ox // 2, base - 24, shade(rgb(218, 210, 188), 0.58))


def draw_cheng_hoo(c, x, base):
    """Cheng Hoo Mosque: Chinese-style mosque with red columns and layered
    green pagoda roof instead of a conventional dome."""
    chinese_temple(c, x, base, rgb(174, 56, 44), rgb(48, 128, 86))
    c.line(x, base - 14, x, base - 18, GOLD)


def draw_ampel(c, x, base):
    """Ampel Mosque: old white Arab-quarter mosque with broad layered Javanese
    roof and slim minaret."""
    stone = rgb(218, 210, 188)
    c.fill_rect(x - 9, base - 8, x + 9, base, stone)
    tiered_roof(c, x, base - 8, 10, rgb(96, 82, 62))
    tiered_roof(c, x, base - 12, 7, rgb(96, 82, 62))
    c.line(x + 12, base, x + 12, base - 18, stone)
    c.fill_poly([(x + 11, base - 18), (x + 12, base - 22), (x + 13, base - 18)], stone)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)


def draw_gelora_bung_tomo(c, x, base):
    """Gelora Bung Tomo Stadium: wide modern concrete ring with green accent."""
    stadium(c, x, base, rgb(170, 172, 156), accent=rgb(52, 138, 82))


def draw_submarine(c, x, base):
    """Surabaya Submarine Monument: dark KRI Pasopati submarine hull with fin
    and bow taper, mounted ashore."""
    hull = rgb(38, 48, 54)
    hi = rgb(82, 98, 104)
    c.fill_ellipse(x, base - 4, 13, 4, hull)
    c.fill_poly([(x - 13, base - 4), (x - 17, base - 6), (x - 16, base - 2)], hull)
    c.fill_rect(x + 2, base - 11, x + 5, base - 6, hull)
    c.fill_rect(x + 3, base - 13, x + 4, base - 11, hull)
    c.line(x - 10, base - 6, x + 9, base - 6, hi)
    c.line(x - 15, base, x + 15, base, rgb(112, 102, 82))


BESPOKE = {
    CITY_ID: [
        ("heroes-monument-surabaya", draw_heroes_monument, 20),
        ("cheng-hoo-mosque", draw_cheng_hoo, 56),
        ("ampel-mosque", draw_ampel, 94),
        ("gelora-bung-tomo-stadium", draw_gelora_bung_tomo, 128),
        ("surabaya-submarine-monument", draw_submarine, 162),
    ]
}
