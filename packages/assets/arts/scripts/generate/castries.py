"""Bespoke landmark portraits for Castries — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, rgb, paint_dome


CITY_ID = "castries"


def draw_castries_cathedral(c, x, base):
    """Cathedral Basilica of the Immaculate Conception: Castries' great stone
    cathedral — massive square tower, dark volcanic stone, gabled nave."""
    stone = rgb(162, 154, 144)
    dark = rgb(122, 114, 104)
    width = 24
    x0 = x - width // 2
    # long nave with gable
    c.fill_rect(x0 + 6, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    for i in range(3):
        span = 5 - i
        y = base - 9 - i
        c.line(
            x0 + width - span - 4,
            y,
            x0 + width - 4 + span - span * 2 + span * 2 - 8,
            y,
            stone,
        )
    # tall pointed windows — interior mural glow hints
    for wx in range(x0 + 8, x0 + width - 2, 5):
        c.line(wx, base - 6, wx, base - 2, INK)
        c.set(wx, base - 7, INK)
    # massive square west tower
    tx = x0
    c.fill_rect(tx, base - 15, tx + 6, base, stone)
    c.line(tx + 5, base - 15, tx + 5, base, dark)
    # belfry with twin lancets
    c.fill_rect(tx + 1, base - 13, tx + 4, base - 9, INK)
    c.line(tx + 2, base - 13, tx + 2, base - 9, stone)
    # battlement crown + small spirelets
    for bx in range(tx, tx + 7, 2):
        c.line(bx, base - 15, bx, base - 17, stone)

def draw_derek_walcott_square(c, x, base):
    """Derek Walcott Square: the white memorial fountain under the great
    samaan tree — cast-iron bandstand with sweeping curved roof."""
    white = rgb(242, 240, 236)
    green = rgb(84, 130, 88)
    dark = rgb(60, 98, 64)
    iron = rgb(148, 158, 150)
    # the samaan tree — huge canopy mass behind
    rows = [(10, 9), (12, 11), (14, 10), (15, 7)]
    for yd, half in rows:
        y = base - yd
        c.line(x - half + 2, y, x + half + 2, y, green)
        c.line(x + half - 2, y, x + half + 2, y, dark)
    c.line(x + 4, base - 6, x + 4, base, rgb(122, 88, 58))
    # white bandstand in front — columns + curved iron roof
    c.fill_rect(x - 5, base - 1, x + 1, base, white)
    for cxn in range(x - 5, x + 2, 3):
        c.line(cxn, base - 4, cxn, base - 1, white)
    for i, span in enumerate((3, 2, 1)):
        y = base - 5 - i
        c.line(x - 2 - span, y, x - 2 + span, y, iron)
    c.set(x - 2, base - 8, dark)

def draw_castries_market(c, x, base):
    """Castries Market: the orange-roofed iron market hall — long ridged
    metal roof on open cast-iron columns, produce colors spilling out."""
    orange = rgb(196, 112, 52)
    dark = rgb(152, 82, 34)
    iron = rgb(120, 126, 132)
    width = 26
    x0 = x - width // 2
    # open column line
    for cxn in range(x0 + 1, x0 + width, 4):
        c.line(cxn, base - 4, cxn, base, iron)
    # produce hints — color dabs under the open hall
    for px, col in (
        (2, rgb(240, 190, 60)),
        (7, rgb(190, 80, 60)),
        (12, rgb(90, 150, 80)),
        (17, rgb(230, 140, 50)),
        (22, rgb(240, 190, 60)),
    ):
        c.set(x0 + px, base, col)
    # long ridged metal roof — sawtooth ridge lines
    c.fill_rect(x0, base - 6, x0 + width, base - 4, orange)
    c.fill_rect(x0 + width - 3, base - 6, x0 + width, base - 4, dark)
    for rx in range(x0, x0 + width + 1, 4):
        c.line(rx, base - 6, rx + 2, base - 8, orange)
        c.line(rx + 2, base - 8, rx + 4, base - 6, dark)

def draw_government_house_lc(c, x, base):
    """Government House, Saint Lucia: the victorian gingerbread mansion on the
    morne — white fretwork verandas, steep roofs, louvered jalousies."""
    white = rgb(244, 242, 238)
    dark = rgb(204, 202, 196)
    roof = rgb(96, 140, 96)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # fretwork veranda — lattice shadow lines
    c.line(x0 + 1, base - 3, x0 + width - 1, base - 3, dark)
    for vx in range(x0 + 1, x0 + width - 1, 2):
        c.set(vx, base - 2, dark)
    for vx in range(x0 + 1, x0 + width, 4):
        c.line(vx, base - 4, vx, base, white)
    # jalousie windows upper
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 5, rgb(120, 150, 128))
    # steep green roof + ornate gable
    for i in range(4):
        span = width // 2 + 1 - i * 2
        y = base - 9 - i
        c.line(x - span, y, x + span, y, roof)
    # fretwork gable ornament
    c.line(x - 1, base - 11, x + 1, base - 11, white)

def draw_morne_fortune_lc(c, x, base):
    """Morne Fortuné battery: the hilltop military terrace — arched stone
    powder magazine, cannon row on the grass rampart above Castries."""
    stone = rgb(184, 174, 156)
    dark = rgb(142, 132, 114)
    green = rgb(96, 140, 84)
    width = 22
    x0 = x - width // 2
    # grass rampart bank
    c.fill_rect(x0, base - 2, x0 + width, base, green)
    c.line(x0, base - 2, x0 + width, base - 2, rgb(70, 110, 60))
    # arched powder magazine — the stone vault
    c.fill_rect(x - 4, base - 7, x + 2, base - 2, stone)
    c.line(x + 2, base - 7, x + 2, base - 2, dark)
    paint_dome(c, x - 1, base - 7, 2, stone, dark)
    # arched door
    c.fill_rect(x - 2, base - 5, x, base - 2, INK)
    # cannon row on the rampart
    for gx in range(x0 + 2, x0 + width - 2, 6):
        c.line(gx, base - 2, gx + 2, base - 3, INK)
        c.set(gx, base - 1, INK)

LANDMARKS = [
    ("cathedral-basilica-of-the-immaculate-conception-castries", draw_castries_cathedral, 20),
    ("derek-walcott-square", draw_derek_walcott_square, 56),
    ("castries-market", draw_castries_market, 92),
    ("government-house-saint-lucia", draw_government_house_lc, 128),
    ("morne-fortune-battery", draw_morne_fortune_lc, 160),
]
