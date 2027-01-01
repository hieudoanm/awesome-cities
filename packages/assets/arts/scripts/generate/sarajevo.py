"""Bespoke landmark portraits for Sarajevo — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import bridge, cathedral, modern_tower, mosque

CITY_ID = "sarajevo"


def draw_mosque(c, x, base):
    """Gazi Husrev-beg Mosque: Ottoman dome and slim stone minaret."""
    mosque(c, x, base, rgb(196, 170, 124), minarets=1)


def draw_cathedral(c, x, base):
    """Sacred Heart Cathedral: twin-towered neo-Gothic Catholic cathedral."""
    cathedral(c, x, base, rgb(186, 148, 98), spires=2, height=15)


def draw_vijecnica(c, x, base):
    """Vijećnica: pseudo-Moorish city hall with striped ochre facade, arches,
    and central dome-like roof."""
    ochre = rgb(196, 126, 58)
    cream = rgb(218, 184, 122)
    dark = shade(ochre, 0.55)
    c.fill_rect(x - 10, base - 10, x + 10, base, ochre)
    for yy in (base - 8, base - 5):
        c.line(x - 10, yy, x + 10, yy, cream)
    for ax in range(x - 7, x + 8, 5):
        c.fill_rect(ax, base - 5, ax + 2, base, INK)
        c.set(ax, base - 6, INK)
    c.fill_poly([(x - 8, base - 10), (x, base - 16), (x + 8, base - 10)], dark)
    c.line(x - 10, base, x + 10, base, dark)


def draw_latin(c, x, base):
    """Latin Bridge: small Ottoman stone bridge with three shallow arches."""
    bridge(c, x, base, rgb(178, 150, 110), arches=3)


def draw_avaz(c, x, base):
    """Avaz Twist Tower: dark glass high-rise rotating through a faceted twist."""
    glass = rgb(58, 108, 132)
    dark = shade(glass, 0.5)
    c.fill_poly([(x - 5, base), (x - 4, base - 15), (x + 2, base - 29),
                 (x + 5, base - 14), (x + 3, base)], glass)
    c.line(x - 4, base - 15, x + 4, base - 18, dark)
    c.line(x - 2, base - 23, x + 4, base - 8, dark)
    c.line(x - 5, base, x + 5, base, dark)


BESPOKE = {
    CITY_ID: [
        ("gazi-husrev-beg-mosque", draw_mosque, 20),
        ("sacred-heart-cathedral-sarajevo", draw_cathedral, 56),
        ("vijecnica", draw_vijecnica, 94),
        ("latin-bridge", draw_latin, 128),
        ("avaz-twist-tower", draw_avaz, 162),
    ]
}
