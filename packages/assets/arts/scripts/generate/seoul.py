"""Bespoke landmark portraits for Seoul — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import rgb


CITY_ID = "seoul"


def draw_n_seoul_tower(c, x, base):
    """N Seoul Tower (Namsan Tower): slender white lattice needle on the
    mountain — the circular observation pod near the top with its red
    ring, antenna spike."""
    white = rgb(232, 232, 228)
    dark = rgb(180, 180, 176)
    red = rgb(196, 62, 52)
    height = 44
    top = base - height
    # tapering concrete shaft with lattice hint
    for i in range(26):
        y = base - i
        half = max(1, 3 - i // 9)
        c.line(x - half, y, x + half, y, white)
        if i % 4 == 0:
            c.set(x - half, y, dark)
    # observation pod — wide disc with the red band
    c.fill_rect(x - 5, base - 29, x + 5, base - 27, white)
    c.line(x - 5, base - 28, x + 5, base - 28, red)
    c.line(x - 5, base - 29, x + 5, base - 29, dark)
    c.fill_rect(x - 3, base - 31, x + 3, base - 29, white)
    # upper shaft + antenna
    c.fill_rect(x - 1, base - 36, x + 1, base - 31, white)
    c.line(x, base - 36, x, top, dark)
    c.set(x, top - 1, red)

def draw_gyeongbokgung(c, x, base):
    """Gyeongbokgung Geunjeongjeon: the Joseon throne hall — deep curved
    charcoal tile roof with upturned corners over red pillars, raised on
    the two-tier stone terrace."""
    tile = rgb(84, 92, 100)
    dark = rgb(62, 68, 76)
    red = rgb(158, 64, 46)
    stone = rgb(198, 194, 182)
    # two-tier stone terrace
    c.fill_rect(x - 13, base - 1, x + 13, base, stone)
    c.fill_rect(x - 11, base - 2, x + 11, base - 1, stone)
    c.line(x - 13, base - 1, x + 13, base - 1, rgb(180, 176, 164))
    # red colonnade — deep vermilion posts
    c.fill_rect(x - 9, base - 8, x + 9, base - 2, red)
    for wx in range(x - 8, x + 9, 2):
        c.line(wx, base - 7, wx, base - 3, rgb(112, 44, 32))
    # the great hip-and-gable roof — double eaves
    c.fill_rect(x - 11, base - 10, x + 11, base - 8, tile)
    c.fill_poly([(x - 10, base - 10), (x - 5, base - 15), (x + 5, base - 15), (x + 10, base - 10)], tile)
    c.line(x - 5, base - 15, x + 5, base - 15, dark)
    # upturned eave corners — the gentle Korean lift
    c.set(x - 11, base - 11, tile)
    c.set(x + 11, base - 11, tile)
    c.set(x - 12, base - 12, tile)
    c.set(x + 12, base - 12, tile)
    # ridge-end ornaments
    c.set(x - 5, base - 16, dark)
    c.set(x + 5, base - 16, dark)

def draw_changdeokgung(c, x, base):
    """Changdeokgung Injeongjeon: sister throne hall — distinguished by the
    blue-green glazed tile trim along the ridges and the narrower, taller
    hall proportions of the UNESCO palace."""
    tile = rgb(92, 100, 106)
    dark = rgb(68, 76, 82)
    red = rgb(148, 58, 44)
    teal = rgb(80, 130, 128)
    stone = rgb(200, 196, 184)
    # tall narrow terrace
    c.fill_rect(x - 10, base - 1, x + 10, base, stone)
    # double-height hall — the taller proportion
    c.fill_rect(x - 7, base - 10, x + 7, base - 1, red)
    for wx in range(x - 6, x + 7, 2):
        c.line(wx, base - 9, wx, base - 2, rgb(104, 40, 30))
    # dark tiled roof with blue-green glazed ridge trim
    c.fill_rect(x - 9, base - 12, x + 9, base - 10, tile)
    c.fill_poly([(x - 8, base - 12), (x - 4, base - 17), (x + 4, base - 17), (x + 8, base - 12)], tile)
    # the teal trim along ridge and hips — Changdeokgung's distinction
    c.line(x - 4, base - 17, x + 4, base - 17, teal)
    c.line(x - 8, base - 12, x - 4, base - 17, teal)
    c.line(x + 8, base - 12, x + 4, base - 17, teal)
    c.line(x - 9, base - 12, x + 9, base - 12, dark)
    c.set(x - 9, base - 13, tile)
    c.set(x + 9, base - 13, tile)

def draw_namdaemun(c, x, base):
    """Namdaemun (Sungnyemun): the great south gate — massive stone arch
    base pierced by the arched passage, carrying the two-tier wooden
    gatehouse with deep curved roofs."""
    stone = rgb(190, 184, 170)
    dark = rgb(152, 146, 132)
    tile = rgb(82, 90, 98)
    td = rgb(60, 66, 74)
    timber = rgb(148, 74, 50)
    # stone arch bastion
    c.fill_rect(x - 10, base - 7, x + 10, base, stone)
    c.line(x - 10, base - 4, x + 10, base - 4, dark)
    c.line(x - 10, base - 1, x + 10, base - 1, dark)
    # central arched passage — the negative space
    c.fill_rect(x - 2, base - 5, x + 2, base, rgb(44, 42, 40))
    c.fill_poly([(x - 2, base - 5), (x, base - 6), (x + 2, base - 5)], rgb(44, 42, 40))
    # two-tier gatehouse
    c.fill_rect(x - 8, base - 12, x + 8, base - 7, timber)
    for wx in range(x - 7, x + 8, 2):
        c.line(wx, base - 11, wx, base - 8, rgb(104, 48, 34))
    # lower eave
    c.fill_rect(x - 10, base - 14, x + 10, base - 12, tile)
    c.set(x - 11, base - 15, tile)
    c.set(x + 11, base - 15, tile)
    # upper tier
    c.fill_rect(x - 6, base - 17, x + 6, base - 14, timber)
    # crown roof — deep curve, lifted ends
    c.fill_poly([(x - 8, base - 17), (x - 3, base - 22), (x + 3, base - 22), (x + 8, base - 17)], tile)
    c.line(x - 3, base - 22, x + 3, base - 22, td)
    c.set(x - 8, base - 18, tile)
    c.set(x + 8, base - 18, tile)

def draw_seoul_world_cup_stadium(c, x, base):
    """Seoul World Cup Stadium: the giant rectangular kite — sweeping
    curved roof shell like a traditional Korean kite stretched over the
    bowl, held by perimeter masts."""
    white = rgb(226, 228, 230)
    dark = rgb(182, 186, 192)
    steel = rgb(148, 152, 158)
    # bowl
    c.fill_rect(x - 14, base - 5, x + 14, base, white)
    c.line(x - 14, base - 3, x + 14, base - 3, dark)
    c.fill_rect(x - 12, base - 6, x + 12, base - 5, rgb(110, 116, 126))
    # the kite roof — broad shallow canopy with upturned corners
    c.fill_poly([(x - 15, base - 7), (x - 8, base - 11), (x + 8, base - 11), (x + 15, base - 7)], white)
    c.line(x - 15, base - 7, x - 8, base - 11, dark)
    c.line(x + 15, base - 7, x + 8, base - 11, dark)
    c.line(x - 8, base - 11, x + 8, base - 11, dark)
    # corner lifts — the kite tips
    c.set(x - 16, base - 8, white)
    c.set(x + 16, base - 8, white)
    c.set(x - 17, base - 9, white)
    c.set(x + 17, base - 9, white)
    # perimeter masts
    for mx in (x - 12, x + 12):
        c.line(mx, base - 5, mx, base - 12, steel)

LANDMARKS = [
    ("n-seoul-tower", draw_n_seoul_tower, 20),
    ("gyeongbokgung", draw_gyeongbokgung, 56),
    ("changdeokgung", draw_changdeokgung, 94),
    ("namdaemun", draw_namdaemun, 130),
    ("seoul-world-cup-stadium", draw_seoul_world_cup_stadium, 162),
]
