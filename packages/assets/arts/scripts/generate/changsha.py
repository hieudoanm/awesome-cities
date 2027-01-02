"""Bespoke landmark portraits for changsha — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    STONE,
    city_wall,
    museum_box,
    rgb,
    shade,
    stadium_bowl,
    temple_hall,
)


def draw_yuelu_academy(c, x, base):
    """Yuelu Academy: the thousand-year confucian academy at the mountain foot —
    grey-tiled lecture halls behind the plaque gate."""
    temple_hall(c, x, base, 12, rgb(180, 100, 70), GREY_TILE)


def draw_tianxin_pavilion(c, x, base):
    """Tianxin Pavilion: changsha's old-city gate tower on the last surviving wall
    fragment — brick rampart, twin-eaved watchtower."""
    city_wall(c, x, base, 12, 5)


def draw_orange_isle_mao_statue(c, x, base):
    """Orange Isle Mao Statue: the colossal young mao head of changsha — the
    windswept granite portrait rising over the xiang river isle."""
    granite = rgb(198, 170, 140)
    dark = rgb(152, 126, 98)
    # the head profile — massive blocky portrait bust
    c.fill_rect(x - 4, base - 8, x + 4, base - 1, granite)
    # hair sweep
    c.fill_rect(x - 5, base - 9, x + 3, base - 8, dark)
    c.set(x - 5, base - 10, dark)
    c.set(x - 4, base - 10, dark)
    # face plane highlights
    c.fill_rect(x, base - 7, x + 3, base - 3, shade(granite, 1.1))
    c.set(x + 2, base - 6, dark)
    # base isle
    c.fill_rect(x - 6, base - 1, x + 6, base, rgb(108, 130, 88))


def draw_helong_stadium(c, x, base):
    """Helong Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 30, "full", shell=rgb(212, 212, 200), band=rgb(74, 132, 92))


def draw_hunan_provincial_museum(c, x, base):
    """Hunan Provincial Museum: civic museum — bold horizontal slab, slit windows,
    plinth."""
    museum_box(c, x, base, 14, rgb(197, 196, 173), rgb(116, 89, 75), "flat")


BESPOKE = {
    "changsha": [
        ("yuelu-academy", draw_yuelu_academy, 20),
        ("tianxin-pavilion", draw_tianxin_pavilion, 56),
        ("orange-isle-mao-statue", draw_orange_isle_mao_statue, 94),
        ("helong-stadium", draw_helong_stadium, 130),
        ("hunan-provincial-museum", draw_hunan_provincial_museum, 162),
    ]
}
