"""Bespoke landmark portraits for Antalya — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "antalya"


def draw_yivli_minaret(c, x, base):
    """Yivli Minaret — the fluted minaret: the seljuk brick tower,
    eight red-brick flutes in vertical ribs, the blue-turquoise tile
    band — antalya's symbol since 1230."""
    brick = rgb(166, 88, 58)
    dark = rgb(130, 66, 44)
    teal = rgb(84, 140, 132)
    # massive square base — the seljuk footing
    c.fill_rect(x - 2, base - 4, x + 2, base, brick)
    c.line(x - 2, base - 4, x + 2, base - 4, dark)
    # the eight fluted ribs — vertical stripes of dark/light brick
    c.fill_rect(x - 2, base - 13, x + 2, base - 4, brick)
    for fx in range(x - 2, x + 3):
        c.line(fx, base - 13, fx, base - 4, dark if fx % 2 else brick)
    # turquoise tile band — the famous glazed accent
    c.fill_rect(x - 2, base - 14, x + 2, base - 13, teal)
    # balcony + cap
    c.fill_rect(x - 2, base - 15, x + 2, base - 14, brick)
    c.fill_poly([(x - 2, base - 15), (x, base - 18), (x + 2, base - 15)], rgb(100, 104, 112))
    c.line(x, base - 18, x, base - 20, GOLD)


def draw_hadrians_gate(c, x, base):
    """Hadrian's Gate — Uckapilar: the triple marble arches of the
    roman triumphal gate, flanked by towers, on ataturk avenue."""
    marble = rgb(236, 232, 220)
    dark = rgb(190, 186, 172)
    width = 18
    x0 = x - width // 2
    # flanking towers — round towers bookending the gate
    c.fill_rect(x0, base - 7, x0 + 2, base, marble)
    c.fill_rect(x0 + width - 2, base - 7, x0 + width, base, marble)
    c.line(x0, base - 7, x0 + 2, base - 7, dark)
    c.line(x0 + width - 2, base - 7, x0 + width, base - 7, dark)
    # attic band — the entablature across the top
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base - 5, marble)
    c.line(x0 + 2, base - 7, x0 + width - 2, base - 7, dark)
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    # the triple arches — openings piercing the arcade
    for ax in (x0 + 3, x0 + 8, x0 + 13):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax, base - 5, INK)
        c.set(ax + 1, base - 5, INK)
    # pier columns between arches
    for px in (x0 + 6, x0 + 11):
        c.line(px, base - 5, px, base, dark)
    # marble base mass between arches
    c.fill_rect(x0 + 2, base - 4, x0 + 2, base, marble)
    c.fill_rect(x0 + 13, base - 4, x0 + 13, base, marble)


def draw_hidirlik_tower(c, x, base):
    """Hidirlik Tower: the roman cylindrical tower of the harbor —
    squat round drum of ancient blocks, crenellated rim, a lighthouse
    before it was a watchtower."""
    stone = rgb(208, 192, 164)
    dark = rgb(166, 150, 124)
    # cylindrical drum — drawn as a broad low mass with curved shading
    c.fill_rect(x - 4, base - 8, x + 4, base, stone)
    c.fill_ellipse(x, base - 8, 4, 1, stone)
    c.line(x - 4, base - 8, x - 4, base, dark)
    c.line(x + 4, base - 8, x + 4, base, dark)
    # block courses — the ancient masonry lines
    c.line(x - 4, base - 5, x + 4, base - 5, dark)
    c.line(x - 4, base - 3, x + 4, base - 3, dark)
    # crenellated rim
    for cx in range(x - 3, x + 4, 2):
        c.set(cx, base - 10, stone)
    # small upper chamber
    c.fill_rect(x - 1, base - 12, x + 1, base - 9, stone)
    c.line(x - 1, base - 12, x + 1, base - 12, dark)
    c.fill_circle(x, base - 10, 1, INK)


def draw_antalya_museum(c, x, base):
    """Antalya Museum: the modern archaeological museum — long low
    white mass, recessed glass bays, flat roof canopy."""
    white = rgb(232, 230, 224)
    dark = rgb(186, 184, 178)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    for wx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    c.fill_rect(x0 - 1, base - 7, x0 + width + 1, base - 6, white)
    c.line(x0 - 1, base - 7, x0 + width + 1, base - 7, dark)


def draw_antalya_stadium(c, x, base):
    """Antalya Stadium: the perfect-circle arena — red-and-white mosaic
    cladding wrapping the round drum on its pedestal, the flat solar-panel
    roof covering everything, first of turkey's solar stadiums."""
    white = rgb(236, 232, 226)
    red = rgb(196, 60, 48)
    dark = rgb(140, 138, 132)
    green = rgb(90, 148, 88)
    panel = rgb(70, 90, 120)
    width = 24
    x0 = x - width // 2
    # circular drum with the red/white mosaic — alternating panels
    for i, px in enumerate(range(x0 + 2, x0 + width - 2, 2)):
        col = red if i % 3 in (0,) else white
        c.fill_rect(px, base - 6, px + 1, base, col)
    c.line(x0 + 2, base - 6, x0 + width - 2, base - 6, dark)
    # pedestal plinth beneath the drum
    c.fill_rect(x0, base - 1, x0 + width, base, rgb(180, 176, 168))
    # flat roof plane of solar panels covering the whole circle
    c.fill_rect(x0 + 1, base - 8, x0 + width - 1, base - 6, panel)
    for gx in range(x0 + 2, x0 + width - 2, 3):
        c.line(gx, base - 8, gx, base - 6, rgb(50, 66, 92))
    c.line(x0 + 1, base - 8, x0 + width - 1, base - 8, dark)
    # pitch glimpse at the open centre
    c.fill_rect(x - 4, base - 5, x + 4, base - 3, green)


LANDMARKS = [
    ("yivli-minaret", draw_yivli_minaret, 20),
    ("hadrian-s-gate-antalya", draw_hadrians_gate, 56),
    ("hidirlik-tower", draw_hidirlik_tower, 94),
    ("antalya-museum", draw_antalya_museum, 130),
    ("antalya-stadium", draw_antalya_stadium, 162),
]
