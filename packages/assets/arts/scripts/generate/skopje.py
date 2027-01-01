"""Bespoke landmark portraits for Skopje — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import bridge, fortress, mosque, stadium

CITY_ID = "skopje"


def draw_fortress(c, x, base):
    """Skopje Fortress: long stone Kale ramparts overlooking the Vardar."""
    fortress(c, x, base, rgb(158, 132, 96), towers=3, height=9)


def draw_stone_bridge(c, x, base):
    """Stone Bridge: broad multi-arched Ottoman bridge linking old and new Skopje."""
    bridge(c, x, base, rgb(184, 154, 108), arches=4)


def draw_mustafa(c, x, base):
    """Mustafa Pasha Mosque: elegant Ottoman dome and single tall minaret."""
    mosque(c, x, base, rgb(202, 176, 128), minarets=1)


def draw_arena(c, x, base):
    """Toše Proeski Arena: large national stadium bowl with continuous roof."""
    stadium(c, x, base, rgb(168, 166, 150), accent=rgb(212, 210, 198), fins=False)


def draw_warrior(c, x, base):
    """Warrior on a Horse: gigantic column-mounted equestrian statue rising from
    a fountain basin."""
    stone = rgb(174, 158, 126)
    bronze = rgb(74, 92, 66)
    dark = shade(stone, 0.55)
    c.fill_ellipse(x, base - 1, 10, 2, rgb(76, 132, 164))
    c.fill_rect(x - 3, base - 18, x + 3, base - 2, stone)
    # horse and rider silhouette
    c.fill_rect(x - 4, base - 22, x + 3, base - 20, bronze)
    c.line(x + 3, base - 21, x + 6, base - 23, bronze)
    c.set(x - 1, base - 24, bronze)
    c.line(x - 3, base - 20, x - 5, base - 18, bronze)
    c.line(x + 2, base - 20, x + 4, base - 18, bronze)
    c.line(x - 6, base, x + 6, base, dark)


BESPOKE = {
    CITY_ID: [
        ("skopje-fortress", draw_fortress, 20),
        ("stone-bridge-skopje", draw_stone_bridge, 56),
        ("mustafa-pasha-mosque", draw_mustafa, 94),
        ("tose-proeski-arena", draw_arena, 128),
        ("warrior-on-a-horse", draw_warrior, 162),
    ]
}
