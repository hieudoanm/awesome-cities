"""Bespoke landmark portraits for Davao."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import obelisk, palace, stadium
from generate.southeast_asia_kit import chinese_temple

CITY_ID = "davao"


def draw_san_pedro(c, x, base):
    """San Pedro Cathedral Davao: modern curved ark-like roof facade."""
    stone = rgb(204, 190, 164)
    roof = rgb(94, 86, 72)
    c.fill_rect(x - 9, base - 8, x + 9, base, stone)
    c.fill_poly([(x - 9, base - 8), (x - 1, base - 14), (x + 9, base - 10), (x + 9, base - 8)], roof)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x, base - 14, x, base - 18, GOLD)
    c.line(x - 9, base, x + 9, base, shade(stone, 0.56))


def draw_lon_wa(c, x, base):
    """Lon Wa Buddhist Temple: red Chinese temple with flared green roof."""
    chinese_temple(c, x, base, rgb(174, 58, 44), rgb(52, 124, 82))


def draw_rizal_park(c, x, base):
    """Rizal Park Monument Davao: modest obelisk on stepped plinth."""
    obelisk(c, x, base, rgb(196, 184, 154), height=22, plinth=True)


def draw_city_hall(c, x, base):
    """Davao City Hall: classical columned municipal facade."""
    palace(c, x, base, rgb(202, 184, 142), width=28, height=9, columns=True, pediment=True)


def draw_up_mindanao(c, x, base):
    """UP Mindanao Stadium: compact university athletics bowl."""
    stadium(c, x, base, rgb(170, 172, 156), accent=rgb(120, 54, 142), fins=False)


BESPOKE = {
    CITY_ID: [
        ("san-pedro-cathedral-davao", draw_san_pedro, 20),
        ("lon-wa-buddhist-temple", draw_lon_wa, 56),
        ("rizal-park-monument-davao", draw_rizal_park, 94),
        ("davao-city-hall", draw_city_hall, 128),
        ("up-mindanao-stadium", draw_up_mindanao, 162),
    ]
}
