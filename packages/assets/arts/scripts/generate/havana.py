"""Bespoke landmark portraits for Havana — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, GLASS_DARK, rgb, paint_dome


CITY_ID = "havana"


def draw_capitolio_havana(c, x, base):
    """El Capitolio: Havana's white capitol — long colonnaded facade, high
    central drum and the great stone dome, statue-topped."""
    white = rgb(238, 234, 224)
    dark = rgb(196, 192, 182)
    width = 28
    x0 = x - width // 2
    # long facade with colonnade
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    for cxn in range(x0 + 2, x0 + width - 2, 3):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # central pediment
    for i in range(3):
        span = 5 - i
        c.line(x - span, base - 8 - i, x + span, base - 8 - i, white)
    # high drum + great ribbed dome
    c.fill_rect(x - 3, base - 13, x + 3, base - 8, white)
    c.line(x + 3, base - 13, x + 3, base - 8, dark)
    paint_dome(c, x, base - 13, 4, rgb(214, 208, 194), rgb(168, 160, 146))
    # dome ribs
    for dx in (-2, 0, 2):
        c.line(x + dx, base - 14, x + dx - 1, base - 16, rgb(168, 160, 146))
    # lantern + statue of the republic
    c.fill_rect(x - 1, base - 18, x + 1, base - 17, white)
    c.line(x, base - 19, x, base - 21, GOLD)

def draw_morro_castle(c, x, base):
    """El Morro: the harbour fortress — sloped ochre walls with battlements
    and the tall striped lighthouse tower rising behind them."""
    ochre = rgb(198, 158, 104)
    dark = rgb(152, 116, 72)
    width = 24
    x0 = x - width // 2
    # sloped fortress walls — battered profile
    c.fill_rect(x0, base - 5, x0 + width, base, ochre)
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base - 5, ochre)
    c.fill_rect(x0 + width - 4, base - 5, x0 + width, base, dark)
    # battlements
    for bx in range(x0 + 2, x0 + width - 2, 4):
        c.line(bx, base - 7, bx, base - 9, ochre)
    # gun ports
    for gx in range(x0 + 2, x0 + width - 2, 5):
        c.set(gx, base - 3, INK)
    # lighthouse tower rising behind — banded, with lantern
    lx = x + 3
    c.fill_rect(lx - 2, base - 18, lx + 2, base - 7, rgb(232, 224, 208))
    c.line(lx + 2, base - 18, lx + 2, base - 7, dark)
    for by in range(base - 15, base - 8, 4):
        c.line(lx - 2, by, lx + 2, by, dark)
    # lantern room + cap
    c.fill_rect(lx - 1, base - 21, lx + 1, base - 19, GLASS_DARK)
    paint_dome(c, lx, base - 21, 1, rgb(120, 60, 48))
    c.line(lx, base - 22, lx, base - 23, INK)

def draw_gran_teatro(c, x, base):
    """Gran Teatro de La Habana: ornate white wedding-cake facade — corner
    turrets crowned with angel statue groups, arched galleries."""
    white = rgb(240, 236, 228)
    dark = rgb(198, 194, 186)
    width = 20
    x0 = x - width // 2
    # main facade with two arched gallery tiers
    c.fill_rect(x0, base - 10, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 10, x0 + width, base, dark)
    for ax in range(x0 + 2, x0 + width - 3, 5):
        # ground tier arches
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        # upper tier arches
        c.fill_rect(ax, base - 8, ax + 2, base - 6, INK)
        c.set(ax + 1, base - 4, white)
        c.set(ax + 1, base - 8, white)
    # corner turrets rising proud with statue crowns — the signature
    for tx in (x0, x0 + width - 3):
        c.fill_rect(tx, base - 14, tx + 3, base - 10, white)
        c.line(tx + 2, base - 14, tx + 2, base - 10, dark)
        # angel group silhouette — tiny winged figure cluster
        ay = base - 15
        c.set(tx + 1, ay, dark)
        c.line(tx, ay - 1, tx + 2, ay - 1, dark)
        c.set(tx, ay - 2, dark)
        c.set(tx + 2, ay - 2, dark)
    # central parapet sculpture hint
    c.line(x - 1, base - 10, x + 1, base - 12, dark)

def draw_hotel_nacional(c, x, base):
    """Hotel Nacional de Cuba: twin-towered 1930s palatial hotel — long low
    wings stepping up to the twin Spanish-revival towers."""
    cream = rgb(232, 216, 186)
    dark = rgb(188, 172, 142)
    roof = rgb(148, 90, 60)
    width = 30
    x0 = x - width // 2
    # long wings
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.fill_rect(x0 + width - 3, base - 5, x0 + width, base, dark)
    c.line(x0, base - 6, x0 + width, base - 6, roof)
    # window rhythm
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.set(wx, base - 2, GLASS_DARK)
        c.set(wx, base - 4, GLASS_DARK)
    # twin towers with tiled hip caps — the identity
    for tx in (x - 7, x + 4):
        c.fill_rect(tx, base - 12, tx + 3, base, cream)
        c.line(tx + 3, base - 12, tx + 3, base, dark)
        # windows up the tower
        for wy in range(base - 10, base - 1, 3):
            c.set(tx + 1, wy, GLASS_DARK)
        # tiled pyramidal hip cap
        for i in range(3):
            c.line(tx - 1 + i, base - 13 - i, tx + 4 - i, base - 13 - i, roof)
        c.line(tx + 1, base - 16, tx + 1, base - 17, INK)
    # arched central entrance
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)

def draw_jose_marti_memorial(c, x, base):
    """José Martí Memorial: the five-pointed star tower of Revolution Square —
    tapering marble star-plan shaft, lookout bulge near the summit."""
    marble = rgb(226, 222, 212)
    dark = rgb(180, 176, 166)
    height = 26
    top = base - height
    # flared base block
    c.fill_rect(x - 4, base - 3, x + 4, base, marble)
    c.line(x - 4, base - 3, x + 4, base - 3, dark)
    # tapering star shaft — wider low, with edge notch lines
    for i in range(height - 8):
        y = base - 3 - i
        half = max(1, 3 - i // 6)
        c.line(x - half, y, x + half, y, marble)
        c.set(x + half, y, dark)
        if i % 5 == 0:
            c.set(x, y, dark)
    # lookout bulge near the summit
    c.fill_rect(x - 3, top + 3, x + 3, top + 5, marble)
    c.line(x - 3, top + 5, x + 3, top + 5, dark)
    c.fill_rect(x - 2, top + 4, x + 2, top + 4, GLASS_DARK)
    # pointed crown
    for i in range(3):
        span = 1 - i // 2
        c.line(x - span, top + 2 - i, x + span, top + 2 - i, marble)
    c.line(x, top, x, top - 1, marble)

LANDMARKS = [
    ("el-capitolio", draw_capitolio_havana, 22),
    ("morro-castle-havana", draw_morro_castle, 58),
    ("gran-teatro-de-la-habana", draw_gran_teatro, 95),
    ("hotel-nacional-de-cuba", draw_hotel_nacional, 130),
    ("jose-marti-memorial", draw_jose_marti_memorial, 162),
]
