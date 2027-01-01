"""Bespoke landmark portraits for Hamburg — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import palace, stadium, tower, tv_tower

CITY_ID = "hamburg"


def draw_elbphilharmonie(c, x, base):
    """Elbphilharmonie: red-brick warehouse base carrying a rippling glass wave."""
    brick = rgb(150, 76, 56)
    glass = rgb(90, 152, 178)
    dark = shade(glass, 0.52)
    c.fill_rect(x - 13, base - 7, x + 13, base, brick)
    for wx in range(x - 10, x + 11, 5):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)
    # undulating glass crown
    c.fill_poly([(x - 12, base - 7), (x - 8, base - 13), (x - 2, base - 10),
                 (x + 4, base - 16), (x + 11, base - 9), (x + 13, base - 7)], glass)
    c.line(x - 8, base - 13, x - 2, base - 10, dark)
    c.line(x - 2, base - 10, x + 4, base - 16, dark)


def draw_st_michaelis(c, x, base):
    """St Michaelis Church: Hamburg's copper-green baroque tower over a pale nave."""
    stone = rgb(198, 172, 126)
    copper = rgb(66, 120, 92)
    dark = shade(stone, 0.56)
    c.fill_rect(x - 8, base - 9, x + 8, base, stone)
    c.fill_rect(x - 3, base - 21, x + 3, base, stone)
    c.fill_circle(x, base - 15, 2, rgb(232, 224, 188))
    c.set(x, base - 15, INK)
    c.fill_rect(x - 4, base - 24, x + 4, base - 21, copper)
    c.fill_poly([(x - 3, base - 24), (x, base - 31), (x + 3, base - 24)], copper)
    c.line(x - 8, base, x + 8, base, dark)


def draw_city_hall(c, x, base):
    """Hamburg City Hall: ornate neo-Renaissance sandstone front with central tower."""
    stone = rgb(190, 158, 106)
    palace(c, x, base, stone, width=27, height=8, columns=True, pediment=False)
    c.fill_rect(x - 2, base - 20, x + 2, base - 8, stone)
    c.fill_poly([(x - 3, base - 20), (x, base - 27), (x + 3, base - 20)], shade(stone, 0.5))


def draw_heinrich_hertz(c, x, base):
    """Heinrich Hertz Tower: slim concrete telecommunications needle."""
    tv_tower(c, x, base, rgb(164, 168, 160), height=31)


def draw_volksparkstadion(c, x, base):
    """Volksparkstadion: large modern bowl wrapped in pale roof cladding."""
    stadium(c, x, base, rgb(174, 174, 164), accent=rgb(210, 210, 198), fins=False)


BESPOKE = {
    CITY_ID: [
        ("elbphilharmonie", draw_elbphilharmonie, 20),
        ("st-michaelis-church", draw_st_michaelis, 56),
        ("hamburg-city-hall", draw_city_hall, 94),
        ("heinrich-hertz-tower", draw_heinrich_hertz, 128),
        ("volksparkstadion", draw_volksparkstadion, 162),
    ]
}
