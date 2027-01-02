"""Bespoke landmark portraits for tianjin — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    big_wheel_tower,
    church,
    city_wall,
    rgb,
    stadium_bowl,
    tv_tower,
)


def draw_tianjin_eye(c, x, base):
    """Tianjin Eye: the great ferris wheel straddling the Hai River bridge — the
    only wheel built over a bridge."""
    big_wheel_tower(c, x, base)


def draw_tianjin_tv_tower(c, x, base):
    """Tianjin TV Tower: the slender needle rising from the lake — thin shaft,
    small observation pod, sharp antenna."""
    tv_tower(c, x, base, 18, GREY_TILE)
    c.fill_rect(x - 4, base - 1, x + 4, base, rgb(72, 116, 150))


def draw_tianjin_cathedral(c, x, base):
    """Tianjin Cathedral: Xikai Cathedral — red-and-cream Romanesque basilica
    with twin green copper domed towers."""
    brick = rgb(164, 82, 52)
    cream = rgb(226, 204, 154)
    green = rgb(70, 126, 88)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 10, base - 10, x + 10, base, brick)
    c.fill_poly([(x - 12, base - 10), (x, base - 15), (x + 12, base - 10)], cream)
    c.fill_circle(x, base - 6, 3, ink)
    c.fill_rect(x - 3, base - 6, x + 3, base, ink)
    # twin green domed towers are the unmistakable silhouette
    for tx in (x - 8, x + 8):
        c.fill_rect(tx - 2, base - 20, tx + 2, base - 9, cream)
        c.fill_circle(tx, base - 21, 3, green)
        c.line(tx, base - 24, tx, base - 27, green)
    c.line(x, base - 15, x, base - 18, cream)

def draw_ancient_culture_street_gate(c, x, base):
    """Ancient Culture Street Gate: Tianjin's ornate paifang — three passages,
    red pillars, blue beams and small green tiled roofs."""
    red = rgb(160, 62, 46)
    blue = rgb(58, 104, 170)
    green = rgb(78, 130, 88)
    gold = rgb(216, 178, 74)
    for px in (x - 10, x - 4, x + 3, x + 9):
        c.fill_rect(px, base - 10, px + 1, base, red)
    # triple dark openings
    for px in (x - 8, x, x + 7):
        c.fill_rect(px - 1, base - 5, px + 1, base, rgb(32, 28, 26))
    # decorated blue beam and three little tiled roofs
    c.fill_rect(x - 11, base - 12, x + 10, base - 10, blue)
    for cx, w in [(x - 7, 5), (x, 7), (x + 7, 5)]:
        c.fill_poly([(cx - w // 2 - 1, base - 12), (cx, base - 15), (cx + w // 2 + 1, base - 12)], green)
        c.set(cx, base - 15, gold)

def draw_tianjin_olympic_center_stadium(c, x, base):
    """Tianjin Olympic Center Stadium: the Water Drop — smooth translucent oval
    shell with a continuous rounded skin rather than open concrete tiers."""
    shell = rgb(142, 184, 204)
    pale = rgb(202, 226, 232)
    dark = rgb(82, 126, 148)
    green = rgb(58, 132, 72)
    # droplet-like continuous membrane shell
    c.fill_ellipse(x, base - 6, 14, 7, shell)
    c.fill_ellipse(x - 2, base - 8, 9, 4, pale)
    # subtle panel lattice across the skin
    for px in range(x - 10, x + 11, 5):
        c.line(px, base - 11, px + 2, base - 2, dark)
    for yy in (base - 9, base - 6):
        c.line(x - 12, yy, x + 12, yy, dark)
    c.fill_ellipse(x, base - 4, 7, 2, green)
    c.fill_rect(x - 7, base - 4, x + 7, base - 2, green)

BESPOKE = {
    "tianjin": [
        ("tianjin-eye", draw_tianjin_eye, 20),
        ("tianjin-tv-tower", draw_tianjin_tv_tower, 56),
        ("tianjin-cathedral", draw_tianjin_cathedral, 94),
        ("ancient-culture-street-gate", draw_ancient_culture_street_gate, 130),
        ("tianjin-olympic-center-stadium", draw_tianjin_olympic_center_stadium, 162),
    ]
}
