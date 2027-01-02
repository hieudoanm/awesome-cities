"""Bespoke landmark portraits for Sao Tome — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "sao-tome"


def draw_sao_tome_cathedral(c, x, base):
    """São Tomé Cathedral — Sé: the white colonial cathedral — twin
    towers, rose window, the island's mother church."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    slate = rgb(100, 104, 112)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 12, tx + 3, base, white)
        c.line(tx, base - 12, tx, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 7, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 15), (tx + 4, base - 12)], slate)
    c.fill_rect(x - 5, base - 9, x + 4, base, white)
    c.fill_poly([(x - 5, base - 9), (x, base - 13), (x + 4, base - 9)], slate)
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(70, 58, 44))


def draw_sao_sebastao(c, x, base):
    """Fort São Sebastião: the ochre sea fort — crenellated walls,
    corner bastions, the lighthouse-tower rising within."""
    ochre = rgb(198, 148, 94)
    dark = rgb(156, 112, 66)
    white = rgb(238, 236, 230)
    width = 22
    x0 = x - width // 2
    # ramparts
    c.fill_rect(x0, base - 6, x0 + width, base, ochre)
    for cx in range(x0, x0 + width + 1, 2):
        c.set(cx, base - 7, ochre)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # corner bastions
    for tx in (x0, x0 + width - 3):
        c.fill_rect(tx, base - 9, tx + 3, base - 6, ochre)
        c.line(tx, base - 9, tx, base - 6, dark)
    # the white lighthouse-tower rising within the walls
    c.fill_rect(x - 1, base - 13, x + 1, base - 6, white)
    c.line(x - 1, base - 13, x - 1, base - 6, rgb(190, 188, 182))
    c.fill_rect(x - 1, base - 15, x + 1, base - 13, rgb(50, 54, 60))
    # gate
    c.fill_rect(x - 4, base - 3, x - 2, base, rgb(62, 46, 32))


def draw_sao_tome_palace(c, x, base):
    """Presidential Palace, São Tomé: the pink colonial palace — arched
    loggia, white trim, tiled hip roof."""
    pink = rgb(220, 168, 146)
    cream = rgb(240, 234, 222)
    dark = rgb(178, 134, 112)
    terra = rgb(168, 98, 66)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, pink)
    for ax in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(ax, base - 4, ax + 1, base - 1, cream)
    c.line(x0, base - 7, x0 + width, base - 7, cream)
    # tiled hip roof
    c.fill_poly([(x0 - 1, base - 7), (x0 + 3, base - 10), (x0 + width - 3, base - 10), (x0 + width + 1, base - 7)], terra)
    c.line(x0 - 1, base - 7, x0 + 3, base - 10, dark)


def draw_12_julho(c, x, base):
    """Estádio 12 de Julho: the tiny island national stadium — one covered
    grandstand with a deep simple pitched roof, open grass around."""
    green = rgb(96, 140, 92)
    white = rgb(236, 236, 230)
    dark = rgb(180, 180, 172)
    width = 20
    x0 = x - width // 2
    # open grass surrounds
    c.fill_rect(x0, base - 1, x0 + width, base, green)
    # the single grandstand — small concrete mass
    c.fill_rect(x0 + 4, base - 3, x0 + width - 4, base - 1, rgb(200, 196, 188))
    c.line(x0 + 4, base - 3, x0 + width - 4, base - 3, dark)
    # deep simple pitched roof over the grandstand only
    c.fill_poly([(x0 + 3, base - 3), (x - 1, base - 7), (x0 + width - 3, base - 3)], white)
    c.line(x0 + 3, base - 3, x - 1, base - 7, dark)
    c.line(x - 1, base - 7, x0 + width - 3, base - 3, dark)

def draw_independence_sao_tome(c, x, base):
    """Independence Monument, São Tomé: the white vertical stele —
    tapering pillar, star finial, stepped base."""
    white = rgb(236, 234, 228)
    dark = rgb(190, 188, 182)
    # stepped base
    c.fill_rect(x - 4, base - 1, x + 4, base, white)
    c.fill_rect(x - 3, base - 3, x + 3, base - 1, white)
    c.line(x - 4, base - 1, x + 4, base - 1, dark)
    # tapering stele
    c.fill_poly([(x - 2, base - 3), (x - 1, base - 14), (x + 1, base - 14), (x + 2, base - 3)], white)
    c.line(x - 2, base - 3, x - 1, base - 14, dark)
    c.line(x + 2, base - 3, x + 1, base - 14, dark)
    # star finial
    c.set(x, base - 15, GOLD)
    c.set(x - 1, base - 14, GOLD)
    c.set(x + 1, base - 14, GOLD)


LANDMARKS = [
    ("sao-tome-cathedral", draw_sao_tome_cathedral, 20),
    ("fort-sao-sebastao", draw_sao_sebastao, 56),
    ("presidential-palace-sao-tome", draw_sao_tome_palace, 94),
    ("estadio-12-de-julho", draw_12_julho, 130),
    ("independence-monument-sao-tome", draw_independence_sao_tome, 162),
]
