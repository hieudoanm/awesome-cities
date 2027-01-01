"""Bespoke landmark portraits for Zagreb — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import cathedral, palace, stadium, tower

CITY_ID = "zagreb"


def draw_cathedral(c, x, base):
    """Zagreb Cathedral: tall twin neo-Gothic spires rising over a broad stone nave."""
    cathedral(c, x, base, rgb(186, 154, 108), spires=2, height=17)
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 1, base - 25, tx + 1, base - 17, rgb(186, 154, 108))
        c.fill_poly([(tx - 2, base - 25), (tx, base - 32), (tx + 2, base - 25)], shade(rgb(186, 154, 108), 0.5))


def draw_st_mark(c, x, base):
    """Church of St Mark: small Gothic church with the brightly tiled heraldic roof."""
    stone = rgb(198, 174, 132)
    red = rgb(154, 60, 52)
    white = rgb(226, 220, 196)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 9, base - 9, x + 9, base, stone)
    c.fill_poly([(x - 9, base - 9), (x, base - 16), (x + 9, base - 9)], red)
    # checker/crest pixels on roof
    for rx in range(x - 6, x + 7, 4):
        c.set(rx, base - 11, white)
        c.set(rx + 1, base - 10, GOLD)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 9, base, x + 9, base, dark)


def draw_lotrscak(c, x, base):
    """Lotrščak Tower: compact medieval tower with lookout windows and red cap."""
    stone = rgb(184, 158, 116)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 4, base - 19, x + 4, base, stone)
    c.fill_rect(x - 2, base - 15, x + 2, base - 11, INK)
    c.fill_rect(x - 5, base - 21, x + 5, base - 19, stone)
    c.fill_poly([(x - 5, base - 21), (x, base - 26), (x + 5, base - 21)], rgb(138, 66, 52))
    c.line(x - 4, base, x + 4, base, dark)


def draw_national_theatre(c, x, base):
    """Croatian National Theatre: golden neo-Baroque theater with central dome."""
    stone = rgb(202, 156, 74)
    dome = rgb(92, 122, 100)
    palace(c, x, base, stone, width=27, height=8, columns=True, pediment=False)
    c.fill_rect(x - 3, base - 12, x + 3, base - 8, stone)
    paint_dome(c, x, base - 12, 4, dome, shade(dome, 0.56))


def draw_maksimir(c, x, base):
    """Stadion Maksimir: open concrete bowl with deep roof rim."""
    stadium(c, x, base, rgb(168, 164, 148), fins=True)


BESPOKE = {
    CITY_ID: [
        ("zagreb-cathedral", draw_cathedral, 20),
        ("church-of-st-mark-zagreb", draw_st_mark, 56),
        ("lotrscak-tower", draw_lotrscak, 94),
        ("croatian-national-theatre-zagreb", draw_national_theatre, 128),
        ("stadion-maksimir", draw_maksimir, 162),
    ]
}
