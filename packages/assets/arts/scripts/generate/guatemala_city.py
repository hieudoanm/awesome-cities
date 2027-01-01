"""Bespoke landmark portraits for Guatemala City — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, rgb, paint_dome


CITY_ID = "guatemala-city"


def draw_palacio_nacional_gt(c, x, base):
    """Palacio Nacional de la Cultura: the green-tinted concrete palace —
    long arcaded facade, corner pavilions, the central tower pediment."""
    green = rgb(140, 158, 138)
    dark = rgb(104, 122, 102)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, green)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # arcade rhythm — two tiers of arches
    for ax in range(x0 + 2, x0 + width - 3, 4):
        c.fill_rect(ax, base - 4, ax + 1, base, INK)
        c.set(ax, base - 6, dark)
    # corner pavilions stepping up
    for px in (x0, x0 + width - 3):
        c.fill_rect(px, base - 9, px + 3, base - 7, green)
        c.line(px + 2, base - 9, px + 2, base - 7, dark)
    # central pediment tower
    c.fill_rect(x - 3, base - 11, x + 3, base - 7, green)
    for i in range(3):
        span = 3 - i
        y = base - 12 - i
        c.line(x - span, y, x + span, y, dark)

def draw_catedral_guatemala(c, x, base):
    """Catedral Metropolitana de Guatemala: massive earthquake-proof baroque —
    heavy twin towers, deep niches, blue-domed rear cupolas."""
    stone = rgb(210, 196, 168)
    dark = rgb(164, 150, 124)
    width = 22
    x0 = x - width // 2
    # nave mass
    c.fill_rect(x0 + 4, base - 9, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 9, x0 + width - 4, base, dark)
    # deep central niche + pediment
    c.fill_rect(x - 2, base - 7, x + 2, base, dark)
    c.fill_rect(x - 1, base - 6, x + 1, base, INK)
    for i in range(3):
        span = 4 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, stone)
    # heavy twin towers — squat, thick, quake-resistant
    for tx in (x0, x0 + width - 6):
        c.fill_rect(tx, base - 15, tx + 6, base, stone)
        c.line(tx + 5, base - 15, tx + 5, base, dark)
        c.fill_rect(tx + 1, base - 13, tx + 4, base - 10, INK)
        # belfry cap with small cupola
        c.fill_rect(tx + 1, base - 17, tx + 4, base - 15, stone)
        paint_dome(c, tx + 2, base - 17, 2, rgb(96, 148, 190), rgb(66, 110, 152))

def draw_torre_reformador(c, x, base):
    """Torre del Reformador: Guatemala's little Eiffel — green steel lattice
    pylon with splayed legs, belted mid-deck and a beacon top."""
    steel = rgb(86, 132, 102)
    dark = rgb(58, 96, 72)
    height = 22
    top = base - height
    # splayed lattice legs converging
    for i in range(8):
        y = base - i
        spread = 6 - int(i * 0.7)
        c.set(x - spread, y, steel)
        c.set(x + spread, y, steel)
    # leg cross-bracing
    c.line(x - 5, base - 1, x + 5, base - 6, dark)
    c.line(x + 5, base - 1, x - 5, base - 6, dark)
    # mid belt deck
    c.fill_rect(x - 4, base - 9, x + 4, base - 8, steel)
    c.line(x - 4, base - 8, x + 4, base - 8, dark)
    # tapering lattice shaft
    for i in range(10, height - 3):
        y = base - i
        half = max(1, 3 - (i - 10) // 4)
        c.line(x - half, y, x + half, y, steel)
        if i % 2 == 0:
            c.line(x - half, y, x + half, y - 1, dark)
    # crown + beacon
    c.fill_rect(x - 2, base - height + 3, x + 2, base - height + 4, steel)
    c.line(x, top, x, top - 2, INK)
    c.set(x, top - 3, rgb(226, 96, 96))

def draw_mapa_en_relieve(c, x, base):
    """Mapa en Relieve: the giant relief map's viewing structure — tall open
    steel-frame pylons linked by a narrow viewing walkway."""
    steel = rgb(120, 128, 136)
    dark = rgb(88, 96, 104)
    width = 26
    x0 = x - width // 2
    # two open frame towers
    for tx in (x0 + 2, x0 + width - 5):
        c.fill_rect(tx, base - 14, tx + 1, base, steel)
        c.fill_rect(tx + 2, base - 14, tx + 3, base, steel)
        # zigzag cross ties
        for wy in range(base - 12, base, 4):
            c.line(tx, wy, tx + 3, wy + 2, dark)
            c.line(tx + 3, wy, tx, wy + 2, dark)
    # viewing walkway linking the towers
    c.fill_rect(x0, base - 8, x0 + width, base - 7, steel)
    c.line(x0, base - 8, x0 + width, base - 8, dark)
    # railing
    for rx in range(x0, x0 + width + 1, 3):
        c.set(rx, base - 9, dark)

def draw_teatro_nacional_gt(c, x, base):
    """Teatro Nacional Miguel Ángel Asturias: the blue concrete fortress of
    culture — angular modernist mass with the folded prow roofline."""
    blue = rgb(96, 128, 164)
    dark = rgb(68, 96, 130)
    width = 24
    x0 = x - width // 2
    # angular mass — stepped prow form rising to the right
    c.fill_rect(x0, base - 5, x0 + width, base, blue)
    c.fill_rect(x0 + 6, base - 9, x0 + width - 2, base - 5, blue)
    c.fill_rect(x0 + width - 6, base - 9, x0 + width - 2, base - 5, dark)
    # folded prow crown — the slanted cut
    c.line(x0 + 4, base - 9, x0 + 14, base - 12, blue)
    c.line(x0 + 14, base - 12, x0 + width - 2, base - 9, blue)
    c.line(x0 + 14, base - 12, x0 + width - 2, base - 9, dark)
    # slit windows in vertical rhythm
    for wx in range(x0 + 2, x0 + width - 4, 5):
        c.line(wx, base - 4, wx, base - 1, INK)
    # entry recess
    c.fill_rect(x - 2, base - 3, x + 2, base, INK)

LANDMARKS = [
    ("palacio-nacional-de-la-cultura", draw_palacio_nacional_gt, 20),
    ("catedral-metropolitana-de-guatemala", draw_catedral_guatemala, 56),
    ("torre-del-reformador", draw_torre_reformador, 92),
    ("mapa-en-relieve", draw_mapa_en_relieve, 128),
    ("teatro-nacional-miguel-angel-asturias", draw_teatro_nacional_gt, 160),
]
