"""Bespoke landmark portraits for Tbilisi — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "tbilisi"


def draw_narikala(c, x, base):
    """Narikala Fortress: the ancient citadel — stone walls and towers
    striding along the steep ridge above the mtkvari bend, the walls
    the persians, arabs and mongols each rebuilt."""
    stone = rgb(196, 180, 152)
    dark = rgb(156, 142, 116)
    # the steep ridge
    c.fill_poly([(x - 11, base), (x - 4, base - 5), (x + 5, base - 5), (x + 10, base)], rgb(148, 138, 120))
    # walls striding along the crest — stepped segments
    c.fill_rect(x - 6, base - 7, x - 1, base - 5, stone)
    c.fill_rect(x, base - 8, x + 5, base - 5, stone)
    c.line(x - 6, base - 7, x - 1, base - 7, dark)
    c.line(x, base - 8, x + 5, base - 8, dark)
    for cx in range(x - 6, x + 5, 2):
        c.set(cx, base - 8 if cx >= x else base - 8, stone)
    # watch towers — the ridge pair
    c.fill_rect(x - 8, base - 10, x - 6, base - 5, stone)
    c.line(x - 8, base - 10, x - 8, base - 5, dark)
    c.set(x - 8, base - 11, stone)
    c.set(x - 6, base - 11, stone)
    c.fill_rect(x + 6, base - 9, x + 8, base - 5, stone)
    c.set(x + 6, base - 10, stone)
    c.set(x + 8, base - 10, stone)


def draw_sameba(c, x, base):
    """Sameba — the Holy Trinity Cathedral: the golden central dome
    soaring over its cruciform terraces, the free-standing bell tower —
    the largest orthodox cathedral of the caucasus."""
    white = rgb(240, 236, 226)
    dark = rgb(194, 190, 180)
    gold = rgb(212, 180, 92)
    width = 18
    x0 = x - width // 2
    # cruciform terraces — stepped base masses
    c.fill_rect(x0, base - 4, x0 + width, base, white)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base - 4, white)
    c.line(x0 + 2, base - 7, x0 + width - 2, base - 7, dark)
    # the soaring drum + golden dome
    c.fill_rect(x - 2, base - 11, x + 2, base - 7, white)
    c.line(x - 2, base - 11, x - 2, base - 7, dark)
    c.line(x + 2, base - 11, x + 2, base - 7, dark)
    c.fill_ellipse(x, base - 11, 3, 2, gold)
    c.line(x, base - 13, x, base - 15, GOLD)
    # free-standing bell tower
    tx = x0 + width + 1
    c.fill_rect(tx, base - 12, tx + 2, base, white)
    c.line(tx, base - 12, tx, base, dark)
    c.fill_rect(tx - 1, base - 9, tx + 3, base - 8, dark)
    c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 14), (tx + 3, base - 12)], gold)


def draw_mother_georgia(c, x, base):
    """Mother of Georgia — Kartlis Deda: the aluminum colossus on the
    sololaki ridge — the robed woman with sword in one hand and wine
    bowl in the other, watching over the city since 1958."""
    silver = rgb(206, 210, 214)
    dark = rgb(168, 172, 176)
    # the ridge footing
    c.fill_poly([(x - 5, base), (x - 2, base - 3), (x + 2, base - 3), (x + 5, base)], rgb(150, 140, 122))
    # pedestal column
    c.fill_rect(x - 1, base - 7, x + 1, base - 3, silver)
    c.line(x - 1, base - 7, x - 1, base - 3, dark)
    # the robed figure — columnar dress tapering to shoulders
    c.fill_poly([(x - 2, base - 7), (x - 1, base - 14), (x + 1, base - 14), (x + 2, base - 7)], silver)
    # head
    c.fill_circle(x, base - 15, 1, silver)
    # sword arm raised right — rigid vertical
    c.line(x + 2, base - 11, x + 3, base - 15, silver)
    # wine bowl arm held left — cupped low
    c.line(x - 2, base - 11, x - 3, base - 10, silver)
    c.set(x - 4, base - 10, silver)


def draw_metekhi(c, x, base):
    """Metekhi Church: the cliff-edge chapel — the ancient church
    perched sheer above the mtkvari rapids, cross-crowned dome,
    vakhtang's fortress church on the rock."""
    stone = rgb(208, 188, 154)
    dark = rgb(166, 148, 118)
    # the sheer cliff — river rock below
    c.fill_poly([(x - 6, base), (x - 3, base - 4), (x + 3, base - 4), (x + 6, base)], rgb(142, 132, 116))
    c.line(x - 4, base - 1, x + 4, base - 1, dark)
    # the church on the cliff crest — compact mass
    c.fill_rect(x - 3, base - 8, x + 3, base - 4, stone)
    c.line(x - 3, base - 8, x + 3, base - 8, dark)
    # cross-crowned dome — the georgian drum
    c.fill_rect(x - 1, base - 10, x + 1, base - 8, stone)
    c.fill_ellipse(x, base - 10, 2, 1, rgb(100, 104, 112))
    # the cross finial
    c.line(x, base - 11, x, base - 14, GOLD)
    c.line(x - 1, base - 13, x + 1, base - 13, GOLD)
    # arched windows
    c.fill_rect(x - 2, base - 6, x - 1, base - 4, INK)
    c.fill_rect(x + 1, base - 6, x + 2, base - 4, INK)


def draw_paichadze_stadium(c, x, base):
    """Boris Paichadze Stadium: Tbilisi's Dinamo Arena — immense elliptical bowl
    wrapped in repeating white arches beneath the Caucasus foothills."""
    white = rgb(232, 232, 220)
    blue = rgb(70, 110, 160)
    green = rgb(58, 132, 72)
    hills = rgb(88, 116, 88)
    c.fill_poly([(x - 16, base - 6), (x - 9, base - 13), (x - 2, base - 8), (x + 6, base - 14), (x + 16, base - 6)], hills)
    c.fill_ellipse(x, base - 5, 15, 6, white)
    c.fill_ellipse(x, base - 5, 12, 4, blue)
    c.fill_ellipse(x, base - 5, 8, 3, green)
    c.fill_rect(x - 8, base - 5, x + 8, base - 3, green)
    for ax in range(x - 12, x + 13, 4):
        c.fill_circle(ax, base - 5, 1, INK)
        c.fill_rect(ax - 1, base - 5, ax + 1, base - 2, INK)
    c.line(x - 13, base - 11, x + 13, base - 11, white)

LANDMARKS = [
    ("narikala-fortress", draw_narikala, 20),
    ("sameba-cathedral", draw_sameba, 56),
    ("mother-of-georgia-statue", draw_mother_georgia, 94),
    ("metekhi-church", draw_metekhi, 130),
    ("boris-paichadze-stadium", draw_paichadze_stadium, 162),
]
