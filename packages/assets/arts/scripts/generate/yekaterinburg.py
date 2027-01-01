"""Bespoke landmark portraits for Yekaterinburg — registered into
BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import orthodox, palace, stadium

CITY_ID = "yekaterinburg"


def draw_church_blood(c, x, base):
    """Church on the Blood: white Russian Orthodox memorial church crowned by
    golden onion domes."""
    orthodox(c, x, base, rgb(216, 208, 188), GOLD, domes=4)


def draw_vysotsky(c, x, base):
    """Vysotsky Skyscraper: stepped blue-glass high-rise with broad lower slab
    and narrow upper crown."""
    glass = rgb(68, 128, 164)
    dark = shade(glass, 0.5)
    c.fill_rect(x - 6, base - 19, x + 6, base, glass)
    c.fill_rect(x - 4, base - 27, x + 4, base - 19, glass)
    c.fill_rect(x - 2, base - 31, x + 2, base - 27, glass)
    for yy in range(base - 28, base - 2, 5):
        c.line(x - 5, yy, x + 5, yy, dark)
    c.line(x - 6, base, x + 6, base, dark)


def draw_arena(c, x, base):
    """Ekaterinburg Arena: unusual football bowl wrapped by a dense colonnade of
    temporary external stands."""
    concrete = rgb(168, 166, 150)
    stadium(c, x, base, concrete, fins=False)
    dark = shade(concrete, 0.52)
    for fx in range(x - 13, x + 14, 3):
        c.line(fx, base - 7, fx, base, dark)


def draw_palace(c, x, base):
    """Rastorguyev-Kharitonov Palace: ochre classical estate front with central
    columned portico."""
    palace(c, x, base, rgb(204, 166, 96), width=29, height=8, columns=True, pediment=True)


def draw_opera(c, x, base):
    """Yekaterinburg Opera Theatre: formal columned theater facade with broad
    triangular pediment."""
    palace(c, x, base, rgb(198, 174, 126), width=27, height=9, columns=True, pediment=True)


BESPOKE = {
    CITY_ID: [
        ("church-on-the-blood", draw_church_blood, 20),
        ("vysotsky-skyscraper", draw_vysotsky, 56),
        ("ekaterinburg-arena", draw_arena, 94),
        ("rastorguyev-kharitonov-palace", draw_palace, 128),
        ("yekaterinburg-opera-theatre", draw_opera, 162),
    ]
}
