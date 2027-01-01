"""Bespoke landmark portraits for Istanbul — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb


CITY_ID = "istanbul"


def draw_hagia_sophia(c, x, base):
    """Hagia Sophia: the Byzantine apex — the colossal shallow central dome
    on its arched drum ringed by forty windows, cascades of half-domes and
    buttresses falling away to either side, Ottoman minarets at the
    corners."""
    stone = rgb(206, 178, 148)
    dark = rgb(166, 140, 112)
    lead = rgb(118, 122, 128)
    ld = rgb(90, 94, 100)
    # massive stepped body
    c.fill_rect(x - 12, base - 8, x + 12, base, stone)
    c.fill_rect(x - 9, base - 12, x + 9, base - 8, stone)
    # buttress piers
    for bx in (x - 11, x + 9):
        c.fill_rect(bx, base - 10, bx + 2, base, dark)
    # half-domes cascading east and west
    c.fill_ellipse(x - 8, base - 12, 4, 3, lead)
    c.fill_ellipse(x + 8, base - 12, 4, 3, lead)
    # the great central dome — shallow, ringed by the cornice
    c.fill_rect(x - 5, base - 15, x + 5, base - 12, stone)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - 14, wx, base - 13, INK)
    c.fill_ellipse(x, base - 15, 6, 4, lead)
    c.line(x - 4, base - 16, x + 4, base - 16, ld)
    # finial
    c.line(x, base - 19, x, base - 21, GOLD)
    # four Ottoman minarets — pencil slim, balconied
    for tx in (x - 15, x - 13, x + 13, x + 15):
        if tx in (x - 13, x + 15):
            continue  # asymmetric — two pairs flank at different offsets
        c.line(tx, base, tx, base - 20, stone)
        c.line(tx - 1, base - 12, tx + 1, base - 12, dark)
        c.line(tx - 1, base - 16, tx + 1, base - 16, dark)
        c.fill_poly([(tx - 1, base - 20), (tx, base - 24), (tx + 1, base - 20)], ld)
        c.set(tx, base - 25, GOLD)

def draw_blue_mosque(c, x, base):
    """Blue Mosque (Sultan Ahmed): the cascade — domes stacking in perfect
    pyramidal order up to the great central dome, six slender minarets,
    the only mosque in Türkiye so endowed."""
    stone = rgb(212, 200, 176)
    dark = rgb(172, 160, 138)
    lead = rgb(112, 118, 126)
    ld = rgb(86, 92, 100)
    # prayer hall mass
    c.fill_rect(x - 11, base - 8, x + 11, base, stone)
    for wx in (x - 7, x - 3, x + 1, x + 5):
        c.line(wx, base - 2, wx, base - 5, INK)
    # cascade of semi-domes — the pyramidal composition
    c.fill_ellipse(x - 8, base - 8, 4, 3, lead)
    c.fill_ellipse(x + 8, base - 8, 4, 3, lead)
    c.fill_rect(x - 8, base - 11, x + 8, base - 8, stone)
    c.fill_ellipse(x - 5, base - 11, 3, 3, lead)
    c.fill_ellipse(x + 5, base - 11, 3, 3, lead)
    # the great dome
    c.fill_rect(x - 4, base - 14, x + 4, base - 11, stone)
    c.fill_ellipse(x, base - 14, 5, 4, lead)
    c.line(x - 4, base - 15, x + 4, base - 15, ld)
    c.line(x, base - 18, x, base - 20, GOLD)
    # six minarets — the defining count
    for tx in (x - 15, x - 13, x + 13, x + 15):
        c.line(tx, base, tx, base - 18, stone)
        c.line(tx - 1, base - 13, tx + 1, base - 13, dark)
        c.fill_poly([(tx - 1, base - 18), (tx, base - 22), (tx + 1, base - 18)], ld)
    for tx in (x - 12, x + 12):
        c.line(tx, base - 8, tx, base - 15, stone)
        c.fill_poly([(tx - 1, base - 15), (tx, base - 18), (tx + 1, base - 15)], ld)

def draw_galata_tower(c, x, base):
    """Galata Tower: the medieval Genoese stone cylinder — thick tapering
    shaft, corbelled gallery ring near the top, tall conical witch-hat
    cap."""
    stone = rgb(198, 180, 152)
    dark = rgb(158, 142, 116)
    cone = rgb(96, 88, 82)
    height = 40
    top = base - height
    # tapering cylindrical shaft
    for i in range(28):
        y = base - i
        half = 4 - i // 10
        c.line(x - half, y, x + half, y, stone)
        if i % 5 == 0:
            c.set(x - half, y, dark)
    # small windows up the shaft
    for wy in (base - 6, base - 13, base - 20):
        c.fill_rect(x - 1, wy, x + 1, wy + 1, INK)
    # corbelled gallery — the flared ring
    c.fill_rect(x - 5, base - 31, x + 5, base - 28, stone)
    c.line(x - 5, base - 28, x + 5, base - 28, dark)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - 30, wx, base - 29, INK)
    # the witch-hat cone
    c.fill_poly([(x - 5, base - 31), (x, top), (x + 5, base - 31)], cone)
    c.line(x - 5, base - 31, x, top, rgb(76, 70, 66))
    c.line(x, top, x, top - 2, dark)

def draw_topkapi(c, x, base):
    """Topkapi Palace — the Tower of Justice rising over the imperial
    kitchens: the tall chimneys row and the distinctive tower with its
    wide-eaved cap, the palace's silhouette anchor."""
    stone = rgb(210, 198, 172)
    dark = rgb(170, 158, 134)
    lead = rgb(108, 114, 122)
    # kitchen row — the famous line of tall chimneys
    c.fill_rect(x - 12, base - 6, x + 4, base, stone)
    for cx in range(x - 11, x + 3, 3):
        c.fill_rect(cx, base - 11, cx + 1, base - 6, stone)
        c.set(cx, base - 12, stone)
    # small lead domes between chimneys
    for dx in range(x - 9, x + 4, 4):
        c.fill_ellipse(dx, base - 6, 2, 1, lead)
    # Tower of Justice — slender, taller than everything, wide-eaved cap
    tx = x + 9
    c.fill_rect(tx - 2, base - 20, tx + 2, base, stone)
    c.fill_rect(tx - 1, base - 13, tx + 1, base - 11, INK)
    # the cap — broad eaves then the pointed roof
    c.fill_rect(tx - 4, base - 23, tx + 4, base - 20, stone)
    c.line(tx - 4, base - 20, tx + 4, base - 20, dark)
    c.fill_poly([(tx - 4, base - 23), (tx, base - 29), (tx + 4, base - 23)], lead)
    c.line(tx, base - 29, tx, base - 31, GOLD)

def draw_maidens_tower(c, x, base):
    """Maiden's Tower (Kiz Kulesi): the tiny islet tower in the Bosphorus —
    white lighthouse-like tower with a gallery and conical cap, on the
    low fortified platform ring."""
    white = rgb(232, 230, 224)
    dark = rgb(186, 184, 178)
    stone = rgb(150, 148, 142)
    # islet platform ring
    c.fill_ellipse(x, base - 1, 10, 2, stone)
    c.fill_rect(x - 9, base - 3, x + 9, base - 1, stone)
    c.fill_poly([(x - 9, base - 3), (x - 5, base - 5), (x + 5, base - 5), (x + 9, base - 3)], stone)
    # the white tower
    c.fill_rect(x - 2, base - 15, x + 2, base - 5, white)
    c.line(x - 2, base - 15, x - 2, base - 5, dark)
    c.line(x + 2, base - 15, x + 2, base - 5, dark)
    c.set(x, base - 8, INK)
    c.set(x, base - 11, INK)
    # gallery + conical cap
    c.fill_rect(x - 3, base - 17, x + 3, base - 15, white)
    c.line(x - 3, base - 15, x + 3, base - 15, dark)
    c.fill_poly([(x - 3, base - 17), (x, base - 22), (x + 3, base - 17)], rgb(110, 104, 98))
    c.line(x, base - 22, x, base - 24, dark)

LANDMARKS = [
    ("hagia-sophia", draw_hagia_sophia, 20),
    ("blue-mosque", draw_blue_mosque, 56),
    ("galata-tower", draw_galata_tower, 94),
    ("topkapi-palace", draw_topkapi, 130),
    ("maiden-s-tower", draw_maidens_tower, 162),
]
