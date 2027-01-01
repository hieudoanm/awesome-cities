"""Bespoke landmark portraits for Huainan."""

from generate.landmark_kit import INK, rgb, shade
from generate.east_asia_kit import city_wall, modern_museum, temple_hall, upturned_roof
from generate.europe_kit import stadium

CITY_ID = "huainan"


def draw_shouxian_ancient_city_wall(c, x, base):
    """Shouxian Ancient City Wall: broad crenellated Song wall and central gate."""
    city_wall(c, x, base, width=30, height=9, stone=rgb(146, 126, 96), gatehouse=True)


def draw_anhui_chu_culture_museum(c, x, base):
    """Anhui Chu Culture Museum: monumental dark sloping roof over pale galleries."""
    body = rgb(184, 176, 153)
    c.fill_rect(x - 13, base - 8, x + 13, base, body)
    c.fill_poly([(x - 16, base - 8), (x - 6, base - 15), (x + 11, base - 11), (x + 15, base - 8)], rgb(68, 82, 76))
    for wx in range(x - 9, x + 10, 5):
        c.fill_rect(wx, base - 6, wx + 1, base - 2, INK)
    c.line(x - 13, base, x + 13, base, shade(body, 0.55))


def draw_shouzhou_confucian_temple(c, x, base):
    """Shouzhou Confucian Temple: axial red Dacheng hall behind a ceremonial gate."""
    temple_hall(c, x, base, width=20, height=10, wall=rgb(170, 64, 45), roof=rgb(63, 94, 78), tiers=2)
    c.fill_rect(x - 13, base - 5, x - 11, base, rgb(170, 64, 45))
    upturned_roof(c, x - 12, base - 5, 3, rgb(63, 94, 78))


def draw_bao_en_temple_shouxian(c, x, base):
    """Bao'en Temple: ancient monastic hall with a compact side pagoda."""
    temple_hall(c, x - 2, base, width=19, height=9, wall=rgb(160, 76, 52), roof=rgb(76, 103, 84), tiers=1)
    tx = x + 11
    y = base
    for i in range(4):
        w = 3 - (i > 2)
        c.fill_rect(tx - w, y - 3, tx + w, y, rgb(144, 98, 65))
        upturned_roof(c, tx, y - 3, w + 1, rgb(76, 103, 84))
        y -= 6


def draw_huainan_olympic_sports_center_stadium(c, x, base):
    """Huainan Olympic stadium: rugby-ball lattice shell and open oval rim."""
    concrete = rgb(170, 172, 160)
    stadium(c, x, base, concrete, accent=rgb(78, 124, 144), fins=True)
    for dx in (-9, -4, 1, 6):
        c.line(x + dx, base - 10, x + dx + 5, base - 1, shade(concrete, 0.5))


BESPOKE = {
    CITY_ID: [
        ("shouxian-ancient-city-wall", draw_shouxian_ancient_city_wall, 20),
        ("anhui-chu-culture-museum", draw_anhui_chu_culture_museum, 56),
        ("shouzhou-confucian-temple", draw_shouzhou_confucian_temple, 94),
        ("bao-en-temple-shouxian", draw_bao_en_temple_shouxian, 128),
        ("huainan-olympic-sports-center-stadium", draw_huainan_olympic_sports_center_stadium, 162),
    ]
}
