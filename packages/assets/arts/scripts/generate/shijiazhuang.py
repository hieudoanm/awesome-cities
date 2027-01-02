"""Bespoke landmark portraits for shijiazhuang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    cable_bridge,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_zhaozhou_bridge_museum(c, x, base):
    """Zhaozhou Bridge: Li Chun's Sui-dynasty open-spandrel stone arch —
    one shallow crescent span with two small flood arches in each spandrel."""
    stone = rgb(204, 190, 164)
    dark = rgb(154, 140, 118)
    water = rgb(72, 116, 150)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0, base - 1, x0 + width, base, water)
    # low segmental deck
    c.fill_rect(x0, base - 5, x0 + width, base - 3, stone)
    # broad shallow main arch void
    c.fill_ellipse(x, base - 1, 8, 4, water)
    c.fill_rect(x - 9, base - 1, x + 9, base, water)
    # signature open spandrels: small arches piercing both shoulders
    for ax in (x - 8, x - 5, x + 4, x + 7):
        c.fill_rect(ax, base - 4, ax + 1, base - 3, water)
        c.set(ax, base - 5, water)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    for px in range(x0 + 1, x0 + width, 3):
        c.set(px, base - 7, stone)


def draw_xumi_pagoda_zhengding(c, x, base):
    """Xumi Pagoda Zhengding: multi-eaved pagoda — stacked storeys, flying roofs,
    finial mast."""
    pagoda(c, x, base, 4, 9, RED_WALL, TEMPLE_GREEN)


def draw_longxing_temple(c, x, base):
    """Longxing Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 11, rgb(200, 163, 122), rgb(199, 169, 63), roof_rise=3)


def draw_shijiazhuang_stadium(c, x, base):
    """Shijiazhuang Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 31, "full", shell=rgb(223, 205, 212), band=rgb(120, 118, 126))


def draw_hebei_museum(c, x, base):
    """Hebei Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 20, rgb(165, 156, 123), rgb(156, 92, 52), "pitch")


BESPOKE = {
    "shijiazhuang": [
        ("zhaozhou-bridge-museum", draw_zhaozhou_bridge_museum, 20),
        ("xumi-pagoda-zhengding", draw_xumi_pagoda_zhengding, 56),
        ("longxing-temple", draw_longxing_temple, 94),
        ("shijiazhuang-stadium", draw_shijiazhuang_stadium, 130),
        ("hebei-museum", draw_hebei_museum, 162),
    ]
}
