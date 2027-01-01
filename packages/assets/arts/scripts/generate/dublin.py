"""Bespoke landmark portraits for Dublin — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, INK, rgb


CITY_ID = "dublin"


def draw_spire_of_dublin(c, x, base):
    """Spire of Dublin: the soaring stainless-steel needle — extremely slender,
    gently tapered, catching a bright vertical highlight above a small stone
    plinth on O'Connell Street."""
    steel = rgb(188, 202, 206)
    light = rgb(236, 244, 244)
    dark = rgb(106, 126, 132)
    # low stepped granite base
    c.fill_rect(x - 4, base - 1, x + 4, base, rgb(118, 112, 104))
    c.fill_rect(x - 3, base - 3, x + 3, base - 1, rgb(150, 144, 134))
    # needle body: width narrows as it climbs
    for i in range(45):
        y = base - 3 - i
        half = 2 if i < 10 else (1 if i < 31 else 0)
        c.fill_rect(x - half, y, x + half, y, steel)
        c.line(x, y, x, y, light)
        if half:
            c.set(x - half, y, dark)
    c.set(x, base - 49, light)


def draw_dublin_castle(c, x, base):
    """Dublin Castle: the castle's unmistakable mix — a round medieval Record
    Tower beside a long regular Georgian facade, crenellations and rows of
    sash windows joining fortress and palace."""
    stone = rgb(164, 142, 110)
    pale = rgb(204, 188, 154)
    dark = rgb(106, 88, 66)
    roof = rgb(82, 88, 92)
    # round record tower at left, broad and crenellated
    c.fill_ellipse(x - 12, base - 13, 7, 12, stone)
    c.fill_rect(x - 18, base - 13, x - 6, base, stone)
    c.line(x - 16, base - 22, x - 16, base, dark)
    c.line(x - 8, base - 22, x - 8, base, dark)
    for bx in range(x - 17, x - 6, 3):
        c.fill_rect(bx, base - 26, bx + 1, base - 23, stone)
    c.fill_circle(x - 12, base - 17, 1, INK)
    # attached georgian facade to the right
    c.fill_rect(x - 5, base - 15, x + 16, base, pale)
    c.fill_poly([(x - 5, base - 15), (x + 1, base - 19), (x + 16, base - 19), (x + 16, base - 15)], roof)
    c.line(x - 5, base - 15, x + 16, base - 15, dark)
    # two floors of sash windows
    for wy in (base - 13, base - 7):
        for wx in range(x - 2, x + 15, 4):
            c.fill_rect(wx, wy, wx + 1, wy + 3, INK)
            c.line(wx, wy + 1, wx + 1, wy + 1, rgb(180, 204, 216))
    # central door and small balcony
    c.fill_rect(x + 6, base - 5, x + 8, base, INK)
    c.fill_circle(x + 7, base - 5, 1, INK)
    c.line(x + 4, base - 8, x + 10, base - 8, dark)
    # chimney pots
    for cx in (x, x + 7, x + 13):
        c.fill_rect(cx, base - 22, cx + 1, base - 19, stone)


def draw_st_patricks_cathedral_dublin(c, x, base):
    """St Patrick's Cathedral Dublin: the long Gothic nave with steep roof and
    battlemented west tower, pointed windows marching beneath flying stone
    parapets and a short slender spire."""
    stone = rgb(180, 174, 154)
    dark = rgb(116, 108, 92)
    roof = rgb(76, 90, 98)
    width = 32
    x0 = x - width // 2
    # long nave body and steep roof
    c.fill_rect(x0 + 7, base - 13, x0 + width, base, stone)
    c.fill_poly([(x0 + 6, base - 13), (x0 + 13, base - 19), (x0 + width, base - 13)], roof)
    c.line(x0 + 6, base - 13, x0 + width, base - 13, dark)
    # pointed windows along nave
    for wx in range(x0 + 10, x0 + width - 1, 5):
        c.fill_rect(wx, base - 11, wx + 1, base - 4, INK)
        c.line(wx, base - 11, wx + 1, base - 13, INK)
        c.line(wx + 1, base - 13, wx + 2, base - 11, INK)
    # buttress fins
    for bx in range(x0 + 8, x0 + width, 6):
        c.fill_rect(bx, base - 10, bx, base, dark)
    # massive west tower on the left
    c.fill_rect(x0, base - 25, x0 + 8, base, stone)
    c.line(x0, base - 25, x0, base, dark)
    c.line(x0 + 8, base - 25, x0 + 8, base, dark)
    # tower battlements and corner pinnacles
    for bx in range(x0, x0 + 8, 3):
        c.fill_rect(bx, base - 27, bx + 1, base - 25, stone)
    for px in (x0, x0 + 8):
        c.fill_poly([(px - 1, base - 27), (px, base - 31), (px + 1, base - 27)], stone)
    # short central spire above the tower
    c.fill_poly([(x0 + 2, base - 27), (x0 + 4, base - 36), (x0 + 6, base - 27)], stone)
    c.line(x0 + 4, base - 36, x0 + 4, base - 27, dark)
    # lancet and doorway
    c.fill_rect(x0 + 3, base - 21, x0 + 5, base - 15, INK)
    c.fill_rect(x0 + 3, base - 5, x0 + 5, base, INK)
    c.fill_circle(x0 + 4, base - 5, 2, INK)


def draw_aviva_stadium(c, x, base):
    """Aviva Stadium: the flowing modern bowl — translucent curved tiers, a
    sweeping wave-like roofline and repeated angled steel ribs wrapping the
    arena."""
    glass = rgb(116, 164, 184)
    light = rgb(176, 218, 226)
    steel = rgb(82, 108, 118)
    dark = rgb(42, 66, 76)
    field = rgb(64, 138, 78)
    # low dark footprint and green pitch glimpse
    c.fill_ellipse(x, base - 5, 17, 6, dark)
    c.fill_ellipse(x, base - 5, 12, 3, field)
    # wave roof: two stacked curved bands approximated by stepped ellipses
    c.fill_ellipse(x, base - 11, 17, 9, glass)
    c.fill_ellipse(x + 2, base - 9, 14, 6, light)
    c.fill_ellipse(x, base - 7, 11, 4, dark)
    c.fill_ellipse(x, base - 6, 9, 2, field)
    # diagonal rib cage wrapping the facade
    for rx in range(-15, 17, 4):
        c.line(x + rx, base - 16 + abs(rx) // 5, x + rx + 3, base - 4, steel)
    # lip highlight and open north-end notch
    c.line(x - 14, base - 15, x + 10, base - 15, light)
    c.fill_rect(x + 11, base - 13, x + 16, base - 8, INK)
    c.line(x + 11, base - 13, x + 16, base - 8, steel)


def draw_hapenny_bridge(c, x, base):
    """Ha'penny Bridge: Dublin's white cast-iron pedestrian bridge — a high
    elliptical arch over the Liffey, delicate railings, side arches and a row
    of old-fashioned lamps."""
    iron = rgb(226, 226, 216)
    dark = rgb(132, 136, 128)
    water = rgb(48, 102, 130)
    # river and stone banks
    c.fill_rect(x - 18, base - 2, x + 18, base, water)
    c.line(x - 17, base - 2, x + 17, base - 2, rgb(94, 150, 174))
    c.fill_rect(x - 18, base - 4, x - 15, base, dark)
    c.fill_rect(x + 15, base - 4, x + 18, base, dark)
    # solid white spandrel following the high central arch
    for dx in range(-14, 15):
        y = base - 5 - int((14 * 14 - dx * dx) / 28)
        for yy in range(y, base - 3):
            c.set(x + dx, yy, iron)
    # carve the river through the inner arch, leaving a thick pale rib
    for dx in range(-10, 11):
        y = base - 4 - int((10 * 10 - dx * dx) / 18)
        for yy in range(y, base - 1):
            c.set(x + dx, yy, water)
    c.fill_rect(x - 15, base - 4, x - 11, base - 2, iron)
    c.fill_rect(x + 11, base - 4, x + 15, base - 2, iron)
    # deck and delicate railing
    c.fill_rect(x - 16, base - 11, x + 16, base - 10, iron)
    c.line(x - 16, base - 12, x + 16, base - 12, iron)
    for rx in range(x - 15, x + 16, 2):
        c.line(rx, base - 12, rx, base - 10, dark)
    # three lamps rising from the rail
    for lx in (x - 9, x, x + 9):
        c.line(lx, base - 12, lx, base - 17, iron)
        c.fill_circle(lx, base - 18, 1, GOLD)
        c.set(lx, base - 19, GOLD)


LANDMARKS = [
    ("spire-of-dublin", draw_spire_of_dublin, 20),
    ("dublin-castle", draw_dublin_castle, 56),
    ("st-patrick-s-cathedral-dublin", draw_st_patricks_cathedral_dublin, 94),
    ("aviva-stadium", draw_aviva_stadium, 130),
    ("ha-penny-bridge", draw_hapenny_bridge, 162),
]
