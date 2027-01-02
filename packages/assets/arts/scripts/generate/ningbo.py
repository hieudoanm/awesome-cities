"""Bespoke landmark portraits for ningbo — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    church,
    pagoda,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_tianyi_pavilion(c, x, base):
    """Tianyi Pavilion: China's oldest private library — two-storey black-tile
    and white-wall Baoshu building with bow-shaped fire gables above Tianyi pond."""
    white = rgb(226, 222, 208)
    dark = rgb(74, 76, 72)
    timber = rgb(106, 76, 52)
    # Tianyi pond reflection strip
    c.fill_rect(x - 11, base - 1, x + 11, base, rgb(72, 116, 150))
    # broad six-bay two-storey library body
    c.fill_rect(x - 9, base - 7, x + 9, base - 1, white)
    c.line(x - 9, base - 4, x + 9, base - 4, timber)
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 5, timber)
        c.fill_rect(wx, base - 3, wx + 1, base - 2, timber)
    # flush gable tile roof plus the raised bow-shaped fire walls
    c.fill_poly([(x - 10, base - 7), (x, base - 10), (x + 10, base - 7)], dark)
    c.line(x - 8, base - 7, x - 8, base - 10, white)
    c.line(x + 8, base - 7, x + 8, base - 10, white)
    c.set(x - 8, base - 11, white)
    c.set(x + 8, base - 11, white)


def draw_tianfeng_pagoda(c, x, base):
    """Tianfeng Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 5, 9, RED_WALL, GREY_TILE)


def draw_ningbo_cathedral(c, x, base):
    """Ningbo Cathedral: gabled church nave with spire."""
    church(c, x, base, rgb(214, 206, 172), rgb(121, 99, 94), 13)


def draw_ningbo_olympic_sports_centre(c, x, base):
    """Ningbo Olympic Sports Centre: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 26, "full", shell=rgb(204, 200, 186), band=rgb(55, 105, 170))


def draw_king_ashoka_temple(c, x, base):
    """King Ashoka Temple: chinese temple hall — columned body under a heavy hip
    roof with lifted eaves."""
    temple_hall(c, x, base, 12, rgb(191, 90, 70), rgb(79, 124, 88), roof_rise=3)


BESPOKE = {
    "ningbo": [
        ("tianyi-pavilion", draw_tianyi_pavilion, 20),
        ("tianfeng-pagoda", draw_tianfeng_pagoda, 56),
        ("ningbo-cathedral", draw_ningbo_cathedral, 94),
        ("ningbo-olympic-sports-centre", draw_ningbo_olympic_sports_centre, 130),
        ("king-ashoka-temple", draw_king_ashoka_temple, 162),
    ]
}
