"""Bespoke landmark portraits for harbin — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD, IMPERIAL_YELLOW, INK, RED_WALL,
    grand_theatre, monument_column, rgb, stadium_bowl,
    temple_hall, GREY_TILE, TEMPLE_GREEN, WHITE_WALL,
)


def draw_saint_sophia_cathedral_harbin(c, x, base):
    """Saint Sophia Cathedral Harbin: the russian orthodox brick basilica — red
    brick mass, great green onion dome with cross, four satellite domes."""
    brick = rgb(160, 84, 60)
    onion = rgb(60, 130, 90)
    c.fill_rect(x - 7, base - 6, x + 7, base, brick)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 5, wx + 1, base - 3, INK)
        c.set(wx, base - 6, INK)
    # central onion dome on tall drum
    c.fill_rect(x - 1, base - 9, x + 1, base - 6, brick)
    c.fill_circle(x, base - 11, 2, onion)
    c.set(x, base - 13, onion)
    c.line(x, base - 14, x, base - 16, GOLD)
    c.set(x, base - 15, GOLD)
    # satellite cupolas
    for dx in (-5, 5):
        c.fill_rect(x + dx, base - 8, x + dx + 1, base - 6, brick)
        c.fill_circle(x + dx, base - 9, 1, onion)
        c.set(x + dx, base - 11, GOLD)


def draw_harbin_flood_control_monument(c, x, base):
    """Flood Control Monument: Songhua riverfront memorial — central
    obelisk embraced by a semicircular colonnade."""
    stone = rgb(198, 190, 172)
    dark = rgb(142, 136, 120)
    # curved colonnade as two wings of columns
    for wx in range(x - 9, x + 10, 3):
        if wx != x:
            c.line(wx, base, wx, base - 5, stone)
    c.line(x - 9, base - 5, x + 9, base - 5, stone)
    c.line(x - 9, base, x + 9, base, dark)
    # central victory obelisk on stepped base
    c.fill_rect(x - 2, base - 2, x + 2, base, stone)
    c.fill_rect(x - 1, base - 11, x + 1, base - 2, stone)
    c.fill_poly([(x - 1, base - 11), (x, base - 14), (x + 1, base - 11)], stone)
    c.set(x, base - 15, GOLD)


def draw_harbin_ice_lantern_pavilion(c, x, base):
    """Harbin Ice Lantern pavilion: a crystalline pagoda of glowing ice —
    cyan translucent tiers edged in magenta and gold."""
    ice = rgb(126, 210, 224)
    ice_dark = rgb(72, 150, 178)
    pink = rgb(214, 92, 160)
    # stacked faceted ice tiers
    widths = (9, 7, 5)
    y = base
    for i, w in enumerate(widths):
        c.fill_rect(x - w // 2, y - 3, x + w // 2, y, ice)
        c.line(x - w // 2, y - 3, x - w // 2, y, ice_dark)
        c.fill_poly([(x - w // 2 - 1, y - 3), (x, y - 5), (x + w // 2 + 1, y - 3)], rgb(178, 232, 238))
        c.set(x - w // 2 - 1, y - 4, pink)
        c.set(x + w // 2 + 1, y - 4, pink)
        y -= 5
    c.line(x, y, x, y - 1, ice_dark)
    c.set(x, y - 2, GOLD)


def draw_harbin_grand_theatre(c, x, base):
    """Harbin Grand Theatre: MAD's wind-sculpted white snowdrift — two
    fluid aluminium volumes looping around a glass cleft."""
    white = rgb(236, 238, 238)
    shade_col = rgb(184, 192, 194)
    glass = rgb(96, 164, 190)
    # large sweeping volume
    c.fill_poly([(x - 12, base), (x - 9, base - 8), (x - 3, base - 12), (x + 1, base - 8), (x + 3, base)], white)
    # smaller curling volume and tail
    c.fill_poly([(x, base), (x + 2, base - 7), (x + 8, base - 9), (x + 12, base - 5), (x + 11, base)], white)
    # crystalline glass cleft between the two
    c.fill_poly([(x - 1, base), (x, base - 8), (x + 2, base)], glass)
    c.line(x - 9, base - 8, x - 3, base - 12, shade_col)
    c.line(x + 2, base - 7, x + 8, base - 9, shade_col)


def draw_harbin_international_stadium(c, x, base):
    """Harbin International Stadium: a silver winterized oval — smooth
    enclosed shell, blue seating slit, snow-white roof cap."""
    silver = rgb(194, 200, 204)
    dark = rgb(134, 142, 148)
    blue = rgb(54, 104, 170)
    width = 28
    x0 = x - width // 2
    # smooth enclosed exterior rather than open concrete tiers
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base, silver)
    c.fill_poly([(x0 + 2, base - 7), (x - 6, base - 10), (x + 7, base - 10), (x0 + width - 2, base - 7)], rgb(228, 230, 230))
    c.line(x0 + 3, base - 4, x0 + width - 3, base - 4, blue)
    for px in range(x0 + 4, x0 + width - 3, 4):
        c.line(px, base - 7, px, base - 1, dark)
    c.line(x0 + 2, base - 7, x0 + width - 2, base - 7, dark)


BESPOKE = {
    "harbin": [
        ("saint-sophia-cathedral-harbin", draw_saint_sophia_cathedral_harbin, 20),
        ("harbin-flood-control-monument", draw_harbin_flood_control_monument, 56),
        ("harbin-ice-lantern-pavilion", draw_harbin_ice_lantern_pavilion, 94),
        ("harbin-grand-theatre", draw_harbin_grand_theatre, 130),
        ("harbin-international-stadium", draw_harbin_international_stadium, 162),
    ]
}
