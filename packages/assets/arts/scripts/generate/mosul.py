"""Bespoke landmark portraits for Mosul — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "mosul"


def draw_nuri_ruins(c, x, base):
    """Al-Nuri Mosque — the leaning al-hadba minaret, shown in ruin:
    the leaning shaft that bent over mosul for eight centuries, beside
    the shattered dome — mourned, reconstructed, mourned again."""
    stone = rgb(208, 190, 158)
    dark = rgb(166, 148, 118)
    brick = rgb(172, 96, 62)
    # the shattered dome — broken half-crown
    c.fill_rect(x - 5, base - 4, x - 1, base, stone)
    c.fill_poly([(x - 4, base - 4), (x - 3, base - 6), (x - 1, base - 5)], stone)
    c.set(x - 4, base - 5, INK)
    c.line(x - 5, base - 4, x - 1, base - 4, dark)
    # rubble courses at the base
    c.set(x - 6, base, stone)
    c.set(x - 2, base, dark)
    c.set(x, base - 1, stone)
    # the leaning al-hadba minaret — tilted brick shaft, its famous lean
    # stacked offset courses leaning right as they rise
    for level in range(7):
        ly = base - 2 - level * 2
        off = level // 2
        c.fill_rect(x + 2 + off, ly, x + 4 + off, ly + 1, brick)
    c.line(x + 2, base - 2, x + 2, base, dark)
    # surviving cap — tilted
    c.fill_poly([(x + 5, base - 15), (x + 7, base - 17), (x + 8, base - 15)], stone)


def draw_old_mosul_bridge(c, x, base):
    """Old Mosul Bridge: the iron bridge over the tigris — trussed steel
    spans on stone piers, the city's river crossing since 1932."""
    steel = rgb(150, 156, 164)
    dark = rgb(112, 118, 126)
    stone = rgb(190, 176, 150)
    water = rgb(96, 132, 164)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0, base - 1, x0 + width, base, water)
    # stone piers
    for px in range(x0 + 3, x0 + width - 2, 7):
        c.fill_rect(px, base - 3, px + 1, base - 1, stone)
    # deck
    c.fill_rect(x0, base - 4, x0 + width, base - 3, steel)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    # the truss — X-braced bays above the deck
    for bx in range(x0, x0 + width - 4, 4):
        c.line(bx, base - 4, bx + 4, base - 7, dark)
        c.line(bx, base - 7, bx + 4, base - 4, dark)
        c.line(bx, base - 7, bx, base - 4, dark)
    c.line(x0 + width - 1, base - 7, x0 + width - 1, base - 4, dark)
    c.line(x0, base - 7, x0 + width, base - 7, dark)


def draw_nineveh_gate(c, x, base):
    """Nineveh Walls Gate — Nergal Gate: the reconstructed assyrian
    portal — massive mudbrick mass, the great arch, flanked by the
    winged-bull watch of the ancient ramparts."""
    mudbrick = rgb(188, 152, 104)
    dark = rgb(150, 118, 76)
    # massive mudbrick masses flanking the arch
    c.fill_rect(x - 6, base - 8, x - 2, base, mudbrick)
    c.fill_rect(x + 2, base - 8, x + 6, base, mudbrick)
    c.line(x - 6, base - 8, x - 2, base - 8, dark)
    c.line(x + 2, base - 8, x + 6, base - 8, dark)
    # brick courses — the mudbrick coursing
    for ly in (base - 3, base - 5, base - 7):
        c.line(x - 6, ly, x - 2, ly, dark)
        c.line(x + 2, ly, x + 6, ly, dark)
    # the arch bridging over
    c.fill_poly([(x - 2, base - 6), (x, base - 8), (x + 2, base - 6)], mudbrick)
    # the arch void
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.set(x, base - 6, INK)
    # stepped crenellation
    for cx in (x - 5, x - 3, x + 3, x + 5):
        c.set(cx, base - 9, mudbrick)


def draw_mosul_museum(c, x, base):
    """Mosul Cultural Museum: Mohamed Makiya's monolithic Nineveh-stone
    modernism — tall arched portal, slit windows, Assyrian mass."""
    stone = rgb(210, 190, 154)
    dark = rgb(158, 138, 104)
    width = 17
    x0 = x - width // 2
    # monolithic stone block with stepped top terrace
    c.fill_rect(x0, base - 6, x0 + width, base, stone)
    c.fill_rect(x0 + 2, base - 8, x0 + width - 3, base - 6, stone)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # tall Assyrian-arched entrance recessed in shadow
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.fill_rect(x - 1, base - 6, x + 1, base - 5, INK)
    # narrow horizontal clerestory slits
    for wx in (x0 + 2, x0 + width - 5):
        c.fill_rect(wx, base - 7, wx + 2, base - 7, INK)
    c.line(x0 + 2, base - 8, x0 + width - 3, base - 8, dark)


def draw_mosul_stadium(c, x, base):
    """Mosul Stadium: the big Nineveh athletics bowl — open concrete
    terraces, a partial upper deck, and angular light pylons."""
    concrete = rgb(204, 198, 184)
    dark = rgb(148, 142, 130)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 3, base - 4, x0 + width - 3, base - 4, rgb(170, 164, 150))
    # partial second tier rising only along the main side
    c.fill_rect(x - 9, base - 8, x + 8, base - 5, concrete)
    c.line(x - 9, base - 8, x + 8, base - 8, dark)
    # two raked pylons with crossbar lamp heads
    for fx, lean in ((x0 + 1, -1), (x0 + width - 1, 1)):
        c.line(fx, base, fx + lean, base - 12, dark)
        c.line(fx + lean - 1, base - 12, fx + lean + 1, base - 12, rgb(232, 230, 220))


LANDMARKS = [
    ("al-nuri-mosque-ruins", draw_nuri_ruins, 20),
    ("old-mosul-bridge", draw_old_mosul_bridge, 56),
    ("nineveh-walls-gate", draw_nineveh_gate, 94),
    ("mosul-museum", draw_mosul_museum, 130),
    ("mosul-stadium", draw_mosul_stadium, 162),
]
