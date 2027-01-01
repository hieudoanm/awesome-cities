"""Bespoke landmark portraits for Basseterre — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, WHITE, GOLD, rgb, paint_dome


CITY_ID = "basseterre"


def draw_berkeley_memorial(c, x, base):
    """Berkeley Memorial: the green-painted circus clock tower — ornate
    victorian drinking fountain kiosk with clock faces on all sides."""
    green = rgb(96, 138, 100)
    dark = rgb(66, 102, 72)
    # stepped plinth
    c.fill_rect(x - 4, base - 1, x + 4, base, rgb(200, 194, 184))
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, green)
    # ornate column shaft
    c.fill_rect(x - 1, base - 8, x + 1, base - 2, green)
    c.line(x + 1, base - 8, x + 1, base - 2, dark)
    # clock cube — white faces on all sides
    c.fill_rect(x - 2, base - 12, x + 2, base - 9, green)
    c.fill_rect(x - 1, base - 11, x + 1, base - 9, WHITE)
    c.set(x, base - 10, INK)
    # domed kiosk cap + finial
    paint_dome(c, x, base - 12, 2, green, dark)
    c.line(x, base - 14, x, base - 16, dark)
    c.set(x, base - 17, GOLD)
    # corner water-fountain busts at the plinth
    c.set(x - 3, base - 2, dark)
    c.set(x + 3, base - 2, dark)

def draw_independence_square_kn(c, x, base):
    """Independence Square, Basseterre: the georgian square's centrepiece —
    white fountain basin ringed by painted colonial facades."""
    white = rgb(240, 238, 232)
    dark = rgb(200, 198, 192)
    blue = rgb(140, 190, 214)
    # fountain basin — octagonal white rim with water inside
    c.fill_rect(x - 6, base - 2, x + 6, base, white)
    c.fill_rect(x - 5, base - 1, x + 5, base, blue)
    c.line(x - 6, base - 2, x + 6, base - 2, dark)
    # central fountain column + spray tiers
    c.line(x, base - 2, x, base - 6, white)
    c.fill_rect(x - 2, base - 5, x + 2, base - 4, white)
    c.line(x, base - 6, x, base - 8, white)
    # water jets — white dabs
    c.set(x - 1, base - 7, rgb(210, 232, 244))
    c.set(x + 1, base - 6, rgb(210, 232, 244))
    c.set(x, base - 9, rgb(210, 232, 244))
    # georgian facade hints flanking — painted slivers of the square
    c.fill_rect(x - 9, base - 5, x - 7, base, rgb(226, 196, 186))
    c.fill_rect(x + 7, base - 5, x + 9, base, rgb(186, 206, 218))
    c.set(x - 8, base - 3, INK)
    c.set(x + 8, base - 3, INK)

def draw_st_georges_basseterre(c, x, base):
    """St. George's Anglican Church, Basseterre: the grey stone gothic parish
    church — crenellated square tower, large pointed east window."""
    stone = rgb(178, 172, 162)
    dark = rgb(136, 130, 120)
    width = 20
    x0 = x - width // 2
    # nave with big pointed windows
    c.fill_rect(x0 + 5, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    for wx in range(x0 + 7, x0 + width - 2, 4):
        c.line(wx, base - 6, wx, base - 2, INK)
        c.set(wx, base - 7, INK)
    # crenellated square tower
    tx = x0
    c.fill_rect(tx, base - 14, tx + 5, base, stone)
    c.line(tx + 4, base - 14, tx + 4, base, dark)
    c.fill_rect(tx + 1, base - 12, tx + 3, base - 9, INK)
    for bx in range(tx, tx + 6, 2):
        c.line(bx, base - 14, bx, base - 16, stone)
    # corner pinnacles
    for px in (tx, tx + 4):
        c.line(px, base - 16, px, base - 18, dark)

def draw_immaculate_conception_kn(c, x, base):
    """Immaculate Conception Cathedral, Basseterre: the twin-towered stone
    catholic cathedral — ornate grey towers with white spired crowns."""
    stone = rgb(168, 160, 150)
    dark = rgb(128, 120, 110)
    width = 22
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    # central rose window + pointed gable
    c.fill_circle(x, base - 10, 1, INK)
    for i in range(3):
        span = 4 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, stone)
    # twin towers with spires
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 15, tx + 5, base, stone)
        c.line(tx + 4, base - 15, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 13, tx + 3, base - 10, INK)
        # white pyramid spire
        for i in range(5):
            span = max(0, 1 - i // 3)
            y = base - 16 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, rgb(232, 230, 224))
        c.line(tx + 2, base - 21, tx + 2, base - 22, INK)

def draw_treasury_basseterre(c, x, base):
    """National Museum (Old Treasury), Basseterre: the volcanic-stone treasury
    building — massive arched porte-cochère entry, white-trimmed upper tier."""
    stone = rgb(158, 148, 136)
    dark = rgb(118, 108, 96)
    white = rgb(240, 238, 232)
    width = 18
    x0 = x - width // 2
    # massive stone mass
    c.fill_rect(x0, base - 9, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # the great arched porte-cochère — entry arch through the ground floor
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 3, base - 6, x + 3, base - 6, white)
    # white-trimmed upper windows
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 8, wx + 1, base - 6, white)
        c.set(wx, base - 7, INK)
    # parapet + small pediment
    c.line(x0, base - 9, x0 + width, base - 9, white)
    for i in range(2):
        span = 3 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)

LANDMARKS = [
    ("berkeley-memorial", draw_berkeley_memorial, 20),
    ("independence-square-basseterre", draw_independence_square_kn, 56),
    ("st-george-s-anglican-church-basseterre", draw_st_georges_basseterre, 92),
    ("immaculate-conception-cathedral-basseterre", draw_immaculate_conception_kn, 128),
    ("national-museum-basseterre", draw_treasury_basseterre, 160),
]
