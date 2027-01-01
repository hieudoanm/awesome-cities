"""Bespoke landmark portraits for Monaco — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import cathedral, fortress, stadium

CITY_ID = "monaco"


def draw_palace(c, x, base):
    """Prince's Palace: fortified white-and-stone palace sitting on the Rock."""
    stone = rgb(196, 176, 138)
    dark = shade(stone, 0.55)
    c.fill_poly([(x - 13, base), (x - 8, base - 5), (x + 8, base - 5),
                 (x + 13, base)], shade(stone, 0.72))
    c.fill_rect(x - 9, base - 11, x + 9, base - 4, stone)
    for tx in (x - 8, x + 8):
        c.fill_rect(tx - 1, base - 15, tx + 1, base - 4, stone)
        c.fill_poly([(tx - 2, base - 15), (tx, base - 19), (tx + 2, base - 15)], dark)
    c.fill_rect(x - 2, base - 8, x + 2, base - 4, INK)


def draw_casino(c, x, base):
    """Monte Carlo Casino: Belle Époque facade with twin ornate copper cupolas."""
    stone = rgb(206, 174, 112)
    copper = rgb(76, 126, 92)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 9, base - 10, x + 9, base, stone)
    c.fill_poly([(x - 8, base - 10), (x, base - 15), (x + 8, base - 10)], stone)
    for tx in (x - 7, x + 7):
        c.fill_rect(tx - 2, base - 14, tx + 2, base - 10, stone)
        paint_dome(c, tx, base - 14, 3, copper, shade(copper, 0.55))
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 9, base, x + 9, base, dark)


def draw_oceanographic(c, x, base):
    """Oceanographic Museum: monumental white palace dramatically overhanging
    the cliff face."""
    stone = rgb(216, 207, 184)
    dark = shade(stone, 0.56)
    c.fill_rect(x - 10, base - 14, x + 10, base - 5, stone)
    for wx in range(x - 8, x + 9, 4):
        c.fill_rect(wx, base - 11, wx + 1, base - 7, INK)
    # cliff dropping beneath it
    c.fill_poly([(x - 8, base - 5), (x + 8, base - 5), (x + 4, base),
                 (x - 5, base)], dark)
    c.line(x - 10, base - 14, x + 10, base - 14, dark)


def draw_cathedral(c, x, base):
    """Monaco Cathedral: white Romanesque-Byzantine cathedral with rounded apse
    and small bell tower."""
    stone = rgb(214, 204, 182)
    cathedral(c, x, base, stone, spires=0, dome=rgb(156, 92, 66), height=13)
    c.fill_rect(x + 9, base - 18, x + 11, base, stone)
    c.fill_poly([(x + 9, base - 18), (x + 10, base - 23), (x + 11, base - 18)], shade(stone, 0.5))


def draw_stade(c, x, base):
    """Stade Louis II: compact stadium with its distinctive row of exterior arches."""
    concrete = rgb(184, 184, 170)
    stadium(c, x, base, concrete, fins=False)
    for ax in range(x - 11, x + 12, 5):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax, base - 5, INK)


BESPOKE = {
    CITY_ID: [
        ("prince-s-palace-of-monaco", draw_palace, 20),
        ("monte-carlo-casino", draw_casino, 56),
        ("oceanographic-museum-of-monaco", draw_oceanographic, 94),
        ("monaco-cathedral", draw_cathedral, 128),
        ("stade-louis-ii", draw_stade, 162),
    ]
}
