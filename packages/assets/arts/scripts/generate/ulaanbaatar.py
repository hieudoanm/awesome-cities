"""Bespoke landmark portraits for ulaanbaatar — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    STONE,
    hip_roof,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_gandan_monastery(c, x, base):
    """Gandan Monastery: ulaanbaatar's great megit janraisig temple — white walls,
    gilt roof tiers, mongolian-tibetan massing."""
    white = rgb(238, 236, 228)
    gold_roof = rgb(214, 172, 60)
    c.fill_rect(x - 7, base - 5, x + 7, base, white)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    hip_roof(c, x - 8, x + 8, base - 5, 3, gold_roof)
    hip_roof(c, x - 5, x + 5, base - 8, 2, gold_roof)
    c.set(x, base - 10, GOLD)


def draw_zaisan_memorial(c, x, base):
    """Zaisan Memorial: the circular soviet-mongol friendship monument on its hill
    south of the city — ring wall with the mosaic frieze."""
    stone = rgb(214, 206, 192)
    dark = rgb(172, 164, 150)
    hill = rgb(108, 130, 88)
    c.fill_poly(
        [(x - 9, base), (x, base - 4), (x + 9, base)],
        hill,
    )
    # ring monument on the hilltop
    c.fill_rect(x - 4, base - 8, x + 4, base - 4, stone)
    for dx in range(-4, 5, 2):
        c.set(x + dx, base - 9, stone)
    c.line(x - 4, base - 7, x + 4, base - 7, dark)
    c.fill_rect(x - 1, base - 11, x + 1, base - 9, stone)
    c.set(x, base - 12, GOLD)


def draw_choijin_lama_temple_museum(c, x, base):
    """Choijin Lama Temple Museum: civic museum — bold horizontal slab, slit
    windows, plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


def draw_bogd_khan_palace(c, x, base):
    """Bogd Khan Palace: palace hall — imperial yellow roofs over red columns."""
    temple_hall(c, x, base, 15, RED_WALL, IMPERIAL_YELLOW, roof_rise=4)


def draw_national_stadium_ulaanbaatar(c, x, base):
    """National Stadium Ulaanbaatar: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 25, "full")


BESPOKE = {
    "ulaanbaatar": [
        ("gandan-monastery", draw_gandan_monastery, 20),
        ("zaisan-memorial", draw_zaisan_memorial, 56),
        ("choijin-lama-temple-museum", draw_choijin_lama_temple_museum, 94),
        ("bogd-khan-palace", draw_bogd_khan_palace, 130),
        ("national-stadium-ulaanbaatar", draw_national_stadium_ulaanbaatar, 162),
    ]
}
