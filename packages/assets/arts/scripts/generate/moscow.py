"""Bespoke landmark portraits for Moscow — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, GLASS_DARK, rgb, paint_dome, paint_onion


CITY_ID = "moscow"


def draw_st_basils(c, x, base):
    """St Basil's Cathedral: the bouquet of nine candy-coloured onion domes —
    striped, zigzagged and swirled, red brick towers beneath."""
    brick = rgb(176, 72, 52)
    dark = rgb(134, 50, 38)
    width = 20
    x0 = x - width // 2
    # clustered red towers of different heights
    towers = [(x0 + 1, 8), (x0 + 5, 12), (x0 + 9, 16), (x0 + 13, 11), (x0 + 17, 8)]
    for tx, th in towers:
        c.fill_rect(tx, base - th, tx + 3, base, brick)
        c.line(tx + 3, base - th, tx + 3, base, dark)
        # white arch hints
        c.fill_rect(tx + 1, base - 4, tx + 2, base - 1, rgb(240, 232, 218))
    # onion domes in different colourways — the signature
    domes = [
        (x0 + 2, 8, rgb(60, 148, 84)),
        (x0 + 6, 12, rgb(226, 176, 54)),
        (x0 + 10, 16, rgb(64, 132, 200)),
        (x0 + 14, 11, rgb(60, 148, 84)),
        (x0 + 18, 8, rgb(226, 176, 54)),
    ]
    for dx, th, col in domes:
        paint_onion(c, dx, base - th, 2, col)
    # central tall tent roof behind the domes
    for i in range(6):
        span = 2 - i // 3
        c.line(x - span, base - 18 - i, x + span, base - 18 - i, rgb(150, 172, 96))

def draw_spasskaya_tower(c, x, base):
    """Spasskaya Tower: red-brick Kremlin clock tower — white stone trim,
    great clock face, tiered white belfry and ruby star on the spire."""
    brick = rgb(172, 62, 46)
    dark = rgb(130, 42, 32)
    white = rgb(238, 232, 220)
    width = 8
    x0 = x - width // 2
    height = 22
    top = base - height
    # main brick shaft with white trim edges
    c.fill_rect(x0, top + 8, x0 + width, base, brick)
    c.line(x0, top + 8, x0, base, white)
    c.line(x0 + width, top + 8, x0 + width, base, dark)
    # clock face — big white disc
    c.fill_rect(x0 + 2, top + 11, x0 + width - 2, top + 14, white)
    c.set(x0 + width // 2, top + 12, INK)
    # tiered white belfry tiers stepping in
    c.fill_rect(x0 + 1, top + 5, x0 + width - 1, top + 7, brick)
    c.fill_rect(x0 + 2, top + 2, x0 + width - 2, top + 4, white)
    c.fill_rect(x0 + 3, top, x0 + width - 3, top + 1, brick)
    # green spire + ruby star
    for i in range(4):
        span = max(0, 2 - i)
        y = top - 1 - i
        c.line(x - span, y, x + span, y, rgb(88, 128, 88))
    c.set(x, top - 5, rgb(226, 40, 40))

def draw_moscow_state_university(c, x, base):
    """MSU Main Building: Stalinist wedding-cake — wide stepped wings flowing
    into the central tower, tiered crown, gold spire with star."""
    stone = rgb(212, 190, 156)
    dark = rgb(164, 142, 110)
    width = 32
    x0 = x - width // 2
    # stepped wings — outer low, inner higher
    c.fill_rect(x0, base - 7, x0 + width, base, stone)
    c.fill_rect(x0 + width - 4, base - 7, x0 + width, base, dark)
    c.fill_rect(x0 + 6, base - 13, x0 + width - 6, base - 7, stone)
    c.fill_rect(x0 + width - 10, base - 13, x0 + width - 6, base - 7, dark)
    # window rhythm
    for wy in range(base - 5, base, 3):
        for wx in range(x0 + 2, x0 + width - 2, 4):
            c.set(wx, wy, GLASS_DARK)
    # central tower tiering up
    c.fill_rect(x - 5, base - 20, x + 5, base - 13, stone)
    c.line(x + 5, base - 20, x + 5, base - 13, dark)
    c.fill_rect(x - 3, base - 26, x + 3, base - 20, stone)
    c.line(x + 3, base - 26, x + 3, base - 20, dark)
    # colonnade notch on the tower
    for wx in range(x - 3, x + 4, 2):
        c.line(wx, base - 18, wx, base - 15, dark)
    # gold spire + star
    c.line(x, base - 26, x, base - 34, rgb(212, 178, 96))
    c.set(x, base - 35, GOLD)

def draw_ostankino(c, x, base):
    """Ostankino Tower: the concrete needle — long tapering shaft swelling
    into the stacked observation rings near the top."""
    concrete = rgb(192, 186, 176)
    dark = rgb(146, 140, 130)
    height = 38
    top = base - height
    # long tapering shaft
    for i in range(height - 9):
        y = base - i
        half = max(1, 3 - i // 10)
        c.line(x - half, y, x + half, y, concrete)
        c.set(x + half, y, dark)
    # observation bulge — three stacked rings
    for ry, half in ((top + 5, 4), (top + 3, 5), (top + 1, 4)):
        c.fill_rect(x - half, ry, x + half, ry + 1, concrete)
        c.line(x - half, ry + 1, x + half, ry + 1, dark)
    c.fill_rect(x - 3, top + 2, x + 3, top + 4, GLASS_DARK)
    # needle mast
    c.line(x, top, x, top - 4, INK)

def draw_christ_savior(c, x, base):
    """Cathedral of Christ the Savior: vast white cube, the colossal gilded
    central dome, four smaller gilt domes at the corners."""
    white = rgb(240, 238, 232)
    dark = rgb(202, 200, 192)
    gold = rgb(230, 186, 70)
    gold_dk = rgb(192, 148, 46)
    width = 22
    x0 = x - width // 2
    # massive white cube body
    c.fill_rect(x0, base - 10, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 10, x0 + width, base, dark)
    # arched windows and the great portal
    for ax in range(x0 + 2, x0 + width - 4, 5):
        c.fill_rect(ax, base - 6, ax + 2, base - 2, INK)
        c.set(ax + 1, base - 6, white)
    # four small gilt corner domes
    for dx in (-8, -4, 4, 8):
        if abs(dx) > 5:
            paint_dome(c, x + dx, base - 10, 2, gold, gold_dk)
    # drum + colossal central golden dome
    c.fill_rect(x - 4, base - 14, x + 4, base - 10, white)
    paint_dome(c, x, base - 14, 5, gold, gold_dk)
    # gilded crown + cross
    c.line(x, base - 19, x, base - 22, GOLD)
    c.line(x - 1, base - 21, x + 1, base - 21, GOLD)

LANDMARKS = [
    ("saint-basil-s-cathedral", draw_st_basils, 22),
    ("spasskaya-tower", draw_spasskaya_tower, 58),
    ("moscow-state-university-main-building", draw_moscow_state_university, 95),
    ("ostankino-tower", draw_ostankino, 130),
    ("cathedral-of-christ-the-savior", draw_christ_savior, 162),
]
