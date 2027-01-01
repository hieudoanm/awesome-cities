"""Bespoke landmark portraits for Vientiane."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import stadium
from generate.southeast_asia_kit import golden_stupa, tiered_roof, tiered_temple

CITY_ID = "vientiane"


def draw_pha_that_luang(c, x, base):
    """Pha That Luang: Laos's gilded national stupa, a stepped pyramidal base
    crowned by a tall lotus-bud spire."""
    color = GOLD
    dark = shade(color, 0.58)
    c.fill_rect(x - 11, base - 3, x + 11, base, color)
    c.fill_rect(x - 8, base - 6, x + 8, base - 3, color)
    c.fill_rect(x - 5, base - 9, x + 5, base - 6, color)
    golden_stupa(c, x, base - 9, color, height=16, width=5)
    c.line(x - 11, base, x + 11, base, dark)


def draw_patuxai(c, x, base):
    """Patuxai Victory Monument: a triumphal arch with five ornate Laotian
    tower crowns."""
    stone = rgb(184, 168, 132)
    dark = shade(stone, 0.54)
    c.fill_rect(x - 10, base - 10, x + 10, base, stone)
    c.fill_rect(x - 3, base - 6, x + 3, base, INK)
    c.fill_rect(x - 8, base - 13, x + 8, base - 10, stone)
    for ox, h in ((-6, 3), (0, 6), (6, 3)):
        tiered_roof(c, x + ox, base - 13 - h + 3, 3, stone, dark)
        c.line(x + ox, base - 14 - h, x + ox, base - 17 - h, dark)
    c.line(x - 10, base, x + 10, base, dark)


def draw_wat_si_saket(c, x, base):
    """Wat Si Saket: low cloistered temple hall beneath layered red-brown
    Laotian roofs."""
    tiered_temple(c, x, base, rgb(206, 174, 112), rgb(148, 64, 48), tiers=3)


def draw_haw_phra_kaew(c, x, base):
    """Haw Phra Kaew: ornate temple hall with tall flared green-and-gold
    roof tiers and a narrow central finial."""
    tiered_temple(c, x, base, rgb(196, 150, 82), rgb(56, 118, 82), tiers=4)


def draw_laos_national_stadium(c, x, base):
    """Laos National Stadium: compact concrete football bowl with open dark
    rim."""
    stadium(c, x, base, rgb(174, 172, 154))


BESPOKE = {
    CITY_ID: [
        ("pha-that-luang", draw_pha_that_luang, 20),
        ("patuxai-victory-monument", draw_patuxai, 56),
        ("wat-si-saket", draw_wat_si_saket, 94),
        ("haw-phra-kaew", draw_haw_phra_kaew, 128),
        ("laos-national-stadium", draw_laos_national_stadium, 162),
    ]
}
