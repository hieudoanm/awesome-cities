"""Bespoke landmark portraits for nagoya — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    castle_tenshu,
    rgb,
    temple_hall,
    tv_tower,
)


def draw_nagoya_castle(c, x, base):
    """Nagoya Castle: the green-roofed keep with golden shachihoko — five white
    tiers on the stone wall, the largest of the owari branch."""
    castle_tenshu(c, x, base, 4, 11)
    # golden shachi dolphins at the roof corners
    c.set(x - 4, base - 22, GOLD)
    c.set(x + 4, base - 22, GOLD)


def draw_nagoya_tv_tower(c, x, base):
    """Nagoya TV Tower: lattice tv tower — tapering shaft, observation pod, antenna."""
    tv_tower(c, x, base, 16, GREY_TILE)


def draw_atsuta_shrine(c, x, base):
    """Atsuta Shrine: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE)


def draw_osu_kannon(c, x, base):
    """Osu Kannon: chinese temple hall — columned body under a heavy hip roof with
    lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, IMPERIAL_YELLOW)


def draw_vantelin_dome_nagoya(c, x, base):
    """Vantelin Dome Nagoya: the dragons' silver geodesic oval — low hovering shell
    beside the castle ward."""
    shell = rgb(216, 218, 222)
    dark = rgb(172, 174, 180)
    half = 12
    for dx in range(-half, half + 1):
        rise = 6 - (dx * dx) * 6 // (half * half)
        c.line(x + dx, base, x + dx, base - rise, shell)
    for dx in range(-half + 2, half, 5):
        rise = 6 - (dx * dx) * 6 // (half * half)
        c.line(x + dx, base, x + dx, base - rise + 1, dark)


BESPOKE = {
    "nagoya": [
        ("nagoya-castle", draw_nagoya_castle, 20),
        ("nagoya-tv-tower", draw_nagoya_tv_tower, 56),
        ("atsuta-shrine", draw_atsuta_shrine, 94),
        ("osu-kannon", draw_osu_kannon, 130),
        ("vantelin-dome-nagoya", draw_vantelin_dome_nagoya, 162),
    ]
}
