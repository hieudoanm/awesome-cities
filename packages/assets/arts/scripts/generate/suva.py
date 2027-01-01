"""Bespoke landmark portraits for Suva — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "suva"


def draw_sacred_heart_suva(c, x, base):
    """Sacred Heart Cathedral, Suva: the sandstone Romanesque — twin
    crenellated towers flanking the gabled west front, round-arch
    openings."""
    stone = rgb(208, 182, 138)
    dark = rgb(166, 142, 104)
    slate = rgb(100, 104, 112)
    # twin crenellated towers
    for tx in (x - 9, x + 5):
        c.fill_rect(tx, base - 12, tx + 4, base, stone)
        c.line(tx, base - 12, tx, base, dark)
        c.line(tx + 4, base - 12, tx + 4, base, dark)
        # crenellations
        for cx in range(tx, tx + 5, 2):
            c.set(cx, base - 13, stone)
        # round-arch belfry opening
        c.set(tx + 2, base - 9, INK)
    # gabled west front between the towers
    c.fill_rect(x - 5, base - 9, x + 5, base, stone)
    c.fill_poly([(x - 5, base - 9), (x, base - 14), (x + 5, base - 9)], slate)
    # rose window
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    # nave
    c.fill_rect(x - 5, base - 7, x + 11, base, stone)
    c.fill_poly([(x - 5, base - 7), (x + 3, base - 11), (x + 11, base - 7)], slate)


def draw_fiji_museum(c, x, base):
    """Fiji Museum: the colonial bungalow in the gardens — white weatherboard,
    wide veranda under the corrugated hip roof, louvered windows."""
    white = rgb(232, 230, 222)
    dark = rgb(186, 184, 176)
    iron = rgb(150, 128, 96)
    width = 18
    x0 = x - width // 2
    # weatherboard body
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    # veranda posts
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    # louvre hints
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 130, 150))
    # big corrugated hip roof
    c.fill_poly([(x0 - 1, base - 6), (x0 + 2, base - 9), (x0 + width - 2, base - 9), (x0 + width + 1, base - 6)], iron)
    c.line(x0 - 1, base - 6, x0 + 2, base - 9, rgb(118, 98, 72))


def draw_anz_stadium(c, x, base):
    """ANZ National Stadium, Suva: the modest concrete grandstand — single
    cantilevered roof over tiered seating, open embankments."""
    concrete = rgb(200, 198, 192)
    dark = rgb(160, 158, 152)
    width = 26
    x0 = x - width // 2
    # embankment tiers
    c.fill_rect(x0, base - 3, x0 + width, base, rgb(110, 150, 100))
    c.fill_rect(x0 + 4, base - 5, x0 + width - 4, base - 3, concrete)
    c.fill_rect(x0 + 6, base - 7, x0 + width - 6, base - 5, rgb(96, 102, 112))
    # cantilever roof on slender columns
    c.fill_rect(x0 + 5, base - 10, x0 + width - 5, base - 9, concrete)
    c.line(x0 + 5, base - 10, x0 + width - 5, base - 10, dark)
    for px in (x0 + 6, x0 + width - 7):
        c.line(px, base - 9, px, base - 5, dark)


def draw_suva_city_hall(c, x, base):
    """Suva City Hall: the white colonial civic block — arcaded verandas
    stacked in two storeys, central pediment with clock."""
    white = rgb(236, 234, 226)
    dark = rgb(190, 188, 180)
    slate = rgb(98, 102, 110)
    width = 16
    x0 = x - width // 2
    # two-storey arcaded block
    c.fill_rect(x0, base - 10, x0 + width, base, white)
    for ax in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(ax, base - 4, ax + 1, base - 1, rgb(70, 64, 56))
        c.fill_rect(ax, base - 8, ax + 1, base - 6, rgb(70, 64, 56))
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # central pediment with clock
    c.fill_poly([(x - 3, base - 10), (x, base - 13), (x + 3, base - 10)], slate)
    c.fill_circle(x, base - 10, 1, rgb(248, 244, 232))
    c.set(x, base - 10, INK)


def draw_holy_trinity_suva(c, x, base):
    """Holy Trinity Cathedral, Suva: the tall concrete A-frame — one vast
    steep roof plane sweeping nearly to the ground."""
    concrete = rgb(206, 200, 188)
    dark = rgb(166, 160, 148)
    slate = rgb(96, 100, 108)
    # the great steep gable — roof plane dominates everything
    c.fill_poly([(x - 9, base), (x, base - 18), (x + 9, base)], slate)
    c.fill_poly([(x - 7, base), (x, base - 16), (x + 7, base)], concrete)
    # slit windows up the center
    for sy in range(base - 2, base - 14, -3):
        c.set(x, sy, INK)
    # small fleche
    c.line(x, base - 18, x, base - 21, GOLD)


LANDMARKS = [
    ("sacred-heart-cathedral-suva", draw_sacred_heart_suva, 20),
    ("fiji-museum", draw_fiji_museum, 56),
    ("anz-national-stadium", draw_anz_stadium, 94),
    ("suva-city-hall", draw_suva_city_hall, 130),
    ("holy-trinity-cathedral-suva", draw_holy_trinity_suva, 162),
]
