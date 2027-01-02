"""Bespoke landmark portraits for Izmir — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "izmir"


def draw_izmir_clock_tower(c, x, base):
    """Izmir Clock Tower: the ornate ottoman tower of konak square —
    slender tiered shaft, arched openings, the city's beloved symbol."""
    stone = rgb(218, 204, 180)
    dark = rgb(174, 160, 138)
    # tiered base — the fountain-like footing
    c.fill_rect(x - 2, base - 3, x + 2, base, stone)
    c.line(x - 2, base - 3, x + 2, base - 3, dark)
    # slender shaft — narrower upper section
    c.fill_rect(x - 1, base - 10, x + 1, base - 3, stone)
    c.line(x - 1, base - 10, x - 1, base - 3, dark)
    c.line(x + 1, base - 10, x + 1, base - 3, dark)
    # arched openings band
    c.fill_rect(x - 2, base - 12, x + 2, base - 10, stone)
    c.line(x - 1, base - 11, x - 1, base - 10, INK)
    c.line(x + 1, base - 11, x + 1, base - 10, INK)
    # clock stage
    c.fill_rect(x - 2, base - 14, x + 2, base - 12, stone)
    c.fill_circle(x, base - 13, 1, INK)
    c.set(x, base - 13, stone)
    # ottoman cap — the small dome finial
    c.fill_ellipse(x, base - 14, 1, 1, rgb(100, 104, 112))
    c.line(x, base - 15, x, base - 18, GOLD)


def draw_kadifekale(c, x, base):
    """Kadifekale — the Velvet Castle: the ancient hilltop fortress —
    stone ramparts and square towers above the bay."""
    stone = rgb(190, 172, 140)
    dark = rgb(152, 136, 106)
    c.fill_poly([(x - 10, base), (x - 5, base - 3), (x + 4, base - 3), (x + 9, base)], rgb(148, 136, 118))
    c.fill_rect(x - 7, base - 6, x + 6, base - 3, stone)
    c.line(x - 7, base - 6, x + 6, base - 6, dark)
    for cx in range(x - 6, x + 6, 2):
        c.set(cx, base - 7, stone)
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 9, tx + 2, base - 3, stone)
        c.line(tx, base - 9, tx, base - 3, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 10, stone)


def draw_asansor(c, x, base):
    """Asansor — the Elevator Tower: the 1907 brick lift tower joining
    the cliff-top street to the shore — the tall arched brick shaft."""
    brick = rgb(176, 104, 68)
    dark = rgb(138, 78, 50)
    cream = rgb(232, 224, 206)
    # the tall brick shaft
    c.fill_rect(x - 2, base - 16, x + 2, base, brick)
    c.line(x - 2, base - 16, x - 2, base, dark)
    c.line(x + 2, base - 16, x + 2, base, dark)
    # arched openings up the shaft
    for wy in (base - 4, base - 8, base - 12):
        c.fill_rect(x - 1, wy, x + 1, wy + 1, INK)
    # cream banding — the tower's striped masonry
    c.line(x - 2, base - 6, x + 2, base - 6, cream)
    c.line(x - 2, base - 11, x + 2, base - 11, cream)
    # crown — the open terrace deck
    c.fill_rect(x - 3, base - 17, x + 3, base - 16, brick)
    c.line(x - 3, base - 17, x + 3, base - 17, dark)
    c.fill_rect(x - 2, base - 19, x + 2, base - 17, cream)
    # railing posts
    for rx in range(x - 2, x + 3, 2):
        c.line(rx, base - 19, rx, base - 20, dark)


def draw_izmir_stadium(c, x, base):
    """Izmir Ataturk Stadium: Turkey's monumental 1971 concrete athletics bowl —
    exposed slanted exterior columns and a long cantilevered main-stand roof."""
    concrete = rgb(178, 172, 158)
    dark = rgb(108, 104, 94)
    seat = rgb(76, 108, 140)
    grass = rgb(64, 126, 72)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, dark)
    c.fill_ellipse(x, base - 4, 9, 2, seat)
    c.fill_ellipse(x, base - 4, 6, 1, grass)
    for px in range(x - 12, x + 13, 4):
        c.line(px, base, px + 2, base - 6, dark)
    c.fill_rect(x - 8, base - 9, x + 6, base - 7, concrete)
    c.fill_poly([(x - 8, base - 9), (x + 6, base - 9), (x + 10, base - 7), (x - 8, base - 7)], rgb(210, 204, 188))
    c.line(x - 8, base - 9, x + 6, base - 9, dark)


def draw_konak_mosque(c, x, base):
    """Konak Mosque — Yali Mosque: the petite octagonal waterfront
    mosque — small dome, single slim minaret, tile-adorned."""
    cream = rgb(236, 228, 208)
    dark = rgb(188, 180, 160)
    lead = rgb(110, 116, 124)
    teal = rgb(84, 140, 132)
    # small octagonal prayer hall — the waterfront jewel
    c.fill_poly([(x - 4, base), (x - 5, base - 4), (x - 3, base - 6), (x + 3, base - 6), (x + 5, base - 4), (x + 4, base)], cream)
    c.line(x - 5, base - 4, x - 3, base - 6, dark)
    c.line(x + 3, base - 6, x + 5, base - 4, dark)
    # tile accent band
    c.line(x - 4, base - 2, x + 4, base - 2, teal)
    # small single dome
    c.fill_ellipse(x, base - 6, 2, 2, lead)
    c.line(x, base - 8, x, base - 10, GOLD)
    # single slim minaret
    tx = x + 7
    c.fill_rect(tx, base - 12, tx + 1, base, cream)
    c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
    c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], lead)


LANDMARKS = [
    ("izmir-clock-tower", draw_izmir_clock_tower, 20),
    ("kadifekale-fortress", draw_kadifekale, 56),
    ("asansor-tower", draw_asansor, 94),
    ("izmir-ataturk-stadium", draw_izmir_stadium, 130),
    ("konak-mosque", draw_konak_mosque, 162),
]
