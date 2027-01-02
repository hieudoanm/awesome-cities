"""Bespoke landmark portraits for Tripoli — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "tripoli"


def draw_red_castle(c, x, base):
    """Red Castle — Assaraya al-Hamra: the vast ochre fortress sprawling
    over the harbor corner, crenellated walls of varied heights."""
    red = rgb(188, 128, 84)
    dark = rgb(148, 98, 62)
    width = 28
    x0 = x - width // 2
    # sprawling walls — varied heights, stepped massing
    c.fill_rect(x0, base - 6, x0 + width, base, red)
    c.fill_rect(x0 + 4, base - 9, x0 + 14, base - 6, red)
    c.fill_rect(x0 + 16, base - 8, x0 + width - 2, base - 6, red)
    # crenellations everywhere
    for cx in range(x0, x0 + width, 2):
        c.set(cx, base - 7, red)
    for cx in range(x0 + 4, x0 + 14, 2):
        c.set(cx, base - 10, red)
    # tower accents — taller corner bastions
    c.fill_rect(x0 + 1, base - 11, x0 + 4, base - 9, red)
    c.fill_rect(x0 + width - 5, base - 12, x0 + width - 2, base - 8, red)
    for cx in range(x0 + width - 5, x0 + width - 1, 2):
        c.set(cx, base - 13, red)
    # small windows — sparse dark dots
    for wx in range(x0 + 3, x0 + width - 2, 5):
        c.set(wx, base - 4, INK)


def draw_gurgi(c, x, base):
    """Gurgi Mosque: the Ottoman jewel — cascade of domes, slender
    pencil minaret, ornate tiled facade."""
    cream = rgb(228, 218, 194)
    dark = rgb(184, 172, 148)
    white = rgb(240, 238, 232)
    # prayer hall
    c.fill_rect(x - 7, base - 6, x + 5, base, cream)
    for ax in range(x - 5, x + 4, 3):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(84, 70, 54))
    # cascade of domes — big central, small flanking
    paint_dome(c, x - 1, base - 6, 3, white, dark)
    paint_dome(c, x - 6, base - 6, 1, white, dark)
    paint_dome(c, x + 4, base - 6, 1, white, dark)
    c.line(x - 1, base - 9, x - 1, base - 11, GOLD)
    # pencil minaret — tall, thin, balconied
    tx = x + 8
    c.fill_rect(tx, base - 16, tx + 1, base, cream)
    c.fill_rect(tx - 1, base - 12, tx + 2, base - 11, dark)
    c.fill_poly([(tx - 1, base - 16), (tx, base - 19), (tx + 2, base - 16)], rgb(100, 104, 112))
    c.line(tx, base - 19, tx, base - 21, GOLD)


def draw_marcus_aurelius_arch(c, x, base):
    """Arch of Marcus Aurelius: the four-fronted Roman triumphal arch —
    cube mass with arched openings on every face, Corinthian columns."""
    stone = rgb(214, 196, 164)
    dark = rgb(172, 154, 124)
    # cubic mass — the four-fronted body
    c.fill_rect(x - 6, base - 9, x + 6, base, stone)
    # the arch openings — two visible faces
    c.fill_rect(x - 2, base - 5, x + 2, base, rgb(70, 58, 46))
    c.fill_circle(x, base - 5, 2, rgb(70, 58, 46))
    # corinthian column hints — pilaster strips flanking
    for px in (x - 5, x + 4):
        c.line(px, base - 8, px, base, dark)
    # attic — the stepped upper block with inscription band
    c.fill_rect(x - 5, base - 11, x + 5, base - 9, stone)
    c.line(x - 5, base - 10, x + 5, base - 10, dark)
    c.line(x - 6, base - 9, x + 6, base - 9, dark)


def draw_al_fateh(c, x, base):
    """Al-Fateh Tower: the modern slab — white concrete office tower,
    ribbon windows, stepped podium."""
    white = rgb(232, 232, 228)
    dark = rgb(186, 186, 182)
    glass = rgb(110, 146, 170)
    # stepped podium
    c.fill_rect(x - 6, base - 2, x + 6, base, white)
    c.fill_rect(x - 4, base - 4, x + 4, base - 2, white)
    # the slab
    c.fill_rect(x - 3, base - 20, x + 3, base - 4, white)
    c.line(x - 3, base - 20, x - 3, base - 4, dark)
    c.line(x + 3, base - 20, x + 3, base - 4, dark)
    # ribbon windows
    for wy in range(base - 6, base - 19, -2):
        c.fill_rect(x - 2, wy, x + 2, wy, glass)
    # roof plant cap
    c.fill_rect(x - 2, base - 22, x + 2, base - 20, white)
    c.line(x - 2, base - 22, x + 2, base - 22, dark)


def draw_tripoli_stadium(c, x, base):
    """Tripoli International Stadium: the huge Mediterranean concrete bowl —
    continuous aging upper rim, four tall lattice floodlights and renovated color bands."""
    concrete = rgb(184, 178, 162)
    dark = rgb(116, 112, 100)
    blue = rgb(64, 116, 156)
    green = rgb(70, 132, 78)
    grass = rgb(62, 126, 70)
    c.fill_ellipse(x, base - 4, 15, 5, concrete)
    c.fill_ellipse(x, base - 4, 12, 3, dark)
    c.fill_ellipse(x - 4, base - 4, 5, 2, blue)
    c.fill_ellipse(x + 4, base - 4, 5, 2, green)
    c.fill_ellipse(x, base - 4, 6, 1, grass)
    for px in range(x - 13, x + 14, 3):
        c.line(px, base - 5, px, base, dark)
    for px in (x - 15, x - 9, x + 9, x + 15):
        c.line(px, base, px, base - 13, dark)
        c.line(px - 1, base - 8, px + 1, base - 10, dark)
        c.fill_rect(px - 2, base - 14, px + 2, base - 12, rgb(226, 224, 202))

LANDMARKS = [
    ("red-castle-museum", draw_red_castle, 20),
    ("gurgi-mosque", draw_gurgi, 56),
    ("marcus-aurelius-arch", draw_marcus_aurelius_arch, 94),
    ("al-fateh-tower", draw_al_fateh, 130),
    ("tripoli-grand-stadium", draw_tripoli_stadium, 162),
]
