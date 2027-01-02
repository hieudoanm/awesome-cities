"""Bespoke landmark portraits for nanchong — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, INK, hip_roof, rgb


def draw_langzhong_ancient_city(c, x, base):
    """Langzhong Ancient City: the great bend of the jialing river wrapping
    two thousand years of black-tiled roofscape, huaguang tower rising over
    the dense eaves."""
    water = rgb(96, 146, 158)
    roof = rgb(70, 70, 68)
    white = rgb(232, 228, 218)
    timber = rgb(150, 92, 58)
    # the jialing's great bend along the bottom
    c.fill_rect(x - 13, base - 1, x + 13, base, water)
    c.set(x - 6, base - 1, rgb(120, 168, 178))
    c.set(x + 5, base - 1, rgb(120, 168, 178))
    # dense black-tiled roofscape stepping up the bank — overlapping rows
    for row, (y, off) in enumerate(((base - 2, 0), (base - 4, 2))):
        for i, hx in enumerate(range(x - 11 + off, x + 9, 4)):
            c.fill_rect(hx, y - 1, hx + 3, y, white)
            c.fill_poly([(hx - 1, y - 1), (hx + 1, y - 2), (hx + 4, y - 1)], roof)
    # huaguang tower rising over the rooftops — triple-eaved timber tower
    c.fill_rect(x + 4, base - 8, x + 8, base - 4, timber)
    hip_roof(c, x + 3, x + 9, base - 8, 2, rgb(96, 96, 92))
    c.fill_rect(x + 5, base - 11, x + 7, base - 9, timber)
    hip_roof(c, x + 4, x + 8, base - 11, 2, rgb(96, 96, 92))
    c.set(x + 6, base - 13, GOLD)


def draw_nanchong_museum(c, x, base):
    """Nanchong Museum: the silk city's civic museum — broad horizontal
    galleries wrapped in a woven screen recalling silk cloth, deep cornice."""
    stone = rgb(210, 204, 192)
    dark = rgb(152, 146, 134)
    silk = rgb(226, 210, 176)
    width = 18
    x0 = x - width // 2
    # gallery mass
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, stone)
    # woven silk screen texture — crosshatch band across the facade
    for px in range(x0 + 2, x0 + width - 2, 2):
        c.line(px, base - 5, px + 1, base - 3, silk)
    for px in range(x0 + 2, x0 + width - 2, 2):
        c.line(px + 1, base - 5, px, base - 3, rgb(200, 184, 150))
    # deep cornice slab
    c.fill_rect(x0, base - 6, x0 + width, base - 5, rgb(120, 122, 118))
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # recessed entry
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def draw_nanchong_sports_center_stadium(c, x, base):
    """Nanchong Sports Center Stadium: the jialing-bend arena — yellow seat
    bowl, white tensile canopy petals swept like oars around the rim."""
    concrete = rgb(200, 196, 188)
    dark = rgb(140, 140, 136)
    yellow = rgb(214, 178, 60)
    shell = rgb(238, 238, 232)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 3, base - 5, x0 + width - 3, base - 4, yellow)
    c.fill_rect(x - 6, base - 3, x + 6, base - 1, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # swept oar-blade canopy petals — angled white blades around the rim
    for px in range(x0 + 3, x0 + width - 4, 5):
        c.fill_poly([(px, base - 6), (px + 3, base - 9), (px + 5, base - 6)], shell)
        c.line(px, base - 6, px + 3, base - 9, dark)
    # slim pylons
    for fx in (x - 12, x + 12):
        c.line(fx, base - 4, fx, base - 10, dark)
        c.set(fx, base - 10, rgb(255, 240, 180))


def draw_nanchong_confucius_temple(c, x, base):
    """Nanchong Confucius Temple: the northern-sichuan wenmiao — dacheng
    hall behind its carved stone lingxing gate, red walls, old cypress."""
    red = rgb(178, 60, 42)
    dark = rgb(120, 42, 30)
    roof = rgb(96, 96, 92)
    stone = rgb(206, 200, 188)
    cypress = rgb(74, 106, 66)
    width = 14
    x0 = x - width // 2
    # the stone lingxing gate in front — three gateways on pillars
    for gx in (x - 8, x - 5, x + 4, x + 7):
        c.line(gx, base, gx, base - 4, stone)
    c.line(x - 8, base - 4, x - 5, base - 4, stone)
    c.line(x + 4, base - 4, x + 7, base - 4, stone)
    c.set(x - 6, base - 5, stone)
    c.set(x + 5, base - 5, stone)
    # dacheng hall behind — red walls, grey double-eave roof
    c.fill_rect(x0 + 3, base - 5, x0 + width - 3, base - 1, red)
    c.fill_rect(x - 1, base - 3, x + 1, base - 1, dark)
    hip_roof(c, x0 + 2, x0 + width - 2, base - 5, 2, roof)
    c.line(x0 + 4, base - 8, x0 + width - 4, base - 8, rgb(70, 70, 66))
    # old cypress at the corner
    c.line(x + 9, base, x + 9, base - 3, rgb(96, 70, 40))
    c.fill_ellipse(x + 9, base - 5, 2, 2, cypress)


def draw_white_pagoda_nanchong(c, x, base):
    """White Pagoda of Nanchong: the sui-dynasty wuliang pagoda on heming
    hill — thirteen dense white-plastered eaves on the square brick shaft,
    pale against the sky."""
    white = rgb(236, 232, 222)
    shade = rgb(196, 190, 178)
    dark = rgb(120, 116, 108)
    green = rgb(96, 128, 78)
    # heming hill knoll beneath
    c.fill_poly([(x - 8, base), (x, base - 3), (x + 8, base)], green)
    # thirteen dense white eaves on the tapering square shaft
    y = base - 2
    half = 4
    for storey in range(10):
        # narrow plaster body band
        c.fill_rect(x - half + 1, y - 1, x + half - 1, y, white)
        # wide thin eave — the dense white rhythm
        c.fill_rect(x - half - 1, y - 2, x + half + 1, y - 1, white)
        c.line(x - half - 1, y - 1, x + half + 1, y - 1, shade)
        y -= 2
        if storey in (2, 5, 7):
            half -= 1 if half > 2 else 0
    # slender finial
    c.line(x, y, x, y - 3, dark)
    c.set(x, y - 4, GOLD)


BESPOKE = {
    "nanchong": [
        ("langzhong-ancient-city", draw_langzhong_ancient_city, 20),
        ("nanchong-museum", draw_nanchong_museum, 56),
        ("nanchong-sports-center-stadium", draw_nanchong_sports_center_stadium, 94),
        ("nanchong-confucius-temple", draw_nanchong_confucius_temple, 130),
        ("white-pagoda-nanchong", draw_white_pagoda_nanchong, 162),
    ]
}
