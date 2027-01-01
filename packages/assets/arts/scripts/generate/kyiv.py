"""Bespoke landmark portraits for Kyiv — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, paint_onion, rgb, shade
from generate.europe_kit import orthodox, stadium

CITY_ID = "kyiv"


def draw_motherland(c, x, base):
    """Motherland Monument: colossal steel figure holding sword and shield."""
    steel = rgb(164, 170, 168)
    dark = shade(steel, 0.55)
    c.fill_rect(x - 6, base - 3, x + 6, base, shade(steel, 0.72))
    # legs, torso, head
    c.line(x - 1, base - 3, x - 2, base - 14, steel)
    c.line(x + 1, base - 3, x + 2, base - 14, steel)
    c.fill_rect(x - 2, base - 21, x + 2, base - 13, steel)
    c.set(x, base - 23, steel)
    # raised sword and shield
    c.line(x + 2, base - 20, x + 8, base - 31, steel)
    c.line(x + 8, base - 31, x + 9, base - 35, dark)
    c.fill_rect(x - 6, base - 20, x - 3, base - 15, steel)
    c.line(x - 6, base, x + 6, base, dark)


def draw_saint_sophia(c, x, base):
    """Saint Sophia Cathedral: white-and-green cathedral mass with clustered
    golden domes."""
    white = rgb(214, 208, 188)
    orthodox(c, x, base, white, GOLD, domes=4)
    # characteristic green roofs
    c.line(x - 7, base - 10, x + 7, base - 10, rgb(76, 126, 90))


def draw_st_michael(c, x, base):
    """St Michael's Golden-Domed Monastery: pale blue Baroque cathedral with
    brilliant golden domes."""
    bluewhite = rgb(178, 204, 214)
    orthodox(c, x, base, bluewhite, GOLD, domes=3)
    c.fill_rect(x + 10, base - 20, x + 12, base, bluewhite)
    paint_onion(c, x + 11, base - 19, 2, GOLD)


def draw_lavra(c, x, base):
    """Kyiv Pechersk Lavra: golden-domed monastery crowned by the Great Bell Tower."""
    white = rgb(214, 204, 182)
    orthodox(c, x - 3, base, white, GOLD, domes=3)
    # Great Lavra Bell Tower
    c.fill_rect(x + 9, base - 26, x + 12, base, white)
    c.fill_rect(x + 9, base - 20, x + 12, base - 17, INK)
    paint_onion(c, x + 10, base - 25, 2, GOLD)


def draw_olimpiyskiy(c, x, base):
    """Olimpiyskiy Stadium: broad modern national stadium bowl with pale roof."""
    stadium(c, x, base, rgb(170, 170, 158), accent=rgb(218, 218, 206), fins=False)


BESPOKE = {
    CITY_ID: [
        ("motherland-monument", draw_motherland, 20),
        ("saint-sophia-cathedral", draw_saint_sophia, 56),
        ("st-michael-s-golden-domed-monastery", draw_st_michael, 94),
        ("kyiv-pechersk-lavra", draw_lavra, 128),
        ("olimpiyskiy-stadium", draw_olimpiyskiy, 162),
    ]
}
