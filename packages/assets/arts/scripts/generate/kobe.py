"""Bespoke landmark portraits for kobe — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    INK,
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
    """Ikuta Shrine: the vermilion heart of kobe — red-lacquered worship hall
    behind its torii gate, deep eaves, sacred grove crowding close."""
    vermilion = rgb(200, 62, 40)
    dark = rgb(152, 44, 30)
    roof = rgb(70, 72, 78)
    grove = rgb(70, 110, 76)
    # torii gate first — vermilion posts and double lintels
    c.line(x - 4, base, x - 4, base - 6, vermilion)
    c.line(x + 4, base, x + 4, base - 6, vermilion)
    c.line(x - 5, base - 6, x + 5, base - 6, vermilion)
    c.line(x - 4, base - 4, x + 4, base - 4, vermilion)
    # worship hall behind — compact vermilion body, deep roof
    c.fill_rect(x - 3, base - 8, x + 3, base - 6, vermilion)
    c.fill_poly([(x - 5, base - 8), (x - 3, base - 11), (x + 3, base - 11), (x + 5, base - 8)], roof)
    c.line(x - 5, base - 8, x - 3, base - 11, INK)
    # sacred grove crowding close
    c.fill_circle(x - 7, base - 3, 1, grove)
    c.fill_circle(x + 7, base - 3, 1, grove)


def draw_kobe_city_hall_observation(c, x, base):
    """Kobe City Hall: the civic high-rise with the free observation gallery —
    simple government slab with lit top band."""
    office_slab(c, x, base, 8, 12, rgb(198, 192, 180))
    c.line(x - 4, base - 12, x + 4, base - 12, GOLD)


def draw_noevir_stadium_kobe(c, x, base):
    """Noevir Stadium Kobe: the misaki park arena — white continuous shell
    with great exposed rib arches leaping over the bowl."""
    white = rgb(236, 238, 240)
    dark = rgb(180, 184, 188)
    width = 24
    x0 = x - width // 2
    # the bowl — low silver ring
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, rgb(150, 154, 158))
    c.fill_ellipse(x, base - 7, width // 2 - 2, 2, white)
    c.line(x0 + 2, base - 7, x0 + width - 2, base - 7, dark)
    # great rib arches leaping over the shell
    c.fill_ellipse(x, base - 7, width // 2 + 1, 5, white)
    c.fill_rect(x0 - 1, base - 7, x0 + width + 1, base - 5, rgb(32, 34, 42))
    c.fill_rect(x0 - 1, base - 6, x0 + width + 1, base - 4, rgb(32, 34, 42))
    c.fill_rect(x0, base - 5, x0 + width, base - 4, rgb(32, 34, 42))
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, rgb(150, 154, 158))
    c.fill_ellipse(x, base - 7, width // 2 - 2, 2, white)
    c.line(x0 + 2, base - 7, x0 + width - 2, base - 7, dark)
    # rib lines across the arch
    for px in range(x0 + 3, x0 + width - 2, 4):
        c.line(px, base - 9, px + 1, base - 10, dark)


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
