"""Bespoke landmark portraits for sapporo — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, IMPERIAL_YELLOW, INK, RED_WALL,
    STONE, WHITE_WALL, museum_box, rgb,
    shade, temple_hall, DARK_TILE, GOLD,
    torii,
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
    """Hokkaido Shrine: a Shinto sanctuary in Maruyama forest — dark
    timber worship hall with deep gabled roof behind a simple torii."""
    timber = rgb(116, 78, 48)
    darkwood = rgb(76, 52, 34)
    roof = rgb(82, 88, 84)
    # torii in front
    for px in (x - 7, x + 6):
        c.fill_rect(px, base - 7, px + 1, base, timber)
    c.fill_rect(x - 8, base - 8, x + 8, base - 7, timber)
    # broad irimoya-like gabled worship hall behind
    c.fill_rect(x - 5, base - 5, x + 5, base, timber)
    c.fill_poly([(x - 7, base - 5), (x, base - 10), (x + 7, base - 5)], roof)
    c.line(x, base - 10, x, base - 11, darkwood)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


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
    """Sapporo Beer Museum: the 1890 red-brick malt factory — gabled
    Germanic facade, tall chimney and the red Kaitakushi star."""
    brick = rgb(158, 58, 42)
    dark = rgb(106, 38, 30)
    slate = rgb(76, 80, 82)
    # gabled red-brick factory hall
    c.fill_rect(x - 7, base - 6, x + 5, base, brick)
    c.fill_poly([(x - 7, base - 6), (x - 1, base - 10), (x + 5, base - 6)], brick)
    c.line(x - 7, base - 6, x + 5, base - 6, dark)
    for wx in range(x - 5, x + 4, 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, INK)
    # tall chimney with the red star emblem
    c.fill_rect(x + 7, base - 15, x + 9, base, brick)
    c.line(x + 7, base - 12, x + 9, base - 12, dark)
    c.set(x + 8, base - 14, rgb(220, 34, 34))
    # star on the gable too
    c.set(x - 1, base - 7, rgb(220, 34, 34))


BESPOKE = {
    "sapporo": [
        ("sapporo-tv-tower", draw_sapporo_tv_tower, 20),
        ("sapporo-clock-tower", draw_sapporo_clock_tower, 56),
        ("hokkaido-shrine", draw_hokkaido_shrine, 94),
        ("sapporo-dome", draw_sapporo_dome, 130),
        ("sapporo-beer-museum", draw_sapporo_beer_museum, 162),
    ]
}
