"""Bespoke landmark portraits for Riyadh — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb, paint_dome


CITY_ID = "riyadh"


def draw_kingdom_centre_riyadh(c, x, base):
    """Kingdom Centre: the megatall bottle-opener — a tapering blue glass
    shaft whose upper third splits into two curved wings around a tall
    inverted-arch void, closed by the skybridge crown."""
    glass = rgb(104, 154, 188)
    dark = rgb(62, 104, 140)
    light = rgb(166, 205, 224)
    # solid tapering lower shaft
    for i in range(28):
        y = base - i
        half = max(4, 7 - i // 7)
        c.line(x - half, y, x + half, y, glass)
        c.set(x - half, y, dark)
        c.set(x + half, y, dark)
        if i % 6 == 2:
            c.line(x - half + 1, y, x + half - 1, y, light)
    # the split crown: wings curve apart around the great catenary opening,
    # narrow at its lower point and widening as it rises
    for i in range(28, 42):
        y = base - i
        outer = max(3, 6 - (i - 28) // 5)
        inner = min(4, max(0, (i - 29) // 3))
        for sgn in (-1, 1):
            xa = x + sgn * outer
            xb = x + sgn * (inner + 1)
            if sgn < 0:
                c.line(xa, y, xb, y, glass)
                c.set(xa, y, dark)
                c.set(xb, y, light)
            else:
                c.line(xb, y, xa, y, glass)
                c.set(xa, y, dark)
                c.set(xb, y, light)
    # skybridge and crown cap locking the wings together
    c.line(x - 3, base - 38, x + 3, base - 38, rgb(210, 226, 236))
    c.fill_rect(x - 4, base - 44, x + 4, base - 42, glass)
    c.line(x - 4, base - 44, x + 4, base - 44, dark)
    c.fill_rect(x - 2, base - 47, x + 2, base - 45, glass)
    c.line(x, base - 47, x, base - 49, dark)

def draw_masmak_fortress(c, x, base):
    """Masmak Fortress: Riyadh's clay-and-mudbrick stronghold — squat
    tapered corner towers, heavy crenellated ochre walls, and the small
    dark palmwood gate at the center."""
    adobe = rgb(194, 146, 88)
    dark = rgb(148, 104, 58)
    light = rgb(220, 174, 112)
    gate = rgb(68, 48, 34)
    # corner towers first, slightly tapered and taller than the curtain wall
    for tx in (x - 12, x + 12):
        c.fill_rect(tx - 2, base - 14, tx + 2, base, adobe)
        c.fill_rect(tx - 1, base - 16, tx + 1, base - 15, adobe)
        c.line(tx - 2, base - 14, tx - 2, base, dark)
        c.set(tx + 2, base - 6, dark)
        c.set(tx, base - 11, INK)
    # broad curtain wall
    c.fill_rect(x - 11, base - 11, x + 11, base, adobe)
    c.line(x - 11, base - 11, x + 11, base - 11, light)
    c.line(x + 11, base - 11, x + 11, base, dark)
    # crenellated parapet, uneven like the mudbrick original
    for cx in range(x - 10, x + 11, 3):
        c.fill_rect(cx, base - 13, cx + 1, base - 12, adobe)
    # tiny high windows and vertical plaster seams
    for wx in (x - 7, x - 4, x + 4, x + 7):
        c.set(wx, base - 8, INK)
    c.line(x - 8, base - 5, x - 8, base - 2, dark)
    c.line(x + 8, base - 5, x + 8, base - 2, dark)
    # recessed central gate with a shallow pointed head
    c.fill_rect(x - 2, base - 5, x + 2, base, gate)
    c.set(x - 1, base - 6, gate)
    c.set(x + 1, base - 6, gate)
    c.set(x, base - 7, gate)
    c.line(x, base - 5, x, base, light)
    for sy in (base - 4, base - 2):
        c.set(x - 1, sy, GOLD)
        c.set(x + 1, sy, GOLD)

def draw_al_rajhi_mosque(c, x, base):
    """Al Rajhi Grand Mosque: a monumental sandstone prayer hall crowned by
    the broad central dome, with a deep iwan portal and twin pencil
    minarets framing the composition."""
    stone = rgb(218, 190, 146)
    dark = rgb(174, 146, 104)
    dome = rgb(94, 142, 146)
    dd = rgb(66, 108, 114)
    # broad hall and arcaded side wings
    c.fill_rect(x - 13, base - 7, x + 13, base, stone)
    c.line(x - 13, base - 7, x + 13, base - 7, dark)
    for wx in (x - 10, x - 7, x + 7, x + 10):
        c.fill_rect(wx - 1, base - 4, wx, base, INK)
        c.set(wx - 1, base - 5, stone)
    # central iwan rising from the facade
    c.fill_rect(x - 4, base - 12, x + 4, base, stone)
    c.line(x - 4, base - 12, x + 4, base - 12, dark)
    c.fill_rect(x - 2, base - 8, x + 2, base, rgb(54, 58, 62))
    c.set(x - 1, base - 9, rgb(54, 58, 62))
    c.set(x + 1, base - 9, rgb(54, 58, 62))
    # drum and broad central dome
    c.fill_rect(x - 4, base - 14, x + 4, base - 12, stone)
    paint_dome(c, x, base - 14, 5, dome, dd)
    c.line(x, base - 20, x, base - 22, GOLD)
    # twin slim minarets with balconies and sharp caps
    for tx in (x - 15, x + 15):
        c.fill_rect(tx - 1, base - 21, tx + 1, base, stone)
        c.line(tx + 1, base - 21, tx + 1, base, dark)
        c.line(tx - 2, base - 12, tx + 2, base - 12, dark)
        c.line(tx - 2, base - 17, tx + 2, base - 17, dark)
        c.fill_poly([(tx - 1, base - 21), (tx, base - 26), (tx + 1, base - 21)], dd)
        c.set(tx, base - 27, GOLD)

def draw_king_fahd_stadium(c, x, base):
    """King Fahd International Stadium: the desert-tent bowl — a round
    concrete ring beneath the white scalloped membrane roof pulled up by a
    crown of cable masts."""
    concrete = rgb(172, 168, 154)
    dark = rgb(126, 122, 112)
    membrane = rgb(238, 238, 230)
    cable = rgb(104, 108, 112)
    # circular lower bowl
    c.fill_rect(x - 14, base - 5, x + 14, base, concrete)
    c.fill_rect(x - 12, base - 7, x + 12, base - 5, rgb(92, 98, 106))
    c.line(x - 14, base - 3, x + 14, base - 3, dark)
    c.line(x - 14, base, x + 14, base, dark)
    # scalloped membrane rim — repeated tent peaks around the bowl
    for px in range(x - 13, x + 14, 4):
        c.fill_poly(
            [(px - 1, base - 8), (px + 1, base - 11), (px + 3, base - 8)],
            membrane,
        )
    c.line(x - 14, base - 8, x + 14, base - 8, membrane)
    # radial ribs in the fabric
    for px in range(x - 12, x + 13, 4):
        c.line(px, base - 8, px + 1, base - 10, dark)
    # perimeter masts and the cable net that makes the roof read as a tent
    for mx in (x - 13, x - 7, x + 7, x + 13):
        topy = base - 16 if abs(mx - x) > 10 else base - 14
        c.line(mx, base - 5, mx, topy, cable)
        c.line(mx, topy, x + (mx - x) // 2, base - 9, cable)

def draw_al_faisaliah_tower(c, x, base):
    """Al Faisaliah Tower: Riyadh's glass pyramid — a sharply tapering
    faceted shaft carrying the great golden globe just beneath its pointed
    apex."""
    glass = rgb(112, 164, 196)
    dark = rgb(66, 110, 142)
    light = rgb(178, 216, 232)
    gold = rgb(232, 178, 54)
    gd = rgb(184, 132, 34)
    # tapering triangular shaft with bright center spine
    for i in range(36):
        y = base - i
        half = max(1, 7 - i // 5)
        c.line(x - half, y, x + half, y, glass)
        c.set(x - half, y, dark)
        c.set(x + half, y, dark)
        c.set(x, y, light)
        if i % 6 == 0:
            c.line(x - half + 1, y, x + half - 1, y, dark)
    # diagonal facet lines converging toward the apex
    for sy in range(base - 4, base - 31, -6):
        half = max(1, 7 - (base - sy) // 5)
        c.line(x - half + 1, sy, x, sy - 4, dark)
        c.line(x + half - 1, sy, x, sy - 4, dark)
    # the signature golden ball set high in the frame
    c.fill_circle(x, base - 30, 3, gold)
    c.line(x + 1, base - 32, x + 2, base - 28, gd)
    c.set(x - 1, base - 32, rgb(250, 216, 110))
    # needle apex rising out of the globe
    c.line(x, base - 33, x, base - 42, dark)
    c.set(x, base - 43, GOLD)

LANDMARKS = [
    ("kingdom-centre-tower", draw_kingdom_centre_riyadh, 20),
    ("masmak-fortress", draw_masmak_fortress, 56),
    ("al-rajhi-grand-mosque", draw_al_rajhi_mosque, 94),
    ("king-fahd-stadium", draw_king_fahd_stadium, 130),
    ("al-faisaliah-tower", draw_al_faisaliah_tower, 162),
]
