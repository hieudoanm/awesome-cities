"""Bespoke landmark portraits for chaozhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    INK,
    GOLD,
    GREY_TILE,
    RED_WALL,
    STONE,
    city_wall,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_guangji_bridge(c, x, base):
    """Guangji Bridge: chaozhou's song-dynasty hybrid — stone pavilion pontoons at
    the banks joined by a floating boat section mid-stream."""
    stone = rgb(200, 190, 172)
    dark = rgb(158, 148, 130)
    water = rgb(72, 116, 150)
    c.fill_rect(x - 14, base - 1, x + 14, base, water)
    # bank-side covered arches with tiny pagoda-roof pavilions
    for bx in (-9, 9):
        c.fill_rect(x + bx - 3, base - 3, x + bx + 3, base - 1, stone)
        temple_hall(c, x + bx, base - 3, 4, RED_WALL, GREY_TILE, steps=False)
    # floating boat section — low barges mid-stream
    for fx in range(-4, 5, 2):
        c.fill_rect(x + fx - 1, base - 1, x + fx, base, dark)


def draw_kaiyuan_temple_chaozhou(c, x, base):
    """Kaiyuan Temple: the tang-dynasty monastery of chaozhou — deep red walls
    under swallow-tail ridge roofs, ornate ceramic-cut ridge dragons of
    teochew craft."""
    red = rgb(160, 62, 46)
    dark = rgb(120, 44, 34)
    roof = rgb(80, 82, 88)
    # deep red hall — heavy column bays
    c.fill_rect(x - 6, base - 5, x + 6, base, red)
    for px in range(x - 5, x + 6, 2):
        c.line(px, base - 5, px, base, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # swallow-tail roof — the teochew ridge sweeping up at the ends
    c.fill_poly([(x - 8, base - 5), (x - 5, base - 9), (x + 5, base - 9), (x + 8, base - 5)], roof)
    c.line(x - 8, base - 5, x - 5, base - 9, INK)
    c.line(x + 5, base - 9, x + 8, base - 5, INK)
    # the swallow-tail flicks — upturned ceramic ridge ends
    c.line(x - 8, base - 5, x - 9, base - 8, INK)
    c.line(x + 8, base - 5, x + 9, base - 8, INK)
    # ceramic-cut ridge dragons — colourful inlay accents
    c.set(x - 3, base - 9, rgb(90, 140, 180))
    c.set(x + 3, base - 9, rgb(90, 140, 180))
    c.set(x, base - 9, rgb(228, 175, 55))


def draw_chaozhou_museum(c, x, base):
    """Chaozhou Museum: the han-river museum — modern block wearing teochew
    craft: grey tile skirt roof over white walls, red lantern accents."""
    white = rgb(240, 238, 232)
    dark = rgb(192, 188, 180)
    tile = rgb(88, 90, 96)
    red = rgb(190, 50, 40)
    width = 16
    x0 = x - width // 2
    # white modern mass
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # window slit band
    c.line(x0 + 1, base - 3, x0 + width - 1, base - 3, rgb(100, 130, 155))
    # grey tile skirt roof — the traditional touch on the modern box
    c.fill_poly([(x0 - 1, base - 6), (x0 + 2, base - 10), (x0 + width - 2, base - 10), (x0 + width + 1, base - 6)], tile)
    c.line(x0 - 1, base - 6, x0 + 2, base - 10, INK)
    c.line(x0 + width - 2, base - 10, x0 + width + 1, base - 6, INK)
    # red lantern pair at the entry
    c.fill_circle(x0 + 2, base - 1, 0, red)
    c.fill_circle(x0 + width - 3, base - 1, 0, red)


def draw_chaozhou_stadium(c, x, base):
    """Chaozhou Stadium: the han-jiang arena — white ring with shallow orange
    canopy sweep echoing the city's tiled rooflines."""
    white = rgb(234, 236, 238)
    dark = rgb(180, 182, 186)
    orange = rgb(216, 120, 50)
    width = 22
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, rgb(130, 136, 142))
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    # shallow orange canopy sweep — continuous asymmetric band
    c.fill_ellipse(x0 + width // 2, base - 8, width // 2 - 1, 2, orange)
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base - 4, rgb(32, 34, 42))
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, rgb(130, 136, 142))
    c.fill_ellipse(x0 + width // 2, base - 8, width // 2 - 1, 2, orange)
    c.line(x0 + 3, base - 9, x0 + width - 3, base - 9, rgb(170, 90, 36))


def draw_chaozhou_paifang_gate(c, x, base):
    """Chaozhou Paifang Gate: one of the dense memorial arches of paifang
    street — stone posts and lintels stacked in three tiers of miniature
    tile roofs, carved imperial pedigree."""
    stone = rgb(210, 206, 198)
    dark = rgb(164, 160, 152)
    tile = rgb(88, 90, 96)
    # four stone posts — the triple-opening arch frame
    for px in (x - 6, x - 2, x + 2, x + 6):
        c.line(px, base, px, base - 8, stone)
        c.line(px, base, px, base - 8, dark)
    # three tiers of miniature roofs — big centre tier, small flankers
    c.fill_rect(x - 3, base - 9, x + 3, base - 8, stone)
    c.fill_poly([(x - 4, base - 9), (x, base - 12), (x + 4, base - 9)], tile)
    c.fill_poly([(x - 7, base - 9), (x - 5, base - 11), (x - 2, base - 9)], tile)
    c.fill_poly([(x + 2, base - 9), (x + 5, base - 11), (x + 7, base - 9)], tile)
    # lintel bands between the posts
    c.line(x - 6, base - 5, x + 6, base - 5, stone)
    c.line(x - 6, base - 3, x + 6, base - 3, stone)
    # carved plaque hint at the centre lintel
    c.fill_rect(x - 1, base - 5, x + 1, base - 4, rgb(228, 175, 55))



BESPOKE = {
    "chaozhou": [
        ("guangji-bridge", draw_guangji_bridge, 20),
        ("kaiyuan-temple-chaozhou", draw_kaiyuan_temple_chaozhou, 56),
        ("chaozhou-museum", draw_chaozhou_museum, 94),
        ("chaozhou-stadium", draw_chaozhou_stadium, 130),
        ("chaozhou-paifang-gate", draw_chaozhou_paifang_gate, 162),
    ]
}
