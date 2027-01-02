"""Bespoke landmark portraits for Basra — one file per city so parallel
authoring never contends over the monolith. The corpus carries this
city twice (basra + basrah); basrah.py re-exports this art.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "basra"


def draw_basra_grand_mosque(c, x, base):
    """Basra Grand Mosque: the white-and-gold mosque of the corniche —
    broad dome cascade, twin pencil minarets over the shatt al-arab."""
    white = rgb(242, 240, 234)
    dark = rgb(196, 194, 188)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    c.fill_ellipse(x - 4, base - 6, 2, 2, rgb(216, 214, 208))
    c.fill_ellipse(x + 4, base - 6, 2, 2, rgb(216, 214, 208))
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, white)
    c.fill_ellipse(x, base - 8, 3, 2, rgb(216, 214, 208))
    c.line(x, base - 10, x, base - 12, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 14, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
        c.fill_poly([(tx - 1, base - 14), (tx, base - 17), (tx + 2, base - 14)], rgb(100, 104, 112))
        c.line(tx, base - 17, tx, base - 19, GOLD)


def draw_basra_museum(c, x, base):
    """Basra Museum: the lakeside palace-museum — the former saddam
    palace reborn as the antiquities house, colonnaded riverfront."""
    cream = rgb(234, 226, 206)
    dark = rgb(188, 180, 160)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    # shallow dome + pediment crown
    c.fill_ellipse(x, base - 5, 2, 1, rgb(210, 200, 178))
    c.line(x, base - 6, x, base - 8, GOLD)


def draw_shatt_bridge(c, x, base):
    """Shatt al-Arab Bridge: the river crossing — long low spans on
    piers over the confluence of tigris and euphrates."""
    concrete = rgb(200, 198, 192)
    dark = rgb(158, 156, 150)
    water = rgb(96, 132, 164)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0, base - 1, x0 + width, base, water)
    # deck on piers
    c.fill_rect(x0, base - 4, x0 + width, base - 3, concrete)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    for px in range(x0 + 2, x0 + width - 1, 5):
        c.fill_rect(px, base - 3, px, base - 1, concrete)
    # parapet posts
    for rx in range(x0, x0 + width, 4):
        c.set(rx, base - 5, dark)


def draw_basra_stadium(c, x, base):
    """Basra International Stadium: the palm-trunk bowl — vertical tan fins around the great white continuous roof shell"""
    concrete = rgb(202, 170, 118)
    seat = rgb(74, 116, 82)
    shell = rgb(236, 234, 226)
    accent = rgb(190, 142, 72)
    dark = rgb(118, 122, 126)
    width = 31
    x0 = x - width // 2
    # stepped concrete bowl and colored seat tiers
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, concrete)
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 5, seat)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 4, x0 + width - 4, base - 4, dark)
    # continuous floating roof ring
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, shell)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)
    # identity stripe in the stadium livery
    c.line(x0 + 2, base - 6, x0 + width - 2, base - 6, accent)


def draw_sayyid_ali(c, x, base):
    """Sayyid Ali Mosque: the tiled shrine — blue-tiled portal iwan,
    golden domelet, slim minaret."""
    cream = rgb(236, 228, 208)
    dark = rgb(190, 182, 162)
    teal = rgb(84, 140, 132)
    gold = rgb(212, 180, 92)
    c.fill_rect(x - 6, base - 5, x + 6, base, cream)
    c.line(x - 6, base - 5, x + 6, base - 5, dark)
    # the blue-tiled portal iwan — tall arched recess
    c.fill_rect(x - 1, base - 8, x + 1, base, teal)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.line(x - 1, base - 8, x + 1, base - 8, dark)
    # golden domelet
    c.fill_rect(x - 3, base - 7, x - 2, base - 5, cream)
    c.fill_ellipse(x - 2, base - 7, 1, 1, gold)
    c.fill_rect(x + 2, base - 7, x + 3, base - 5, cream)
    c.fill_ellipse(x + 3, base - 7, 1, 1, gold)
    # slim minaret
    tx = x + 8
    c.fill_rect(tx, base - 12, tx + 1, base, cream)
    c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
    c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], rgb(100, 104, 112))


LANDMARKS = [
    ("basra-grand-mosque", draw_basra_grand_mosque, 20),
    ("basra-museum", draw_basra_museum, 56),
    ("shatt-al-arab-bridge", draw_shatt_bridge, 94),
    ("basra-international-stadium", draw_basra_stadium, 130),
    ("sayyid-ali-mosque", draw_sayyid_ali, 162),
]
