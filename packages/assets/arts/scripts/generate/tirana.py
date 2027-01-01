"""Bespoke landmark portraits for Tirana — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import mosque, stadium, tower

CITY_ID = "tirana"


def draw_ethem_bey(c, x, base):
    """Et'hem Bey Mosque: intimate Ottoman prayer hall, dome, porch and one
    slender frescoed minaret."""
    mosque(c, x, base, rgb(198, 168, 116), minarets=1)
    # small porch arches
    for ax in (x - 5, x, x + 5):
        c.fill_rect(ax - 1, base - 4, ax + 1, base, INK)


def draw_pyramid(c, x, base):
    """Pyramid of Tirana: stark concrete pyramid, broad at the base and open at
    the summit."""
    concrete = rgb(154, 152, 140)
    dark = shade(concrete, 0.55)
    c.fill_poly([(x - 13, base), (x, base - 19), (x + 13, base)], concrete)
    c.line(x, base - 19, x + 13, base, dark)
    c.fill_rect(x - 2, base - 6, x + 2, base, INK)


def draw_clock_tower(c, x, base):
    """Clock Tower of Tirana: tall plain Ottoman stone shaft with small cap."""
    tower(c, x, base, rgb(184, 154, 108), height=25, width=4, clock=True, spire=True)


def draw_resurrection(c, x, base):
    """Resurrection Cathedral: modern Orthodox cathedral with white shell,
    central dome and separate bell tower."""
    white = rgb(214, 208, 190)
    blue = rgb(78, 128, 150)
    dark = shade(white, 0.56)
    c.fill_rect(x - 8, base - 10, x + 8, base, white)
    c.fill_rect(x - 3, base - 15, x + 3, base - 10, white)
    paint_dome(c, x, base - 15, 4, blue, shade(blue, 0.56))
    c.fill_rect(x + 10, base - 20, x + 12, base, white)
    c.fill_poly([(x + 10, base - 20), (x + 11, base - 24), (x + 12, base - 20)], dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 8, base, x + 12, base, dark)


def draw_arena(c, x, base):
    """Arena Kombëtare: angular red-and-black national stadium bowl."""
    concrete = rgb(152, 150, 140)
    red = rgb(154, 42, 48)
    stadium(c, x, base, concrete, accent=red, fins=False)
    for fx in range(x - 11, x + 12, 6):
        c.line(fx, base - 7, fx + 3, base - 1, red)


BESPOKE = {
    CITY_ID: [
        ("et-hem-bey-mosque", draw_ethem_bey, 20),
        ("pyramid-of-tirana", draw_pyramid, 56),
        ("clock-tower-of-tirana", draw_clock_tower, 94),
        ("resurrection-cathedral-tirana", draw_resurrection, 128),
        ("arena-kombetare", draw_arena, 162),
    ]
}
