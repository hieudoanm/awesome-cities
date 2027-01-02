"""Bespoke landmark portraits for Sana'a — one file per city so parallel
authoring never contends over the monolith. The corpus carries this
city twice (sana-a + sanaa); sanaa.py re-exports this art.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "sana-a"


def draw_bab_al_yemen(c, x, base):
    """Bab al-Yemen: the Gate of Yemen — the great rammed-earth tower
    gate of the old city, banded in white gypsum ornament, twin arched
    passages into the thousand-year souk."""
    earth = rgb(196, 148, 100)
    dark = rgb(158, 114, 72)
    gypsum = rgb(240, 236, 226)
    # the massive tower gate — twin flanking masses joined over arches
    c.fill_rect(x - 6, base - 9, x - 2, base, earth)
    c.fill_rect(x + 2, base - 9, x + 6, base, earth)
    c.fill_rect(x - 2, base - 9, x + 2, base - 6, earth)
    c.line(x - 6, base - 9, x + 6, base - 9, dark)
    # gypsum banding — the white ornamental courses
    c.line(x - 6, base - 5, x - 2, base - 5, gypsum)
    c.line(x + 2, base - 5, x + 6, base - 5, gypsum)
    c.line(x - 6, base - 7, x - 2, base - 7, gypsum)
    c.line(x + 2, base - 7, x + 6, base - 7, gypsum)
    # stepped crenellation
    for cx in (x - 6, x - 4, x + 4, x + 6):
        c.set(cx - 1, base - 10, earth)
    # the arch void — the great passage
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.set(x - 1, base - 6, INK)
    c.set(x + 1, base - 6, INK)


def draw_great_mosque_sanaa(c, x, base):
    """Great Mosque of Sana'a: among the oldest mosques in islam —
    the broad stone hall of the ancient city, flat roof, square
    minaret in the himyarite manner."""
    stone = rgb(204, 170, 124)
    dark = rgb(164, 132, 92)
    gypsum = rgb(240, 236, 226)
    width = 18
    x0 = x - width // 2
    # broad ancient hall — flat-roofed mass
    c.fill_rect(x0, base - 6, x0 + width, base, stone)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # gypsum frieze band — the white ornament course
    c.line(x0, base - 4, x0 + width, base - 4, gypsum)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # stepped parapet
    for cx in range(x0 + 1, x0 + width, 3):
        c.set(cx, base - 7, stone)
    # the square himyarite minaret — ancient brick shaft
    tx = x0 + width - 3
    c.fill_rect(tx, base - 11, tx + 2, base - 6, stone)
    c.line(tx, base - 11, tx, base - 6, dark)
    c.line(tx, base - 9, tx + 2, base - 9, gypsum)
    for cx in range(tx, tx + 3, 2):
        c.set(cx, base - 12, stone)


def draw_dar_al_hajar(c, x, base):
    """Dar al-Hajar: the rock palace — the imam's five-storey tower-house
    perched impossibly on a single rock pinnacle at wadi dhahr — white
    gypsum bands, arched windows, yemen's fairy-tale icon."""
    earth = rgb(210, 168, 118)
    dark = rgb(170, 130, 86)
    gypsum = rgb(240, 236, 226)
    # the rock pinnacle — tapering stone needle
    c.fill_poly([(x - 4, base), (x - 2, base - 8), (x + 2, base - 8), (x + 4, base)], rgb(148, 136, 118))
    c.line(x - 3, base - 2, x + 3, base - 2, rgb(130, 118, 102))
    # the five-storey tower-house stacked on the rock's crest
    for storey in range(3):
        sy = base - 8 - storey * 4
        width = 5 - storey
        x0 = x - width // 2 - 1
        c.fill_rect(x0, sy - 3, x0 + width + 2, sy, earth)
        # white gypsum band crowning each storey
        c.line(x0, sy - 3, x0 + width + 2, sy - 3, gypsum)
        # arched windows
        for wx in range(x0 + 1, x0 + width + 1, 2):
            c.set(wx, sy - 2, INK)
    # crown — the stepped parapet finial
    c.line(x - 1, base - 20, x + 1, base - 20, gypsum)


def draw_al_saleh_mosque(c, x, base):
    """Al Saleh Mosque: the vast modern yemeni mosque — six towering
    minarets around the great cascade of domes, the largest in yemen."""
    sand = rgb(232, 212, 176)
    dark = rgb(186, 168, 134)
    lead = rgb(110, 116, 124)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, sand)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    c.fill_ellipse(x - 5, base - 6, 2, 2, lead)
    c.fill_ellipse(x + 5, base - 6, 2, 2, lead)
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, sand)
    c.fill_ellipse(x, base - 8, 3, 2, lead)
    c.line(x, base - 10, x, base - 12, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    # six towering minarets — outer, mid, inner ranks
    for tx, h in ((x0 - 2, 17), (x0 - 1, 15), (x0 + width + 1, 15), (x0 + width + 2, 17)):
        c.fill_rect(tx, base - h, tx + 1, base, sand)
        c.fill_rect(tx - 1, base - h + 4, tx + 2, base - h + 5, dark)
        c.fill_poly([(tx - 1, base - h), (tx, base - h - 3), (tx + 2, base - h)], lead)
        c.line(tx, base - h - 3, tx, base - h - 4, GOLD)


def draw_althawra_stadium(c, x, base):
    """Althawra Stadium: the revolution stadium of sana'a — high-altitude
    concrete ring open to the mountain air, deep single-stand roof, the
    yemeni flag's band at the rim."""
    concrete = rgb(190, 184, 172)
    dark = rgb(148, 142, 132)
    red = rgb(190, 60, 50)
    width = 24
    x0 = x - width // 2
    # concrete ring — exposed tiers
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, dark)
    # the tricolour band — red flash at the rim
    c.line(x0 + 2, base - 1, x0 + width - 2, base - 1, red)
    # deep single-stand roof over the west side
    c.fill_poly([(x0 + 2, base - 5), (x0 + 3, base - 10), (x0 + 12, base - 10), (x0 + 11, base - 5)], rgb(216, 214, 208))
    c.line(x0 + 3, base - 10, x0 + 12, base - 10, dark)
    # mountain backdrop hint — the high city's ridge
    c.fill_poly([(x0 + width - 6, base - 5), (x0 + width - 3, base - 8), (x0 + width, base - 5)], rgb(130, 124, 116))



LANDMARKS = [
    ("bab-al-yemen-gate", draw_bab_al_yemen, 20),
    ("great-mosque-of-sanaa", draw_great_mosque_sanaa, 56),
    ("dar-al-hajar-palace", draw_dar_al_hajar, 94),
    ("al-saleh-mosque", draw_al_saleh_mosque, 130),
    ("althawra-stadium-sanaa", draw_althawra_stadium, 162),
]
