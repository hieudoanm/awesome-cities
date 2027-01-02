"""Bespoke landmark portraits for changzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, GREY_TILE, IMPERIAL_YELLOW, INK, RED_WALL, hip_roof, rgb


def draw_tianning_pagoda(c, x, base):
    """Tianning Pagoda: the world's tallest pagoda — thirteen dense tiers of ornate
    eaves tapering to the golden finial, red pillars between."""
    w = 8
    y = base
    for _ in range(9):
        c.fill_rect(x - w // 2, y - 1, x + w // 2, y, RED_WALL)
        hip_roof(
            c, x - w // 2 - 1, x + w // 2 + 1, y - 1, 1, IMPERIAL_YELLOW, ridge=False
        )
        y -= 2
        w = max(2, w - 1)
    c.line(x, y, x, y - 2, INK)
    c.set(x, y - 3, GOLD)


def draw_tianning_temple(c, x, base):
    """Tianning Temple: the great chan monastery — golden-yellow walls of the
    mahavira hall under twin sweeping roofs, the bronze incense tripod in
    the courtyard before the steps."""
    yellow = rgb(214, 172, 84)
    dark = rgb(158, 124, 56)
    tile = rgb(96, 94, 90)
    bronze = rgb(120, 100, 58)
    # wide hall body with column shadows
    c.fill_rect(x - 9, base - 7, x + 9, base, yellow)
    for cx in range(x - 8, x + 9, 4):
        c.line(cx, base - 7, cx, base, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # lower great eave
    c.fill_poly([(x - 11, base - 7), (x, base - 10), (x + 11, base - 7)], tile)
    c.set(x - 12, base - 8, tile)
    c.set(x + 12, base - 8, tile)
    # upper storey + second sweep
    c.fill_rect(x - 6, base - 12, x + 6, base - 10, yellow)
    c.fill_poly([(x - 8, base - 12), (x, base - 15), (x + 8, base - 12)], tile)
    c.set(x - 9, base - 13, tile)
    c.set(x + 9, base - 13, tile)
    c.line(x, base - 15, x, base - 16, GOLD)
    # courtyard incense tripod in front
    c.fill_circle(x - 12, base - 2, 2, bronze)
    c.line(x - 13, base, x - 13, base - 1, bronze)
    c.line(x - 11, base, x - 11, base - 1, bronze)


def draw_changzhou_museum(c, x, base):
    """Changzhou Museum: the lakeside civic museum — long low white mass split
    by a recessed glass spine, floating roof plane over the entrance."""
    white = rgb(230, 228, 220)
    dark = rgb(160, 156, 146)
    glass = rgb(104, 146, 178)
    # long low mass
    c.fill_rect(x - 13, base - 6, x + 13, base, white)
    c.line(x - 13, base - 6, x + 13, base - 6, dark)
    # recessed glass spine splitting the mass
    c.fill_rect(x - 2, base - 6, x + 2, base, glass)
    for wy in range(base - 5, base, 2):
        c.line(x - 2, wy, x + 2, wy, rgb(70, 100, 130))
    # floating roof plane cantilevering past the walls
    c.fill_rect(x - 15, base - 8, x + 15, base - 6, white)
    c.line(x - 15, base - 8, x + 15, base - 8, dark)
    # slit windows either side of the spine
    for wx in (x - 10, x - 6, x + 5, x + 9):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, INK)


def draw_changzhou_olympic_sports_centre(c, x, base):
    """Changzhou Olympic Sports Centre: the oval ring with its sweeping
    crescent steel roof lifting over the main stand, open at the far side,
    red track around the green pitch."""
    concrete = rgb(176, 172, 158)
    dark = rgb(96, 100, 96)
    shell = rgb(220, 216, 206)
    green = rgb(74, 140, 80)
    rust = rgb(172, 90, 54)
    # bowl with track and field
    c.fill_ellipse(x, base - 4, 13, 4, concrete)
    c.fill_ellipse(x, base - 4, 10, 3, rust)
    c.fill_ellipse(x, base - 4, 7, 2, green)
    c.fill_rect(x - 6, base - 4, x + 6, base - 3, green)
    # the crescent roof sweeping over one side only
    c.fill_poly([(x - 12, base - 6), (x - 6, base - 12), (x + 4, base - 11), (x + 8, base - 7), (x, base - 8), (x - 8, base - 7)], shell)
    c.line(x - 6, base - 12, x + 4, base - 11, dark)
    # twin slim floodlight masts at the open end
    for fx in (x + 10, x + 14):
        c.line(fx, base - 5, fx, base - 12, dark)
        c.set(fx, base - 13, GOLD)


def draw_hongmei_pavilion(c, x, base):
    """Hongmei Pavilion: the red-plum park pavilion — whitewashed jiangnan
    columns under a dark upswept double eave at the water's edge, a plum
    branch reddening beside it."""
    white = rgb(238, 236, 228)
    tile = rgb(88, 86, 82)
    plum = rgb(190, 70, 80)
    water = rgb(96, 140, 170)
    dark = rgb(120, 70, 50)
    # water edge
    c.fill_rect(x - 14, base - 1, x + 14, base, water)
    # platform over the water
    c.fill_rect(x - 6, base - 2, x + 6, base - 1, rgb(190, 182, 166))
    # white columns and open rails
    for cx in (x - 4, x + 3):
        c.fill_rect(cx, base - 6, cx + 1, base - 2, white)
    # dark timber body between columns
    c.fill_rect(x - 4, base - 5, x + 4, base - 4, dark)
    # double upswept eaves — the jiangnan flourish
    c.fill_poly([(x - 7, base - 6), (x, base - 9), (x + 7, base - 6)], tile)
    c.set(x - 8, base - 7, tile)
    c.set(x + 8, base - 7, tile)
    c.fill_poly([(x - 4, base - 9), (x, base - 12), (x + 4, base - 9)], tile)
    c.set(x - 5, base - 10, tile)
    c.set(x + 5, base - 10, tile)
    c.set(x, base - 12, GOLD)
    # plum branch — diagonal with red blossom dots
    c.line(x + 8, base - 2, x + 12, base - 8, rgb(100, 74, 50))
    for bx, by in ((x + 9, base - 4), (x + 10, base - 6), (x + 11, base - 7), (x + 12, base - 5)):
        c.set(bx, by, plum)


BESPOKE = {
    "changzhou": [
        ("tianning-pagoda", draw_tianning_pagoda, 20),
        ("tianning-temple", draw_tianning_temple, 56),
        ("changzhou-museum", draw_changzhou_museum, 94),
        ("changzhou-olympic-sports-centre", draw_changzhou_olympic_sports_centre, 130),
        ("hongmei-pavilion", draw_hongmei_pavilion, 162),
    ]
}
