"""Bespoke landmark portraits for Gazipur — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "gazipur"


def draw_baitur_rauf(c, x, base):
    """Baitur Rauf: the brick mosque of dhaka's edge — light-shaft
    perforated brick walls, the column-free prayer hall where light
    itself is the ornament — the aga khan winner's quiet masterpiece."""
    brick = rgb(188, 120, 74)
    dark = rgb(150, 90, 52)
    width = 14
    x0 = x - width // 2
    # the austere brick mass — near-windowless block
    c.fill_rect(x0, base - 7, x0 + width, base, brick)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    c.line(x0, base - 7, x0, base, dark)
    c.line(x0 + width, base - 7, x0 + width, base, dark)
    # perforation light hints — the small irregular openings
    c.set(x0 + 3, base - 4, INK)
    c.set(x0 + 7, base - 5, INK)
    c.set(x0 + 10, base - 3, INK)
    c.set(x0 + 5, base - 2, INK)
    # flat roofline — utter simplicity
    c.line(x0, base - 7, x0 + width, base - 7, dark)


def draw_masjid_al_mustafa(c, x, base):
    """Masjid Al-Mustafa: the central congregational mosque — domed
    prayer hall, twin slim minarets."""
    cream = rgb(238, 232, 216)
    dark = rgb(192, 186, 172)
    lead = rgb(110, 116, 124)
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    c.fill_rect(x - 2, base - 7, x + 2, base - 5, cream)
    c.fill_ellipse(x, base - 7, 2, 2, lead)
    c.line(x, base - 9, x, base - 11, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 11, tx + 1, base, cream)
        c.fill_rect(tx - 1, base - 8, tx + 2, base - 7, dark)
        c.fill_poly([(tx - 1, base - 11), (tx, base - 14), (tx + 2, base - 11)], lead)


def draw_gazipur_stadium(c, x, base):
    """Gazipur Stadium: the small district ground north of Dhaka — low open
    concrete banks, green outfield and simple grassed embankments."""
    concrete = rgb(176, 170, 154)
    dark = rgb(112, 106, 92)
    grass = rgb(62, 132, 72)
    green = rgb(82, 142, 78)
    c.fill_ellipse(x, base - 3, 13, 4, green)
    c.fill_rect(x - 10, base - 5, x + 10, base - 1, concrete)
    c.fill_rect(x - 8, base - 4, x + 8, base - 2, grass)
    c.line(x - 10, base - 5, x + 10, base - 5, dark)
    c.fill_rect(x - 5, base - 8, x + 5, base - 6, concrete)
    c.fill_poly([(x - 6, base - 8), (x, base - 10), (x + 6, base - 8)], rgb(218, 214, 202))
    for px in (x - 12, x + 12):
        c.line(px, base, px, base - 9, dark)
        c.fill_rect(px - 1, base - 10, px + 1, base - 9, rgb(226, 224, 202))


def draw_gazipur_central(c, x, base):
    """Gazipur Central Mosque: the town jame mosque — small domes
    across the roof line, single minaret."""
    cream = rgb(236, 230, 214)
    dark = rgb(190, 184, 170)
    lead = rgb(110, 116, 124)
    width = 12
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    for dx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_ellipse(dx, base - 5, 1, 1, lead)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    tx = x0 + width + 1
    c.fill_rect(tx, base - 10, tx + 1, base, cream)
    c.fill_rect(tx - 1, base - 7, tx + 2, base - 6, dark)
    c.fill_poly([(tx - 1, base - 10), (tx, base - 13), (tx + 2, base - 10)], lead)


def draw_gazipur_church(c, x, base):
    """Gazipur Church: a small Bangladeshi parish church — brick nave beneath
    a pale tin gable, porch cross and vegetation pressing close."""
    brick = rgb(176, 102, 64)
    dark = rgb(132, 74, 46)
    tin = rgb(178, 186, 184)
    glass = rgb(70, 116, 142)
    leaf = rgb(72, 124, 70)
    c.fill_rect(x - 5, base - 5, x + 5, base, brick)
    c.fill_poly([(x - 6, base - 5), (x, base - 9), (x + 6, base - 5)], tin)
    c.line(x - 6, base - 5, x + 6, base - 5, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in (x - 3, x + 2):
        c.fill_rect(wx, base - 3, wx + 1, base - 2, glass)
    c.line(x, base - 9, x, base - 12, GOLD)
    c.line(x - 1, base - 11, x + 1, base - 11, GOLD)
    c.fill_poly([(x - 8, base), (x - 6, base - 5), (x - 4, base)], leaf)
    c.fill_poly([(x + 5, base), (x + 7, base - 4), (x + 9, base)], leaf)

LANDMARKS = [
    ("baitur-rauf", draw_baitur_rauf, 20),
    ("masjid-al-mustafa", draw_masjid_al_mustafa, 56),
    ("gazipur-stadium", draw_gazipur_stadium, 94),
    ("gazipur-central-mosque", draw_gazipur_central, 130),
    ("gazipur-church", draw_gazipur_church, 162),
]
