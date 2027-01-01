"""Bespoke landmark portraits for Chicago — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "chicago"


def draw_willis_tower(c, x, base):
    """Willis Tower: the bundled tube — nine square black tubes rising to
    staggered heights, bronze glass banding, twin antennas over the two
    tallest tubes."""
    black = rgb(52, 56, 62)
    dark = rgb(36, 40, 46)
    bronze = rgb(120, 96, 72)
    height = 46
    top = base - height
    # bundled tubes — center tallest, shoulders stepping down
    tubes = [(-6, 34), (-3, 40), (0, 46), (3, 38), (6, 30)]
    for dx, h in tubes:
        c.fill_rect(x + dx - 1, base - h, x + dx + 1, base, black)
        # bronze glass horizontal banding
        for wy in range(base - 4, base - h + 2, -5):
            c.line(x + dx - 1, wy, x + dx + 1, wy, bronze)
        c.line(x + dx - 1, base - h, x + dx + 1, base - h, dark)
    # twin antennas
    c.line(x, top, x, top - 4, INK)
    c.line(x - 3, base - 40, x - 3, base - 43, INK)


def draw_hancock_center(c, x, base):
    """John Hancock Center: the tapered black obelisk — walls narrowing as
    they rise, giant X-braces crossing the facade, twin masts."""
    black = rgb(56, 58, 64)
    dark = rgb(40, 42, 48)
    brace = rgb(150, 154, 160)
    height = 42
    top = base - height
    # tapered shaft
    for i in range(height - 4):
        y = base - i
        half = 6 - i // 8
        c.line(x - half, y, x + half, y, black)
    # the X-bracing — the facade's structural signature
    c.line(x - 6, base, x + 4, top + 6, brace)
    c.line(x + 6, base, x - 4, top + 6, brace)
    c.line(x - 5, base - 12, x + 3, base - 30, brace)
    c.line(x + 5, base - 12, x - 3, base - 30, brace)
    # floor banding
    for wy in range(base - 3, top + 5, -6):
        half = 6 - (base - wy) // 8
        c.line(x - half, wy, x + half, wy, dark)
    # twin masts
    c.line(x - 2, top + 4, x - 2, top, INK)
    c.line(x + 2, top + 4, x + 2, top, INK)
    c.set(x - 2, top - 1, rgb(226, 96, 96))
    c.set(x + 2, top - 1, rgb(226, 96, 96))


def draw_chicago_water_tower(c, x, base):
    """Chicago Water Tower: the little limestone castle that survived the
    fire — crenellated octagonal shaft, small corner tourelles, steep
    central spire."""
    stone = rgb(214, 204, 178)
    dark = rgb(174, 164, 140)
    slate = rgb(96, 100, 108)
    # octagonal shaft — battlemented top
    c.fill_rect(x - 3, base - 18, x + 3, base, stone)
    c.line(x - 3, base - 18, x - 3, base, dark)
    c.line(x + 3, base - 18, x + 3, base, dark)
    # crenellation
    for bx in range(x - 3, x + 4):
        if bx % 2 == 0:
            c.set(bx, base - 19, stone)
    # gothic window slits
    c.fill_rect(x - 1, base - 10, x + 1, base - 7, rgb(62, 58, 52))
    c.set(x, base - 14, INK)
    # steep central spire with small tourelle caps
    c.fill_rect(x - 2, base - 22, x + 2, base - 18, stone)
    c.fill_poly([(x - 2, base - 22), (x, base - 30), (x + 2, base - 22)], slate)
    c.set(x, base - 31, INK)
    # corner tourelles
    for tx in (x - 4, x + 4):
        c.line(tx, base, tx, base - 16, stone)
        c.fill_poly([(tx - 1, base - 16), (tx, base - 21), (tx + 1, base - 16)], slate)


def draw_msi_chicago(c, x, base):
    """Museum of Science and Industry: the Beaux-Arts palace of the 1893
    fair — long columned wings, the great central domed rotunda with its
    sculptured pediment."""
    stone = rgb(224, 216, 198)
    dark = rgb(184, 176, 158)
    copper = rgb(100, 146, 124)
    width = 32
    x0 = x - width // 2
    # long wings with column screens
    c.fill_rect(x0, base - 6, x0 + width, base, stone)
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.line(wx, base - 5, wx, base - 1, dark)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # central rotunda — pedimented portico + the big dome
    c.fill_rect(x - 5, base - 8, x + 5, base - 6, stone)
    c.fill_poly([(x - 5, base - 8), (x, base - 11), (x + 5, base - 8)], stone)
    c.fill_rect(x - 3, base - 12, x + 3, base - 8, stone)
    c.fill_ellipse(x, base - 12, 4, 3, copper)
    c.line(x - 3, base - 13, x + 3, base - 13, rgb(78, 118, 98))
    c.line(x, base - 15, x, base - 17, GOLD)


def draw_dusable_bridge(c, x, base):
    """DuSable Bridge: the Michigan Avenue bascule bridge — four Beaux-Arts
    bridgehouse towers at the corners, the double leaf deck between."""
    stone = rgb(210, 198, 172)
    dark = rgb(170, 158, 134)
    slate = rgb(100, 104, 112)
    # deck
    c.fill_rect(x - 17, base - 2, x + 17, base, rgb(82, 86, 94))
    # four bridgehouses — two pairs flanking the leaf
    for tx in (x - 13, x - 9, x + 9, x + 13):
        c.fill_rect(tx - 1, base - 9, tx + 1, base - 2, stone)
        # mansard-ish cap
        c.fill_poly([(tx - 2, base - 9), (tx, base - 12), (tx + 2, base - 9)], slate)
        c.set(tx, base - 5, INK)
    # bascule leaf hints — raised truss lines mid-span
    c.line(x - 6, base - 2, x - 2, base - 6, dark)
    c.line(x + 6, base - 2, x + 2, base - 6, dark)
    # railings
    c.line(x - 17, base - 3, x + 17, base - 3, stone)


LANDMARKS = [
    ("willis-tower", draw_willis_tower, 20),
    ("john-hancock-center-tower", draw_hancock_center, 56),
    ("chicago-water-tower", draw_chicago_water_tower, 94),
    ("museum-of-science-and-industry", draw_msi_chicago, 130),
    ("dusable-bridge", draw_dusable_bridge, 162),
]
