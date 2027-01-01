"""Bespoke landmark portraits for Jieyang."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.east_asia_kit import courtyard_house, gate_tower, temple_hall, upturned_roof

CITY_ID = "jieyang"


def draw_jinxian_gate(c, x, base):
    """Jinxian Gate Tower: red ceremonial gatehouse with two dramatic roof layers."""
    gate_tower(c, x, base, width=20, wall=rgb(168, 59, 42), roof=rgb(55, 91, 75), tiers=2)


def draw_jieyang_confucian_temple(c, x, base):
    """Jieyang Confucian Temple: broad red hall with Chaozhou ceramic ridge ornaments."""
    temple_hall(c, x, base, width=22, height=10, wall=rgb(171, 62, 43), roof=rgb(61, 97, 78), tiers=2)
    for ox in (-7, -3, 3, 7):
        c.set(x + ox, base - 15, GOLD)


def draw_jieyang_tower(c, x, base):
    """Jieyang Tower: modern monumental tower recalling stacked Han gatehouses."""
    wall = rgb(158, 76, 52)
    c.fill_rect(x - 7, base - 12, x + 7, base, shade(wall, 0.78))
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    for y, hw in ((base - 12, 9), (base - 17, 7), (base - 22, 5), (base - 27, 3)):
        c.fill_rect(x - hw + 2, y + 1, x + hw - 2, y + 3, wall)
        upturned_roof(c, x, y, hw, rgb(65, 92, 76))
    c.line(x, base - 31, x, base - 34, GOLD)


def draw_jieyang_city_god_temple(c, x, base):
    """Jieyang City God Temple: dense ornate roofs with dragon-like curved ridges."""
    temple_hall(c, x, base, width=20, height=9, wall=rgb(162, 66, 46), roof=rgb(51, 103, 82), tiers=1)
    for sx in (-1, 1):
        c.line(x + sx * 4, base - 12, x + sx * 8, base - 15, GOLD)
        c.set(x + sx * 9, base - 15, rgb(204, 54, 42))


def draw_former_residence_of_ding_richang(c, x, base):
    """Ding Richang residence: compact Chaoshan grey courtyard with recessed gate."""
    wall = rgb(158, 158, 143)
    courtyard_house(c, x, base, width=24, wall=wall, roof=rgb(66, 80, 78), hall=True)
    c.fill_rect(x - 1, base - 6, x + 1, base, INK)
    c.set(x - 4, base - 4, rgb(190, 54, 42))


BESPOKE = {
    CITY_ID: [
        ("jinxian-gate", draw_jinxian_gate, 20),
        ("jieyang-confucian-temple", draw_jieyang_confucian_temple, 56),
        ("jieyang-tower", draw_jieyang_tower, 94),
        ("jieyang-city-god-temple", draw_jieyang_city_god_temple, 128),
        ("former-residence-of-ding-richang", draw_former_residence_of_ding_richang, 162),
    ]
}
