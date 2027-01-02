"""Bespoke landmark portraits for shenzhen — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, IMPERIAL_YELLOW, INK, RED_WALL,
    rgb, stadium_bowl, temple_hall, GOLD,
    WHITE_WALL, hip_roof, torii,
)


def draw_ping_an_finance_centre(c, x, base):
    """Ping An Finance Centre: shenzhen's 600m supertall — the tapered stone-and-
    glass blade with chamfered corners, sharp crown spike."""
    stone = rgb(190, 188, 182)
    dark = rgb(148, 146, 140)
    widths = [5, 5, 4, 4, 4, 4, 3, 3, 3, 2, 2, 2, 1, 1]
    y = base
    for i, w in enumerate(widths):
        c.fill_rect(x - w, y - 1, x + w, y - 1, stone)
        if i % 3 == 1:
            c.set(x - w, y - 1, dark)
            c.set(x + w, y - 1, dark)
        y -= 1
    c.line(x, y, x, y - 3, dark)
    c.set(x, y - 4, INK)


def draw_diwang_mansion(c, x, base):
    """Diwang Mansion (Shun Hing Square): the twin-spired green-glass tower —
    stepped green shaft crowned by two sharp antenna masts."""
    green = rgb(120, 160, 150)
    dark = rgb(88, 126, 118)
    widths = [5, 4, 4, 3, 3, 2, 2, 2]
    y = base
    for i, w in enumerate(widths):
        c.fill_rect(x - w, y - 1, x + w, y - 1, green)
        if i % 2 == 0:
            c.line(x - w, y - 1, x + w, y - 1, dark)
        y -= 1
    c.line(x - 1, y, x - 1, y - 3, dark)
    c.line(x + 1, y, x + 1, y - 3, dark)
    c.set(x - 1, y - 4, INK)
    c.set(x + 1, y - 4, INK)


def draw_hongfa_temple(c, x, base):
    """Hongfa Temple: the great Buddhist monastery of Fairy Lake — golden
    roofs climbing a green foothill in successive halls."""
    green = rgb(54, 112, 62)
    red = rgb(150, 54, 40)
    gold_roof = rgb(202, 158, 54)
    c.fill_poly([(x - 11, base), (x, base - 5), (x + 11, base)], green)
    # terraces of halls climbing the slope
    for i, hx in enumerate((x - 6, x, x + 6)):
        yy = base - i * 2
        c.fill_rect(hx - 3, yy - 3, hx + 3, yy, red)
        hip_roof(c, hx - 5, hx + 5, yy - 3, 2, gold_roof)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.set(x + 6, base - 8, GOLD)


def draw_shenzhen_bay_stadium(c, x, base):
    """Shenzhen Bay Sports Center: the 'Spring Cocoon' — one continuous
    white lattice shell wrapping stadium, arena and pools."""
    white = rgb(226, 228, 226)
    dark = rgb(138, 142, 144)
    blue = rgb(74, 136, 172)
    width = 29
    x0 = x - width // 2
    # elongated cocoon shell
    c.fill_ellipse(x, base - 5, 14, 6, white)
    # carve a lower horizontal band of blue glass/shadow
    c.fill_rect(x0 + 2, base - 3, x0 + width - 2, base, blue)
    # lattice diagrid across the white shell
    for lx in range(x0 + 2, x0 + width - 2, 4):
        c.line(lx, base - 9, lx + 4, base - 2, dark)
        c.line(lx + 4, base - 9, lx, base - 2, dark)
    c.fill_rect(x - 3, base - 2, x + 3, base, rgb(76, 126, 80))


def draw_chiwan_tianhou_temple(c, x, base):
    """Chiwan Tianhou Temple: the coastal Mazu shrine — red walls, green
    glazed roofs and a ceremonial gate facing the sea."""
    red = rgb(150, 52, 40)
    green_tile = rgb(56, 116, 88)
    gold = rgb(218, 172, 60)
    # small paifang-like sea gate
    for px in (x - 7, x + 6):
        c.fill_rect(px, base - 7, px + 1, base, red)
    c.fill_rect(x - 8, base - 8, x + 8, base - 7, red)
    hip_roof(c, x - 9, x + 9, base - 8, 1, green_tile)
    # main Mazu hall behind
    c.fill_rect(x - 5, base - 5, x + 5, base, red)
    hip_roof(c, x - 7, x + 7, base - 5, 2, green_tile)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.set(x, base - 8, gold)


BESPOKE = {
    "shenzhen": [
        ("ping-an-finance-centre", draw_ping_an_finance_centre, 20),
        ("diwang-mansion", draw_diwang_mansion, 56),
        ("hongfa-temple", draw_hongfa_temple, 94),
        ("shenzhen-bay-stadium", draw_shenzhen_bay_stadium, 130),
        ("chiwan-tianhou-temple", draw_chiwan_tianhou_temple, 162),
    ]
}
