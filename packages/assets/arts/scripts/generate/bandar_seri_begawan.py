"""Bespoke landmark portraits for Bandar Seri Begawan."""

from generate.landmark_kit import GOLD, INK, WHITE, paint_dome, paint_minaret, rgb, shade
from generate.europe_kit import palace, stadium
from generate.southeast_asia_kit import stilt_houses

CITY_ID = "bandar-seri-begawan"


def draw_omar_ali_saifuddien(c, x, base):
    """Omar Ali Saifuddien Mosque: white prayer hall, great gilded dome and
    slender minarets reflected at Brunei's ceremonial lagoon."""
    stone = WHITE
    dark = shade(stone, 0.58)
    c.fill_rect(x - 9, base - 9, x + 9, base, stone)
    c.fill_rect(x - 4, base - 13, x + 4, base - 9, stone)
    paint_dome(c, x, base - 13, 5, GOLD, shade(GOLD, 0.62))
    c.line(x, base - 20, x, base - 22, GOLD)
    for side in (-1, 1):
        paint_minaret(c, x + side * 12, base, 25, stone, dark)
        paint_dome(c, x + side * 7, base - 9, 2, GOLD, shade(GOLD, 0.65))
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 9, base, x + 9, base, dark)


def draw_jame_asr(c, x, base):
    """Jame' Asr Hassanil Bolkiah Mosque: a broad white complex crowned by a
    cluster of golden domes and four high minaret towers."""
    stone = rgb(238, 234, 218)
    dark = shade(stone, 0.57)
    c.fill_rect(x - 12, base - 8, x + 12, base, stone)
    c.fill_rect(x - 5, base - 13, x + 5, base - 8, stone)
    paint_dome(c, x, base - 13, 6, GOLD, shade(GOLD, 0.60))
    for ox in (-7, 7):
        paint_dome(c, x + ox, base - 8, 3, GOLD, shade(GOLD, 0.62))
    for side in (-1, 1):
        tx = x + side * 15
        c.fill_rect(tx - 2, base - 18, tx + 2, base, stone)
        paint_dome(c, tx, base - 18, 3, GOLD, shade(GOLD, 0.62))
        c.line(tx, base - 23, tx, base - 25, GOLD)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 12, base, x + 12, base, dark)


def draw_istana_nurul_iman(c, x, base):
    """Istana Nurul Iman: sprawling white royal palace whose long facade is
    punctuated by repeated golden domes."""
    palace(c, x, base, rgb(232, 228, 212), width=31, height=9, columns=True, pediment=False)
    paint_dome(c, x, base - 12, 4, GOLD, shade(GOLD, 0.62))
    for ox in (-10, 10):
        c.fill_rect(x + ox - 2, base - 11, x + ox + 2, base - 9, WHITE)
        paint_dome(c, x + ox, base - 11, 3, GOLD, shade(GOLD, 0.62))


def draw_kampong_ayer(c, x, base):
    """Kampong Ayer: dense timber stilt houses clustered above the Brunei
    River."""
    stilt_houses(c, x, base)


def draw_hassanal_bolkiah_stadium(c, x, base):
    """Hassanal Bolkiah National Stadium: low open concrete bowl with a light
    cantilevered roof line."""
    stadium(c, x, base, rgb(176, 174, 158), accent=GOLD)


BESPOKE = {
    CITY_ID: [
        ("omar-ali-saifuddien-mosque", draw_omar_ali_saifuddien, 20),
        ("jame-asr-hassanil-bolkiah-mosque", draw_jame_asr, 56),
        ("istana-nurul-iman", draw_istana_nurul_iman, 94),
        ("kampong-ayer-stilt-village", draw_kampong_ayer, 128),
        ("hassanal-bolkiah-stadium", draw_hassanal_bolkiah_stadium, 162),
    ]
}
