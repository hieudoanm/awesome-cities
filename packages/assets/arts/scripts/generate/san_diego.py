"""Bespoke landmark portraits for San Diego — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade

CITY_ID = "san-diego"


def draw_sdma(c, x, base):
    """San Diego Museum of Art: ornate Spanish colonial plateresque facade in
    Balboa Park — carved central retablo tower flanked by lower wings."""
    stone = rgb(210, 184, 138)
    dark = shade(stone, 0.60)
    c.fill_rect(x - 14, base - 8, x + 14, base, stone)
    # highly decorated central frontispiece rising above roofline
    c.fill_rect(x - 4, base - 18, x + 4, base, stone)
    c.line(x + 4, base - 18, x + 4, base, dark)
    for yy in (base - 15, base - 11, base - 7):
        c.fill_rect(x - 1, yy, x + 1, yy + 2, INK)
        c.line(x - 3, yy - 1, x + 3, yy - 1, dark)
    c.fill_poly([(x - 4, base - 18), (x, base - 23), (x + 4, base - 18)], stone)
    c.line(x, base - 23, x, base - 25, GOLD)
    for wx in (x - 10, x - 7, x + 7, x + 10):
        c.fill_rect(wx - 1, base - 5, wx, base - 2, INK)


def draw_coronado_bridge(c, x, base):
    """Coronado Bridge: blue steel box-girder span sweeping in a long curve
    over tall paired concrete piers — no suspension towers or cables."""
    blue = rgb(70, 128, 164)
    dark = shade(blue, 0.58)
    # gently arched continuous deck, highest at center
    for i in range(29):
        t = i / 28
        xx = x - 14 + i
        yy = round(base - 5 - 4 * (1 - (2 * t - 1) ** 2))
        c.line(xx, yy, xx, yy + 1, blue)
    c.line(x - 14, base - 4, x + 14, base - 4, dark)
    # tall slender paired piers descending from the curved deck
    for px in (x - 10, x - 4, x + 4, x + 10):
        top = base - (6 if abs(px - x) > 6 else 8)
        c.line(px, top, px, base, dark)
        c.line(px + 1, top, px + 1, base, dark)


def draw_san_diego_stadium(c, x, base):
    """San Diego Stadium: the round multi-tier concrete bowl — repetitive
    vertical ribs, open upper rim and shallow light standards."""
    concrete = rgb(170, 168, 158)
    dark = shade(concrete, 0.60)
    c.fill_rect(x - 14, base - 10, x + 14, base, concrete)
    c.fill_rect(x - 11, base - 11, x + 11, base - 8, INK)
    c.line(x - 12, base - 12, x + 12, base - 12, concrete)
    for fx in range(x - 13, x + 14, 3):
        c.line(fx, base - 7, fx, base - 1, dark)
    for fx in (x - 12, x + 12):
        c.line(fx, base - 11, fx, base - 17, dark)
        c.fill_rect(fx - 1, base - 18, fx + 1, base - 17, rgb(235, 235, 220))


def draw_california_tower(c, x, base):
    """California Tower: Balboa Park's Spanish Colonial Revival campanile —
    ornate stone shaft, arched belfry and blue tiled dome."""
    stone = rgb(216, 190, 144)
    dark = shade(stone, 0.60)
    tile = rgb(62, 128, 160)
    c.fill_rect(x - 3, base - 28, x + 3, base, stone)
    c.line(x + 3, base - 28, x + 3, base, dark)
    # ornamental horizontal belts and tiny openings
    for yy in (base - 8, base - 15, base - 22):
        c.line(x - 4, yy, x + 4, yy, dark)
    c.fill_rect(x - 1, base - 10, x + 1, base - 7, INK)
    # open belfry arches and tiled cupola
    c.fill_rect(x - 4, base - 34, x + 4, base - 28, stone)
    for wx in (x - 2, x + 1):
        c.fill_rect(wx, base - 32, wx, base - 29, INK)
    paint_dome(c, x, base - 34, 4, tile, shade(tile, 0.58))
    c.line(x, base - 39, x, base - 42, GOLD)


def draw_san_diego_cathedral(c, x, base):
    """San Diego cathedral: mission-revival civic church — pale stucco facade,
    shaped parapet, arched entry and single bell tower."""
    stucco = rgb(226, 204, 164)
    dark = shade(stucco, 0.60)
    c.fill_rect(x - 10, base - 10, x + 10, base, stucco)
    c.fill_poly([(x - 7, base - 10), (x - 4, base - 14), (x, base - 16),
                 (x + 4, base - 14), (x + 7, base - 10)], stucco)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.set(x, base - 6, INK)
    # asymmetric mission bell tower
    c.fill_rect(x + 7, base - 18, x + 11, base, stucco)
    c.fill_rect(x + 8, base - 14, x + 10, base - 10, INK)
    c.fill_poly([(x + 7, base - 18), (x + 9, base - 22), (x + 11, base - 18)], dark)
    c.line(x - 10, base, x + 11, base, dark)


BESPOKE = {
    CITY_ID: [
        ("san-diego-museum-of-art", draw_sdma, 20),
        ("coronado-bridge", draw_coronado_bridge, 56),
        ("san-diego-stadium", draw_san_diego_stadium, 94),
        ("california-tower-san-diego", draw_california_tower, 128),
        ("san-diego-cathedral", draw_san_diego_cathedral, 162),
    ]
}
