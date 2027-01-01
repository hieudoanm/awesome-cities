"""Bespoke landmark portraits for Shanghai — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, rgb


CITY_ID = "shanghai"


def draw_oriental_pearl(c, x, base):
    """Oriental Pearl Tower: the twin magenta spheres threaded on a concrete
    needle — big lower sphere on slanted tripod legs, smaller upper sphere,
    antenna spike."""
    magenta = rgb(196, 112, 150)
    dark = rgb(158, 84, 116)
    concrete = rgb(196, 192, 186)
    height = 44
    top = base - height
    # three slanted tripod legs
    c.line(x - 6, base, x - 1, base - 10, concrete)
    c.line(x + 6, base, x + 1, base - 10, concrete)
    c.line(x, base, x, base - 10, concrete)
    # lower big sphere — the pearl
    c.fill_circle(x, base - 13, 5, magenta)
    c.line(x - 3, base - 16, x + 3, base - 16, dark)
    c.line(x - 4, base - 13, x + 4, base - 13, dark)
    # slim shaft
    c.fill_rect(x - 1, base - 27, x + 1, base - 18, concrete)
    # upper small sphere
    c.fill_circle(x, base - 30, 3, magenta)
    c.line(x - 2, base - 30, x + 2, base - 30, dark)
    # capsule + antenna
    c.fill_rect(x - 1, base - 36, x + 1, base - 33, concrete)
    c.line(x, base - 36, x, top, dark)
    c.set(x, top - 1, rgb(226, 96, 96))

def draw_shanghai_tower(c, x, base):
    """Shanghai Tower: the twisting glass dragon — tapering megatall whose
    silhouette spirals as it rises, rounded asymmetric shoulders."""
    glass = rgb(148, 182, 204)
    dark = rgb(108, 142, 164)
    light = rgb(196, 218, 230)
    height = 48
    top = base - height
    # twisting taper — each floor slab rotated slightly, rendered as a
    # shifting asymmetric bulge
    for i in range(height - 4):
        y = base - i
        half = max(3, 7 - i // 7)
        lean = (i // 6) % 2 if i < height // 2 else -((i // 6) % 2)
        c.line(x - half + lean, y, x + half + lean, y, glass)
        c.set(x - half + lean, y, dark)
        c.set(x + half + lean, y, light)
    # spiral mullion banding
    for wy in range(base - 4, top + 6, -5):
        half = max(3, 7 - (base - wy) // 7)
        lean = ((base - wy) // 6) % 2 if (base - wy) < height // 2 else -(((base - wy) // 6) % 2)
        c.line(x - half + lean, wy, x + half + lean, wy, dark)
    # crown notch
    c.fill_rect(x - 2, top + 1, x + 1, top + 3, glass)
    c.line(x, top, x, top - 2, dark)

def draw_yu_garden(c, x, base):
    """Yu Garden pavilion: the Jiangnan scholar cluster — white plaster
    walls, deep grey tile roofs with dramatic swallow-tail corners swept
    high, a two-tier pavilion over water."""
    wall = rgb(232, 228, 218)
    tile = rgb(86, 90, 96)
    dark = rgb(64, 68, 74)
    red = rgb(148, 70, 50)
    # lower wing — white wall with dark lattice windows
    c.fill_rect(x - 12, base - 5, x - 2, base, wall)
    c.fill_rect(x - 9, base - 4, x - 5, base - 1, dark)
    # wing roof with swept corners
    c.fill_poly([(x - 13, base - 5), (x - 7, base - 9), (x - 1, base - 5)], tile)
    c.set(x - 14, base - 7, tile)
    c.set(x, base - 7, tile)
    # main two-tier pavilion
    c.fill_rect(x - 1, base - 6, x + 9, base, wall)
    for wx in (x + 2, x + 6):
        c.line(wx, base - 5, wx, base - 1, red)
    # lower eave swept wide
    c.fill_rect(x - 2, base - 8, x + 10, base - 6, tile)
    c.set(x - 3, base - 9, tile)
    c.set(x + 11, base - 9, tile)
    # upper chamber
    c.fill_rect(x + 1, base - 12, x + 7, base - 8, wall)
    c.line(x + 3, base - 11, x + 3, base - 9, dark)
    c.line(x + 5, base - 11, x + 5, base - 9, dark)
    # crown roof — high-swallowed corners, the signature flourish
    c.fill_poly([(x, base - 12), (x + 4, base - 16), (x + 8, base - 12)], tile)
    c.line(x - 1, base - 13, x - 2, base - 15, tile)
    c.line(x + 9, base - 13, x + 10, base - 15, tile)
    c.set(x + 4, base - 17, GOLD)

def draw_jingan_temple(c, x, base):
    """Jing'an Temple: the golden Tang-style halls — stacked hip roofs in
    gilt tile over dark timber, the tall central hall rising above the
    courtyard wings."""
    gold = rgb(214, 166, 62)
    dark = rgb(172, 128, 40)
    timber = rgb(110, 66, 44)
    red = rgb(150, 60, 42)
    # courtyard wings
    for wing in (x - 12, x + 6):
        c.fill_rect(wing, base - 5, wing + 6, base, timber)
        c.fill_poly([(wing - 1, base - 5), (wing + 3, base - 9), (wing + 7, base - 5)], gold)
    # central tall hall — three stacked roofs
    c.fill_rect(x - 5, base - 8, x + 5, base, red)
    for wx in range(x - 3, x + 4, 2):
        c.line(wx, base - 7, wx, base - 1, timber)
    # lowest eave
    c.fill_rect(x - 7, base - 10, x + 7, base - 8, gold)
    c.set(x - 8, base - 11, gold)
    c.set(x + 8, base - 11, gold)
    # middle chamber + eave
    c.fill_rect(x - 4, base - 13, x + 4, base - 10, timber)
    c.fill_rect(x - 6, base - 15, x + 6, base - 13, gold)
    c.set(x - 7, base - 16, gold)
    c.set(x + 7, base - 16, gold)
    # crown hall + hip roof
    c.fill_rect(x - 3, base - 18, x + 3, base - 15, red)
    c.fill_poly([(x - 5, base - 18), (x, base - 23), (x + 5, base - 18)], gold)
    c.line(x - 5, base - 18, x, base - 23, dark)
    c.line(x + 5, base - 18, x, base - 23, dark)
    c.set(x, base - 24, GOLD)

def draw_shanghai_stadium(c, x, base):
    """Shanghai Stadium: the saddle-roofed oval — white cantilevered ring
    roof slung from four tall masts, open bowl beneath."""
    white = rgb(228, 230, 232)
    dark = rgb(184, 188, 194)
    # bowl
    c.fill_rect(x - 13, base - 5, x + 13, base, white)
    c.line(x - 13, base - 3, x + 13, base - 3, dark)
    c.fill_rect(x - 11, base - 6, x + 11, base - 5, rgb(120, 126, 136))
    # saddle roof — dips at the sides, peaks over the stands
    for i in range(27):
        t = i / 26.0
        rx = x - 13 + i
        ry = int(round(base - 7 - 2 * ((2 * t - 1) ** 2)))
        c.set(rx, ry, white)
        c.set(rx, ry - 1, white)
    # four slim masts with cable stays
    for mx in (x - 11, x + 11):
        c.line(mx, base - 5, mx - (2 if mx < x else -2), base - 14, dark)
        c.line(mx - (2 if mx < x else -2), base - 14, mx - (5 if mx < x else -5), base - 8, dark)

LANDMARKS = [
    ("oriental-pearl-tower", draw_oriental_pearl, 20),
    ("shanghai-tower", draw_shanghai_tower, 56),
    ("yu-garden-temple", draw_yu_garden, 94),
    ("jing-an-temple", draw_jingan_temple, 130),
    ("shanghai-stadium", draw_shanghai_stadium, 162),
]
