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
    """Nagoya TV Tower: Japan's oldest broadcast tower — an open orange steel
    lattice pylon with four splayed legs and stacked observation decks."""
    orange = rgb(206, 92, 42)
    cream = rgb(238, 226, 204)
    dark = rgb(82, 62, 48)
    # splayed lattice legs and cross braces
    c.line(x - 5, base, x - 1, base - 16, orange)
    c.line(x + 5, base, x + 1, base - 16, orange)
    for yy in range(base - 13, base - 1, 4):
        c.line(x - 4, yy, x + 4, yy, dark)
        c.line(x - 4, yy, x + 4, yy - 3, orange)
        c.line(x + 4, yy, x - 4, yy - 3, orange)
    # two small deck boxes interrupt the tapering shaft
    c.fill_rect(x - 4, base - 18, x + 4, base - 15, cream)
    c.line(x - 2, base - 15, x - 1, base - 24, orange)
    c.line(x + 2, base - 15, x + 1, base - 24, orange)
    c.fill_rect(x - 3, base - 25, x + 3, base - 22, cream)
    c.line(x, base - 25, x, base - 31, orange)
    c.set(x, base - 31, cream)

def draw_atsuta_shrine(c, x, base):
    """Atsuta Shrine: ancient Shinto sanctuary — plain cypress hall with crossed
    chigi roof finials behind a simple wooden torii and deep forest."""
    wood = rgb(112, 82, 50)
    bark = rgb(82, 62, 42)
    green = rgb(54, 96, 58)
    gold = rgb(198, 164, 78)
    # dark forest mass behind the restrained unpainted shrine
    for tx, ty, r in [(x - 11, base - 4, 3), (x + 10, base - 5, 3), (x, base - 9, 4)]:
        c.fill_circle(tx, ty, r, green)
    # shinmei-style low hall, raised slightly on posts
    for px in (x - 7, x + 7):
        c.line(px, base, px, base - 5, wood)
    c.fill_rect(x - 8, base - 9, x + 8, base - 5, wood)
    c.fill_poly([(x - 10, base - 9), (x, base - 15), (x + 10, base - 9)], bark)
    # crossed chigi and short ridge logs
    c.line(x - 4, base - 14, x - 1, base - 18, wood)
    c.line(x - 1, base - 14, x - 4, base - 18, wood)
    c.line(x + 1, base - 14, x + 4, base - 18, wood)
    c.line(x + 4, base - 14, x + 1, base - 18, wood)
    for px in (x - 3, x, x + 3):
        c.fill_rect(px, base - 15, px + 1, base - 13, gold)
    # simple foreground torii
    c.line(x - 6, base, x - 6, base - 5, wood)
    c.line(x + 6, base, x + 6, base - 5, wood)
    c.line(x - 8, base - 6, x + 8, base - 6, wood)

def draw_osu_kannon(c, x, base):
    """Osu Kannon: Nagoya's vermilion temple — broad dark hip roof, red columns,
    and the great red paper lantern hanging at the entrance."""
    red = rgb(186, 48, 38)
    vermilion = rgb(224, 72, 38)
    roof = rgb(72, 68, 64)
    ink = rgb(32, 28, 26)
    gold = rgb(216, 178, 74)
    c.fill_rect(x - 9, base - 8, x + 9, base, red)
    for px in range(x - 8, x + 9, 4):
        c.fill_rect(px, base - 8, px + 1, base, vermilion)
    # broad temple roof with strongly lifted corners
    c.fill_poly([(x - 12, base - 8), (x, base - 14), (x + 12, base - 8), (x + 10, base - 7), (x - 10, base - 7)], roof)
    c.set(x - 12, base - 9, roof)
    c.set(x + 12, base - 9, roof)
    c.fill_rect(x - 4, base - 15, x + 4, base - 13, gold)
    # signature oversized red lantern suspended before the dark doorway
    c.fill_rect(x - 3, base - 5, x + 3, base, ink)
    c.line(x, base - 7, x, base - 5, gold)
    c.fill_circle(x, base - 3, 2, vermilion)
    c.set(x, base - 3, red)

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
