"""Bespoke landmark portraits for Apia — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb, paint_dome


CITY_ID = "apia"


def draw_immaculate_conception(c, x, base):
    """Immaculate Conception Cathedral, Apia: gleaming white samoan-gothic
    cathedral — twin towers, blue trim accents, tall central spire."""
    white = rgb(246, 246, 244)
    dark = rgb(204, 204, 198)
    blue = rgb(96, 140, 190)
    width = 22
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, white)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    # gable with blue trim — samoan accent
    for i in range(4):
        span = 5 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, white)
    c.line(x - 5, base - 9, x + 5, base - 9, blue)
    # rose window
    c.fill_circle(x, base - 10, 1, blue)
    # twin towers with small spires
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 14, tx + 5, base, white)
        c.line(tx + 4, base - 14, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 12, tx + 3, base - 9, INK)
        # small spire
        for i in range(4):
            span = max(0, 1 - i // 2)
            y = base - 15 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, white)
    # tall central spire — the tallest element
    c.fill_rect(x - 1, base - 13, x + 1, base - 9, white)
    for i in range(6):
        span = max(0, 1 - i // 3)
        y = base - 14 - i
        c.line(x - span, y, x + span, y, white)
    c.line(x, base - 20, x, base - 22, INK)

def draw_samoa_parliament_fale(c, x, base):
    """Samoa Parliament House: the great circular fale — ring of white
    columns under the wide conical thatch-style dome roof."""
    white = rgb(238, 236, 230)
    roof = rgb(150, 108, 66)
    dark = rgb(112, 76, 44)
    width = 24
    x0 = x - width // 2
    # ring of columns — open colonnade
    for cxn in range(x0, x0 + width + 1, 3):
        c.line(cxn, base - 3, cxn, base, white)
    # wide conical dome roof — the fale crown
    for i in range(8):
        y = base - 4 - i
        span = width // 2 - int(i * width / 18)
        c.line(x - span, y, x + span, y, roof)
        c.line(x + span - 2, y, x + span, y, dark)
    # crown finial
    c.line(x, base - 12, x, base - 14, dark)
    c.set(x, base - 15, GOLD)

def draw_robert_louis_stevenson(c, x, base):
    """Vailima (Robert Louis Stevenson Museum): the colonial plantation
    villa — deep verandas on two levels, red hip roof, white railings."""
    white = rgb(240, 238, 232)
    dark = rgb(196, 194, 188)
    roof = rgb(172, 72, 52)
    width = 22
    x0 = x - width // 2
    # two-storey villa mass
    c.fill_rect(x0, base - 9, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # deep veranda railings on both levels — horizontal banding
    c.line(x0 + 1, base - 3, x0 + width - 1, base - 3, dark)
    c.line(x0 + 1, base - 7, x0 + width - 1, base - 7, dark)
    # veranda posts
    for vx in range(x0 + 2, x0 + width - 1, 4):
        c.line(vx, base - 3, vx, base, dark)
        c.line(vx, base - 7, vx, base - 4, dark)
    # red hip roof — wide and shallow
    for i in range(4):
        span = width // 2 + 1 - i * 3
        y = base - 10 - i
        c.line(x - span, y, x + span, y, roof)
    c.line(x - 1, base - 13, x + 1, base - 13, roof)

def draw_apia_clocktower(c, x, base):
    """Apia Clock Tower (WWI memorial): white concrete cenotaph clocktower
    on the waterfront — square shaft, clock face, pyramidal cap."""
    white = rgb(238, 236, 230)
    dark = rgb(196, 194, 188)
    # stepped base
    c.fill_rect(x - 4, base - 1, x + 4, base, dark)
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, white)
    # square shaft
    c.fill_rect(x - 2, base - 12, x + 2, base - 2, white)
    c.line(x + 2, base - 12, x + 2, base - 2, dark)
    # clock face near the top
    c.fill_rect(x - 1, base - 11, x + 1, base - 9, rgb(240, 240, 210))
    c.set(x, base - 10, INK)
    # pyramidal cap
    for i in range(3):
        span = 2 - i
        y = base - 13 - i
        c.line(x - span, y, x + span, y, white)
    c.line(x, base - 16, x, base - 17, INK)

def draw_bahai_samoa(c, x, base):
    """Bahá'í House of Worship, Tiapapata: white nine-sided temple — clean
    walls with tall narrow openings, crowned by the white ribbed dome."""
    white = rgb(246, 246, 242)
    dark = rgb(204, 204, 198)
    width = 18
    x0 = x - width // 2
    # nine-sided massing — stepped facade angles
    c.fill_rect(x0 + 2, base - 9, x0 + width - 2, base, white)
    c.fill_rect(x0 + width - 4, base - 9, x0 + width - 2, base, dark)
    c.fill_rect(x0, base - 7, x0 + 2, base, white)
    c.fill_rect(x0 + width - 2, base - 7, x0 + width, base, white)
    # tall narrow openings — nine ribs of glass
    for wx in range(x0 + 3, x0 + width - 2, 3):
        c.line(wx, base - 7, wx, base - 2, rgb(150, 180, 200))
    # ribbed white dome — the crown
    paint_dome(c, x, base - 9, 5, white, dark)
    for dx in (-3, -1, 1, 3):
        c.line(x + dx, base - 10, x + dx - 1, base - 13, dark)
    # lantern finial
    c.fill_rect(x - 1, base - 15, x + 1, base - 14, white)
    c.line(x, base - 16, x, base - 17, GOLD)

LANDMARKS = [
    ("immaculate-conception-cathedral-apia", draw_immaculate_conception, 22),
    ("samoa-parliament-house", draw_samoa_parliament_fale, 58),
    ("vailima-robert-louis-stevenson-museum", draw_robert_louis_stevenson, 95),
    ("apia-clock-tower", draw_apia_clocktower, 130),
    ("bahai-house-of-worship-samoa", draw_bahai_samoa, 162),
]
