"""Bespoke landmark portraits for Port Of Spain — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, WHITE, GOLD, rgb


CITY_ID = "port-of-spain"


def draw_red_house_tt(c, x, base):
    """The Red House: Trinidad's parliament — long renaissance revival facade
    in deep red with white stone dressings and central pediment."""
    red = rgb(172, 60, 50)
    dark = rgb(132, 40, 34)
    white = rgb(240, 236, 228)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, red)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # white dressed windows in strict rhythm
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, white)
        c.fill_rect(wx, base - 3, wx + 1, base - 1, white)
        c.set(wx + 1, base - 6, dark)
    # white quoins + cornice
    c.line(x0, base - 8, x0, base, white)
    c.line(x0, base - 9, x0 + width, base - 9, white)
    # central pediment
    for i in range(3):
        span = 4 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)

def draw_queens_royal_college(c, x, base):
    """Queen's Royal College: the german renaissance 'Magnificent Seven' gem —
    red brick with white stone bands, tall central clock tower, steep roofs."""
    brick = rgb(168, 84, 62)
    white = rgb(240, 236, 226)
    dark = rgb(128, 60, 44)
    slate = rgb(96, 106, 116)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, brick)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # white banding stripes — the stone dressing layers
    c.line(x0, base - 4, x0 + width, base - 4, white)
    c.line(x0, base - 6, x0 + width, base - 6, white)
    # arched windows
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.line(wx, base - 3, wx, base - 1, INK)
    # steep slate roof
    for i in range(3):
        span = width // 2 + 1 - i * 3
        y = base - 8 - i
        c.line(x - span, y, x + span, y, slate)
    # tall central clock tower with steep spire
    c.fill_rect(x - 2, base - 15, x + 2, base - 7, brick)
    c.line(x + 2, base - 15, x + 2, base - 7, dark)
    c.fill_rect(x - 1, base - 13, x + 1, base - 11, WHITE)
    c.set(x, base - 12, INK)
    for i in range(4):
        span = max(0, 1 - i // 2)
        y = base - 16 - i
        c.line(x - span, y, x + span, y, slate)
    c.line(x, base - 20, x, base - 21, INK)

def draw_napa_tt(c, x, base):
    """National Academy for the Performing Arts: the modern cultural vessel —
    sweeping curved aluminium shell rising like a wave or a sail."""
    metal = rgb(204, 212, 218)
    dark = rgb(158, 168, 176)
    glass = rgb(70, 100, 124)
    width = 22
    x0 = x - width // 2
    # glass base band
    c.fill_rect(x0 + 2, base - 2, x0 + width - 2, base, glass)
    c.fill_rect(x0, base - 1, x0 + width, base, metal)
    # sweeping shell — low at left, rising wave crest at right
    for i in range(11):
        y = base - 3 - i
        rise = int(i * i * 0.12)
        left = x0 + 1 + i // 2 - rise // 3
        right = x0 + width - 1 - i // 3 + rise
        right = min(right, x0 + width + 1)
        c.line(left, y, right, y, metal)
        c.set(right, y, dark)
    # shell seam lines
    for dx in (-6, 0, 6):
        c.line(x + dx, base - 3, x + dx + 3, base - 9, dark)

def draw_cathedral_conception_tt(c, x, base):
    """Cathedral of the Immaculate Conception: Port of Spain's romanesque
    cathedral — grey stone twin towers, round arched portals, iron-spire."""
    stone = rgb(186, 182, 174)
    dark = rgb(144, 140, 132)
    width = 20
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    # round arched portal trio
    for ax in range(x0 + 5, x0 + width - 6, 5):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax + 1, base - 4, stone)
    # rose window
    c.fill_circle(x, base - 7, 1, INK)
    # twin grey towers with spire caps
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 14, tx + 5, base, stone)
        c.line(tx + 4, base - 14, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 12, tx + 3, base - 9, INK)
        for i in range(3):
            span = max(0, 1 - i // 2)
            y = base - 15 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, dark)
        c.line(tx + 2, base - 18, tx + 2, base - 19, INK)

def draw_magnificent_seven(c, x, base):
    """Whitehall, Magnificent Seven: the white moorish-venetian fantasy —
    corner tower with green pyramid roof, arched veranda tiers."""
    white = rgb(244, 242, 238)
    dark = rgb(204, 202, 196)
    green = rgb(110, 152, 108)
    width = 20
    x0 = x - width // 2
    # main block with arched veranda tiers
    c.fill_rect(x0 + 4, base - 9, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # two tiers of arches
    for ax in range(x0 + 6, x0 + width - 3, 4):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.fill_rect(ax, base - 8, ax + 2, base - 6, INK)
        c.set(ax + 1, base - 4, white)
        c.set(ax + 1, base - 8, white)
    # corner tower with green pyramid cap — the moorish accent
    tx = x0
    c.fill_rect(tx, base - 13, tx + 5, base, white)
    c.line(tx + 4, base - 13, tx + 4, base, dark)
    c.fill_rect(tx + 1, base - 11, tx + 3, base - 8, INK)
    for i in range(4):
        span = max(0, 2 - i)
        y = base - 14 - i
        c.line(tx + 2 - span, y, tx + 2 + span, y, green)
    c.line(tx + 2, base - 18, tx + 2, base - 19, GOLD)

LANDMARKS = [
    ("red-house-trinidad", draw_red_house_tt, 20),
    ("queen-s-royal-college", draw_queens_royal_college, 56),
    ("national-academy-for-the-performing-arts-trinidad", draw_napa_tt, 92),
    ("cathedral-of-the-immaculate-conception-port-of-spain", draw_cathedral_conception_tt, 128),
    ("whitehall", draw_magnificent_seven, 160),
]
