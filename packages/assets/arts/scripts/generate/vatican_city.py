"""Bespoke landmark portraits for Vatican City — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import obelisk, palace

CITY_ID = "vatican-city"


def draw_st_peters(c, x, base):
    """St Peter's Basilica: colossal travertine facade behind the great rising
    Michelangelo dome."""
    stone = rgb(208, 184, 140)
    domec = rgb(126, 136, 120)
    dark = shade(stone, 0.56)
    # broad facade and colonnade wings
    c.fill_rect(x - 10, base - 10, x + 10, base, stone)
    for wx in range(x - 8, x + 9, 3):
        c.fill_rect(wx, base - 8, wx + 1, base - 2, INK)
    c.fill_rect(x - 14, base - 6, x - 10, base, stone)
    c.fill_rect(x + 10, base - 6, x + 14, base, stone)
    # great dome on high drum
    c.fill_rect(x - 4, base - 18, x + 4, base - 10, stone)
    paint_dome(c, x, base - 18, 7, domec, shade(domec, 0.55))
    c.fill_rect(x - 1, base - 27, x + 1, base - 24, stone)
    c.line(x, base - 27, x, base - 30, GOLD)
    c.line(x - 14, base, x + 14, base, dark)


def draw_obelisk(c, x, base):
    """Vatican Obelisk: the sharp ancient granite needle at the center of the square."""
    obelisk(c, x, base, rgb(158, 132, 104), height=27, plinth=True)


def draw_museums(c, x, base):
    """Vatican Museums: long restrained papal palace range with rhythmic windows."""
    palace(c, x, base, rgb(200, 174, 126), width=30, height=8, columns=False, pediment=False)
    for wx in range(x - 12, x + 13, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 3, INK)


def draw_sistine(c, x, base):
    """Sistine Chapel: plain high rectangular chapel volume, deliberately severe
    outside and crowned by a simple tiled roof."""
    stone = rgb(188, 158, 112)
    roof = rgb(142, 78, 56)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 9, base - 12, x + 9, base, stone)
    c.fill_poly([(x - 9, base - 12), (x, base - 16), (x + 9, base - 12)], roof)
    for wx in range(x - 6, x + 7, 6):
        c.fill_rect(wx, base - 9, wx + 1, base - 5, INK)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 9, base, x + 9, base, dark)


def draw_apostolic(c, x, base):
    """Apostolic Palace: dense ochre papal apartments with stacked window bays."""
    stone = rgb(198, 158, 96)
    dark = shade(stone, 0.56)
    c.fill_rect(x - 10, base - 12, x + 10, base, stone)
    for yy in (base - 10, base - 6):
        for wx in range(x - 8, x + 9, 4):
            c.fill_rect(wx, yy, wx + 1, yy + 2, INK)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 10, base, x + 10, base, dark)


BESPOKE = {
    CITY_ID: [
        ("st-peter-s-basilica", draw_st_peters, 20),
        ("vatican-obelisk", draw_obelisk, 56),
        ("vatican-museums", draw_museums, 94),
        ("sistine-chapel", draw_sistine, 128),
        ("apostolic-palace", draw_apostolic, 162),
    ]
}
