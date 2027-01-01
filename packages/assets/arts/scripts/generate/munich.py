"""Bespoke landmark portraits for Munich — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_onion, rgb, shade
from generate.europe_kit import palace, stadium, tv_tower

CITY_ID = "munich"


def draw_frauenkirche(c, x, base):
    """Munich Frauenkirche: massive brick nave with twin onion-domed towers."""
    brick = rgb(150, 76, 56)
    copper = rgb(70, 116, 84)
    dark = shade(brick, 0.55)
    c.fill_rect(x - 8, base - 13, x + 8, base, brick)
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 2, base - 21, tx + 2, base, brick)
        c.fill_rect(tx - 1, base - 16, tx + 1, base - 12, INK)
        paint_onion(c, tx, base - 20, 3, copper)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 10, base, x + 12, base, dark)


def draw_new_town_hall(c, x, base):
    """Munich New Town Hall: dark neo-Gothic front with the tall central
    glockenspiel tower."""
    stone = rgb(142, 108, 78)
    dark = shade(stone, 0.5)
    c.fill_rect(x - 11, base - 10, x + 11, base, stone)
    for wx in range(x - 9, x + 10, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 3, INK)
    c.fill_rect(x - 2, base - 23, x + 2, base - 10, stone)
    c.fill_rect(x - 1, base - 17, x + 1, base - 13, INK)
    c.fill_poly([(x - 3, base - 23), (x, base - 31), (x + 3, base - 23)], dark)
    c.line(x - 11, base, x + 11, base, dark)


def draw_allianz(c, x, base):
    """Allianz Arena: luminous inflated ETFE cushion shell, diamond-panelled
    and perfectly rounded."""
    shell = rgb(214, 218, 214)
    dark = shade(shell, 0.56)
    c.fill_ellipse(x, base - 5, 14, 6, shell)
    for fx in range(x - 10, x + 11, 5):
        c.line(fx, base - 10, fx + 4, base - 1, dark)
        c.line(fx + 4, base - 10, fx, base - 1, dark)
    c.fill_rect(x - 2, base - 3, x + 2, base, INK)


def draw_olympiaturm(c, x, base):
    """Olympiaturm: slender concrete needle with stacked observation pod."""
    tv_tower(c, x, base, rgb(164, 168, 162), height=32)
    c.fill_rect(x - 3, base - 18, x + 3, base - 15, rgb(164, 168, 162))


def draw_nymphenburg(c, x, base):
    """Nymphenburg Palace: very long Baroque palace with central pavilion and
    symmetric wings."""
    stone = rgb(204, 174, 118)
    palace(c, x, base, stone, width=30, height=7, columns=False, pediment=True)
    for wx in range(x - 12, x + 13, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)


BESPOKE = {
    CITY_ID: [
        ("munich-frauenkirche", draw_frauenkirche, 20),
        ("munich-new-town-hall", draw_new_town_hall, 56),
        ("allianz-arena", draw_allianz, 94),
        ("olympiaturm", draw_olympiaturm, 128),
        ("nymphenburg-palace", draw_nymphenburg, 162),
    ]
}
