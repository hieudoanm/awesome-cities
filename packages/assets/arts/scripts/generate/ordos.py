"""Bespoke landmark portraits for ordos — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, IMPERIAL_YELLOW, RED_WALL, STONE,
    grand_theatre, monument_column, museum_box, stadium_bowl,
    temple_hall, GOLD, INK, TEMPLE_GREEN,
    WHITE_WALL, hip_roof, rgb,
)


def draw_ordos_museum(c, x, base):
    """Ordos Museum: MAD's polished metal desert blob — an undulating
    abstract shell hovering over a dune-like plaza."""
    metal = rgb(178, 174, 164)
    dark = rgb(116, 112, 104)
    sand = rgb(202, 176, 126)
    # undulating dune base
    c.fill_poly([(x - 12, base), (x - 5, base - 2), (x + 2, base - 1), (x + 12, base)], sand)
    # asymmetric amorphous metal shell
    c.fill_poly([(x - 10, base - 1), (x - 8, base - 8), (x - 2, base - 11), (x + 5, base - 10), (x + 10, base - 5), (x + 8, base - 1)], metal)
    c.line(x - 8, base - 8, x - 2, base - 11, dark)
    # entrance void and subtle panel waves
    c.fill_rect(x - 1, base - 3, x + 2, base - 1, INK)
    c.line(x - 7, base - 5, x + 7, base - 6, dark)
    c.line(x - 5, base - 8, x + 5, base - 8, rgb(206, 202, 192))


def draw_genghis_khan_mausoleum(c, x, base):
    """Genghis Khan Mausoleum: three connected Mongolian palace halls —
    white walls, blue-tiled roofs and central golden dome."""
    white = rgb(232, 228, 214)
    blue = rgb(52, 92, 158)
    gold = rgb(218, 166, 54)
    # central hall with dome
    c.fill_rect(x - 5, base - 5, x + 5, base, white)
    c.fill_ellipse(x, base - 5, 4, 3, blue)
    c.line(x, base - 8, x, base - 10, gold)
    # flanking lower domed halls
    for sx in (x - 8, x + 8):
        c.fill_rect(sx - 3, base - 4, sx + 3, base, white)
        c.fill_ellipse(sx, base - 4, 2, 2, blue)
        c.line(sx, base - 6, sx, base - 7, gold)
    # connecting arcade and stepped plinth
    c.fill_rect(x - 9, base - 2, x + 9, base, white)
    c.fill_rect(x - 10, base - 1, x + 10, base, rgb(176, 168, 148))


def draw_ordos_sports_center_stadium(c, x, base):
    """Ordos Sports Center Stadium: the 'golden saddle' — dozens of tall
    inclined bronze columns rising and falling in a saddle-shaped rim."""
    gold = rgb(176, 126, 58)
    dark = rgb(112, 82, 44)
    green = rgb(70, 130, 70)
    width = 29
    x0 = x - width // 2
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, rgb(172, 164, 148))
    c.fill_rect(x0 + 6, base - 3, x0 + width - 6, base - 1, green)
    # giant columns whose tops make the saddle curve
    heights = (8, 9, 10, 11, 10, 9, 8, 9, 10, 11, 10, 9, 8)
    for i, px in enumerate(range(x0 + 1, x0 + width - 1, 2)):
        h = heights[i % len(heights)]
        c.line(px, base, px + (1 if px < x else -1), base - h, gold)
        c.set(px + (1 if px < x else -1), base - h, dark)
    # saddle roof line
    c.line(x0 + 1, base - 8, x, base - 11, dark)
    c.line(x, base - 11, x0 + width - 1, base - 8, dark)


def draw_ordos_grand_theatre(c, x, base):
    """Ordos Grand Theatre: a dark bronze steppe shell — two overlapping
    curved volumes like a helmet or ceremonial saddle."""
    bronze = rgb(126, 88, 54)
    copper = rgb(176, 116, 66)
    dark = rgb(72, 52, 38)
    # two nested asymmetric shells
    c.fill_poly([(x - 11, base), (x - 9, base - 6), (x - 3, base - 10), (x + 4, base - 9), (x + 7, base)], bronze)
    c.fill_poly([(x - 3, base), (x, base - 7), (x + 8, base - 8), (x + 11, base - 4), (x + 10, base)], copper)
    # horizontal aperture and sweeping ridge
    c.line(x - 8, base - 4, x + 5, base - 5, INK)
    c.line(x - 8, base - 6, x - 3, base - 10, dark)
    c.line(x + 1, base - 7, x + 8, base - 8, dark)


def draw_zhungeer_temple(c, x, base):
    """Zhungeer Temple: a Tibetan Buddhist assembly hall on the steppe —
    white battered walls, crimson band, gilded roof and victory finials."""
    white = rgb(230, 226, 210)
    red = rgb(142, 44, 36)
    gold = rgb(210, 158, 52)
    dark = rgb(126, 116, 98)
    # battered white walls
    c.fill_poly([(x - 8, base), (x - 6, base - 7), (x + 6, base - 7), (x + 8, base)], white)
    c.fill_rect(x - 5, base - 8, x + 5, base - 6, red)
    # small dark windows and central doorway
    for wx in (x - 4, x, x + 4):
        c.fill_rect(wx - 1, base - 4, wx, base - 2, INK)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    hip_roof(c, x - 6, x + 6, base - 8, 2, gold)
    c.line(x - 3, base - 10, x - 3, base - 12, gold)
    c.line(x + 3, base - 10, x + 3, base - 12, gold)


BESPOKE = {
    "ordos": [
        ("ordos-museum", draw_ordos_museum, 20),
        ("genghis-khan-mausoleum", draw_genghis_khan_mausoleum, 56),
        ("ordos-sports-center-stadium", draw_ordos_sports_center_stadium, 94),
        ("ordos-grand-theatre", draw_ordos_grand_theatre, 130),
        ("zhungeer-temple", draw_zhungeer_temple, 162),
    ]
}
