"""Bespoke landmark portraits for Hue."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import fortress

CITY_ID = "hue"

WATER = rgb(52, 112, 154)


def vn_roof(c, x, y, half, color):
    """Vietnamese curved tile roof: concave sweep, hard-lifted eave corners."""
    dark = shade(color, 0.5)
    c.line(x - half + 3, y - 3, x + half - 3, y - 3, color)
    c.line(x - half + 2, y - 2, x + half - 2, y - 2, color)
    c.line(x - half + 1, y - 1, x + half - 1, y - 1, color)
    c.line(x - half, y, x + half, y, color)
    for sx in (-1, 1):
        c.set(x + sx * (half + 1), y - 1, color)
        c.set(x + sx * half, y - 2, color)
        c.set(x + sx * (half + 1), y - 2, dark)
    c.line(x - half + 4, y - 4, x + half - 4, y - 4, dark)
    c.line(x - half + 1, y - 1, x + half - 1, y - 1, dark)
    return y - 4


def draw_thien_mu(c, x, base):
    """Thien Mu Pagoda: seven-tier tapering octagonal brick tower."""
    brick = rgb(176, 104, 62)
    dark = shade(brick, 0.55)
    y = base
    for i in range(7):
        hw = 5 - min(3, i // 2)
        c.fill_rect(x - hw, y - 3, x + hw, y, brick)
        c.line(x - hw - 1, y - 3, x + hw + 1, y - 3, dark)
        y -= 4
    c.line(x, y + 1, x, y - 2, GOLD)
    c.line(x - 5, base, x + 5, base, dark)


def draw_imperial_citadel(c, x, base):
    """Hue Imperial Citadel: fortress walls and the tiered Ngo Mon gate."""
    stone = rgb(172, 132, 88)
    dark = shade(stone, 0.55)
    roof = rgb(126, 58, 44)
    # long crenellated walls stepping down from the gate
    for wx, ww, wh in ((x - 13, 5, 5), (x - 7, 4, 6), (x + 4, 4, 6), (x + 9, 5, 5)):
        c.fill_rect(wx, base - wh, wx + ww, base, stone)
        for bx in range(wx, wx + ww + 1, 2):
            c.set(bx, base - wh - 1, stone)
    # gate block: massive stone base with arched passage
    c.fill_rect(x - 3, base - 9, x + 3, base, stone)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x, base - 5, INK)
    # two curved roof tiers over the gate — the Ngo Mon silhouette
    y1 = vn_roof(c, x, base - 10, 8, roof)
    c.fill_rect(x - 4, y1 - 3, x + 4, y1, stone)
    y2 = vn_roof(c, x, y1 - 3, 5, roof)
    c.line(x, y2 - 1, x, y2 - 4, GOLD)
    c.line(x - 13, base, x + 14, base, dark)


def draw_royal_museum(c, x, base):
    """Hue Museum of Royal Fine Arts: long arched loggia under a tiled hip roof."""
    plaster = rgb(214, 174, 96)
    dark = shade(plaster, 0.55)
    roof = rgb(144, 64, 44)
    half = 13
    # long low hall
    c.fill_rect(x - half, base - 7, x + half, base, plaster)
    # continuous arched loggia: repeated arch voids with columns between
    for wx in range(x - half + 2, x + half - 1, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 1, INK)
        c.set(wx, base - 6, INK)
    # colonnade floor band
    c.line(x - half, base, x + half, base, dark)
    # broad tiled hip roof with lifted ends
    c.fill_poly([(x - half - 2, base - 8), (x - half + 2, base - 11),
                 (x + half - 2, base - 11), (x + half + 2, base - 8)], roof)
    for sx in (-1, 1):
        c.set(x + sx * (half + 2), base - 9, roof)
        c.set(x + sx * (half + 1), base - 10, roof)
    c.line(x - half + 3, base - 12, x + half - 3, base - 12, shade(roof, 0.55))


def draw_truong_tien(c, x, base):
    """Truong Tien Bridge: repeated steel truss spans over the Perfume River."""
    steel = rgb(96, 116, 128)
    c.line(x - 15, base - 3, x + 15, base - 3, steel)
    for px in range(x - 14, x + 15, 6):
        c.line(px, base - 3, px, base, steel)
        c.line(px, base - 3, px + 3, base - 9, steel)
        c.line(px + 3, base - 9, px + 6, base - 3, steel)
    c.line(x - 15, base, x + 15, base, WATER)


def draw_hue_cathedral(c, x, base):
    """Hue Cathedral (Phu Cam): two tall straight bell towers framing a steep
    pointed glass gable — Ngo Viet Thu's modernist silhouette."""
    stone = rgb(208, 202, 186)
    dark = shade(stone, 0.62)
    lite = rgb(228, 224, 210)
    glass = rgb(64, 84, 104)
    # broad low nave mass
    c.fill_rect(x - 12, base - 5, x + 12, base, stone)
    # twin bell towers: tall straight shafts with vertical ribbing
    for sx in (-1, 1):
        tx = x + sx * 8
        c.fill_rect(tx - 2, base - 24, tx + 2, base, stone)
        # vertical rib lines — the towers' concrete fin texture
        c.line(tx - 1, base - 24, tx - 1, base, lite)
        c.line(tx + 1, base - 24, tx + 1, base, dark)
        # cap slab and small cross
        c.line(tx - 2, base - 25, tx + 2, base - 25, dark)
        c.line(tx, base - 26, tx, base - 27, dark)
    # steep pointed central gable — the 'open bible' peak
    c.fill_poly([(x - 5, base - 5), (x, base - 19), (x + 5, base - 5)], stone)
    # tall strip of coloured glass down the gable centre
    c.fill_poly([(x - 1, base - 5), (x, base - 17), (x + 1, base - 5)], glass)
    # cross crowning the peak
    c.line(x, base - 20, x, base - 22, dark)
    c.line(x - 1, base - 21, x + 1, base - 21, dark)
    # dark entrance
    c.fill_rect(x - 1, base - 3, x + 1, base, shade(glass, 0.7))
    c.line(x - 12, base, x + 12, base, dark)


BESPOKE = {
    CITY_ID: [
        ("thien-mu-pagoda", draw_thien_mu, 20),
        ("hue-imperial-citadel", draw_imperial_citadel, 56),
        ("hue-museum-of-royal-fine-arts", draw_royal_museum, 94),
        ("truong-tien-bridge", draw_truong_tien, 128),
        ("hue-cathedral", draw_hue_cathedral, 162),
    ]
}
