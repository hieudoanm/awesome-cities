"""Bespoke landmark portraits for wuhan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, INK, GREY_TILE, hip_roof, rgb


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
    """Guiyuan Temple: the 500-arhat monastery — deep yellow plaster walls,
    broad double-eaved grey roofs stacked over the arhat hall, the temple
    gate wall in front."""
    yellow = rgb(216, 178, 92)
    dark = rgb(150, 118, 58)
    tile = rgb(96, 94, 90)
    # enclosing gate wall with round moon gate
    c.fill_rect(x - 13, base - 3, x - 8, base, yellow)
    c.fill_rect(x + 8, base - 3, x + 13, base, yellow)
    c.fill_rect(x - 13, base - 4, x - 8, base - 3, tile)
    c.fill_rect(x + 8, base - 4, x + 13, base - 3, tile)
    # main hall body — yellow plaster with column shadows
    c.fill_rect(x - 7, base - 7, x + 7, base, yellow)
    for cx in range(x - 6, x + 7, 3):
        c.line(cx, base - 7, cx, base, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # lower broad eave
    c.fill_poly([(x - 9, base - 7), (x, base - 10), (x + 9, base - 7)], tile)
    c.set(x - 10, base - 8, tile)
    c.set(x + 10, base - 8, tile)
    # upper storey and second great eave — the double-eave profile
    c.fill_rect(x - 5, base - 12, x + 5, base - 10, yellow)
    c.fill_poly([(x - 7, base - 12), (x, base - 15), (x + 7, base - 12)], tile)
    c.set(x - 8, base - 13, tile)
    c.set(x + 8, base - 13, tile)
    c.line(x, base - 15, x, base - 16, GOLD)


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
    """Wuhan Sports Center Stadium: the 'cloud sails' bowl — white tensile
    membrane roof petals hanging from four great concrete corner pylons
    over an open oval of stands."""
    concrete = rgb(176, 172, 158)
    dark = rgb(96, 100, 96)
    shell = rgb(232, 230, 222)
    green = rgb(74, 140, 80)
    # four corner pylons leaning outward, taller than the shell
    for fx, lean in ((x - 13, -1), (x - 6, 0), (x + 6, 0), (x + 13, 1)):
        c.line(fx, base - 4, fx + lean, base - 15, concrete)
        c.line(fx + 1, base - 4, fx + lean + 1, base - 15, concrete)
    # open oval of stands and green field
    c.fill_ellipse(x, base - 3, 12, 4, concrete)
    c.fill_ellipse(x, base - 3, 9, 3, green)
    c.fill_rect(x - 8, base - 3, x + 8, base - 1, green)
    # the membrane sails — scalloped white panels slung between pylon tops
    c.fill_poly([(x - 13, base - 13), (x - 6, base - 10), (x, base - 12), (x - 6, base - 8)], shell)
    c.fill_poly([(x + 13, base - 13), (x + 6, base - 10), (x, base - 12), (x + 6, base - 8)], shell)
    c.line(x - 13, base - 13, x - 6, base - 10, dark)
    c.line(x + 13, base - 13, x + 6, base - 10, dark)


def draw_gude_temple(c, x, base):
    """Gude Temple: the Yuantong Hall hybrid — square concrete basilica of
    gothic lancets and rose window crowned by nine burmese spires, nowhere
    else in china looks like this."""
    concrete = rgb(188, 178, 160)
    dark = rgb(128, 120, 104)
    gold = rgb(196, 150, 70)
    # the square hall
    c.fill_rect(x - 9, base - 8, x + 9, base, concrete)
    # pointed lancet arches across the facade
    for wx in range(x - 7, x + 8, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 1, INK)
        c.set(wx, base - 6, INK)
    # rose window above the entry
    c.fill_circle(x, base - 6, 1, dark)
    c.set(x, base - 6, INK)
    # heavy cornice with lotus posts
    c.line(x - 9, base - 8, x + 9, base - 8, dark)
    for px in range(x - 8, x + 9, 2):
        c.set(px, base - 9, dark)
    # crown of burmese spires — big central, smaller flanking
    for sx, h, w in ((x, 8, 3), (x - 5, 5, 2), (x + 5, 5, 2), (x - 8, 4, 1), (x + 8, 4, 1)):
        ytop = base - 9 - h
        c.fill_rect(sx - w // 2, base - 11, sx + w // 2, base - 9, gold)
        c.fill_poly([(sx - w // 2 - 1, base - 11), (sx, ytop), (sx + w // 2 + 1, base - 11)], gold)
        c.set(sx, ytop - 1, GOLD)


BESPOKE = {
    "wuhan": [
        ("yellow-crane-tower", draw_yellow_crane_tower, 20),
        ("guiyuan-temple", draw_guiyuan_temple, 56),
        ("wuhan-yangtze-river-bridge", draw_wuhan_yangtze_river_bridge, 94),
        ("wuhan-sports-center-stadium", draw_wuhan_sports_center_stadium, 130),
        ("gude-temple", draw_gude_temple, 162),
    ]
}
