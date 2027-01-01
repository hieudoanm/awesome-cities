"""Bespoke landmark portraits for Cairo — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, CONCRETE_DARK, GLASS, GLASS_DARK, rgb, paint_dome, paint_minaret


CITY_ID = "cairo"


def draw_great_pyramid(c, x, base):
    """Great Pyramid of Giza: smooth-sided stepped edges, two-tone faces with
    the lighter lit face on the left and the apex slightly intact."""
    height = 24
    half = 17
    top = base - height
    for i in range(height):
        y = base - i
        span = half - int(i * half / height)
        lit = rgb(233, 196, 128)
        shd = rgb(196, 152, 92)
        c.line(x - span, y, x, y, lit)
        c.line(x + 1, y, x + span, y, shd)
    # stepped casing texture on the shadow face
    for i in range(3, height, 4):
        y = base - i
        span = half - int(i * half / height)
        c.line(x + 2, y, x + span, y, rgb(176, 134, 78))
    # capstone remnant
    c.line(x - 1, top - 1, x + 1, top - 1, rgb(240, 210, 150))

def draw_great_sphinx(c, x, base):
    """Great Sphinx: recumbent lion body with the nemes-headdress head rising
    in front — reads as a long low mass with an upright head block."""
    sand = rgb(224, 188, 120)
    dark = rgb(184, 142, 84)
    # lion body — long low mass stretching right
    c.fill_rect(x - 2, base - 5, x + 16, base, sand)
    c.fill_rect(x + 12, base - 5, x + 16, base, dark)
    # haunch at rear
    c.fill_rect(x + 10, base - 7, x + 16, base - 5, sand)
    c.line(x + 14, base - 7, x + 16, base - 7, dark)
    # front paws reaching forward
    c.fill_rect(x - 9, base - 2, x - 2, base, sand)
    c.line(x - 9, base - 1, x - 2, base - 1, dark)
    # chest and head with nemes headdress
    c.fill_rect(x - 4, base - 9, x - 1, base - 4, sand)
    c.fill_rect(x - 6, base - 13, x, base - 9, sand)
    c.fill_rect(x - 6, base - 13, x - 4, base - 9, dark)
    # headdress flares
    c.line(x - 6, base - 9, x - 7, base - 6, dark)
    c.line(x, base - 9, x + 1, base - 6, dark)
    # face shadow
    c.set(x - 3, base - 11, INK)
    c.set(x - 2, base - 11, INK)

def draw_sultan_hassan(c, x, base):
    """Sultan Hassan Mosque-Madrasa: monumental Mamluk block with the tall
    pointed-arch portal recess and a single octagonal minaret."""
    stone = rgb(206, 180, 138)
    dark = rgb(160, 134, 96)
    width = 24
    x0 = x - width // 2
    # massive sheer walls
    c.fill_rect(x0, base - 16, x0 + width, base, stone)
    c.fill_rect(x0 + width - 4, base - 16, x0 + width, base, dark)
    # crenellated crown
    for cxn in range(x0, x0 + width + 1, 3):
        c.line(cxn, base - 16, cxn, base - 18, stone)
    # towering portal recess — the signature
    c.fill_rect(x - 2, base - 15, x + 2, base, dark)
    c.fill_rect(x - 1, base - 14, x + 1, base, INK)
    # muqarnas hood hint: stepped arch top
    c.line(x - 2, base - 15, x - 1, base - 16, stone)
    c.line(x + 2, base - 15, x + 1, base - 16, stone)
    # small trefoil windows
    for wx in (x0 + 3, x0 + width - 6):
        c.fill_rect(wx, base - 10, wx + 1, base - 7, INK)
    # single ornate minaret at the corner
    mx = x0 + width + 2
    c.fill_rect(mx - 1, base - 22, mx + 1, base - 6, stone)
    c.line(mx + 1, base - 22, mx + 1, base - 6, dark)
    c.line(mx - 2, base - 18, mx + 2, base - 18, stone)
    paint_dome(c, mx, base - 22, 2, stone, dark)
    c.line(mx, base - 24, mx, base - 26, GOLD)

def draw_muhammad_ali_mosque(c, x, base):
    """Mosque of Muhammad Ali (Citadel): cascading Ottoman domes — big central
    dome on a drum, half-domes around it, twin pencil minarets."""
    stone = rgb(214, 198, 168)
    dark = rgb(170, 152, 122)
    lead = rgb(150, 160, 168)
    width = 26
    x0 = x - width // 2
    # main prayer-hall block
    c.fill_rect(x0, base - 10, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 10, x0 + width, base, dark)
    # arched windows
    for ax in range(x0 + 2, x0 + width - 4, 5):
        c.fill_rect(ax, base - 6, ax + 2, base - 2, INK)
        c.set(ax + 1, base - 6, stone)
    # cascade of small domes along the front
    for dx in (-9, -4, 4, 9):
        paint_dome(c, x + dx, base - 10, 2, lead, CONCRETE_DARK)
    # central drum + great dome
    c.fill_rect(x - 5, base - 14, x + 5, base - 10, stone)
    c.fill_rect(x + 3, base - 14, x + 5, base - 10, dark)
    paint_dome(c, x, base - 14, 5, lead, CONCRETE_DARK)
    c.line(x, base - 19, x, base - 21, GOLD)
    # twin pencil minarets
    paint_minaret(c, x - 10, base, 26, stone, dark)
    paint_minaret(c, x + 10, base, 26, stone, dark)

def draw_cairo_tower(c, x, base):
    """Cairo Tower: open-lattice concrete shaft swelling into the lotus-bud
    crown — the lattice texture and flared top are the identity."""
    concrete = rgb(222, 210, 186)
    dark = rgb(178, 164, 140)
    height = 34
    top = base - height
    # lattice shaft — verticals plus X cross-ties, widening slightly downward
    for dx in (-3, -1, 1, 3):
        c.line(x + dx, top + 8, x + dx, base, concrete)
    for yy in range(top + 9, base, 3):
        c.line(x - 3, yy, x + 3, yy, concrete)
        c.line(x - 3, yy, x + 3, yy + 2, dark)
        c.line(x + 3, yy, x - 3, yy + 2, dark)
    # base flare
    c.fill_rect(x - 4, base - 2, x + 4, base, concrete)
    # lotus crown — widening observation bulb
    for i, span in enumerate((2, 4, 5, 5, 4, 3)):
        y = top + 7 - i
        c.line(x - span, y, x + span, y, concrete)
        c.line(x + span - 1, y, x + span, y, dark)
    # glazed band inside the bulb
    c.line(x - 4, top + 4, x + 4, top + 4, GLASS_DARK)
    c.line(x - 4, top + 3, x + 4, top + 3, GLASS)
    # antenna
    c.line(x, top + 1, x, top - 3, INK)

LANDMARKS = [
    ("great-pyramid-of-giza", draw_great_pyramid, 24),
    ("great-sphinx-of-giza", draw_great_sphinx, 52),
    ("sultan-hassan-mosque", draw_sultan_hassan, 95),
    ("mosque-of-muhammad-ali", draw_muhammad_ali_mosque, 130),
    ("cairo-tower", draw_cairo_tower, 162),
]
