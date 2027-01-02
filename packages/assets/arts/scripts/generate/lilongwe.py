"""Bespoke landmark portraits for Lilongwe — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "lilongwe"


def draw_lilongwe_cathedral(c, x, base):
    """Maula Cathedral: our lady of africa — low modern spreading nave under
    a broad hip roof, semicircular brick bell tower at the corner, green
    white and blue stained glass bands."""
    brick = rgb(178, 122, 84)
    dark = rgb(128, 86, 56)
    roof = rgb(110, 112, 106)
    width = 18
    x0 = x - width // 2
    # the low spreading nave
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, brick)
    # coloured glass bands — green white blue
    for i, col in enumerate((rgb(84, 140, 110), rgb(232, 230, 220), rgb(96, 130, 170))):
        c.fill_rect(x0 + 3 + i * 5, base - 3, x0 + 5 + i * 5, base - 1, col)
    # the broad hip roof sweeping low over the whole nave
    c.fill_poly([
        (x0, base - 4), (x0 + 3, base - 7), (x0 + width - 3, base - 7), (x0 + width, base - 4),
    ], roof)
    c.line(x0, base - 4, x0 + 3, base - 7, dark)
    c.line(x0 + width - 3, base - 7, x0 + width, base - 4, dark)
    # semicircular brick bell tower at the corner
    c.fill_rect(x0 + width + 1, base - 8, x0 + width + 3, base, brick)
    c.fill_ellipse(x0 + width + 2, base - 8, 1, 1, brick)
    c.set(x0 + width + 2, base - 9, rgb(150, 100, 66))
    c.line(x0 + width + 2, base - 9, x0 + width + 2, base - 11, INK)
    c.set(x0 + width + 2, base - 10, GOLD)


def draw_lilongwe_mosque(c, x, base):
    """Lilongwe Central Mosque: the green-domed central mosque — white
    prayer hall, twin pencil minarets."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 8, base - 5, x + 8, base, white)
    c.line(x - 8, base - 5, x + 8, base - 5, dark)
    paint_dome(c, x, base - 5, 3, green)
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 12, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], green)


def draw_bingu_stadium(c, x, base):
    """Bingu National Stadium: the chinese-built landmark — its four great
    steel truss arches leaping 300m over the bowl, the roof hanging
    beneath them, two tiers split by the box strip."""
    concrete = rgb(200, 198, 192)
    dark = rgb(140, 142, 140)
    arch = rgb(232, 232, 236)
    green = rgb(90, 148, 88)
    blue = rgb(90, 120, 178)
    width = 28
    x0 = x - width // 2
    # two-tier stands — blue seats, box strip splitting the tiers
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 3, base - 6, x0 + width - 3, base - 4, blue)
    c.line(x0 + 3, base - 5, x0 + width - 3, base - 5, dark)
    # the pitch
    c.fill_rect(x - 6, base - 3, x + 6, base - 1, green)
    # the four giant truss arches — paired great leaps over the bowl
    for ax0, ax1, rise in ((x - 12, x + 12, 9), (x - 8, x + 8, 12)):
        steps = 16
        for s in range(steps):
            t = s / (steps - 1)
            ax = round(ax0 + (ax1 - ax0) * t)
            ay = base - 6 - round(rise * (1 - (2 * t - 1) ** 2))
            c.set(ax, ay, arch)
            c.set(ax, ay - 1, arch)
    # deck suspended under the arches
    c.line(x - 11, base - 7, x + 11, base - 7, dark)


def draw_malawi_parliament(c, x, base):
    """Parliament of Malawi: the capital hill complex — monumental
    columned portico, administrative slab wings, flag."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    # columned portico
    for px in range(x0 + 2, x0 + width - 1, 3):
        c.line(px, base - 6, px, base, dark)
    c.fill_rect(x0 + 1, base - 7, x0 + width - 1, base - 6, white)
    c.line(x0 + 1, base - 7, x0 + width - 1, base - 7, dark)
    c.fill_rect(x0 - 1, base - 9, x0 + width + 1, base - 8, white)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    # flag
    c.line(x, base - 9, x, base - 13, rgb(110, 110, 110))
    c.fill_rect(x, base - 13, x + 2, base - 12, rgb(200, 60, 50))


def draw_kamuzu_mausoleum(c, x, base):
    """Kamuzu Mausoleum: the founder's marble tomb — the white domed
    memorial hall, four corner pillars, ceremonial approach."""
    white = rgb(238, 238, 234)
    dark = rgb(192, 192, 188)
    # marble memorial hall
    c.fill_rect(x - 7, base - 5, x + 7, base, white)
    c.line(x - 7, base - 5, x + 7, base - 5, dark)
    # corner pillars
    for px in (x - 7, x + 7):
        c.fill_rect(px - 1, base - 6, px + 1, base, white)
        c.line(px - 1, base - 6, px - 1, base, dark)
    # the white dome
    c.fill_ellipse(x, base - 6, 4, 3, white)
    c.line(x - 3, base - 8, x + 3, base - 8, dark)
    c.line(x, base - 9, x, base - 11, GOLD)


LANDMARKS = [
    ("lilongwe-cathedral", draw_lilongwe_cathedral, 20),
    ("lilongwe-central-mosque", draw_lilongwe_mosque, 56),
    ("bingu-national-stadium", draw_bingu_stadium, 94),
    ("parliament-of-malawi", draw_malawi_parliament, 130),
    ("kamuzu-mausoleum", draw_kamuzu_mausoleum, 162),
]
