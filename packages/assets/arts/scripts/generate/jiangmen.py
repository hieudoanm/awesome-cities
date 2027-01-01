"""Bespoke landmark portraits for jiangmen — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    STONE,
    ancient_town,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_kaiping_diaolou(c, x, base):
    """Kaiping Diaolou: the overseas-chinese watchtower house — fortress-like
    concrete shaft, narrow gun-slit windows, renaissance crown loggia."""
    concrete = rgb(196, 182, 158)
    dark = rgb(150, 138, 116)
    c.fill_rect(x - 3, base - 10, x + 3, base, concrete)
    for wy in range(base - 8, base - 1, 3):
        c.set(x - 1, wy, INK)
        c.set(x + 1, wy, INK)
    # ornate crown — wider loggia + little pediment
    c.fill_rect(x - 4, base - 12, x + 4, base - 10, concrete)
    c.set(x - 2, base - 11, INK)
    c.set(x, base - 11, INK)
    c.set(x + 2, base - 11, INK)
    c.fill_poly(
        [(x - 3, base - 12), (x, base - 14), (x + 3, base - 12)],
        dark,
    )


def draw_chikan_ancient_town(c, x, base):
    """Chikan Ancient Town: ancient-town skyline — whitewashed walls, stepping dark
    tile roofs."""
    ancient_town(c, x, base, 18)


def draw_jiangmen_museum(c, x, base):
    """Jiangmen Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_jiangmen_sports_center_stadium(c, x, base):
    """Jiangmen Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 29, "full")


def draw_cha_an_temple(c, x, base):
    """Cha'an Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "jiangmen": [
        ("kaiping-diaolou", draw_kaiping_diaolou, 20),
        ("chikan-ancient-town", draw_chikan_ancient_town, 56),
        ("jiangmen-museum", draw_jiangmen_museum, 94),
        ("jiangmen-sports-center-stadium", draw_jiangmen_sports_center_stadium, 130),
        ("cha-an-temple", draw_cha_an_temple, 162),
    ]
}
