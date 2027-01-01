"""Bespoke landmark portraits for Ottawa — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate.landmark_kit import GOLD, INK, rgb, shade


CITY_ID = "ottawa"


def draw_parliament_hill(c, x, base):
    """Parliament Hill: the Gothic Revival parliamentary ensemble — long
    copper-roofed blocks, pinnacles and the dominant central clock tower."""
    stone = rgb(184, 162, 124)
    dark = shade(stone, 0.62)
    copper = rgb(82, 132, 110)
    # long east/west blocks with steep green roofs
    c.fill_rect(x - 15, base - 8, x + 15, base, stone)
    c.fill_poly([(x - 15, base - 8), (x - 11, base - 12), (x + 11, base - 12),
                 (x + 15, base - 8)], copper)
    for wx in range(x - 12, x + 13, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)
    # central block and simplified Peace Tower silhouette as part of ensemble
    c.fill_rect(x - 4, base - 15, x + 4, base, stone)
    c.fill_rect(x - 2, base - 27, x + 2, base - 15, stone)
    c.set(x, base - 22, INK)
    c.fill_poly([(x - 3, base - 27), (x, base - 33), (x + 3, base - 27)], copper)
    c.line(x, base - 33, x, base - 35, GOLD)
    # end turrets
    for tx in (x - 13, x + 13):
        c.fill_rect(tx - 1, base - 14, tx + 1, base - 8, stone)
        c.fill_poly([(tx - 2, base - 14), (tx, base - 18), (tx + 2, base - 14)], copper)


def draw_peace_tower(c, x, base):
    """Peace Tower: the narrow Gothic clock tower — stone shaft, pointed
    clock stage, green copper roof and flag-topped pinnacle."""
    stone = rgb(190, 170, 132)
    dark = shade(stone, 0.62)
    copper = rgb(76, 128, 108)
    # buttressed shaft
    c.fill_rect(x - 3, base - 30, x + 3, base, stone)
    for bx in (x - 4, x + 4):
        c.line(bx, base, bx, base - 24, dark)
    # narrow lancet openings
    for yy in (base - 7, base - 13, base - 19):
        c.fill_rect(x - 1, yy, x, yy + 2, INK)
    # clock room with dark clock face and paired belfry lights
    c.fill_rect(x - 4, base - 36, x + 4, base - 30, stone)
    c.fill_circle(x, base - 33, 2, INK)
    c.set(x, base - 33, rgb(236, 226, 190))
    for wx in (x - 3, x + 3):
        c.line(wx, base - 35, wx, base - 31, INK)
    # steep copper roof and finial
    c.fill_poly([(x - 4, base - 36), (x, base - 44), (x + 4, base - 36)], copper)
    c.line(x, base - 44, x, base - 47, GOLD)


def draw_chateau_laurier(c, x, base):
    """Château Laurier: railway-hotel limestone mass with steep green copper
    roofs, dormers and a picturesque cluster of turrets."""
    stone = rgb(202, 184, 146)
    dark = shade(stone, 0.66)
    copper = rgb(80, 126, 102)
    # broad hotel block
    c.fill_rect(x - 13, base - 11, x + 13, base, stone)
    c.line(x - 13, base - 11, x + 13, base - 11, dark)
    for wx in range(x - 10, x + 11, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 4, INK)
    # high steep roof plate with rows of dormers
    c.fill_poly([(x - 13, base - 11), (x - 8, base - 18), (x + 8, base - 18),
                 (x + 13, base - 11)], copper)
    for wx in (x - 7, x - 2, x + 3):
        c.fill_rect(wx, base - 15, wx + 1, base - 12, stone)
        c.fill_poly([(wx - 1, base - 15), (wx, base - 17), (wx + 1, base - 15)], copper)
    # conical corner turrets
    for tx in (x - 12, x + 12):
        c.fill_rect(tx - 2, base - 17, tx + 2, base, stone)
        c.fill_poly([(tx - 3, base - 17), (tx, base - 24), (tx + 3, base - 17)], copper)
        c.set(tx, base - 25, GOLD)


def draw_national_gallery(c, x, base):
    """National Gallery of Canada: Moshe Safdie's granite-and-glass composition —
    low stone galleries and the crystalline angular glass Great Hall."""
    granite = rgb(166, 154, 140)
    dark = shade(granite, 0.62)
    glass = rgb(116, 176, 198)
    gl = rgb(164, 214, 228)
    # long low gallery wings
    c.fill_rect(x - 14, base - 6, x + 5, base, granite)
    c.line(x - 14, base - 6, x + 5, base - 6, dark)
    # crystalline glass hall: angular prism rising at the right
    c.fill_poly([(x - 2, base), (x + 1, base - 17), (x + 8, base - 20),
                 (x + 12, base)], glass)
    c.line(x + 1, base - 17, x + 8, base - 20, gl)
    c.line(x + 5, base - 18, x + 5, base, gl)
    c.line(x + 1, base - 10, x + 10, base - 10, gl)
    # small entrance slot and granite parapet rhythm
    c.fill_rect(x - 8, base - 4, x - 5, base, INK)
    for wx in range(x - 13, x + 4, 4):
        c.set(wx, base - 7, dark)


def draw_museum_of_history(c, x, base):
    """Canadian Museum of History: Douglas Cardinal's sweeping organic curves —
    layered limestone waves and coppery rounded roofs, deliberately without
    sharp rectangular edges."""
    stone = rgb(202, 174, 132)
    dark = shade(stone, 0.62)
    copper = rgb(148, 98, 70)
    # successive sweeping horizontal curves, widest at ground
    rows = [(15, 0), (14, 2), (13, 4), (11, 6), (9, 8), (7, 10)]
    for half, h in rows:
        y = base - h
        c.line(x - half, y, x + half - 2, y, stone)
        c.set(x - half, y, dark)
    # undulating copper roof crest
    c.line(x - 9, base - 10, x - 3, base - 13, copper)
    c.line(x - 3, base - 13, x + 4, base - 11, copper)
    c.line(x + 4, base - 11, x + 8, base - 8, copper)
    # irregular glass slits under the wave
    c.line(x - 10, base - 4, x + 7, base - 4, INK)
    c.line(x - 5, base - 6, x + 10, base - 6, INK)
    c.line(x - 13, base, x + 13, base, dark)


BESPOKE = {
    CITY_ID: [
        ("parliament-hill", draw_parliament_hill, 20),
        ("peace-tower", draw_peace_tower, 56),
        ("chateau-laurier", draw_chateau_laurier, 94),
        ("national-gallery-of-canada", draw_national_gallery, 128),
        ("canadian-museum-of-history", draw_museum_of_history, 162),
    ]
}
