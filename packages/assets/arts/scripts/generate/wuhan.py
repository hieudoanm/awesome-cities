"""Bespoke landmark portraits for wuhan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    RED_WALL,
    TEMPLE_GREEN,
    hip_roof,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_yellow_crane_tower(c, x, base):
    """Yellow Crane Tower: the five-tier riverside tower — stacked golden roofs
    flying outward at every level, upturned corners, on Snake Hill above the
    Yangtze."""
    body = rgb(200, 160, 90)
    gold_roof = rgb(214, 172, 60)
    w = 6
    y = base
    for _ in range(5):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, body)
        hip_roof(c, x - w // 2 - 2, x + w // 2 + 2, y - 2, 2, gold_roof)
        y -= 4
    c.fill_rect(x - 1, y - 1, x + 1, y + 1, body)
    hip_roof(c, x - 3, x + 3, y - 1, 2, gold_roof)
    c.set(x, y - 4, GOLD)


def draw_guiyuan_temple(c, x, base):
    """Guiyuan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


def draw_wuhan_yangtze_river_bridge(c, x, base):
    """Wuhan Yangtze River Bridge: the first yangtze crossing — double-deck steel
    truss marching on stone piers, road above rail below."""
    steel = rgb(120, 130, 138)
    dark = rgb(84, 92, 100)
    stone = rgb(170, 160, 144)
    water = rgb(72, 116, 150)
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    # piers
    for px in range(x - 12, x + 13, 6):
        c.fill_rect(px, base - 3, px + 1, base - 1, stone)
    # two truss decks
    for dy in (5, 8):
        c.line(x - 14, base - dy, x + 14, base - dy, steel)
        for tx in range(x - 14, x + 14, 2):
            c.line(tx, base - dy, tx + 1, base - dy - 1, dark)
            c.line(tx + 1, base - dy - 1, tx + 2, base - dy, dark)
        c.line(x - 14, base - dy - 1, x + 14, base - dy - 1, dark)


def draw_wuhan_sports_center_stadium(c, x, base):
    """Wuhan Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 31, "full")


def draw_gude_temple(c, x, base):
    """Gude Temple: chinese temple hall — columned body under a heavy hip roof with
    lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, TEMPLE_GREEN)


BESPOKE = {
    "wuhan": [
        ("yellow-crane-tower", draw_yellow_crane_tower, 20),
        ("guiyuan-temple", draw_guiyuan_temple, 56),
        ("wuhan-yangtze-river-bridge", draw_wuhan_yangtze_river_bridge, 94),
        ("wuhan-sports-center-stadium", draw_wuhan_sports_center_stadium, 130),
        ("gude-temple", draw_gude_temple, 162),
    ]
}
