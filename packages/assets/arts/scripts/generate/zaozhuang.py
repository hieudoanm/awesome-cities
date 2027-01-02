"""Bespoke landmark portraits for zaozhuang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, INK, hip_roof, rgb


def draw_taierzhuang_ancient_city(c, x, base):
    """Taierzhuang Ancient City: the grand-canal water town rebuilt from
    the 1938 battle's ashes — whitewashed merchant houses over dark canal
    water, the tall dougong gate tower at the wharf."""
    water = rgb(70, 110, 130)
    white = rgb(232, 228, 218)
    roof = rgb(70, 70, 68)
    timber = rgb(150, 92, 58)
    red = rgb(178, 60, 42)
    # the grand canal — dark wide water
    c.fill_rect(x - 13, base - 1, x + 13, base, water)
    c.set(x - 5, base - 1, rgb(96, 140, 158))
    # whitewashed merchant houses stepping along the wharf
    for i, hx in enumerate((x - 12, x - 8, x - 4)):
        hh = 3 + (i % 2)
        c.fill_rect(hx, base - hh - 1, hx + 3, base - 1, white)
        c.fill_poly([(hx - 1, base - hh - 1), (hx + 1, base - hh - 2), (hx + 4, base - hh - 1)], roof)
        # red lanterns under the eaves — the canal town's nights
        c.set(hx + 1, base - hh, red)
    # the tall dougong gate tower at the wharf — bracketed multi-eave tower
    c.fill_rect(x + 3, base - 6, x + 7, base - 1, timber)
    hip_roof(c, x + 2, x + 8, base - 6, 2, roof)
    c.fill_rect(x + 4, base - 9, x + 6, base - 7, timber)
    hip_roof(c, x + 3, x + 7, base - 9, 2, roof)
    c.set(x + 5, base - 11, GOLD)
    # high stone arch bridge crossing right
    c.fill_poly([(x + 8, base - 1), (x + 10, base - 3), (x + 12, base - 1)], rgb(196, 190, 178))


def draw_zaozhuang_museum(c, x, base):
    """Zaozhuang Museum: the coal-city museum — dark stone mass split by a
    glazed rift, the railway-memory horizontal lines of the taizao line."""
    darkstone = rgb(96, 94, 90)
    dark = rgb(64, 62, 58)
    glass = rgb(108, 142, 160)
    width = 18
    x0 = x - width // 2
    # dark coal-stone mass
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, darkstone)
    # horizontal strata lines — coal seams and railway memory
    for wy in range(base - 4, base, 2):
        c.line(x0 + 1, wy, x0 + width - 1, wy, dark)
    # glazed rift splitting the mass
    c.fill_rect(x - 1, base - 5, x + 1, base, glass)
    c.line(x - 1, base - 5, x - 1, base, dark)
    c.line(x + 1, base - 5, x + 1, base, dark)
    # cantilevered cap slab
    c.fill_rect(x0, base - 6, x0 + width, base - 5, rgb(120, 118, 112))


def draw_zaozhuang_sports_center_stadium(c, x, base):
    """Zaozhuang Sports Center Stadium: the southern-shandong arena —
    red seat bowl, winged white canopy rising at both touchlines."""
    concrete = rgb(200, 196, 188)
    dark = rgb(140, 140, 136)
    red = rgb(196, 60, 48)
    shell = rgb(238, 238, 232)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 3, base - 5, x0 + width - 3, base - 4, red)
    c.fill_rect(x - 6, base - 3, x + 6, base - 1, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # twin rising wing canopies on the touchlines
    c.fill_poly([(x - 12, base - 6), (x - 8, base - 10), (x - 2, base - 6)], shell)
    c.fill_poly([(x + 2, base - 6), (x + 8, base - 10), (x + 12, base - 6)], shell)
    c.line(x - 12, base - 6, x - 8, base - 10, dark)
    c.line(x + 8, base - 10, x + 12, base - 6, dark)


def draw_baoduguang_temple(c, x, base):
    """Baodu Gu Temple: the flat-topped mesa of southern shandong — sheer
    cliff sides rising to the level summit where the temple perches,
    stair path cut into the scarp."""
    rock = rgb(168, 148, 120)
    dark = rgb(124, 106, 82)
    green = rgb(96, 128, 78)
    red = rgb(178, 60, 42)
    roof = rgb(96, 96, 92)
    # the sheer mesa — vertical cliffs, dead-flat summit
    c.fill_poly([(x - 10, base), (x - 7, base - 9), (x + 7, base - 9), (x + 10, base)], rock)
    c.line(x - 7, base - 9, x + 7, base - 9, green)
    # scarp face shading and the zigzag stair
    c.line(x - 6, base - 8, x - 4, base - 2, dark)
    c.line(x - 4, base - 8, x - 5, base - 1, rgb(232, 228, 218))
    # the tiny temple on the summit table — red walls, grey hip roof
    c.fill_rect(x - 2, base - 12, x + 2, base - 9, red)
    hip_roof(c, x - 3, x + 3, base - 12, 2, roof)
    c.set(x, base - 14, GOLD)


def draw_qingtan_temple(c, x, base):
    """Qingtan Temple: the monastery lost in its ancient sandalwood grove —
    gnarled thousand-year qingtan trees twisting over grey temple roofs in
    the mountain valley."""
    grey = rgb(158, 156, 150)
    roof = rgb(96, 96, 92)
    trunk = rgb(120, 96, 64)
    leaf = rgb(96, 128, 78)
    width = 18
    x0 = x - width // 2
    # temple roofs half-hidden in the grove
    c.fill_rect(x0 + 4, base - 3, x0 + 10, base, grey)
    hip_roof(c, x0 + 3, x0 + 11, base - 3, 2, roof)
    c.fill_rect(x0 + 11, base - 2, x0 + width - 1, base, grey)
    hip_roof(c, x0 + 10, x0 + width, base - 2, 2, roof)
    # gnarled ancient qingtan trunks twisting over the roofs
    c.line(x - 6, base, x - 5, base - 4, trunk)
    c.line(x - 5, base - 4, x - 7, base - 6, trunk)
    c.line(x - 5, base - 4, x - 3, base - 7, trunk)
    c.fill_ellipse(x - 6, base - 8, 3, 2, leaf)
    c.fill_ellipse(x - 2, base - 8, 2, 1, leaf)
    c.line(x + 6, base, x + 7, base - 5, trunk)
    c.line(x + 7, base - 5, x + 9, base - 6, trunk)
    c.fill_ellipse(x + 8, base - 7, 2, 2, leaf)


BESPOKE = {
    "zaozhuang": [
        ("taierzhuang-ancient-city", draw_taierzhuang_ancient_city, 20),
        ("zaozhuang-museum", draw_zaozhuang_museum, 56),
        ("zaozhuang-sports-center-stadium", draw_zaozhuang_sports_center_stadium, 94),
        ("baoduguang-temple", draw_baoduguang_temple, 130),
        ("qingtan-temple", draw_qingtan_temple, 162),
    ]
}
