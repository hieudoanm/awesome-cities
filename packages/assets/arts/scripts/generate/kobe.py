"""Bespoke landmark portraits for kobe — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    RED_WALL,
    WHITE_WALL,
    office_slab,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_kobe_port_tower(c, x, base):
    """Kobe Port Tower: the red hyperboloid lattice drum — the world's first pipe-
    structure tower, narrow waist flaring top and base."""
    red = rgb(200, 60, 50)
    dark = rgb(150, 44, 38)
    widths = [3, 3, 2, 2, 2, 2, 2, 2, 3, 3]
    y = base
    for w in widths:
        c.fill_rect(x - w, y - 1, x + w, y - 1, red)
        c.set(x, y - 1, dark)
        y -= 1
    # lattice x-brace hints
    for dy in range(2, 9, 2):
        c.set(x - 1, base - dy, dark)
        c.set(x + 1, base - dy - 1, dark)
    # observation drum crown
    c.fill_rect(x - 4, y, x + 4, y + 2, red)
    c.line(x - 4, y + 1, x + 4, y + 1, WHITE_WALL)
    c.line(x, y, x, y - 2, dark)


def draw_ikuta_shrine(c, x, base):
    """Ikuta Shrine: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


def draw_kobe_city_hall_observation(c, x, base):
    """Kobe City Hall: the civic high-rise with the free observation gallery —
    simple government slab with lit top band."""
    office_slab(c, x, base, 8, 12, rgb(198, 192, 180))
    c.line(x - 4, base - 12, x + 4, base - 12, GOLD)


def draw_noevir_stadium_kobe(c, x, base):
    """Noevir Stadium Kobe: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 30, "partial")


def draw_akashi_kaikyo_bridge(c, x, base):
    """Akashi Kaikyo Bridge: the world's longest suspension span — twin tall steel
    towers, deep catenary cables, deck over the strait."""
    steel = rgb(200, 200, 204)
    cable = rgb(140, 140, 150)
    water = rgb(72, 120, 158)
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    c.fill_rect(x - 14, base - 3, x + 14, base - 2, steel)
    for tx in (x - 9, x + 9):
        c.line(tx, base - 3, tx, base - 14, steel)
        c.line(tx + 1, base - 3, tx + 1, base - 14, steel)
    # catenary main cable dipping mid-span
    for dx in range(-9, 10):
        sag = 4 - (dx * dx) * 3 // 81
        c.set(x + dx, base - 10 + sag, cable)
    # hangers
    for dx in range(-8, 9, 3):
        sag = 4 - (dx * dx) * 3 // 81
        c.line(x + dx, base - 10 + sag + 1, x + dx, base - 3, cable)


BESPOKE = {
    "kobe": [
        ("kobe-port-tower", draw_kobe_port_tower, 20),
        ("ikuta-shrine", draw_ikuta_shrine, 56),
        ("kobe-city-hall-observation", draw_kobe_city_hall_observation, 94),
        ("noevir-stadium-kobe", draw_noevir_stadium_kobe, 130),
        ("akashi-kaikyo-bridge", draw_akashi_kaikyo_bridge, 162),
    ]
}
