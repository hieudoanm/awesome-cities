"""Bespoke landmark portraits for Taizhou, Jiangsu."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.east_asia_kit import garden_pavilion, modern_museum, temple_hall, upturned_roof

CITY_ID = "taizhou"


def draw_wanghai_tower(c, x, base):
    """Wanghai Tower: grand three-storey riverside pavilion with broad stacked roofs."""
    wall = rgb(162, 77, 52)
    roof = rgb(61, 96, 80)
    c.fill_rect(x - 8, base - 9, x + 8, base, wall)
    c.fill_rect(x - 6, base - 15, x + 6, base - 9, wall)
    c.fill_rect(x - 4, base - 21, x + 4, base - 15, wall)
    for y, hw in ((base - 9, 10), (base - 15, 8), (base - 21, 6)):
        upturned_roof(c, x, y, hw, roof)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x, base - 25, x, base - 28, GOLD)


def draw_mei_lanfang_memorial_hall(c, x, base):
    """Mei Lanfang Memorial Hall: white garden walls and an opera-pavilion courtyard."""
    garden_pavilion(c, x, base, wall=rgb(208, 201, 178), roof=rgb(70, 92, 78), water=True)
    c.fill_rect(x + 8, base - 11, x + 11, base - 3, rgb(202, 194, 172))
    c.fill_poly([(x + 8, base - 11), (x + 9, base - 14), (x + 11, base - 11)], rgb(64, 88, 76))
    c.set(x + 9, base - 7, INK)


def draw_guangxiao_temple_taizhou(c, x, base):
    """Guangxiao Temple: red monastic hall with a small relic pagoda alongside."""
    temple_hall(c, x - 3, base, width=19, height=10, wall=rgb(169, 69, 48), roof=rgb(65, 98, 80), tiers=2)
    tx = x + 11
    for i in range(3):
        y = base - i * 6
        c.fill_rect(tx - 3 + i // 2, y - 3, tx + 3 - i // 2, y, rgb(157, 101, 66))
        upturned_roof(c, tx, y - 3, 4 - i // 2, rgb(65, 98, 80))


def draw_taizhou_museum(c, x, base):
    """Taizhou Museum: crisp folded modern facade above the old-city cultural district."""
    modern_museum(c, x, base, width=27, body=rgb(176, 174, 158), accent=rgb(76, 109, 124), mode="angular")


def draw_memorial_hall_of_the_birthplace_of_the_pla_navy(c, x, base):
    """PLA Navy birthplace memorial: white naval hall with mast, sail and anchor."""
    stone = rgb(202, 202, 190)
    modern_museum(c, x, base, width=24, body=stone, accent=rgb(66, 103, 140), mode="slab")
    c.line(x + 9, base, x + 9, base - 20, INK)
    c.fill_poly([(x + 9, base - 19), (x + 9, base - 6), (x + 2, base - 6)], rgb(232, 232, 220))
    c.line(x + 9, base - 1, x + 13, base - 1, INK)
    c.set(x + 9, base - 21, rgb(190, 44, 38))


BESPOKE = {
    CITY_ID: [
        ("wanghai-tower", draw_wanghai_tower, 20),
        ("mei-lanfang-memorial-hall", draw_mei_lanfang_memorial_hall, 56),
        ("guangxiao-temple-taizhou", draw_guangxiao_temple_taizhou, 94),
        ("taizhou-museum", draw_taizhou_museum, 128),
        ("memorial-hall-of-the-birthplace-of-the-pla-navy", draw_memorial_hall_of_the_birthplace_of_the_pla_navy, 162),
    ]
}
