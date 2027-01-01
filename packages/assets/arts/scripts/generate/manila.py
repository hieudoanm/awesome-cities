"""Bespoke landmark portraits for Manila."""

from generate.landmark_kit import INK, rgb, shade
from generate.europe_kit import cathedral, fortress, stadium

CITY_ID = "manila"


def draw_rizal_monument(c, x, base):
    """Rizal Monument: bronze figure before a tall tapering granite shaft."""
    stone = rgb(168, 164, 148)
    bronze = rgb(74, 96, 72)
    c.fill_rect(x - 5, base - 3, x + 5, base, stone)
    c.fill_poly([(x - 2, base - 3), (x - 1, base - 22), (x + 1, base - 22), (x + 2, base - 3)], stone)
    c.line(x, base - 22, x, base - 24, shade(stone, 0.55))
    c.fill_rect(x + 4, base - 5, x + 6, base, bronze)
    c.set(x + 5, base - 6, bronze)
    c.line(x - 5, base, x + 6, base, shade(stone, 0.55))


def draw_san_agustin(c, x, base):
    """San Agustin Church: massive Baroque stone facade with one bell tower."""
    stone = rgb(188, 162, 124)
    cathedral(c, x, base, stone, spires=1, height=15)
    c.fill_circle(x, base - 11, 2, INK)
    for wx in (x - 5, x + 5):
        c.fill_rect(wx - 1, base - 7, wx + 1, base - 4, INK)


def draw_fort_santiago(c, x, base):
    """Fort Santiago: Spanish colonial citadel walls and central gatehouse."""
    fortress(c, x, base, rgb(184, 148, 102), towers=3, height=10)
    c.fill_rect(x - 2, base - 8, x + 2, base, INK)


def draw_manila_cathedral(c, x, base):
    """Manila Cathedral: Romanesque basilica with central dome and bell tower."""
    stone = rgb(202, 184, 154)
    cathedral(c, x, base, stone, spires=0, dome=rgb(112, 124, 112), height=15)
    c.fill_rect(x + 10, base - 17, x + 13, base, stone)
    c.fill_poly([(x + 10, base - 17), (x + 11, base - 21), (x + 13, base - 17)], shade(stone, 0.55))


def draw_rizal_memorial(c, x, base):
    """Rizal Memorial Stadium: compact Art Deco concrete sports bowl."""
    stadium(c, x, base, rgb(174, 170, 150), accent=rgb(56, 96, 156), fins=True)


BESPOKE = {
    CITY_ID: [
        ("rizal-monument", draw_rizal_monument, 20),
        ("san-agustin-church", draw_san_agustin, 56),
        ("fort-santiago", draw_fort_santiago, 94),
        ("manila-cathedral", draw_manila_cathedral, 128),
        ("rizal-memorial-stadium", draw_rizal_memorial, 162),
    ]
}
