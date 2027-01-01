"""Bespoke landmark portraits for Riga — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import cathedral, obelisk, orthodox, tower, tv_tower

CITY_ID = "riga"


def draw_riga_cathedral(c, x, base):
    """Riga Cathedral: massive red-brick Baltic cathedral with broad gable and
    squat tower."""
    brick = rgb(152, 78, 56)
    dark = shade(brick, 0.55)
    c.fill_rect(x - 10, base - 12, x + 10, base, brick)
    c.fill_poly([(x - 10, base - 12), (x, base - 18), (x + 10, base - 12)], brick)
    c.fill_rect(x + 8, base - 20, x + 12, base, brick)
    c.fill_poly([(x + 8, base - 20), (x + 10, base - 25), (x + 12, base - 20)], dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 10, base, x + 12, base, dark)


def draw_st_peter(c, x, base):
    """St Peter's Church: medieval nave crowned by Riga's tiered needle spire."""
    stone = rgb(174, 118, 78)
    dark = shade(stone, 0.52)
    cathedral(c, x, base, stone, spires=0, height=13)
    c.fill_rect(x - 2, base - 22, x + 2, base - 10, stone)
    c.fill_rect(x - 1, base - 28, x + 1, base - 22, stone)
    c.fill_poly([(x - 2, base - 28), (x, base - 35), (x + 2, base - 28)], dark)


def draw_freedom(c, x, base):
    """Freedom Monument: slender granite column bearing the star-holding figure."""
    stone = rgb(178, 178, 164)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 6, base - 3, x + 6, base, stone)
    c.fill_rect(x - 2, base - 22, x + 2, base - 3, stone)
    c.set(x, base - 25, stone)
    c.line(x - 3, base - 24, x + 3, base - 24, stone)
    c.line(x - 2, base - 27, x + 2, base - 27, GOLD)
    c.line(x - 6, base, x + 6, base, dark)


def draw_tv_tower(c, x, base):
    """Riga TV Tower: very slim tripod-like broadcast needle with small pod."""
    tv_tower(c, x, base, rgb(154, 160, 154), height=33)
    c.line(x, base, x - 5, base, rgb(154, 160, 154))


def draw_nativity(c, x, base):
    """Nativity Cathedral: pale Orthodox cathedral with five gilded domes."""
    orthodox(c, x, base, rgb(205, 190, 154), GOLD, domes=4)
    paint_dome_extra = GOLD
    # fifth central dome emphasis
    c.set(x, base - 25, paint_dome_extra)


BESPOKE = {
    CITY_ID: [
        ("riga-cathedral", draw_riga_cathedral, 20),
        ("st-peter-s-church-riga", draw_st_peter, 56),
        ("freedom-monument-riga", draw_freedom, 94),
        ("riga-tv-tower", draw_tv_tower, 128),
        ("nativity-cathedral-riga", draw_nativity, 162),
    ]
}
