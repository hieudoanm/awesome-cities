"""Bespoke landmark portraits for Makkah — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "makkah"


def draw_abraj_clock_tower(c, x, base):
    """Abraj Al-Bait Clock Tower: the great clock tower over the haram —
    the tallest clock tower in the world, four vast clock faces, the
    crescent finial, its massive stepped podium."""
    stone = rgb(186, 170, 148)
    dark = rgb(148, 132, 112)
    green = rgb(30, 148, 96)
    gold = rgb(212, 180, 92)
    # stepped podium mass — the towers of the complex
    c.fill_rect(x - 7, base - 4, x + 7, base, stone)
    c.fill_rect(x - 5, base - 8, x + 5, base - 4, stone)
    c.fill_rect(x - 4, base - 11, x + 4, base - 8, stone)
    # the main tower shaft — narrowing stages
    c.fill_rect(x - 3, base - 16, x + 3, base - 11, stone)
    c.line(x - 3, base - 16, x - 3, base - 11, dark)
    c.line(x + 3, base - 16, x + 3, base - 11, dark)
    # the great clock face — vast white dial
    c.fill_rect(x - 2, base - 19, x + 2, base - 16, rgb(240, 240, 236))
    c.fill_circle(x, base - 17, 1, INK)
    c.set(x, base - 17, rgb(240, 240, 236))
    # arabic numerals hint — corner marks
    c.set(x - 1, base - 18, INK)
    c.set(x + 1, base - 18, INK)
    # green glass crown + golden crescent finial
    c.fill_rect(x - 1, base - 21, x + 1, base - 19, green)
    c.line(x, base - 21, x, base - 23, gold)
    c.set(x, base - 23, gold)
    c.set(x + 1, base - 23, gold)


def draw_kaaba(c, x, base):
    """Masjid al-Haram — the Kaaba: the black-draped cube at the center
    of islam's holiest mosque, gold kiswa band, set in the white marble
    mataf — the single most sacred silhouette on earth."""
    black = rgb(30, 28, 26)
    gold = rgb(212, 180, 92)
    marble = rgb(238, 236, 228)
    # the mataf — white marble floor ring
    c.fill_rect(x - 7, base - 1, x + 7, base, marble)
    c.line(x - 7, base - 1, x + 7, base - 1, rgb(200, 198, 190))
    # the black cube — the kiswa-draped kaaba
    c.fill_rect(x - 3, base - 7, x + 3, base - 1, black)
    c.line(x - 3, base - 7, x - 3, base - 1, rgb(16, 14, 12))
    c.line(x + 3, base - 7, x + 3, base - 1, rgb(16, 14, 12))
    # the gold band — the embroidered calligraphy band
    c.line(x - 3, base - 5, x + 3, base - 5, gold)
    c.line(x - 3, base - 4, x + 3, base - 4, gold)


def draw_mualla_gate(c, x, base):
    """Jannat al-Mualla Cemetery Gate: the white arched portal of the
    sacred cemetery — pointed arch opening, stepped crenellation."""
    white = rgb(240, 236, 226)
    dark = rgb(194, 190, 180)
    # flanking portal masses
    c.fill_rect(x - 5, base - 7, x - 2, base, white)
    c.fill_rect(x + 2, base - 7, x + 5, base, white)
    c.line(x - 5, base - 7, x - 2, base - 7, dark)
    c.line(x + 2, base - 7, x + 5, base - 7, dark)
    # the pointed arch bridging the portal
    c.fill_poly([(x - 2, base - 7), (x, base - 9), (x + 2, base - 7)], white)
    c.fill_poly([(x - 1, base - 7), (x, base - 8), (x + 1, base - 7)], INK)
    # the arch void below
    c.fill_rect(x - 1, base - 7, x + 1, base, INK)
    # stepped crenellation
    for cx in (x - 5, x - 3, x + 3, x + 5):
        c.set(cx - 1, base - 8, white)


def draw_ajyad_fortress(c, x, base):
    """Ajyad Fortress: the ottoman hilltop fort — stone ramparts and
    square towers on the rocky spur above the haram."""
    stone = rgb(204, 190, 162)
    dark = rgb(164, 150, 124)
    c.fill_poly([(x - 10, base), (x - 5, base - 3), (x + 4, base - 3), (x + 9, base)], rgb(152, 140, 122))
    c.fill_rect(x - 7, base - 6, x + 6, base - 3, stone)
    c.line(x - 7, base - 6, x + 6, base - 6, dark)
    for cx in range(x - 6, x + 6, 2):
        c.set(cx, base - 7, stone)
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 9, tx + 2, base - 3, stone)
        c.line(tx, base - 9, tx, base - 3, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 10, stone)


def draw_jamarat_bridge(c, x, base):
    """Mina Jamarat Bridge: the multi-level stoning bridge — tiered
    concrete decks carried on piers, the great crowd structure of the
    hajj."""
    concrete = rgb(206, 204, 198)
    dark = rgb(164, 162, 156)
    width = 22
    x0 = x - width // 2
    # tiered decks — three levels stepping up
    c.fill_rect(x0, base - 3, x0 + width, base - 2, concrete)
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base - 4, concrete)
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 6, concrete)
    c.line(x0, base - 3, x0 + width, base - 3, dark)
    c.line(x0 + 1, base - 5, x0 + width - 1, base - 5, dark)
    c.line(x0 + 3, base - 7, x0 + width - 3, base - 7, dark)
    # piers carrying the decks
    for px in range(x0 + 1, x0 + width - 1, 5):
        c.fill_rect(px, base - 2, px, base, concrete)
    # ramps hint at the ends
    c.line(x0, base - 2, x0 - 2, base, concrete)
    c.line(x0 + width, base - 2, x0 + width + 2, base, concrete)


LANDMARKS = [
    ("abraj-al-bait-clock-tower", draw_abraj_clock_tower, 20),
    ("masjid-al-haram-kaaba", draw_kaaba, 56),
    ("jannat-al-mualla-cemetery-gate", draw_mualla_gate, 94),
    ("ajyad-fortress", draw_ajyad_fortress, 130),
    ("mina-jamarat-bridge", draw_jamarat_bridge, 162),
]
