"""Bespoke landmark portraits for Luxembourg — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import bridge, cathedral, palace, stadium

CITY_ID = "luxembourg"


def draw_adolphe(c, x, base):
    """Adolphe Bridge: broad sandstone viaduct with tall rounded arches spanning
    the Pétrusse valley."""
    bridge(c, x, base, rgb(188, 154, 104), arches=3)
    # deepen the signature arch voids
    for ax in (x - 8, x, x + 8):
        c.fill_rect(ax - 1, base - 3, ax + 1, base, INK)
        c.set(ax, base - 4, INK)


def draw_grand_ducal(c, x, base):
    """Grand Ducal Palace: ornate Flemish Renaissance facade with steep roofs,
    dormers and clustered turrets."""
    stone = rgb(188, 156, 108)
    roof = rgb(82, 100, 108)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 10, base - 10, x + 10, base, stone)
    c.fill_poly([(x - 10, base - 10), (x - 4, base - 16), (x, base - 12),
                 (x + 5, base - 17), (x + 10, base - 10)], roof)
    for tx in (x - 9, x + 9):
        c.fill_rect(tx - 1, base - 16, tx + 1, base, stone)
        c.fill_poly([(tx - 2, base - 16), (tx, base - 22), (tx + 2, base - 16)], roof)
    for wx in range(x - 7, x + 8, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 3, INK)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 10, base, x + 10, base, dark)


def draw_notre_dame(c, x, base):
    """Notre-Dame Cathedral: late-Gothic cathedral with three dark spires."""
    stone = rgb(184, 154, 112)
    dark = shade(stone, 0.52)
    c.fill_rect(x - 8, base - 12, x + 8, base, stone)
    for tx, h in ((-6, 22), (0, 25), (6, 22)):
        c.fill_rect(x + tx - 1, base - h, x + tx + 1, base, stone)
        c.fill_poly([(x + tx - 2, base - h), (x + tx, base - h - 7),
                     (x + tx + 2, base - h)], dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 8, base, x + 8, base, dark)


def draw_mudam(c, x, base):
    """Mudam: I.M. Pei's angular glass-and-stone museum embedded in Fort Thüngen."""
    glass = rgb(112, 158, 174)
    stone = rgb(172, 154, 116)
    dark = shade(stone, 0.55)
    c.fill_poly([(x - 12, base), (x - 7, base - 10), (x + 2, base - 14),
                 (x + 12, base - 5), (x + 12, base)], glass)
    c.line(x - 7, base - 10, x + 2, base - 14, dark)
    # old fort masonry visible at the flanks
    c.fill_rect(x - 14, base - 4, x - 9, base, stone)
    c.fill_rect(x + 9, base - 4, x + 14, base, stone)
    c.line(x - 14, base, x + 14, base, dark)


def draw_stade(c, x, base):
    """Stade de Luxembourg: clean national football bowl with metallic skin."""
    stadium(c, x, base, rgb(166, 170, 162), accent=rgb(214, 214, 204), fins=True)


BESPOKE = {
    CITY_ID: [
        ("adolphe-bridge", draw_adolphe, 20),
        ("grand-ducal-palace-luxembourg", draw_grand_ducal, 56),
        ("notre-dame-cathedral-luxembourg", draw_notre_dame, 94),
        ("mudam", draw_mudam, 128),
        ("stade-de-luxembourg", draw_stade, 162),
    ]
}
