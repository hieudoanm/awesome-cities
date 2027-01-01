"""Bespoke landmark portraits for Roseau — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb


CITY_ID = "roseau"


def draw_roseau_cathedral(c, x, base):
    """Roseau Cathedral: the grey volcanic-stone gothic cathedral — pointed
    spire on the square west tower, buttressed nave walls."""
    stone = rgb(166, 160, 152)
    dark = rgb(126, 120, 112)
    width = 20
    x0 = x - width // 2
    # buttressed nave
    c.fill_rect(x0 + 5, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # buttress fins along the wall
    for bx in range(x0 + 6, x0 + width - 2, 4):
        c.line(bx, base - 6, bx, base, dark)
    # lancet windows between buttresses
    for wx in range(x0 + 7, x0 + width - 3, 4):
        c.line(wx, base - 5, wx, base - 2, INK)
    # west tower + pointed spire
    tx = x0
    c.fill_rect(tx, base - 13, tx + 5, base, stone)
    c.line(tx + 4, base - 13, tx + 4, base, dark)
    c.fill_rect(tx + 1, base - 11, tx + 3, base - 8, INK)
    # spire
    for i in range(6):
        span = max(0, 2 - i // 3)
        y = base - 14 - i
        c.line(tx + 2 - span, y, tx + 2 + span, y, rgb(96, 106, 116))
    c.line(tx + 2, base - 20, tx + 2, base - 21, INK)

def draw_dominica_museum(c, x, base):
    """Dominica Museum: the yellow wooden colonial market house — shutters,
    veranda posts, steep shingle roof over the old quayside."""
    yellow = rgb(228, 192, 96)
    dark = rgb(184, 148, 66)
    green = rgb(86, 128, 84)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, yellow)
    c.fill_rect(x0 + width - 2, base - 7, x0 + width, base, dark)
    # green shuttered windows
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 3, green)
        c.fill_rect(wx, base - 2, wx + 1, base, green)
    # veranda posts + rail line
    for vx in range(x0, x0 + width + 1, 5):
        c.line(vx, base - 4, vx, base, dark)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    # steep shingle roof
    for i in range(4):
        span = width // 2 + 1 - i * 2
        y = base - 8 - i
        c.line(x - span, y, x + span, y, rgb(120, 88, 56))

def draw_fort_young_dm(c, x, base):
    """Fort Young: the waterfront fort turned hotel — massive stone walls
    rising straight from the sea, arched gateway cut at the waterline."""
    stone = rgb(186, 174, 152)
    dark = rgb(142, 130, 110)
    width = 22
    x0 = x - width // 2
    # massive waterfront walls
    c.fill_rect(x0, base - 7, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # sea-worn base course — darker wet stone at the waterline
    c.line(x0, base, x0 + width, base, dark)
    c.line(x0, base - 1, x0 + width, base - 1, rgb(120, 138, 148))
    # arched sea gateway
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.set(x, base - 4, stone)
    # crenellated parapet + small look-out tower
    for bx in range(x0, x0 + width + 1, 4):
        c.line(bx, base - 7, bx, base - 9, stone)
    c.fill_rect(x0 + width - 6, base - 11, x0 + width - 2, base - 7, stone)
    c.line(x0 + width - 2, base - 11, x0 + width - 2, base - 7, dark)

def draw_bayfront_roseau(c, x, base):
    """Roseau bayfront bandstand: the white victorian gazebo on the seafront —
    slim columns, lattice balustrade, bell-curved metal roof."""
    white = rgb(242, 240, 236)
    dark = rgb(202, 200, 194)
    green = rgb(92, 138, 100)
    width = 12
    x0 = x - width // 2
    # lattice balustrade base
    c.fill_rect(x0 + 1, base - 1, x0 + width - 1, base, white)
    for rx in range(x0 + 1, x0 + width, 2):
        c.set(rx, base, dark)
    # slim columns
    for cxn in range(x0 + 1, x0 + width, 4):
        c.line(cxn, base - 5, cxn, base - 1, white)
    # bell-curved metal roof — flaring eaves
    for i, span in enumerate((6, 5, 4, 3, 1)):
        y = base - 6 - i
        c.line(x - span, y, x + span, y, green)
        c.set(x + span, y, rgb(66, 104, 76))
    # finial
    c.line(x, base - 11, x, base - 12, INK)
    c.set(x, base - 13, GOLD)

def draw_morne_bruce_cross(c, x, base):
    """Morne Bruce viewpoint cross: the white cross on the hilltop garrison
    terrace above Roseau — simple symbol over the whole bay."""
    white = rgb(240, 240, 236)
    stone = rgb(172, 164, 152)
    dark = rgb(132, 124, 112)
    # terrace base with low stone parapet
    c.fill_rect(x - 5, base - 1, x + 5, base, stone)
    c.fill_rect(x - 4, base - 2, x + 4, base - 1, stone)
    c.line(x - 5, base - 1, x + 5, base - 1, dark)
    # tall white cross
    c.line(x, base - 2, x, base - 10, white)
    c.line(x - 2, base - 8, x + 2, base - 8, white)
    c.set(x + 1, base - 3, dark)

LANDMARKS = [
    ("roseau-cathedral", draw_roseau_cathedral, 20),
    ("dominica-museum", draw_dominica_museum, 56),
    ("fort-young", draw_fort_young_dm, 92),
    ("roseau-bayfront-bandstand", draw_bayfront_roseau, 128),
    ("morne-bruce-cross", draw_morne_bruce_cross, 160),
]
