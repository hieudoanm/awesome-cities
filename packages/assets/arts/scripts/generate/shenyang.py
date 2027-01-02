"""Bespoke landmark portraits for shenyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, IMPERIAL_YELLOW, INK, RED_WALL, hip_roof, rgb


def draw_mukden_palace(c, x, base):
    """Mukden Palace: the qing dynasty's manchu palace — red walls, the octagonal
    Dazheng hall with golden finial among yellow roofs."""
    # octagonal dazheng hall — flared skirt roof
    y = base - 3
    c.fill_rect(x - 4, y - 3, x + 4, y, RED_WALL)
    c.fill_rect(x - 1, y - 2, x + 1, y, INK)
    hip_roof(c, x - 6, x + 6, y - 3, 3, IMPERIAL_YELLOW)
    hip_roof(c, x - 4, x + 4, y - 5, 2, IMPERIAL_YELLOW)
    c.set(x, y - 7, GOLD)
    # flanking palace roofs
    for ox in (-8, 6):
        c.fill_rect(x + ox, base - 3, x + ox + 2, base, RED_WALL)
        hip_roof(c, x + ox - 1, x + ox + 3, base - 3, 2, IMPERIAL_YELLOW, ridge=False)
    c.fill_rect(x - 9, base - 1, x + 9, base, rgb(160, 62, 46))


def draw_zhao_mausoleum(c, x, base):
    """Zhao Mausoleum: hong taiji's tomb city — red walled square city with
    corner towers and the great gate hall, the pine-covered treasure mound
    rising behind, stone animals lining the spirit way."""
    red = rgb(158, 60, 44)
    dark = rgb(120, 44, 32)
    tile = rgb(206, 166, 62)
    pine = rgb(58, 102, 60)
    stone = rgb(196, 188, 172)
    # treasure mound behind the walls, crowned with ancient pine domes
    c.fill_circle(x + 5, base - 8, 5, rgb(140, 122, 92))
    for px, pr in ((x + 3, 2), (x + 6, 2), (x + 8, 1)):
        c.fill_circle(px, base - 11, pr, pine)
    # the walled square city — long red wall with crenellated crown
    c.fill_rect(x - 13, base - 5, x + 13, base, red)
    for mx in range(x - 13, x + 14, 2):
        c.set(mx, base - 6, red)
    # corner towers with yellow caps
    for tx in (x - 13, x + 12):
        c.fill_rect(tx, base - 8, tx + 1, base - 5, red)
        c.fill_poly([(tx - 1, base - 8), (tx + 1, base - 10), (tx + 2, base - 8)], tile)
    # central gate hall — archway under a yellow double roof
    c.fill_rect(x - 2, base - 3, x + 2, base, INK)
    c.fill_rect(x - 3, base - 8, x + 3, base - 5, red)
    c.fill_poly([(x - 4, base - 8), (x, base - 11), (x + 4, base - 8)], tile)
    # spirit-way stone animals before the wall
    for ax in (x - 11, x + 9):
        c.fill_rect(ax, base - 2, ax + 2, base, stone)
        c.set(ax, base - 3, stone)


def draw_shenyang_tv_tower(c, x, base):
    """Shenyang TV Tower: the 305m concrete needle — tapering grey shaft,
    multi-storey observation pod flaring like a lantern, long antenna
    lance above liaoning's skyline."""
    shaft = rgb(172, 170, 162)
    dark = rgb(128, 126, 118)
    glass = rgb(120, 156, 182)
    # tapering shaft
    for dy in range(14):
        spread = 2 - dy // 8
        y = base - dy
        c.line(x - spread, y, x + spread, y, shaft)
    # collar ring then the flaring pod
    c.fill_rect(x - 2, base - 15, x + 2, base - 14, dark)
    c.fill_rect(x - 4, base - 19, x + 4, base - 15, glass)
    c.line(x - 4, base - 19, x + 4, base - 19, dark)
    c.line(x - 4, base - 15, x + 4, base - 15, dark)
    c.fill_rect(x - 3, base - 21, x + 3, base - 19, shaft)
    # second smaller pod and antenna
    c.fill_rect(x - 2, base - 23, x + 2, base - 21, glass)
    c.line(x, base - 23, x, base - 29, dark)
    c.set(x, base - 30, dark)


def draw_shenyang_olympic_stadium(c, x, base):
    """Shenyang Olympic Stadium: the crystal crown — twin sweeping curved
    steel roof shells arching over the bowl like opening wings, glassy
    outer wall beneath."""
    concrete = rgb(176, 172, 158)
    dark = rgb(96, 100, 96)
    shell = rgb(216, 222, 228)
    green = rgb(74, 140, 80)
    glass = rgb(130, 162, 188)
    # glassy bowl base
    c.fill_ellipse(x, base - 3, 12, 4, glass)
    c.fill_ellipse(x, base - 3, 9, 3, green)
    c.fill_rect(x - 8, base - 3, x + 8, base - 1, green)
    # the two great wing shells — mirrored arcs meeting near the crown
    c.fill_poly([(x - 13, base - 5), (x - 9, base - 11), (x - 1, base - 14), (x + 1, base - 10), (x - 5, base - 7), (x - 12, base - 4)], shell)
    c.fill_poly([(x + 13, base - 5), (x + 9, base - 11), (x + 1, base - 14), (x - 1, base - 10), (x + 5, base - 7), (x + 12, base - 4)], shell)
    c.line(x - 9, base - 11, x - 1, base - 14, dark)
    c.line(x + 9, base - 11, x + 1, base - 14, dark)


def draw_south_tower_shenyang(c, x, base):
    """South Tower Shenyang: the white tibetan dagoba of guangci temple —
    plastered bell-shaped chorten on its tiered square base, ringed spire
    of thirteen wheels crowning the dome."""
    white = rgb(238, 234, 222)
    shade_w = rgb(198, 194, 182)
    gold = rgb(206, 166, 62)
    # tiered square base
    c.fill_rect(x - 6, base - 2, x + 6, base, white)
    c.fill_rect(x - 5, base - 4, x + 5, base - 2, white)
    c.line(x - 6, base - 2, x + 6, base - 2, shade_w)
    c.line(x - 5, base - 4, x + 5, base - 4, shade_w)
    # bell-shaped dome body
    c.fill_circle(x, base - 8, 4, white)
    c.fill_rect(x - 4, base - 8, x + 4, base - 4, white)
    c.line(x - 4, base - 6, x + 4, base - 6, shade_w)
    # small harmika box and the ringed spire
    c.fill_rect(x - 1, base - 13, x + 1, base - 11, white)
    for ry in range(base - 14, base - 19, -1):
        spread = 2 - (base - 14 - ry) // 3
        c.line(x - spread, ry, x + spread, ry, gold)
    c.set(x, base - 20, gold)


BESPOKE = {
    "shenyang": [
        ("mukden-palace", draw_mukden_palace, 20),
        ("zhao-mausoleum", draw_zhao_mausoleum, 56),
        ("shenyang-tv-tower", draw_shenyang_tv_tower, 94),
        ("shenyang-olympic-stadium", draw_shenyang_olympic_stadium, 130),
        ("south-tower-shenyang", draw_south_tower_shenyang, 162),
    ]
}
