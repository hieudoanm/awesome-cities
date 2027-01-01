"""Bespoke landmark portraits for South Tarawa — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "south-tarawa"


def draw_maneaba(c, x, base):
    """Maneaba ni Maungatabu: the parliament meeting-house — the vast
    traditional maneaba roof, a huge steep thatch hip floating over the
    open post-and-lagoon hall."""
    thatch = rgb(152, 122, 82)
    dark = rgb(118, 92, 60)
    post = rgb(140, 118, 90)
    width = 26
    x0 = x - width // 2
    # open hall — just posts, the maneaba has no walls
    for px in range(x0 + 2, x0 + width - 1, 5):
        c.line(px, base - 5, px, base, post)
    # the great hip roof — broad steep thatch mass
    c.fill_poly([(x0 - 1, base - 5), (x0 + 4, base - 10), (x0 + width - 4, base - 10), (x0 + width + 1, base - 5)], thatch)
    # thatch texture — horizontal lash lines
    for ly in range(base - 6, base - 10, -1):
        c.line(x0 + 1, ly, x0 + width - 1, ly, dark)
    # ridge cap
    c.line(x0 + 4, base - 10, x0 + width - 4, base - 10, dark)


def draw_sacred_heart_tarawa(c, x, base):
    """Sacred Heart Cathedral, Tarawa: the white island cathedral —
    simple gabled nave, small rose window, slim spired tower."""
    white = rgb(236, 234, 226)
    dark = rgb(190, 188, 180)
    slate = rgb(100, 104, 112)
    c.fill_rect(x - 8, base - 7, x + 4, base, white)
    c.fill_poly([(x - 8, base - 7), (x - 2, base - 12), (x + 4, base - 7)], slate)
    c.fill_circle(x - 2, base - 5, 1, rgb(100, 130, 168))
    for wx in range(x - 6, x + 4, 3):
        c.line(wx, base - 2, wx, base - 4, INK)
    # slim tower
    c.fill_rect(x + 7, base - 11, x + 9, base, white)
    c.line(x + 7, base - 11, x + 7, base, dark)
    c.fill_poly([(x + 6, base - 11), (x + 8, base - 16), (x + 10, base - 11)], slate)
    c.line(x + 8, base - 16, x + 8, base - 18, GOLD)


def draw_betio_memorial(c, x, base):
    """Betio Memorial: the WWII remembrance — white obelisk on a stepped
    concrete base, flanked by low plaque walls."""
    white = rgb(232, 230, 224)
    dark = rgb(186, 184, 178)
    # stepped base
    c.fill_rect(x - 5, base - 2, x + 5, base, white)
    c.fill_rect(x - 3, base - 4, x + 3, base - 2, white)
    c.line(x - 5, base - 2, x + 5, base - 2, dark)
    # obelisk — tapering shaft
    c.fill_poly([(x - 2, base - 4), (x - 1, base - 16), (x + 1, base - 16), (x + 2, base - 4)], white)
    c.line(x - 2, base - 4, x - 1, base - 16, dark)
    c.line(x + 2, base - 4, x + 1, base - 16, dark)
    # flanking plaque walls
    for wx in (x - 8, x + 6):
        c.fill_rect(wx, base - 2, wx + 2, base, white)
        c.line(wx, base - 2, wx + 2, base - 2, dark)


def draw_bairiki_stadium(c, x, base):
    """Bairiki National Stadium: the island ground — ring of grass
    terracing, small covered grandstand at the halfway line."""
    concrete = rgb(204, 202, 196)
    dark = rgb(164, 162, 156)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0, base - 2, x0 + width, base, rgb(110, 148, 98))
    c.fill_rect(x - 5, base - 4, x + 5, base - 2, concrete)
    c.fill_rect(x - 6, base - 6, x + 6, base - 5, concrete)
    c.line(x - 6, base - 6, x + 6, base - 6, dark)
    for px in (x - 4, x + 4):
        c.line(px, base - 5, px, base - 2, dark)


def draw_parliament_library(c, x, base):
    """Kiribati Parliament Library: the neat modern reading room —
    compact flat-roofed block, ribbon windows, entrance canopy."""
    white = rgb(230, 228, 222)
    dark = rgb(184, 182, 176)
    glass = rgb(120, 156, 178)
    width = 16
    x0 = x - width // 2
    # compact block
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    # ribbon windows
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base - 4, glass)
    c.fill_rect(x0 + 1, base - 3, x0 + width - 3, base - 2, glass)
    # flat roof + entrance canopy
    c.fill_rect(x0 - 1, base - 8, x0 + width + 1, base - 7, white)
    c.line(x0 - 1, base - 8, x0 + width + 1, base - 8, dark)
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, white)
    c.line(x - 3, base - 2, x - 3, base, dark)
    c.line(x + 3, base - 2, x + 3, base, dark)


LANDMARKS = [
    ("maneaba-ni-maungatabu", draw_maneaba, 20),
    ("sacred-heart-cathedral-tarawa", draw_sacred_heart_tarawa, 56),
    ("betio-memorial", draw_betio_memorial, 94),
    ("bairiki-national-stadium", draw_bairiki_stadium, 130),
    ("kiribati-parliament-library", draw_parliament_library, 162),
]
