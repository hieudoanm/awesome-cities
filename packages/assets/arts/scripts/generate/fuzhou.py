"""Bespoke landmark portraits for fuzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    RED_WALL,
    church,
    city_wall,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_white_pagoda_fuzhou(c, x, base):
    """White Pagoda of fuzhou: the slim white octagonal pagoda on yu hill — seven
    plastered tiers, each eave lifting."""
    white = rgb(238, 236, 228)
    dark = rgb(160, 152, 140)
    w = 5
    y = base
    for _ in range(7):
        c.fill_rect(x - w // 2, y - 1, x + w // 2, y, white)
        c.fill_rect(x - w // 2 - 1, y - 1, x + w // 2 + 1, y - 1, dark)
        y -= 2
    c.line(x, y, x, y - 1, dark)
    c.set(x, y - 2, GOLD)


def draw_xichan_temple(c, x, base):
    """Xichan Temple: Fuzhou's ancient monastery — low vermilion halls before
    the very tall Bao'en pagoda rising behind them."""
    red = rgb(158, 58, 44)
    tile = rgb(82, 80, 76)
    brick = rgb(172, 92, 58)
    gold = rgb(216, 178, 74)
    ink = rgb(32, 28, 26)
    # towering pagoda shaft behind the monastic roofs
    y = base - 5
    w = 5
    for tier in range(5):
        c.fill_rect(x + 5 - w // 2, y - 2, x + 5 + w // 2, y, brick)
        c.fill_poly([(x + 5 - w // 2 - 2, y - 2), (x + 5, y - 4), (x + 5 + w // 2 + 2, y - 2)], tile)
        y -= 4
        w = max(2, w - 1)
    c.line(x + 5, y + 1, x + 5, y - 2, gold)
    # foreground temple hall
    c.fill_rect(x - 12, base - 6, x + 3, base, red)
    c.fill_rect(x - 7, base - 4, x - 4, base, ink)
    c.fill_poly([(x - 14, base - 6), (x - 5, base - 11), (x + 5, base - 6)], tile)
    c.set(x - 14, base - 7, tile)
    c.set(x + 5, base - 7, tile)

def draw_fuzhou_cathedral(c, x, base):
    """St Dominic's Cathedral, Fuzhou: green-brick Gothic basilica with one
    tall corner bell tower and cross-topped spire."""
    brick = rgb(118, 132, 106)
    darkbrick = rgb(82, 98, 76)
    stone = rgb(204, 196, 172)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 9, base - 9, x + 8, base, brick)
    c.fill_poly([(x - 10, base - 9), (x - 1, base - 14), (x + 9, base - 9)], darkbrick)
    c.fill_circle(x - 1, base - 7, 2, ink)
    c.fill_rect(x - 3, base - 4, x + 1, base, ink)
    # single high north tower — the cathedral's signature
    c.fill_rect(x + 5, base - 22, x + 10, base, brick)
    c.fill_rect(x + 6, base - 16, x + 9, base - 13, ink)
    c.fill_poly([(x + 4, base - 22), (x + 7, base - 28), (x + 11, base - 22)], stone)
    c.line(x + 7, base - 28, x + 7, base - 31, ink)
    c.line(x + 6, base - 30, x + 8, base - 30, ink)

def draw_fuzhou_olympic_stadium(c, x, base):
    """Fuzhou Olympic Stadium: blue-white coastal bowl whose long wave roof
    sweeps higher on one side."""
    blue = rgb(82, 136, 176)
    white = rgb(232, 236, 232)
    green = rgb(58, 132, 72)
    dark = rgb(52, 92, 124)
    c.fill_ellipse(x, base - 5, 14, 6, blue)
    c.fill_ellipse(x, base - 5, 10, 4, white)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    # asymmetric wave crest over the grandstand
    c.line(x - 13, base - 9, x - 5, base - 13, white)
    c.line(x - 5, base - 13, x + 5, base - 11, white)
    c.line(x + 5, base - 11, x + 13, base - 8, white)
    c.line(x - 12, base - 8, x + 12, base - 7, dark)

def draw_three_lanes_gate(c, x, base):
    """Three Lanes and Seven Alleys gate: whitewashed Fuzhou lane walls and a
    dark saddle-backed roof over the narrow passage."""
    white = rgb(238, 236, 226)
    tile = rgb(74, 72, 68)
    wood = rgb(112, 70, 44)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 12, base - 8, x + 12, base, white)
    # high curved/saddle wall tops typical of the historic lanes
    c.fill_poly([(x - 13, base - 8), (x - 8, base - 12), (x - 3, base - 8)], tile)
    c.fill_poly([(x + 3, base - 8), (x + 8, base - 12), (x + 13, base - 8)], tile)
    c.fill_poly([(x - 5, base - 9), (x, base - 13), (x + 5, base - 9)], tile)
    c.fill_rect(x - 2, base - 6, x + 2, base, ink)
    c.line(x - 2, base - 6, x + 2, base - 6, wood)
    c.set(x - 10, base - 4, ink)
    c.set(x + 10, base - 4, ink)

BESPOKE = {
    "fuzhou": [
        ("white-pagoda-fuzhou", draw_white_pagoda_fuzhou, 20),
        ("xichan-temple", draw_xichan_temple, 56),
        ("fuzhou-cathedral", draw_fuzhou_cathedral, 94),
        ("fuzhou-olympic-stadium", draw_fuzhou_olympic_stadium, 130),
        ("three-lanes-gate", draw_three_lanes_gate, 162),
    ]
}
