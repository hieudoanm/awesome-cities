"""Bespoke landmark portraits for Vilnius — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import cathedral, palace, tower, tv_tower

CITY_ID = "vilnius"


def draw_gediminas(c, x, base):
    """Gediminas Tower: lone red-brick castle tower standing on its green hill."""
    hill = rgb(78, 112, 66)
    brick = rgb(154, 72, 54)
    dark = shade(brick, 0.52)
    c.fill_poly([(x - 13, base), (x - 6, base - 6), (x + 4, base - 7),
                 (x + 13, base)], hill)
    c.fill_rect(x - 3, base - 19, x + 3, base - 6, brick)
    for bx in range(x - 2, x + 3, 2):
        c.set(bx, base - 20, brick)
    c.fill_rect(x - 1, base - 14, x + 1, base - 11, INK)
    c.line(x - 3, base - 6, x + 3, base - 6, dark)


def draw_cathedral(c, x, base):
    """Vilnius Cathedral: severe white classical temple front with detached
    belfry character."""
    stone = rgb(218, 211, 190)
    palace(c, x, base, stone, width=25, height=8, columns=True, pediment=True)
    for tx in (x - 11, x + 11):
        c.fill_rect(tx - 1, base - 12, tx + 1, base, stone)


def draw_st_anne(c, x, base):
    """St Anne's Church: flamboyant red-brick Gothic facade with clustered
    delicate spires."""
    brick = rgb(154, 66, 50)
    dark = shade(brick, 0.48)
    c.fill_rect(x - 7, base - 12, x + 7, base, brick)
    for tx, h in ((-5, 22), (0, 26), (5, 22)):
        c.fill_rect(x + tx - 1, base - h, x + tx + 1, base, brick)
        c.fill_poly([(x + tx - 2, base - h), (x + tx, base - h - 6),
                     (x + tx + 2, base - h)], dark)
    c.fill_poly([(x - 6, base - 12), (x, base - 20), (x + 6, base - 12)], brick)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 7, base, x + 7, base, dark)


def draw_gate_dawn(c, x, base):
    """Gate of Dawn: surviving city gate with a small chapel above the arch."""
    stone = rgb(198, 166, 114)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 8, base - 11, x + 8, base, stone)
    c.fill_rect(x - 2, base - 6, x + 2, base, INK)
    c.set(x - 3, base - 7, INK)
    c.set(x + 3, base - 7, INK)
    c.fill_rect(x - 5, base - 15, x + 5, base - 11, stone)
    c.fill_poly([(x - 5, base - 15), (x, base - 19), (x + 5, base - 15)], stone)
    c.fill_circle(x, base - 13, 1, GOLD)
    c.line(x - 8, base, x + 8, base, dark)


def draw_tv_tower(c, x, base):
    """Vilnius TV Tower: concrete needle with broad observation deck."""
    tv_tower(c, x, base, rgb(160, 164, 158), height=30)
    c.fill_rect(x - 4, base - 21, x + 4, base - 19, rgb(160, 164, 158))


BESPOKE = {
    CITY_ID: [
        ("gediminas-tower", draw_gediminas, 20),
        ("vilnius-cathedral", draw_cathedral, 56),
        ("st-anne-s-church-vilnius", draw_st_anne, 94),
        ("gate-of-dawn", draw_gate_dawn, 128),
        ("vilnius-tv-tower", draw_tv_tower, 162),
    ]
}
