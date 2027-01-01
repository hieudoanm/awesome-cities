"""Bespoke landmark portraits for Dili."""

from generate.landmark_kit import rgb, shade
from generate.europe_kit import cathedral, stadium
from generate.southeast_asia_kit import colonial_block

CITY_ID = "dili"


def draw_cristo_rei(c, x, base):
    """Cristo Rei of Dili: Christ statue atop a globe and coastal pedestal."""
    stone = rgb(198, 188, 164)
    bronze = rgb(168, 156, 128)
    c.fill_rect(x - 4, base - 8, x + 4, base, stone)
    c.fill_circle(x, base - 11, 4, rgb(86, 126, 148))
    c.line(x, base - 15, x, base - 22, bronze)
    c.line(x - 3, base - 19, x + 3, base - 19, bronze)
    c.set(x, base - 23, bronze)
    c.line(x - 4, base, x + 4, base, shade(stone, 0.56))


def draw_cathedral(c, x, base):
    """Immaculate Conception Cathedral Dili: pale modern cathedral tower."""
    cathedral(c, x, base, rgb(214, 206, 184), spires=1, height=14)


def draw_tasi_tolu(c, x, base):
    """Tasi Tolu Monument: three pale peace pillars on a shared plinth."""
    stone = rgb(220, 214, 194)
    c.fill_rect(x - 8, base - 3, x + 8, base, stone)
    for ox, h in ((-5, 15), (0, 20), (5, 15)):
        c.fill_rect(x + ox - 1, base - h, x + ox + 1, base - 3, stone)
    c.line(x - 8, base, x + 8, base, shade(stone, 0.56))


def draw_dili_stadium(c, x, base):
    """Dili Stadium: small open municipal football bowl."""
    stadium(c, x, base, rgb(170, 170, 154), fins=False)


def draw_presidential_palace(c, x, base):
    """Presidential Palace Dili: pale colonial government facade."""
    colonial_block(c, x, base, rgb(216, 202, 174), width=29, height=9, tower=True)


BESPOKE = {
    CITY_ID: [
        ("cristo-rei-of-dili", draw_cristo_rei, 20),
        ("immaculate-conception-cathedral-dili", draw_cathedral, 56),
        ("tasi-tolu-monument", draw_tasi_tolu, 94),
        ("dili-stadium", draw_dili_stadium, 128),
        ("presidential-palace-dili", draw_presidential_palace, 162),
    ]
}
