"""Bespoke landmark portraits for fukuoka — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    DARK_TILE,
    GOLD,
    RED_WALL,
    TEMPLE_GREEN,
    city_wall,
    rgb,
    temple_hall,
    torii,
)


def draw_fukuoka_tower(c, x, base):
    """Fukuoka Tower: the mirrored sea-front needle — triangular cross-section
    half-mirrored shaft, sky lounge band near the top."""
    mirror = rgb(150, 180, 205)
    dark = rgb(110, 140, 168)
    for dy in range(15):
        spread = 3 - dy // 6
        c.fill_rect(x - spread, base - dy, x + spread, base - dy, mirror)
        c.set(x, base - dy, dark)
    # observation band
    c.fill_rect(x - 2, base - 13, x + 2, base - 12, dark)
    c.line(x - 2, base - 12, x + 2, base - 12, GOLD)
    c.line(x, base - 15, x, base - 18, dark)


def draw_fukuoka_castle_ruins(c, x, base):
    """Fukuoka Castle Ruins: fortification — heavy crenellated rampart with gate."""
    city_wall(c, x, base, 15, 7)


def draw_kushida_shrine(c, x, base):
    """Kushida Shrine: hakata's tutelary shrine — cypress-bark roof hall behind the
    shrine gate, ginkgo by the yard."""
    torii(c, x - 4, base, width=5)
    temple_hall(c, x + 4, base, 7, rgb(150, 110, 74), DARK_TILE, steps=False)


def draw_fukuoka_paypay_dome(c, x, base):
    """Fukuoka PayPay Dome: japan's first retractable-roof ballpark — the geodesic
    white panels of the hawks' seaside dome."""
    shell = rgb(226, 226, 228)
    dark = rgb(178, 178, 184)
    half = 11
    for dx in range(-half, half + 1):
        rise = 7 - (dx * dx) * 7 // (half * half)
        c.line(x + dx, base, x + dx, base - rise, shell)
    # geodesic panel seams
    for dx in range(-half + 2, half, 4):
        rise = 7 - (dx * dx) * 7 // (half * half)
        c.line(x + dx, base, x + dx, base - rise + 1, dark)


def draw_hakozaki_shrine(c, x, base):
    """Hakozaki Shrine: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, TEMPLE_GREEN)


BESPOKE = {
    "fukuoka": [
        ("fukuoka-tower", draw_fukuoka_tower, 20),
        ("fukuoka-castle-ruins", draw_fukuoka_castle_ruins, 56),
        ("kushida-shrine", draw_kushida_shrine, 94),
        ("fukuoka-paypay-dome", draw_fukuoka_paypay_dome, 130),
        ("hakozaki-shrine", draw_hakozaki_shrine, 162),
    ]
}
