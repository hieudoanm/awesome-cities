"""Bespoke landmark portraits for quanzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, INK, rgb


def draw_kaiyuan_temple_quanzhou(c, x, base):
    """Kaiyuan Temple: the twin stone pagodas — Zhenguo and Renshou, a pair of
    five-storey octagonal granite pagodas flanking the temple, china's
    tallest stone pagoda pair."""
    stone = rgb(168, 158, 142)
    dark = rgb(118, 110, 96)
    for px in (x - 9, x + 9):
        w = 5
        y = base
        for _ in range(5):
            c.fill_rect(px - w // 2, y - 2, px + w // 2, y, stone)
            c.set(px, y - 1, dark)
            # granite eave slab wider than the body
            c.fill_rect(px - w // 2 - 1, y - 3, px + w // 2 + 1, y - 2, dark)
            y -= 3
            w = max(2, w - 1)
        c.line(px, y, px, y - 2, dark)
        c.set(px, y - 3, GOLD)
    # low temple hall linking them at the foot
    c.fill_rect(x - 4, base - 2, x + 4, base, rgb(160, 62, 46))
    c.fill_poly([(x - 6, base - 2), (x, base - 5), (x + 6, base - 2)], rgb(112, 110, 104))


def draw_qingjing_mosque(c, x, base):
    """Qingjing Mosque: the 1009 stone gatehouse ruin — a tall granite
    pointed-arch portal with crenellated crown, the broken prayer-hall
    walls beside it."""
    stone = rgb(172, 166, 152)
    dark = rgb(120, 116, 104)
    # gatehouse block
    c.fill_rect(x - 4, base - 10, x + 4, base, stone)
    # crenellated crown — arabic battlements
    for mx in range(x - 4, x + 5, 2):
        c.set(mx, base - 11, stone)
    c.line(x - 4, base - 10, x + 4, base - 10, dark)
    # the tall pointed arch — signature islamic portal
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 1, base - 5, INK)
    c.set(x + 1, base - 5, INK)
    c.set(x, base - 6, INK)
    # small arched niche above
    c.set(x, base - 8, dark)
    # broken prayer-hall wall stubs either side
    for wx, h in ((x - 8, 5), (x - 6, 3), (x + 6, 4), (x + 8, 2)):
        c.fill_rect(wx, base - h, wx + 1, base, stone)
        c.set(wx, base - h - 1, stone)


def draw_luoyang_bridge(c, x, base):
    """Luoyang Bridge: the song-dynasty stone beam bridge — long low granite
    deck marching across the estuary on boat-shaped piers, a small stone
    pagoda standing watch midspan."""
    stone = rgb(178, 170, 152)
    dark = rgb(128, 122, 106)
    water = rgb(72, 116, 150)
    # water with light ripple rows
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    for wx in range(x - 13, x + 13, 5):
        c.set(wx, base - 1, rgb(110, 150, 180))
    # the long flat deck
    c.fill_rect(x - 14, base - 3, x + 14, base - 2, stone)
    c.line(x - 14, base - 3, x + 14, base - 3, dark)
    # boat-shaped piers — pointed cutwaters
    for px in range(x - 12, x + 13, 5):
        c.fill_rect(px, base - 2, px + 1, base - 1, dark)
        c.set(px, base - 3, dark)
    # balustrade posts along the deck
    for px in range(x - 13, x + 14, 3):
        c.set(px, base - 4, stone)
    # the small guardian pagoda midspan
    c.fill_rect(x + 3, base - 6, x + 4, base - 4, stone)
    c.fill_poly([(x + 2, base - 6), (x + 3, base - 8), (x + 5, base - 6)], dark)
    c.set(x + 3, base - 9, stone)


def draw_quanzhou_museum(c, x, base):
    """Quanzhou Museum: the minnan-palace museum — white walls under layered
    vermilion sweeping roofs with swallow-tail ridges, the grand central
    stair climbing to the exhibition hall."""
    white = rgb(236, 232, 222)
    red = rgb(172, 68, 46)
    dark = rgb(120, 60, 40)
    # grand central stair fanning to the entrance
    for i in range(3):
        c.line(x - 2 - i, base - i, x + 2 + i, base - i, rgb(190, 184, 170))
    # main white body
    c.fill_rect(x - 10, base - 7, x + 10, base - 2, white)
    for wx in range(x - 8, x + 9, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 3, INK)
    c.fill_rect(x - 1, base - 4, x + 1, base - 2, INK)
    # lower sweeping roof with lifted swallow-tail corners
    c.fill_poly([(x - 12, base - 7), (x, base - 10), (x + 12, base - 7)], red)
    c.set(x - 13, base - 8, red)
    c.set(x + 13, base - 8, red)
    c.line(x - 12, base - 7, x + 12, base - 7, dark)
    # upper smaller roof tier
    c.fill_rect(x - 5, base - 12, x + 5, base - 10, white)
    c.fill_poly([(x - 7, base - 12), (x, base - 15), (x + 7, base - 12)], red)
    c.set(x - 8, base - 13, red)
    c.set(x + 8, base - 13, red)
    # ridge-end ornaments curling upward
    c.set(x, base - 15, GOLD)


def draw_quanzhou_stadium(c, x, base):
    """Quanzhou Strait Sports Center Stadium: the blooming-flower bowl —
    open petal roof segments over the stands, four tall corner lighthouse
    masts, the tallest doubling as the torch tower."""
    concrete = rgb(178, 174, 160)
    dark = rgb(96, 100, 96)
    shell = rgb(226, 224, 214)
    green = rgb(74, 140, 80)
    # open bowl with field
    c.fill_ellipse(x, base - 4, 13, 4, concrete)
    c.fill_ellipse(x, base - 4, 10, 3, green)
    c.fill_rect(x - 9, base - 4, x + 9, base - 2, green)
    # petal roof segments — overlapping arcs hugging the rim, gaps between
    for px, pw in ((x - 8, 5), (x, 6), (x + 8, 5)):
        c.fill_ellipse(px, base - 6, pw, 3, shell)
        c.fill_rect(px - pw, base - 6, px + pw, base - 5, shell)
    # re-open the field after the petal shells overlap it
    c.fill_ellipse(x, base - 4, 9, 2, green)
    c.fill_rect(x - 8, base - 4, x + 8, base - 2, green)
    # four corner lighthouse masts — slim towers with lamp crowns
    for fx in (x - 13, x - 6, x + 6, x + 13):
        h = 16 if fx == x + 13 else 12
        c.line(fx, base - 5, fx, base - h, dark)
        c.fill_rect(fx - 1, base - h - 2, fx + 1, base - h, shell)
        c.set(fx, base - h - 1, GOLD)


BESPOKE = {
    "quanzhou": [
        ("kaiyuan-temple-quanzhou", draw_kaiyuan_temple_quanzhou, 20),
        ("qingjing-mosque", draw_qingjing_mosque, 56),
        ("luoyang-bridge", draw_luoyang_bridge, 94),
        ("quanzhou-museum", draw_quanzhou_museum, 130),
        ("quanzhou-stadium", draw_quanzhou_stadium, 162),
    ]
}
