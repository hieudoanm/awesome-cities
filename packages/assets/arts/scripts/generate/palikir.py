"""Bespoke landmark portraits for Palikir — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "palikir"


def draw_palikir_capitol(c, x, base):
    """Palikir Capitol: the low modern concrete government complex —
    long horizontal block, brise-soleil grid facade, flat overhanging
    roof planes."""
    concrete = rgb(206, 202, 194)
    dark = rgb(166, 162, 154)
    width = 26
    x0 = x - width // 2
    # long horizontal block — brise-soleil grid
    c.fill_rect(x0, base - 8, x0 + width, base, concrete)
    for gx in range(x0 + 2, x0 + width - 1, 3):
        for gy in range(base - 2, base - 7, -2):
            c.fill_rect(gx, gy, gx + 1, gy, rgb(80, 76, 70))
    # overhanging flat roofs — two plate levels
    c.fill_rect(x0 - 1, base - 9, x0 + width + 1, base - 8, concrete)
    c.fill_rect(x0 + 2, base - 10, x0 + width - 2, base - 9, concrete)
    c.line(x0 - 1, base - 9, x0 + width + 1, base - 9, dark)


def draw_ihm_cathedral(c, x, base):
    """Immaculate Heart of Mary Cathedral, Palikir: the modern island
    cathedral — broad gabled concrete nave, open side walls for the
    trade winds, cross-topped gable."""
    concrete = rgb(214, 208, 196)
    dark = rgb(174, 168, 156)
    slate = rgb(100, 104, 112)
    # broad gabled nave
    c.fill_rect(x - 9, base - 6, x + 9, base, concrete)
    c.fill_poly([(x - 9, base - 6), (x, base - 14), (x + 9, base - 6)], slate)
    c.line(x - 9, base - 6, x, base - 14, dark)
    c.line(x, base - 14, x + 9, base - 6, dark)
    # open-air side walls — deep openings
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 4, wx + 1, base, rgb(70, 64, 56))
    # cross at the gable peak
    c.line(x, base - 14, x, base - 17, GOLD)
    c.line(x - 1, base - 16, x + 1, base - 16, GOLD)


def draw_pohnpei_stadium(c, x, base):
    """Pohnpei State Stadium: the island ground — grass ring around the
    pitch, one small covered grandstand."""
    concrete = rgb(204, 202, 196)
    dark = rgb(164, 162, 156)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0, base - 2, x0 + width, base, rgb(110, 148, 98))
    c.fill_rect(x - 5, base - 5, x + 5, base - 2, concrete)
    c.fill_rect(x - 6, base - 7, x + 6, base - 6, concrete)
    c.line(x - 6, base - 7, x + 6, base - 7, dark)


def draw_nan_madol(c, x, base):
    """Nan Madol: the megalithic Venice — walls of columnar basalt stacked
    like black logs in crisscross courses, rising from the lagoon."""
    basalt = rgb(72, 76, 82)
    dark = rgb(52, 56, 62)
    light = rgb(96, 100, 106)
    # the great basalt wall — crisscross log-cabin courses
    for course in range(9):
        y = base - course
        if course % 2 == 0:
            # horizontal logs — long runs with end gaps
            for seg in range(-12, 12, 4):
                c.fill_rect(x + seg, y, x + seg + 3, y, basalt if (seg // 4 + course) % 2 else dark)
        else:
            # crosswise logs — short stub ends visible
            for seg in range(-11, 12, 3):
                c.set(x + seg, y, light)
    # a break in the wall — the water channel
    c.fill_rect(x + 5, base - 4, x + 7, base, rgb(90, 130, 150))
    # stepped corner tower — higher stacking at the corner
    for course in range(9, 12):
        y = base - course
        c.fill_rect(x - 12, y, x - 8, y, basalt if course % 2 else dark)


def draw_kolonia_bell_tower(c, x, base):
    """Kolonia Church Bell Tower: the whitewashed mission tower — plain
    tapered shaft, open arched belfry, pyramid cap."""
    white = rgb(236, 234, 226)
    dark = rgb(190, 188, 180)
    slate = rgb(100, 104, 112)
    # tapered shaft
    c.fill_poly([(x - 3, base), (x - 2, base - 12), (x + 2, base - 12), (x + 3, base)], white)
    c.line(x - 3, base, x - 2, base - 12, dark)
    c.line(x + 3, base, x + 2, base - 12, dark)
    # open arched belfry
    c.fill_rect(x - 2, base - 15, x + 2, base - 12, white)
    c.fill_rect(x - 1, base - 14, x + 1, base - 12, INK)
    # pyramid cap
    c.fill_poly([(x - 3, base - 15), (x, base - 19), (x + 3, base - 15)], slate)
    c.line(x, base - 19, x, base - 21, GOLD)
    # small church hint at the foot
    c.fill_rect(x - 8, base - 4, x - 4, base, white)
    c.fill_poly([(x - 8, base - 4), (x - 6, base - 7), (x - 4, base - 4)], slate)


LANDMARKS = [
    ("palikir-capitol", draw_palikir_capitol, 20),
    ("immaculate-heart-of-mary-cathedral-palikir", draw_ihm_cathedral, 56),
    ("pohnpei-state-stadium", draw_pohnpei_stadium, 94),
    ("nan-madol", draw_nan_madol, 130),
    ("kolonia-church-bell-tower", draw_kolonia_bell_tower, 162),
]
