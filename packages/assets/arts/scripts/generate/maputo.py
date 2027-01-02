"""Bespoke landmark portraits for Maputo — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "maputo"


def draw_maputo_cathedral(c, x, base):
    """Maputo Cathedral — Nossa Senhora da Conceicao: the white modernist
    cathedral — the great sweeping concrete spire, an angular sail."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    # the great sweeping spire — a concrete sail rising from the nave
    c.fill_poly([(x - 3, base), (x - 2, base - 12), (x, base - 18), (x + 2, base - 12), (x + 3, base), (x + 1, base), (x, base - 10), (x - 1, base)], white)
    c.line(x - 2, base - 12, x, base - 18, dark)
    c.line(x, base - 18, x + 2, base - 12, dark)
    c.line(x, base - 18, x, base - 20, GOLD)
    # low nave wings spreading either side
    c.fill_poly([(x - 9, base), (x - 8, base - 5), (x - 3, base - 5), (x - 3, base)], white)
    c.fill_poly([(x + 3, base), (x + 3, base - 5), (x + 8, base - 5), (x + 9, base)], white)
    for wx in (x - 6, x + 5):
        c.line(wx, base - 2, wx, base - 4, INK)


def draw_maputo_fortress(c, x, base):
    """Fortress of Maputo: the portuguese star fort — thick ochre
    ramparts, corner bastions, the inner keep."""
    ochre = rgb(200, 152, 96)
    dark = rgb(162, 118, 70)
    # star-fort ramparts — the squat angled walls
    c.fill_rect(x - 9, base - 4, x + 9, base, ochre)
    c.line(x - 9, base - 4, x + 9, base - 4, dark)
    # corner bastions — projecting diamond points
    for bx in (x - 9, x + 9):
        c.fill_poly([(bx - 1, base - 4), (bx, base - 6), (bx + 1, base - 4)], ochre)
        c.line(bx - 1, base - 4, bx, base - 6, dark)
    # crenellated top
    for cx in range(x - 8, x + 9, 2):
        c.set(cx, base - 5, ochre)
    # the inner keep — small tower within
    c.fill_rect(x - 1, base - 8, x + 1, base - 4, ochre)
    c.line(x - 1, base - 8, x + 1, base - 8, dark)


def draw_maputo_mosque(c, x, base):
    """Maputo Central Mosque: the white-and-green downtown mosque —
    corner dome, twin minarets."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 7, base - 6, x + 7, base, white)
    c.line(x - 7, base - 6, x + 7, base - 6, dark)
    paint_dome(c, x, base - 6, 3, green)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x - 9, x + 8):
        c.fill_rect(tx, base - 12, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], green)


def draw_natural_history_maputo(c, x, base):
    """Natural History Museum, Maputo: the ornate colonial palace —
    white mass, central pedimented gable, arched windows."""
    white = rgb(238, 232, 220)
    dark = rgb(192, 186, 174)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.line(x0, base - 8, x0 + width, base - 8, dark)
    # arched windows
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, rgb(100, 128, 148))
    # central pedimented gable
    c.fill_rect(x - 2, base - 10, x + 2, base - 8, white)
    c.fill_poly([(x - 3, base - 10), (x, base - 13), (x + 3, base - 10)], white)
    c.line(x - 3, base - 10, x, base - 13, dark)


def draw_zimpeto(c, x, base):
    """Estadio do Zimpeto: Mozambique's national stadium — broad circular white
    concrete ring with a golden seating band under a sweeping blue roofline."""
    white = rgb(232, 230, 214)
    gold = rgb(226, 176, 52)
    blue = rgb(70, 110, 160)
    green = rgb(58, 132, 72)
    c.fill_ellipse(x, base - 5, 14, 6, white)
    c.fill_ellipse(x, base - 5, 11, 4, gold)
    c.fill_ellipse(x, base - 5, 8, 3, green)
    c.fill_rect(x - 8, base - 5, x + 8, base - 3, green)
    # continuous blue ribbon roof around the rim
    c.line(x - 12, base - 10, x + 12, base - 10, blue)
    c.line(x - 10, base - 12, x + 10, base - 12, blue)
    for px in range(x - 9, x + 10, 6):
        c.line(px, base - 10, px, base - 7, white)

LANDMARKS = [
    ("maputo-cathedral", draw_maputo_cathedral, 20),
    ("fortress-of-maputo", draw_maputo_fortress, 56),
    ("maputo-central-mosque", draw_maputo_mosque, 94),
    ("natural-history-museum-maputo", draw_natural_history_maputo, 130),
    ("estadio-do-zimpeto", draw_zimpeto, 162),
]
