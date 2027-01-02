"""Bespoke landmark portraits for Mashhad — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "mashhad"


def draw_imam_reza_shrine(c, x, base):
    """Imam Reza Shrine: the golden heart of khorasan — the vast golden
    dome over the eighth imam's tomb, golden twin minarets, the great
    tiled sahn courtyards spreading around — the holiest ground in iran."""
    sand = rgb(228, 208, 170)
    dark = rgb(182, 164, 130)
    tile = rgb(72, 148, 172)
    gold = rgb(228, 190, 84)
    width = 20
    x0 = x - width // 2
    # the spreading sahn masses — courtyard wings
    c.fill_rect(x0, base - 5, x0 + width, base, sand)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # small blue courtyard domes
    c.fill_ellipse(x - 7, base - 5, 1, 1, tile)
    c.fill_ellipse(x + 7, base - 5, 1, 1, tile)
    # the golden dome — the great gilded cap on its drum
    c.fill_rect(x - 2, base - 9, x + 2, base - 5, sand)
    c.fill_ellipse(x, base - 9, 3, 3, gold)
    c.line(x - 2, base - 9, x - 2, base - 11, rgb(196, 158, 60))
    c.line(x + 2, base - 9, x + 2, base - 11, rgb(196, 158, 60))
    c.line(x, base - 12, x, base - 14, GOLD)
    # golden twin minarets — gilded shafts flanking the dome
    for tx in (x - 5, x + 4):
        c.fill_rect(tx, base - 14, tx + 1, base - 5, gold)
        c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, rgb(196, 158, 60))
        c.fill_poly([(tx - 1, base - 14), (tx, base - 16), (tx + 2, base - 14)], gold)


def draw_goharshad(c, x, base):
    """Goharshad Mosque: the timurid jewel beside the shrine — the deep
    blue pishtaq portal, twin towering mosaic minarets, the vast azure
    dome with its floral tile-work."""
    tile = rgb(72, 128, 172)
    dark_tile = rgb(52, 96, 136)
    sand = rgb(230, 212, 174)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, sand)
    c.line(x0, base - 5, x0 + width, base - 5, rgb(184, 166, 132))
    # the vast azure dome
    c.fill_rect(x - 2, base - 8, x + 2, base - 5, sand)
    c.fill_ellipse(x, base - 8, 3, 3, tile)
    c.line(x - 2, base - 8, x - 2, base - 10, dark_tile)
    c.line(x + 2, base - 8, x + 2, base - 10, dark_tile)
    c.line(x, base - 11, x, base - 13, GOLD)
    # deep blue pishtaq — the towering portal
    c.fill_rect(x0 + 1, base - 10, x0 + 3, base, tile)
    c.fill_rect(x0 + 1, base - 4, x0 + 3, base, INK)
    # towering mosaic minarets
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 15, tx + 1, base, tile)
        c.fill_rect(tx - 1, base - 11, tx + 2, base - 10, dark_tile)
        c.fill_poly([(tx - 1, base - 15), (tx, base - 18), (tx + 2, base - 15)], rgb(100, 104, 112))
        c.line(tx, base - 18, tx, base - 20, GOLD)


def draw_nader_tomb(c, x, base):
    """Tomb of Nader Shah: the horseback conqueror's memorial — the
    bronze equestrian statue on its rough stone tent-mound, the
    afsharid shah astride the steps of the khorasan hills."""
    stone = rgb(180, 164, 140)
    dark = rgb(142, 128, 106)
    bronze = rgb(118, 88, 56)
    # the rough stone mound — tent-like peak
    c.fill_poly([(x - 7, base), (x - 2, base - 7), (x + 2, base - 7), (x + 7, base)], stone)
    c.line(x - 2, base - 7, x + 2, base - 7, dark)
    c.line(x - 4, base - 2, x + 4, base - 2, dark)
    # the equestrian statue atop — horseman silhouette
    c.fill_rect(x - 2, base - 9, x + 1, base - 8, bronze)
    c.line(x + 1, base - 9, x + 2, base - 10, bronze)
    c.line(x - 2, base - 9, x - 1, base - 11, bronze)
    c.fill_circle(x - 1, base - 11, 0, bronze)
    # legs astride the peak
    c.line(x - 1, base - 8, x - 1, base - 7, bronze)
    c.line(x, base - 8, x, base - 7, bronze)


def draw_mashhad_museum(c, x, base):
    """Mashhad Museum: the astan quds museum — modern classical mass,
    columned entry, shallow dome."""
    cream = rgb(232, 224, 204)
    dark = rgb(186, 178, 158)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    for px in range(x0 + 2, x0 + width - 1, 4):
        c.line(px, base - 4, px, base, dark)
    for wx in range(x0 + 1, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    c.fill_ellipse(x, base - 5, 2, 1, rgb(206, 196, 174))
    c.line(x, base - 6, x, base - 8, GOLD)


def draw_imam_reza_stadium(c, x, base):
    """Imam Reza Stadium: iran's first full tensile cable roof — the steel
    compression ring crown floating high above the bowl on its cable web,
    membrane skin glowing beneath the ring."""
    shell = rgb(236, 234, 226)
    dark = rgb(130, 134, 132)
    concrete = rgb(198, 194, 186)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    # seating bowl and pitch
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.fill_rect(x - 6, base - 3, x + 6, base - 1, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # membrane skin slung low over the stands
    c.fill_rect(x0 + 3, base - 6, x0 + width - 3, base - 4, shell)
    # the cable web — radiating lines up to the crown
    for px in range(x0 + 3, x0 + width - 2, 4):
        c.line(px, base - 6, x, base - 12, dark)
    # the compression ring crown floating high — the illuminated ellipse
    c.fill_ellipse(x, base - 12, 9, 2, shell)
    c.line(x - 9, base - 12, x + 9, base - 12, GOLD)
    c.fill_ellipse(x, base - 12, 7, 1, dark)


LANDMARKS = [
    ("imam-reza-shrine", draw_imam_reza_shrine, 20),
    ("goharshad-mosque", draw_goharshad, 56),
    ("tomb-of-nader-shah", draw_nader_tomb, 94),
    ("mashhad-museum", draw_mashhad_museum, 130),
    ("imam-reza-stadium", draw_imam_reza_stadium, 162),
]
