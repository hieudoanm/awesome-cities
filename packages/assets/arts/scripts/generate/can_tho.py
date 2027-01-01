"""Bespoke landmark portraits for Can Tho."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.southeast_asia_kit import chinese_temple, colonial_block, tiered_roof, tiered_temple

CITY_ID = "can-tho"


def draw_museum(c, x, base):
    """Can Tho Museum: yellow colonial museum with central pediment."""
    colonial_block(c, x, base, rgb(214, 178, 92), width=28, height=9, tower=True)


def draw_ong_pagoda(c, x, base):
    """Ong Pagoda: red Chinese temple with curved green ceramic roof."""
    chinese_temple(c, x, base, rgb(172, 58, 44), rgb(52, 124, 82))


def draw_can_tho_bridge(c, x, base):
    """Can Tho Bridge: twin-pylon cable-stayed bridge over the Hau River."""
    concrete = rgb(196, 196, 182)
    dark = shade(concrete, 0.55)
    c.line(x - 15, base - 3, x + 15, base - 3, concrete)
    for tx in (x - 5, x + 5):
        c.fill_rect(tx - 1, base - 20, tx + 1, base - 3, concrete)
        c.line(tx, base - 20, tx, base - 22, dark)
        for dx in (-10, -6, 6, 10):
            c.line(tx, base - 18, tx + dx, base - 3, concrete)
    c.line(x - 15, base, x + 15, base, rgb(52, 112, 154))


def draw_binh_thuy(c, x, base):
    """Binh Thuy Temple: ornate southern Vietnamese tiered temple hall."""
    tiered_temple(c, x, base, rgb(192, 126, 58), rgb(54, 122, 82), tiers=3)


def draw_ninh_kieu_tower(c, x, base):
    """Ninh Kieu Pier Tower: small riverfront lookout with tiled cap."""
    stone = rgb(190, 162, 108)
    c.fill_rect(x - 3, base - 17, x + 3, base, stone)
    tiered_roof(c, x, base - 17, 5, rgb(116, 64, 48))
    c.line(x, base - 21, x, base - 24, GOLD)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.line(x - 8, base, x + 8, base, rgb(52, 112, 154))


BESPOKE = {
    CITY_ID: [
        ("can-tho-museum", draw_museum, 20),
        ("ong-pagoda", draw_ong_pagoda, 56),
        ("can-tho-bridge", draw_can_tho_bridge, 94),
        ("binh-thuy-temple", draw_binh_thuy, 128),
        ("ninh-kieu-pier-tower", draw_ninh_kieu_tower, 162),
    ]
}
