"""Bespoke landmark portraits for Naypyidaw."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import palace, stadium
from generate.southeast_asia_kit import golden_stupa, tiered_roof

CITY_ID = "naypyidaw"


def draw_uppatasanti(c, x, base):
    """Uppatasanti Pagoda: Naypyidaw's monumental gilded stupa, nearly a
    full-scale echo of Shwedagon."""
    golden_stupa(c, x, base, GOLD, height=27, width=8)


def draw_national_museum(c, x, base):
    """National Museum Naypyidaw: broad pale institutional facade with a
    central pediment and regular window rhythm."""
    palace(c, x, base, rgb(202, 190, 164), width=29, height=9, columns=True, pediment=True)


def draw_parliament(c, x, base):
    """Naypyidaw Parliament Complex: a formal symmetrical block crowned by
    repeated Burmese pyatthat spires."""
    stone = rgb(198, 180, 142)
    dark = shade(stone, 0.56)
    c.fill_rect(x - 13, base - 8, x + 13, base, stone)
    c.fill_rect(x - 5, base - 12, x + 5, base - 8, stone)
    for ox, h in ((-9, 4), (0, 7), (9, 4)):
        tiered_roof(c, x + ox, base - 8 - h + 2, 4, rgb(126, 64, 48), dark)
        c.line(x + ox, base - 11 - h, x + ox, base - 14 - h, GOLD)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.line(x - 13, base, x + 13, base, dark)


def draw_thatta_pagoda(c, x, base):
    """Thatta Thattaha Maha Bawdi Pagoda: another tall golden bell stupa with
    concentric ceremonial spire rings."""
    golden_stupa(c, x, base, rgb(218, 158, 45), height=24, width=7)


def draw_wunna_theikdi(c, x, base):
    """Wunna Theikdi Stadium: modern low bowl with a pale roof strip and
    repeated concrete fins."""
    stadium(c, x, base, rgb(168, 172, 160), accent=rgb(196, 70, 48))


BESPOKE = {
    CITY_ID: [
        ("uppatasanti-pagoda", draw_uppatasanti, 20),
        ("national-museum-naypyidaw", draw_national_museum, 56),
        ("naypyidaw-parliament-complex", draw_parliament, 94),
        ("thatta-thattaha-maha-bawdi-pagoda", draw_thatta_pagoda, 128),
        ("wunna-theikdi-stadium", draw_wunna_theikdi, 162),
    ]
}
