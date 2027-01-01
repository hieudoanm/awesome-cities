"""Bespoke landmark portraits for shenzhen — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    rgb,
    stadium_bowl,
    temple_hall,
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
    """Hongfa Temple: shenzhen's great monastery in the botanical garden —
    imperial-yellow roofs stepping up the wooded slope."""
    temple_hall(c, x, base, 13, RED_WALL, IMPERIAL_YELLOW)


def draw_shenzhen_bay_stadium(c, x, base):
    """Shenzhen Bay Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 25, "partial")


def draw_chiwan_tianhou_temple(c, x, base):
    """Chiwan Tianhou Temple: chinese temple hall — columned body under a heavy hip
    roof with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


BESPOKE = {
    "shenzhen": [
        ("ping-an-finance-centre", draw_ping_an_finance_centre, 20),
        ("diwang-mansion", draw_diwang_mansion, 56),
        ("hongfa-temple", draw_hongfa_temple, 94),
        ("shenzhen-bay-stadium", draw_shenzhen_bay_stadium, 130),
        ("chiwan-tianhou-temple", draw_chiwan_tianhou_temple, 162),
    ]
}
