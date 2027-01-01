"""Bespoke landmark portraits for Tallinn — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import cathedral, orthodox, tower, tv_tower

CITY_ID = "tallinn"


def draw_toompea(c, x, base):
    """Toompea Castle: hilltop stone castle dominated by Tall Hermann."""
    stone = rgb(168, 148, 112)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 11, base - 8, x + 11, base, stone)
    for bx in range(x - 10, x + 11, 3):
        c.set(bx, base - 9, stone)
    c.fill_rect(x + 7, base - 25, x + 11, base, stone)
    c.fill_rect(x + 8, base - 20, x + 10, base - 17, INK)
    c.fill_poly([(x + 7, base - 25), (x + 9, base - 30), (x + 11, base - 25)], dark)
    c.line(x - 11, base, x + 11, base, dark)


def draw_alexander_nevsky(c, x, base):
    """Alexander Nevsky Cathedral: white-and-red Orthodox cathedral with black
    onion domes and gold finials."""
    stone = rgb(204, 190, 160)
    black = rgb(54, 58, 62)
    orthodox(c, x, base, stone, black, domes=4)
    # red vertical accents
    for ox in (-6, 0, 6):
        c.line(x + ox, base - 10, x + ox, base - 2, rgb(148, 70, 58))


def draw_town_hall(c, x, base):
    """Tallinn Town Hall: Gothic merchant facade with arcade and needle-thin
    octagonal spire."""
    stone = rgb(190, 158, 108)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 9, base - 10, x + 9, base, stone)
    for ax in range(x - 7, x + 8, 4):
        c.fill_rect(ax, base - 5, ax + 1, base, INK)
        c.set(ax, base - 6, INK)
    c.fill_poly([(x - 9, base - 10), (x, base - 15), (x + 9, base - 10)], stone)
    c.fill_rect(x - 1, base - 25, x + 1, base - 10, stone)
    c.fill_poly([(x - 2, base - 25), (x, base - 32), (x + 2, base - 25)], dark)
    c.line(x - 9, base, x + 9, base, dark)


def draw_st_olaf(c, x, base):
    """St Olaf's Church: tall brick nave with Tallinn's soaring slender spire."""
    cathedral(c, x, base, rgb(162, 92, 64), spires=0, height=15)
    c.fill_rect(x - 2, base - 24, x + 2, base - 10, rgb(162, 92, 64))
    c.fill_poly([(x - 3, base - 24), (x, base - 34), (x + 3, base - 24)], shade(rgb(162, 92, 64), 0.5))


def draw_tv_tower(c, x, base):
    """Tallinn TV Tower: concrete needle with a circular observation pod."""
    tv_tower(c, x, base, rgb(160, 164, 158), height=30)


BESPOKE = {
    CITY_ID: [
        ("toompea-castle", draw_toompea, 20),
        ("alexander-nevsky-cathedral-tallinn", draw_alexander_nevsky, 56),
        ("tallinn-town-hall", draw_town_hall, 94),
        ("st-olaf-s-church-tallinn", draw_st_olaf, 128),
        ("tallinn-tv-tower", draw_tv_tower, 162),
    ]
}
