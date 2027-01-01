"""Bespoke landmark portraits for tianjin — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    big_wheel_tower,
    church,
    city_wall,
    rgb,
    stadium_bowl,
    tv_tower,
)


def draw_tianjin_eye(c, x, base):
    """Tianjin Eye: the great ferris wheel straddling the Hai River bridge — the
    only wheel built over a bridge."""
    big_wheel_tower(c, x, base)


def draw_tianjin_tv_tower(c, x, base):
    """Tianjin TV Tower: the slender needle rising from the lake — thin shaft,
    small observation pod, sharp antenna."""
    tv_tower(c, x, base, 18, GREY_TILE)
    c.fill_rect(x - 4, base - 1, x + 4, base, rgb(72, 116, 150))


def draw_tianjin_cathedral(c, x, base):
    """Tianjin Cathedral: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 11)


def draw_ancient_culture_street_gate(c, x, base):
    """Ancient Culture Street Gate: crenellated city wall section with arched gate
    tower."""
    city_wall(c, x, base, 14)


def draw_tianjin_olympic_center_stadium(c, x, base):
    """Tianjin Olympic Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 29, "full")


BESPOKE = {
    "tianjin": [
        ("tianjin-eye", draw_tianjin_eye, 20),
        ("tianjin-tv-tower", draw_tianjin_tv_tower, 56),
        ("tianjin-cathedral", draw_tianjin_cathedral, 94),
        ("ancient-culture-street-gate", draw_ancient_culture_street_gate, 130),
        ("tianjin-olympic-center-stadium", draw_tianjin_olympic_center_stadium, 162),
    ]
}
