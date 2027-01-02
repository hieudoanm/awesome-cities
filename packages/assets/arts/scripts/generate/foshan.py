"""Bespoke landmark portraits for foshan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD, IMPERIAL_YELLOW, RED_WALL, TEMPLE_GREEN,
    ancient_town, rgb, stadium_bowl, temple_hall,
    tower_block, GREY_TILE, INK, WHITE_WALL,
    hip_roof,
)


def draw_foshan_ancestral_temple(c, x, base):
    """Foshan Ancestral Temple: the beidi temple — ornate cantonese roofs with
    ceramic figurine ridges, red walls, the famous pottery ridge."""
    temple_hall(c, x, base, 12, RED_WALL, TEMPLE_GREEN)
    # pottery figurine studs along the ridge
    c.set(x - 3, base - 9, GOLD)
    c.set(x, base - 11, GOLD)
    c.set(x + 3, base - 9, GOLD)


def draw_nanfeng_ancient_kiln(c, x, base):
    """Nanfeng Ancient Kiln: the five-century dragon kiln — a long stepped
    brick tube crawling uphill, arched stoke holes and little chimneys."""
    brick = rgb(154, 82, 52)
    dark = rgb(106, 54, 36)
    # sloping dragon body, stepped up the hill
    for i in range(6):
        xx = x - 9 + i * 3
        yy = base - i
        c.fill_rect(xx, yy - 3, xx + 3, yy, brick)
        c.fill_rect(xx + 1, yy - 2, xx + 2, yy - 1, INK)
    # tiled cap following the slope
    c.line(x - 10, base - 3, x + 9, base - 9, dark)
    c.line(x - 10, base - 4, x + 9, base - 10, brick)
    # kiln chimneys
    for cx in (x - 5, x + 2, x + 7):
        c.line(cx, base - 5, cx, base - 9, dark)
        c.set(cx, base - 10, INK)


def draw_century_lotus_stadium(c, x, base):
    """Century Lotus Stadium: a vast white spoked membrane roof — forty
    folded petals opening like a lotus over the circular bowl."""
    white = rgb(234, 234, 228)
    shade_col = rgb(170, 172, 168)
    green = rgb(66, 126, 74)
    width = 29
    x0 = x - width // 2
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, rgb(184, 180, 170))
    c.fill_rect(x0 + 6, base - 3, x0 + width - 6, base - 1, green)
    # overlapping petal points around the rim
    for px in range(x0 + 1, x0 + width - 2, 3):
        c.fill_poly([(px, base - 7), (px + 2, base - 10), (px + 4, base - 7)], white)
    c.fill_ellipse(x, base - 7, 14, 2, white)
    for rx in range(x0 + 2, x0 + width - 1, 3):
        c.line(rx, base - 9, x, base - 7, shade_col)


def draw_foshan_tower(c, x, base):
    """Foshan Tower: the television tower's tapering concrete shaft with a
    broad circular observation lantern above a low podium."""
    shaft = rgb(198, 196, 188)
    dark = rgb(138, 138, 132)
    glass = rgb(74, 138, 172)
    c.fill_rect(x - 5, base - 1, x + 5, base, rgb(152, 146, 134))
    c.fill_poly([(x - 3, base - 1), (x - 1, base - 12), (x + 1, base - 12), (x + 3, base - 1)], shaft)
    # broad double-deck lantern
    c.fill_rect(x - 4, base - 15, x + 4, base - 12, shaft)
    c.line(x - 4, base - 13, x + 4, base - 13, glass)
    c.line(x - 4, base - 15, x + 4, base - 15, dark)
    c.line(x, base - 15, x, base - 19, dark)
    c.set(x, base - 20, GOLD)


def draw_xiqiao_mountain_temple(c, x, base):
    """Xiqiao Mountain: the towering white Nanhai Guanyin seated above
    temple roofs on the green volcanic hill."""
    green = rgb(64, 118, 68)
    white = rgb(232, 230, 218)
    shade_col = rgb(184, 182, 170)
    tile = rgb(80, 86, 82)
    # green hill plinth
    c.fill_poly([(x - 10, base), (x, base - 5), (x + 10, base)], green)
    # seated white Guanyin silhouette
    c.fill_circle(x, base - 12, 2, white)
    c.fill_rect(x - 2, base - 10, x + 2, base - 7, white)
    c.fill_rect(x - 5, base - 7, x + 5, base - 4, white)
    c.line(x - 3, base - 6, x + 3, base - 6, shade_col)
    # small temple roofs at the foot
    for hx in (x - 8, x + 4):
        c.fill_rect(hx, base - 2, hx + 4, base, rgb(154, 62, 44))
        hip_roof(c, hx - 1, hx + 5, base - 2, 1, tile)


BESPOKE = {
    "foshan": [
        ("foshan-ancestral-temple", draw_foshan_ancestral_temple, 20),
        ("nanfeng-ancient-kiln", draw_nanfeng_ancient_kiln, 56),
        ("century-lotus-stadium", draw_century_lotus_stadium, 94),
        ("foshan-tower", draw_foshan_tower, 130),
        ("xiqiao-mountain-temple", draw_xiqiao_mountain_temple, 162),
    ]
}
