"""Bespoke landmark portraits for Bucharest — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import cathedral, palace, stadium

CITY_ID = "bucharest"


def draw_parliament(c, x, base):
    """Palace of the Parliament: colossal wide neoclassical slab with stacked
    column bays and central projecting mass."""
    stone = rgb(204, 188, 152)
    dark = shade(stone, 0.58)
    c.fill_rect(x - 15, base - 11, x + 15, base, stone)
    for yy in (base - 9, base - 5):
        for wx in range(x - 13, x + 14, 4):
            c.fill_rect(wx, yy, wx + 1, yy + 2, INK)
    c.fill_rect(x - 4, base - 15, x + 4, base, stone)
    c.line(x - 4, base - 15, x + 4, base - 15, dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 15, base, x + 15, base, dark)


def draw_athenaeum(c, x, base):
    """Romanian Athenaeum: circular concert hall with columned portico and ribbed
    central dome."""
    stone = rgb(210, 194, 158)
    dark = shade(stone, 0.56)
    c.fill_rect(x - 9, base - 9, x + 9, base, stone)
    for wx in range(x - 6, x + 7, 3):
        c.line(wx, base - 9, wx, base, dark)
    c.fill_poly([(x - 8, base - 9), (x, base - 13), (x + 8, base - 9)], stone)
    c.fill_rect(x - 3, base - 16, x + 3, base - 12, stone)
    paint_dome(c, x, base - 16, 5, shade(stone, 0.78), dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)


def draw_arch(c, x, base):
    """Arch of Triumph: pale single triumphal arch with stepped attic."""
    stone = rgb(202, 178, 132)
    dark = shade(stone, 0.56)
    c.fill_rect(x - 7, base - 13, x + 7, base - 10, stone)
    c.fill_rect(x - 8, base - 16, x + 8, base - 13, stone)
    c.fill_rect(x - 6, base - 10, x - 3, base, stone)
    c.fill_rect(x + 3, base - 10, x + 6, base, stone)
    c.fill_rect(x - 2, base - 7, x + 2, base, INK)
    c.set(x - 3, base - 8, INK)
    c.set(x + 3, base - 8, INK)
    c.line(x - 8, base, x + 8, base, dark)


def draw_stavropoleos(c, x, base):
    """Stavropoleos Monastery: small ornate Brâncovenesc church with carved porch
    and tiled central turret."""
    stone = rgb(192, 150, 94)
    tile = rgb(138, 72, 54)
    cathedral(c, x, base, stone, spires=0, dome=tile, height=12)
    for ax in (x - 4, x, x + 4):
        c.fill_rect(ax - 1, base - 4, ax + 1, base, INK)


def draw_arena(c, x, base):
    """Arena Națională: modern oval national stadium with bright continuous roof."""
    stadium(c, x, base, rgb(170, 170, 158), accent=rgb(216, 214, 200), fins=False)


BESPOKE = {
    CITY_ID: [
        ("palace-of-the-parliament", draw_parliament, 20),
        ("romanian-athenaeum", draw_athenaeum, 56),
        ("arch-of-triumph-bucharest", draw_arch, 94),
        ("stavropoleos-monastery", draw_stavropoleos, 128),
        ("arena-nationala", draw_arena, 162),
    ]
}
