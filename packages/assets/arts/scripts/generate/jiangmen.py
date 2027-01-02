"""Bespoke landmark portraits for jiangmen — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    STONE,
    ancient_town,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_kaiping_diaolou(c, x, base):
    """Kaiping Diaolou: the overseas-chinese watchtower house — fortress-like
    concrete shaft, narrow gun-slit windows, renaissance crown loggia."""
    concrete = rgb(196, 182, 158)
    dark = rgb(150, 138, 116)
    c.fill_rect(x - 3, base - 10, x + 3, base, concrete)
    for wy in range(base - 8, base - 1, 3):
        c.set(x - 1, wy, INK)
        c.set(x + 1, wy, INK)
    # ornate crown — wider loggia + little pediment
    c.fill_rect(x - 4, base - 12, x + 4, base - 10, concrete)
    c.set(x - 2, base - 11, INK)
    c.set(x, base - 11, INK)
    c.set(x + 2, base - 11, INK)
    c.fill_poly(
        [(x - 3, base - 12), (x, base - 14), (x + 3, base - 12)],
        dark,
    )


def draw_chikan_ancient_town(c, x, base):
    """Chikan Ancient Town: riverside qilou shophouses — continuous arcaded
    walkways, narrow upper windows and signboards."""
    plaster = rgb(214, 198, 164)
    shadow = rgb(92, 70, 52)
    tile = rgb(84, 78, 70)
    water = rgb(72, 122, 154)
    red = rgb(158, 62, 46)
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    c.fill_rect(x - 14, base - 10, x + 14, base - 1, plaster)
    # arcade rhythm is the signature
    for px in range(x - 13, x + 14, 4):
        c.fill_rect(px, base - 4, px + 1, base - 1, shadow)
        c.fill_rect(px, base - 8, px + 1, base - 6, rgb(32, 28, 26))
    for px, col in [(x - 10, red), (x, rgb(58, 104, 170)), (x + 9, red)]:
        c.fill_rect(px - 2, base - 10, px + 2, base - 8, col)
    c.fill_poly([(x - 15, base - 10), (x, base - 13), (x + 15, base - 10)], tile)

def draw_jiangmen_museum(c, x, base):
    """Jiangmen Museum: white overseas-Chinese cultural museum with a broad
    wave-like roof echoing emigrant ships and the Tan river."""
    white = rgb(230, 228, 214)
    glass = rgb(82, 128, 150)
    grey = rgb(142, 146, 140)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 12, base - 7, x + 12, base, white)
    c.fill_rect(x - 10, base - 5, x + 10, base - 2, glass)
    # undulating ship/wave roof
    pts = [(x - 14, base - 7), (x - 8, base - 12), (x - 2, base - 9), (x + 5, base - 13), (x + 14, base - 8)]
    for i in range(len(pts) - 1):
        x1, y1 = pts[i]; x2, y2 = pts[i + 1]
        c.line(x1, y1, x2, y2, grey)
        c.line(x1, y1 + 1, x2, y2 + 1, grey)
    c.fill_rect(x - 2, base - 3, x + 2, base, ink)

def draw_jiangmen_sports_center_stadium(c, x, base):
    """Jiangmen Sports Center Stadium: oval silver arena with a blue translucent
    canopy dipping low over the main stand."""
    silver = rgb(176, 180, 174)
    blue = rgb(74, 130, 176)
    green = rgb(58, 132, 72)
    white = rgb(228, 232, 226)
    c.fill_ellipse(x, base - 5, 14, 6, silver)
    c.fill_ellipse(x, base - 5, 10, 4, blue)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    c.fill_poly([(x - 14, base - 8), (x - 3, base - 12), (x + 14, base - 8), (x + 12, base - 6), (x - 12, base - 6)], white)
    c.line(x - 13, base - 8, x + 13, base - 8, blue)

def draw_cha_an_temple(c, x, base):
    """Cha'an Temple: Jiangmen hillside monastery — red prayer hall under dark
    tiles with a small pagoda rising through trees."""
    red = rgb(158, 58, 44)
    tile = rgb(72, 72, 68)
    green = rgb(62, 108, 62)
    brick = rgb(168, 88, 54)
    gold = rgb(216, 178, 74)
    for tx, ty in [(x - 12, base - 3), (x + 11, base - 4), (x - 7, base - 9)]:
        c.fill_circle(tx, ty, 3, green)
    c.fill_rect(x - 9, base - 7, x + 7, base, red)
    c.fill_poly([(x - 12, base - 7), (x - 1, base - 12), (x + 10, base - 7)], tile)
    # compact rear pagoda
    y = base - 4
    for tier, w in [(0, 6), (1, 5), (2, 4)]:
        c.fill_rect(x + 8 - w // 2, y - 2, x + 8 + w // 2, y, brick)
        c.fill_poly([(x + 8 - w // 2 - 1, y - 2), (x + 8, y - 4), (x + 8 + w // 2 + 1, y - 2)], tile)
        y -= 4
    c.line(x + 8, y + 1, x + 8, y - 1, gold)

BESPOKE = {
    "jiangmen": [
        ("kaiping-diaolou", draw_kaiping_diaolou, 20),
        ("chikan-ancient-town", draw_chikan_ancient_town, 56),
        ("jiangmen-museum", draw_jiangmen_museum, 94),
        ("jiangmen-sports-center-stadium", draw_jiangmen_sports_center_stadium, 130),
        ("cha-an-temple", draw_cha_an_temple, 162),
    ]
}
