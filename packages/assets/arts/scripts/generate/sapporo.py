"""Bespoke landmark portraits for sapporo — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    STONE,
    WHITE_WALL,
    museum_box,
    rgb,
    shade,
    temple_hall,
)


def draw_sapporo_tv_tower(c, x, base):
    """Sapporo TV Tower: the red lattice tower in odori park — eiffel-type flared
    lattice legs, observation deck band, red-and-white paint."""
    red = rgb(200, 60, 50)
    dark = rgb(150, 44, 38)
    # flared lattice shaft
    c.fill_poly(
        [(x - 4, base), (x - 1, base - 11), (x + 1, base - 11), (x + 4, base)],
        red,
    )
    for yy in range(base - 1, base - 10, -3):
        c.line(x - 3, yy, x + 3, yy - 1, dark)
    # observation pod
    c.fill_rect(x - 2, base - 13, x + 2, base - 11, red)
    c.line(x - 2, base - 12, x + 2, base - 12, WHITE_WALL)
    # antenna
    c.line(x, base - 13, x, base - 17, red)
    c.set(x, base - 18, WHITE_WALL)


def draw_sapporo_clock_tower(c, x, base):
    """Sapporo Clock Tower: the white wooden american-frontier drill hall — gabled
    roof carrying the square clock turret."""
    white = rgb(240, 238, 232)
    dark = rgb(120, 116, 110)
    c.fill_rect(x - 5, base - 5, x + 5, base, white)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in (x - 4, x + 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, INK)
    # gable + clock turret
    c.fill_poly(
        [(x - 5, base - 5), (x, base - 8), (x + 5, base - 5)],
        shade(white, 0.92),
    )
    c.fill_rect(x - 2, base - 11, x + 2, base - 8, white)
    c.fill_circle(x, base - 10, 1, INK)
    c.fill_poly(
        [(x - 3, base - 11), (x, base - 13), (x + 3, base - 11)],
        dark,
    )


def draw_hokkaido_shrine(c, x, base):
    """Hokkaido Shrine: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, IMPERIAL_YELLOW)


def draw_sapporo_dome(c, x, base):
    """Sapporo Dome: the silver hovering egg — half-oval shell with the floating
    roof line, home of the consadole."""
    shell = rgb(214, 216, 220)
    dark = rgb(170, 172, 178)
    half = 12
    for dx in range(-half, half + 1):
        rise = 7 - (dx * dx) * 7 // (half * half)
        c.line(x + dx, base, x + dx, base - rise, shell)
    c.line(x - half, base - 3, x + half, base - 3, dark)


def draw_sapporo_beer_museum(c, x, base):
    """Sapporo Beer Museum: civic museum — bold horizontal slab, slit windows,
    plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


BESPOKE = {
    "sapporo": [
        ("sapporo-tv-tower", draw_sapporo_tv_tower, 20),
        ("sapporo-clock-tower", draw_sapporo_clock_tower, 56),
        ("hokkaido-shrine", draw_hokkaido_shrine, 94),
        ("sapporo-dome", draw_sapporo_dome, 130),
        ("sapporo-beer-museum", draw_sapporo_beer_museum, 162),
    ]
}
