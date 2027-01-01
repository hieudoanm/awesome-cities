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
    """Gazipur Stadium: the delta-north bowl — continuous ring, sweeping
    white cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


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
    """Gazipur Church: the small parish church — brick nave, lancet
    windows, bell gable cross."""
    brick = rgb(186, 112, 70)
    dark = rgb(148, 84, 50)
    c.fill_rect(x - 4, base - 5, x + 4, base, brick)
    c.line(x - 4, base - 5, x + 4, base - 5, dark)
    c.fill_poly([(x - 4, base - 5), (x, base - 8), (x + 4, base - 5)], rgb(150, 92, 62))
    for wx in (x - 2, x + 1):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
        c.set(wx, base - 4, INK)
    c.fill_rect(x - 1, base - 9, x + 1, base - 8, brick)
    c.set(x, base - 9, INK)
    c.line(x, base - 9, x, base - 12, GOLD)
    c.line(x - 1, base - 11, x + 1, base - 11, GOLD)


LANDMARKS = [
    ("baitur-rauf", draw_baitur_rauf, 20),
    ("masjid-al-mustafa", draw_masjid_al_mustafa, 56),
    ("gazipur-stadium", draw_gazipur_stadium, 94),
    ("gazipur-central-mosque", draw_gazipur_central, 130),
    ("gazipur-church", draw_gazipur_church, 162),
]
