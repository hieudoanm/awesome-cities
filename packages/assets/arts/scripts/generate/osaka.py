"""Bespoke landmark portraits for Osaka — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, INK, rgb


CITY_ID = "osaka"


def draw_osaka_castle(c, x, base):
    """Osaka Castle: the iconic five-tiered keep — massive stone base, white
    plaster walls, green copper roofs sweeping out at every level, black-gold
    trim and the small golden shachi crest at the very top."""
    wall = rgb(232, 228, 210)
    roof = rgb(40, 112, 92)
    roof_dark = rgb(22, 72, 62)
    stone = rgb(126, 118, 104)
    dark = rgb(64, 68, 62)
    # sloped cyclopean stone base
    c.fill_poly([(x - 16, base), (x - 12, base - 8), (x + 12, base - 8), (x + 16, base)], stone)
    c.line(x - 12, base - 8, x + 12, base - 8, dark)
    for rx in range(x - 13, x + 14, 5):
        c.line(rx, base - 2, rx + 3, base - 6, rgb(88, 82, 72))
    # five receding tiers; broad lower keep, compact upper tower
    tiers = [
        (14, base - 8, base - 15),
        (12, base - 15, base - 22),
        (10, base - 22, base - 29),
        (8, base - 29, base - 35),
        (6, base - 35, base - 41),
    ]
    for i, (half, bottom, top) in enumerate(tiers):
        c.fill_rect(x - half, top, x + half, bottom, wall)
        c.line(x - half, top, x - half, bottom, dark)
        c.line(x + half, top, x + half, bottom, dark)
        # black vertical central panel and tiny windows
        c.fill_rect(x - 1, top + 2, x + 1, bottom - 1, INK if i % 2 == 0 else dark)
        # sweeping green roof lip, wider than the tier
        rw = half + 3
        c.fill_poly([(x - rw, top), (x, top - 4), (x + rw, top)], roof)
        c.line(x - rw, top, x, top - 4, roof_dark)
        c.line(x, top - 4, x + rw, top, roof_dark)
        # turned-up eave tips
        c.set(x - rw - 1, top - 1, roof)
        c.set(x + rw + 1, top - 1, roof)
    # golden shachi crest finial
    c.set(x, base - 45, GOLD)
    c.line(x - 1, base - 43, x + 1, base - 43, GOLD)


def draw_tsutenkaku_tower(c, x, base):
    """Tsutenkaku Tower: Osaka's red-and-cream steel lattice tower — narrow
    tapering truss legs, crisscross bracing, prominent stacked observation
    decks and a thin antenna mast."""
    red = rgb(188, 62, 48)
    cream = rgb(226, 204, 166)
    dark = rgb(112, 42, 36)
    # spread footings and tapering lattice legs
    c.fill_rect(x - 9, base - 1, x - 5, base, red)
    c.fill_rect(x + 5, base - 1, x + 9, base, red)
    c.line(x - 8, base, x - 3, base - 25, red)
    c.line(x + 8, base, x + 3, base - 25, red)
    c.line(x - 2, base, x - 2, base - 25, red)
    c.line(x + 2, base, x + 2, base - 25, red)
    # x-braced truss webbing
    for y in range(base - 4, base - 24, -5):
        c.line(x - 7, y, x + 7, y - 4, red)
        c.line(x + 7, y, x - 7, y - 4, red)
        c.line(x - 6, y - 2, x + 6, y - 2, dark)
    # first broad observation deck
    c.fill_rect(x - 7, base - 29, x + 7, base - 25, cream)
    c.line(x - 7, base - 29, x + 7, base - 29, red)
    c.line(x - 7, base - 26, x + 7, base - 26, red)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 28, wx + 1, base - 27, INK)
    # upper shaft and smaller circular crown deck
    c.fill_rect(x - 3, base - 37, x + 3, base - 29, red)
    c.line(x - 3, base - 37, x + 3, base - 29, dark)
    c.line(x + 3, base - 37, x + 3, base - 29, dark)
    c.fill_rect(x - 6, base - 41, x + 6, base - 37, cream)
    c.fill_circle(x, base - 39, 6, cream)
    c.fill_rect(x - 4, base - 40, x + 4, base - 38, INK)
    # antenna and beacon
    c.line(x, base - 44, x, base - 50, red)
    c.set(x, base - 51, GOLD)


def draw_shitennoji(c, x, base):
    """Shitenno-ji: Japan's ancient temple complex — vermilion columns, a broad
    gated hall in front and the unmistakable five-storey pagoda rising behind
    with repeated curved roofs."""
    red = rgb(176, 58, 40)
    cream = rgb(220, 190, 142)
    roof = rgb(78, 82, 78)
    dark = rgb(48, 48, 44)
    # foreground temple gate/hall
    c.fill_rect(x - 16, base - 8, x - 2, base, cream)
    c.fill_rect(x - 15, base - 7, x - 3, base, red)
    c.fill_poly([(x - 17, base - 8), (x - 9, base - 13), (x - 1, base - 8)], roof)
    c.line(x - 17, base - 8, x - 9, base - 13, dark)
    c.line(x - 9, base - 13, x - 1, base - 8, dark)
    c.fill_rect(x - 10, base - 5, x - 7, base, INK)
    # five-tier pagoda behind to the right
    px = x + 7
    for tier in range(5):
        bottom = base - tier * 7
        top = bottom - 5
        half = 7 - tier
        c.fill_rect(px - half + 2, top, px + half - 2, bottom, cream)
        c.line(px - half + 2, top, px - half + 2, bottom, red)
        c.line(px + half - 2, top, px + half - 2, bottom, red)
        rw = half + 3
        c.fill_poly([(px - rw, top), (px, top - 3), (px + rw, top)], roof)
        c.line(px - rw, top, px, top - 3, dark)
        c.line(px, top - 3, px + rw, top, dark)
    # central finial mast and rings
    c.line(px, base - 38, px, base - 47, red)
    for yy in range(base - 45, base - 39, 2):
        c.line(px - 2, yy, px + 2, yy, GOLD)
    c.set(px, base - 48, GOLD)


def draw_umeda_sky_building(c, x, base):
    """Umeda Sky Building: twin mirrored glass towers joined at the summit by
    the circular Floating Garden Observatory, with diagonal escalator shafts
    crossing the open air between them."""
    glass = rgb(94, 142, 164)
    light = rgb(158, 204, 216)
    steel = rgb(82, 100, 108)
    dark = rgb(42, 58, 68)
    # two separate glass towers
    for tx in (x - 9, x + 6):
        c.fill_rect(tx, base - 31, tx + 6, base, glass)
        c.line(tx, base - 31, tx, base, steel)
        c.line(tx + 6, base - 31, tx + 6, base, steel)
        for wx in range(tx + 1, tx + 6, 2):
            c.line(wx, base - 29, wx, base - 2, light)
        for wy in range(base - 27, base - 2, 5):
            c.line(tx, wy, tx + 6, wy, dark)
    # connecting escalator trusses crossing the void
    c.line(x - 2, base - 24, x + 5, base - 34, steel)
    c.line(x + 5, base - 24, x - 2, base - 34, steel)
    c.line(x - 2, base - 22, x + 5, base - 32, light)
    c.line(x + 5, base - 22, x - 2, base - 32, light)
    # large circular sky observatory ring astride both towers
    c.fill_circle(x + 1, base - 36, 8, steel)
    c.fill_circle(x + 1, base - 36, 5, light)
    c.fill_circle(x + 1, base - 36, 2, dark)
    # rooftop parapets and central mast
    c.fill_rect(x - 10, base - 33, x + 12, base - 31, steel)
    c.line(x + 1, base - 44, x + 1, base - 48, steel)
    c.set(x + 1, base - 49, GOLD)


def draw_sumiyoshi_taisha(c, x, base):
    """Sumiyoshi Taisha: the ancient Shinto shrine — deep vermilion railings
    and columns, dark sweeping gabled roofs, and the steeply arched Sorihashi
    drum bridge as its signature silhouette."""
    vermilion = rgb(204, 58, 34)
    darkred = rgb(128, 34, 26)
    roof = rgb(58, 66, 62)
    water = rgb(50, 102, 130)
    # water under the drum bridge
    c.fill_rect(x - 16, base - 2, x + 16, base, water)
    c.line(x - 15, base - 2, x + 15, base - 2, rgb(94, 150, 174))
    # steep semicircular vermilion arch bridge at left/center
    for dx in range(-14, 5):
        y = base - 3 - int((9 * 9 - (dx + 5) * (dx + 5)) / 14)
        c.set(x + dx, y, vermilion)
        c.set(x + dx, y - 1, vermilion)
    # bridge rails and vertical posts following the arc
    for dx in range(-13, 4, 3):
        y = base - 4 - int((9 * 9 - (dx + 5) * (dx + 5)) / 14)
        c.line(x + dx, y, x + dx, y - 4, vermilion)
        c.set(x + dx, y - 5, GOLD)
    c.line(x - 13, base - 8, x + 3, base - 8, darkred)
    # shrine hall at right with straight-edged forked roof silhouette
    hx = x + 7
    c.fill_rect(hx - 4, base - 10, hx + 9, base, vermilion)
    c.fill_poly([(hx - 7, base - 10), (hx + 2, base - 16), (hx + 11, base - 10)], roof)
    c.line(hx - 7, base - 10, hx + 2, base - 16, INK)
    c.line(hx + 2, base - 16, hx + 11, base - 10, INK)
    # crossed chigi roof fins and bright column bays
    c.line(hx - 1, base - 16, hx - 4, base - 20, roof)
    c.line(hx + 5, base - 16, hx + 8, base - 20, roof)
    for wx in range(hx - 2, hx + 9, 4):
        c.fill_rect(wx, base - 8, wx + 1, base - 2, INK)


LANDMARKS = [
    ("osaka-castle", draw_osaka_castle, 20),
    ("tsutenkaku-tower", draw_tsutenkaku_tower, 56),
    ("shitenno-ji", draw_shitennoji, 94),
    ("umeda-sky-building", draw_umeda_sky_building, 130),
    ("sumiyoshi-taisha", draw_sumiyoshi_taisha, 162),
]
