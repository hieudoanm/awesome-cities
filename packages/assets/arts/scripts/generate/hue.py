"""Bespoke landmark portraits for Hue."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import fortress
from generate.southeast_asia_kit import colonial_block, tiered_roof

CITY_ID = "hue"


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
    """Hue Imperial Citadel: fortress walls and tiered Meridian Gate."""
    fortress(c, x, base, rgb(172, 132, 88), towers=2, height=10)
    tiered_roof(c, x, base - 12, 6, rgb(126, 58, 44))
    tiered_roof(c, x, base - 16, 4, rgb(126, 58, 44))
    c.line(x, base - 17, x, base - 21, GOLD)


def draw_royal_museum(c, x, base):
    """Hue Museum of Royal Fine Arts: ochre colonial gallery facade."""
    colonial_block(c, x, base, rgb(206, 162, 82), width=29, height=9, tower=False)


def draw_truong_tien(c, x, base):
    """Truong Tien Bridge: repeated steel truss spans over the Perfume River."""
    steel = rgb(96, 116, 128)
    c.line(x - 15, base - 3, x + 15, base - 3, steel)
    for px in range(x - 14, x + 15, 6):
        c.line(px, base - 3, px, base, steel)
        c.line(px, base - 3, px + 3, base - 9, steel)
        c.line(px + 3, base - 9, px + 6, base - 3, steel)
    c.line(x - 15, base, x + 15, base, rgb(52, 112, 154))


def draw_hue_cathedral(c, x, base):
    """Hue Cathedral: modernist pale church with two tall curved spire fins."""
    stone = rgb(210, 202, 182)
    c.fill_rect(x - 9, base - 8, x + 9, base, stone)
    c.fill_poly([(x - 9, base - 8), (x, base - 13), (x + 9, base - 8)], stone)
    for tx in (x - 7, x + 7):
        c.fill_poly([(tx - 1, base - 8), (tx, base - 22), (tx + 1, base - 8)], stone)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 9, base, x + 9, base, shade(stone, 0.55))


BESPOKE = {
    CITY_ID: [
        ("thien-mu-pagoda", draw_thien_mu, 20),
        ("hue-imperial-citadel", draw_imperial_citadel, 56),
        ("hue-museum-of-royal-fine-arts", draw_royal_museum, 94),
        ("truong-tien-bridge", draw_truong_tien, 128),
        ("hue-cathedral", draw_hue_cathedral, 162),
    ]
}
