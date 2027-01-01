"""Bespoke landmark portraits for Bekasi."""

from generate.landmark_kit import GOLD, INK, rgb
from generate.europe_kit import mosque, stadium, tower
from generate.southeast_asia_kit import chinese_temple, government_hall

CITY_ID = "bekasi"


def draw_patriot_stadium(c, x, base):
    """Patriot Candrabhaga Stadium: compact open concrete bowl with a bright
    roof stripe."""
    stadium(c, x, base, rgb(170, 172, 158), accent=rgb(196, 62, 48))


def draw_al_barkah(c, x, base):
    """Al-Barkah Grand Mosque: green-domed city mosque framed by tall pencil
    minarets."""
    mosque(c, x, base, rgb(202, 198, 172), minarets=2)


def draw_hok_lay_kiong(c, x, base):
    """Hok Lay Kiong Temple: red Chinese temple with curved green ceramic
    roofs."""
    chinese_temple(c, x, base, rgb(170, 54, 44), rgb(56, 124, 84))


def draw_city_hall(c, x, base):
    """Bekasi City Hall: plain tropical civic slab with fins and a flagpole."""
    government_hall(c, x, base, rgb(188, 178, 154), width=27)


def draw_clock_tower(c, x, base):
    """Bekasi Clock Tower: narrow civic clock shaft capped by a pointed roof."""
    tower(c, x, base, rgb(178, 154, 108), height=23, width=5, clock=True)


BESPOKE = {
    CITY_ID: [
        ("patriot-candrabhaga-stadium", draw_patriot_stadium, 20),
        ("al-barkah-grand-mosque", draw_al_barkah, 56),
        ("hok-lay-kiong-temple", draw_hok_lay_kiong, 94),
        ("bekasi-city-hall", draw_city_hall, 128),
        ("bekasi-clock-tower", draw_clock_tower, 162),
    ]
}
