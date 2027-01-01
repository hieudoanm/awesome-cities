"""Bespoke landmark portraits for Guankou and its host city Liuyang."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.east_asia_kit import courtyard_house, modern_museum, temple_hall, upturned_roof

CITY_ID = "guankou"


def draw_liuyang_sky_theatre(c, x, base):
    """Liuyang Sky Theatre: broad wing-like riverside canopy over an oval stage."""
    shell = rgb(218, 216, 202)
    edge = rgb(178, 58, 48)
    c.fill_poly([(x - 14, base - 5), (x - 8, base - 14), (x + 8, base - 14),
                 (x + 14, base - 5), (x + 9, base), (x - 9, base)], shell)
    c.line(x - 8, base - 14, x + 8, base - 14, edge)
    c.fill_ellipse(x, base - 4, 9, 3, INK)
    c.line(x - 14, base, x + 14, base, rgb(48, 116, 158))


def draw_liuyang_confucian_temple(c, x, base):
    """Liuyang Confucian Temple: red ceremonial gate and sweeping tiled hall."""
    temple_hall(c, x, base, width=21, height=10, wall=rgb(170, 62, 44), roof=rgb(63, 94, 75), tiers=2)
    c.fill_rect(x - 1, base - 7, x + 1, base - 5, GOLD)


def draw_liuyang_museum(c, x, base):
    """Liuyang Museum: cultural complex of three clean horizontal exhibition halls."""
    body = rgb(174, 170, 152)
    for ox, w, h in ((-9, 8, 7), (0, 10, 9), (9, 8, 6)):
        c.fill_rect(x + ox - w // 2, base - h, x + ox + w // 2, base, body)
        c.line(x + ox - w // 2, base - h, x + ox + w // 2, base - h, rgb(80, 108, 122))
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.line(x - 14, base, x + 14, base, shade(body, 0.55))


def draw_china_fireworks_culture_museum(c, x, base):
    """China Fireworks Culture Museum: Tang-style hall crowned by a fireworks burst."""
    temple_hall(c, x, base, width=22, height=10, wall=rgb(164, 71, 48), roof=rgb(74, 100, 80), tiers=2)
    cx, cy = x, base - 24
    for dx, dy in ((0, -4), (0, 4), (-4, 0), (4, 0), (-3, -3), (3, -3), (-3, 3), (3, 3)):
        c.line(cx, cy, cx + dx, cy + dy, GOLD)
    c.set(cx, cy, rgb(204, 54, 42))


def draw_former_residence_of_tan_sitong(c, x, base):
    """Former Residence of Tan Sitong: grey Hunan courtyard behind a white wall."""
    wall = rgb(186, 181, 162)
    courtyard_house(c, x, base, width=25, wall=wall, roof=rgb(70, 84, 82), hall=True)
    c.fill_rect(x + 8, base - 8, x + 10, base - 6, INK)


BESPOKE = {
    CITY_ID: [
        ("liuyang-sky-theatre", draw_liuyang_sky_theatre, 20),
        ("liuyang-confucian-temple", draw_liuyang_confucian_temple, 56),
        ("liuyang-museum", draw_liuyang_museum, 94),
        ("china-fireworks-culture-museum", draw_china_fireworks_culture_museum, 128),
        ("former-residence-of-tan-sitong", draw_former_residence_of_tan_sitong, 162),
    ]
}
