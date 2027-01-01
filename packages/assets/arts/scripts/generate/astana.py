"""Bespoke landmark portraits for Astana — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, CONCRETE_DARK, rgb, paint_dome, paint_minaret


CITY_ID = "astana"


def draw_bayterek(c, x, base):
    """Bayterek Tower: the white branching 'tree of life' opening into a cup
    that cradles the golden egg — Astana's emblem."""
    white = rgb(240, 238, 230)
    dark = rgb(200, 198, 190)
    gold = rgb(232, 190, 80)
    gold_dk = rgb(196, 154, 52)
    height = 24
    top = base - height
    # tapering shaft
    for i in range(height - 8):
        y = base - i
        half = max(1, 2 - i // 8)
        c.line(x - half, y, x + half, y, white)
        c.set(x + half, y, dark)
    # branch ribs splaying open
    for dx in (-3, -2, 2, 3):
        c.line(x + dx // 2, top + 6, x + dx * 2, top + 1, white)
    # cup ring
    c.line(x - 5, top + 2, x + 5, top + 2, white)
    c.line(x - 5, top + 3, x + 5, top + 3, dark)
    # golden egg sphere cradled in the cup
    paint_dome(c, x, top + 1, 4, gold, gold_dk)
    c.line(x - 3, top + 1, x + 3, top + 1, gold)
    c.fill_rect(x - 4, top - 1, x + 4, top + 1, gold)
    c.fill_rect(x + 2, top - 1, x + 4, top + 1, gold_dk)
    # base spread
    c.fill_rect(x - 4, base - 1, x + 4, base, white)

def draw_khan_shatyr(c, x, base):
    """Khan Shatyr: the giant leaning transparent tent — a sweeping cone of
    cable-net fabric pulled to an off-centre mast ring."""
    fabric = rgb(226, 232, 236)
    dark = rgb(180, 188, 196)
    width = 30
    x0 = x - width // 2
    height = 18
    # leaning cone — apex off-centre left
    apex_x = x - 3
    for i in range(height):
        y = base - i
        span = int((width // 2) * (1 - i / height))
        c.line(x - span, y, x + span, y, fabric)
        c.line(x + span - 1, y, x + span, y, dark)
    # cable net lines converging to the offset apex
    for bx in range(x0 + 3, x0 + width, 5):
        c.line(bx, base, apex_x, base - height + 1, dark)
    # apex mast ring poking out
    c.line(apex_x, base - height, apex_x + 2, base - height - 3, CONCRETE_DARK)

def draw_palace_of_peace(c, x, base):
    """Palace of Peace and Reconciliation: the great glass pyramid — crisp
    four-sided pyramid with visible grid facets and the apex lantern."""
    glass = rgb(128, 172, 198)
    dark = rgb(92, 136, 164)
    light = rgb(178, 208, 226)
    height = 18
    half = 15
    for i in range(height):
        y = base - i
        span = half - int(i * half / height)
        c.line(x - span, y, x, y, light)
        c.line(x + 1, y, x + span, y, glass)
        c.line(x + span - 1, y, x + span, y, dark)
    # facet grid lines
    for i in range(3, height, 4):
        y = base - i
        span = half - int(i * half / height)
        c.line(x - span, y, x + span, y, dark)
    # apex lantern + doves hint
    top = base - height
    c.fill_rect(x - 1, top - 2, x + 1, top, rgb(200, 220, 232))
    c.line(x, top - 3, x, top - 4, INK)

def draw_hazrat_sultan(c, x, base):
    """Hazrat Sultan Mosque: vast white mosque — great central dome on a high
    drum, four small corner domes, four slender minarets."""
    white = rgb(244, 242, 236)
    dark = rgb(204, 202, 194)
    gold = rgb(222, 180, 84)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # arched portal
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.set(x, base - 5, white)
    # corner domelets
    for dx in (-8, 8):
        paint_dome(c, x + dx, base - 8, 2, rgb(150, 170, 190), CONCRETE_DARK)
    # high drum + great azure dome
    c.fill_rect(x - 4, base - 12, x + 4, base - 8, white)
    paint_dome(c, x, base - 12, 4, rgb(96, 152, 196), rgb(64, 112, 156))
    c.line(x, base - 16, x, base - 18, gold)
    # four slender minarets — only the front two visible in profile
    for mx in (x0 - 2, x0 + width + 2):
        paint_minaret(c, mx, base, 20, white, dark)

def draw_akorda(c, x, base):
    """Ak Orda Palace: the presidential palace — long white colonnaded block,
    blue-gold central dome over the ceremonial entrance."""
    white = rgb(242, 240, 232)
    dark = rgb(202, 200, 192)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # colonnade
    for cxn in range(x0 + 2, x0 + width - 2, 3):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # central dome block
    c.fill_rect(x - 4, base - 11, x + 4, base - 7, white)
    paint_dome(c, x, base - 11, 4, rgb(92, 148, 192), rgb(60, 110, 156))
    c.line(x, base - 15, x, base - 17, GOLD)
    # flag
    c.line(x + 8, base - 7, x + 8, base - 12, INK)
    c.line(x + 8, base - 12, x + 11, base - 11, rgb(60, 160, 200))

LANDMARKS = [
    ("bayterek-tower", draw_bayterek, 20),
    ("khan-shatyr", draw_khan_shatyr, 56),
    ("palace-of-peace-and-reconciliation", draw_palace_of_peace, 94),
    ("hazrat-sultan-mosque", draw_hazrat_sultan, 130),
    ("ak-orda-presidential-palace", draw_akorda, 162),
]
