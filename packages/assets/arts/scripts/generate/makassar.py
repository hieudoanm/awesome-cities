"""Bespoke landmark portraits for Makassar."""

from generate.landmark_kit import GOLD, INK, paint_dome, paint_minaret, rgb, shade
from generate.europe_kit import fortress, stadium
from generate.southeast_asia_kit import lighthouse

CITY_ID = "makassar"


def draw_fort_rotterdam(c, x, base):
    """Fort Rotterdam: Dutch coastal fortress of pale walls, gatehouse and
    sharp tiled bastion roofs."""
    stone = rgb(194, 164, 116)
    fortress(c, x, base, stone, towers=3, height=10)
    dark = shade(rgb(92, 118, 82), 0.62)
    c.fill_poly([(x - 3, base - 12), (x, base - 16), (x + 3, base - 12)], dark)


def draw_99_dome(c, x, base):
    """99 Dome Mosque Makassar: a dense cluster of small golden-orange domes
    around the large central dome."""
    stone = rgb(224, 208, 174)
    dark = shade(stone, 0.58)
    c.fill_rect(x - 11, base - 7, x + 11, base, stone)
    c.fill_rect(x - 4, base - 11, x + 4, base - 7, stone)
    paint_dome(c, x, base - 11, 5, rgb(198, 116, 45), shade(rgb(198, 116, 45), 0.6))
    for ox in (-9, -6, 6, 9):
        paint_dome(c, x + ox, base - 7, 2, rgb(198, 116, 45), shade(rgb(198, 116, 45), 0.6))
    paint_minaret(c, x + 13, base, 22, stone, dark)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)


def draw_floating_mosque(c, x, base):
    """Floating Mosque Makassar: turquoise dome and twin minarets standing on
    a pale platform above the sea."""
    stone = rgb(224, 220, 204)
    teal = rgb(52, 142, 150)
    c.line(x - 14, base, x + 14, base, rgb(50, 112, 156))
    c.fill_rect(x - 10, base - 2, x + 10, base, stone)
    c.fill_rect(x - 8, base - 9, x + 8, base - 2, stone)
    c.fill_rect(x - 3, base - 13, x + 3, base - 9, stone)
    paint_dome(c, x, base - 13, 5, teal, shade(teal, 0.58))
    for side in (-1, 1):
        paint_minaret(c, x + side * 12, base - 2, 19, stone, shade(stone, 0.58))


def draw_gelora_bj_habibie(c, x, base):
    """Gelora BJ Habibie Stadium: compact modern bowl with red ring accent."""
    stadium(c, x, base, rgb(172, 170, 154), accent=rgb(184, 58, 46))


def draw_paotere_lighthouse(c, x, base):
    """Paotere Harbor Lighthouse: slim banded harbor light at the old pinisi
    port."""
    lighthouse(c, x, base, rgb(218, 214, 194), rgb(176, 54, 46), height=24)


BESPOKE = {
    CITY_ID: [
        ("fort-rotterdam", draw_fort_rotterdam, 20),
        ("99-dome-mosque-makassar", draw_99_dome, 56),
        ("floating-mosque-makassar", draw_floating_mosque, 94),
        ("gelora-bj-habibie-stadium", draw_gelora_bj_habibie, 128),
        ("paotere-harbor-lighthouse", draw_paotere_lighthouse, 162),
    ]
}
