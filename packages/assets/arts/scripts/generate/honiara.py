"""Bespoke landmark portraits for Honiara — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "honiara"


def draw_holy_cross(c, x, base):
    """Holy Cross Cathedral, Honiara: the modern Melanesian cathedral —
    steep tropical roof in the leaf-hut tradition over a concrete nave,
    small cross at the peak."""
    concrete = rgb(210, 204, 192)
    dark = rgb(170, 164, 152)
    iron = rgb(130, 110, 84)
    # low concrete nave
    c.fill_rect(x - 9, base - 5, x + 9, base, concrete)
    for wx in range(x - 7, x + 8, 3):
        c.line(wx, base - 2, wx, base - 4, INK)
    # the vast steep leaf-hut roof — taller than the walls
    c.fill_poly([(x - 10, base - 5), (x, base - 17), (x + 10, base - 5)], iron)
    c.line(x - 10, base - 5, x, base - 17, dark)
    c.line(x + 10, base - 5, x, base - 17, dark)
    # ridge shadow lines
    for t in range(3):
        off = 3 + t * 3
        c.line(x - off, base - 5 - t * 2 - 3, x + off, base - 5 - t * 2 - 3, rgb(112, 94, 70))
    c.line(x, base - 17, x, base - 20, GOLD)


def draw_guadalcanal_memorial(c, x, base):
    """Guadalcanal American Memorial: the hilltop granite pylon — tall
    stepped monolith flanked by curved memorial walls."""
    granite = rgb(178, 174, 168)
    dark = rgb(138, 134, 128)
    # central pylon — tall stepped monolith
    c.fill_rect(x - 2, base - 18, x + 2, base, granite)
    c.fill_rect(x - 1, base - 21, x + 1, base - 18, granite)
    c.line(x - 2, base - 18, x - 2, base, dark)
    c.line(x + 2, base - 18, x + 2, base, dark)
    # stepped cap
    c.fill_rect(x - 2, base - 18, x + 2, base - 17, dark)
    # curved flanking walls — stepped arcs
    for sx in (-1, 1):
        wx = x + sx * 5
        c.fill_rect(wx - 2, base - 3, wx + 2, base, granite)
        c.fill_rect(wx + sx * 2 - 1, base - 2, wx + sx * 2 + 1, base, granite)


def draw_honiara_market(c, x, base):
    """Honiara Central Market: the waterfront iron-roofed trading shed —
    broad low-slung gable, open bays spilling produce."""
    iron = rgb(136, 118, 92)
    dark = rgb(106, 90, 68)
    post = rgb(152, 134, 108)
    width = 24
    x0 = x - width // 2
    for px in range(x0, x0 + width + 1, 4):
        c.line(px, base - 4, px, base, post)
    c.fill_rect(x0 + 1, base - 2, x0 + width - 1, base - 1, rgb(72, 62, 52))
    # produce hints — small color dots at the bays
    for i, px in enumerate(range(x0 + 2, x0 + width - 1, 5)):
        c.set(px, base, rgb(150, 110, 60) if i % 2 else rgb(110, 140, 70))
    # broad low gable
    c.fill_poly([(x0 - 1, base - 4), (x0 + width // 2, base - 9), (x0 + width + 1, base - 4)], iron)
    c.line(x0 - 1, base - 4, x0 + width // 2, base - 9, dark)


def draw_lawson_tama(c, x, base):
    """Lawson Tama Stadium: the bare football ground — modest single
    grandstand with a simple cantilever roof, open grass banks."""
    concrete = rgb(202, 200, 194)
    dark = rgb(162, 160, 154)
    width = 26
    x0 = x - width // 2
    # grass bank
    c.fill_rect(x0, base - 2, x0 + width, base, rgb(108, 148, 98))
    # single covered grandstand — center strip only
    c.fill_rect(x - 7, base - 5, x + 7, base - 2, concrete)
    c.fill_rect(x - 8, base - 7, x + 8, base - 6, concrete)
    c.line(x - 8, base - 7, x + 8, base - 7, dark)
    for px in (x - 6, x + 6):
        c.line(px, base - 6, px, base - 2, dark)


def draw_solomon_museum(c, x, base):
    """National Museum of Solomon Islands: the long low museum — flat
    concrete slab roof over louvered walls, island-modernist calm."""
    concrete = rgb(212, 206, 194)
    dark = rgb(172, 166, 154)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, concrete)
    # louvered walls — fine horizontal rhythm
    for ly in range(base - 1, base - 6, -1):
        c.line(x0 + 1, ly, x0 + width - 1, ly, dark)
    # flat overhanging slab roof
    c.fill_rect(x0 - 2, base - 7, x0 + width + 2, base - 6, concrete)
    c.line(x0 - 2, base - 7, x0 + width + 2, base - 7, dark)


LANDMARKS = [
    ("holy-cross-cathedral-honiara", draw_holy_cross, 20),
    ("guadalcanal-american-memorial", draw_guadalcanal_memorial, 56),
    ("honiara-central-market", draw_honiara_market, 94),
    ("lawson-tama-stadium", draw_lawson_tama, 130),
    ("national-museum-of-solomon-islands", draw_solomon_museum, 162),
]
