"""Bespoke landmark portraits for Vaduz — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import INK, rgb, shade
from generate.europe_kit import cathedral, fortress, stadium

CITY_ID = "vaduz"


def draw_vaduz_castle(c, x, base):
    """Vaduz Castle: compact princely castle perched on its steep green spur."""
    hill = rgb(78, 112, 66)
    stone = rgb(178, 154, 112)
    dark = shade(stone, 0.55)
    c.fill_poly([(x - 14, base), (x - 7, base - 7), (x + 3, base - 9),
                 (x + 13, base)], hill)
    c.fill_rect(x - 5, base - 15, x + 5, base - 8, stone)
    for tx in (x - 5, x + 5):
        c.fill_rect(tx - 1, base - 18, tx + 1, base - 8, stone)
        c.fill_poly([(tx - 2, base - 18), (tx, base - 22), (tx + 2, base - 18)], dark)
    c.fill_rect(x - 1, base - 12, x + 1, base - 8, INK)


def draw_cathedral(c, x, base):
    """Cathedral of St Florin: neo-Gothic parish cathedral with one tall spire."""
    cathedral(c, x, base, rgb(178, 146, 104), spires=1, height=14)


def draw_kunstmuseum(c, x, base):
    """Kunstmuseum Liechtenstein: severe black cuboid art museum."""
    black = rgb(45, 50, 54)
    dark = shade(black, 0.55)
    c.fill_rect(x - 10, base - 13, x + 10, base, black)
    c.line(x - 10, base - 13, x + 10, base - 13, rgb(95, 102, 106))
    for wx in range(x - 7, x + 8, 5):
        c.line(wx, base - 11, wx, base - 2, dark)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)


def draw_landtag(c, x, base):
    """Landtag of Liechtenstein: low modern parliament with sloped roof plane."""
    concrete = rgb(178, 174, 158)
    dark = shade(concrete, 0.55)
    c.fill_rect(x - 12, base - 6, x + 12, base, concrete)
    c.fill_poly([(x - 13, base - 6), (x - 2, base - 13), (x + 13, base - 7),
                 (x + 13, base - 5), (x - 1, base - 11), (x - 13, base - 4)], dark)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.line(x - 12, base, x + 12, base, dark)


def draw_rheinpark(c, x, base):
    """Rheinpark Stadion: compact alpine football ground with simple roofed bowl."""
    stadium(c, x, base, rgb(166, 168, 156), fins=True)


BESPOKE = {
    CITY_ID: [
        ("vaduz-castle", draw_vaduz_castle, 20),
        ("cathedral-of-st-florin", draw_cathedral, 56),
        ("kunstmuseum-liechtenstein", draw_kunstmuseum, 94),
        ("landtag-of-liechtenstein", draw_landtag, 128),
        ("rheinpark-stadion", draw_rheinpark, 162),
    ]
}
