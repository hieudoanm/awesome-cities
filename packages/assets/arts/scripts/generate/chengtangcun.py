"""Bespoke landmark portraits for chengtangcun — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, INK, hip_roof, rgb


def draw_tengzhou_museum(c, x, base):
    """Tengzhou Museum: home of the han stone reliefs — heavy stone-clad
    hall, deep frieze band of carved panels echoing the tomb slabs inside."""
    stone = rgb(202, 194, 180)
    dark = rgb(148, 140, 126)
    width = 18
    x0 = x - width // 2
    # heavy stone hall
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, stone)
    c.line(x0 + 1, base - 5, x0 + width - 1, base - 5, dark)
    # frieze of carved relief panels — the han stone gallery's signature
    for px in range(x0 + 2, x0 + width - 3, 3):
        c.fill_rect(px, base - 4, px + 1, base - 3, dark)
        c.set(px, base - 4, rgb(120, 112, 98))
    # recessed entry
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # flat heavy cornice
    c.fill_rect(x0, base - 6, x0 + width, base - 5, rgb(178, 170, 156))
    c.line(x0, base - 6, x0 + width, base - 6, dark)


def draw_tengzhou_olympic_center_stadium(c, x, base):
    """Tengzhou Olympic Center Stadium: the southern-shandong arena — white
    membrane petals curving over the rim, green field within."""
    concrete = rgb(200, 196, 188)
    dark = rgb(140, 140, 136)
    shell = rgb(238, 238, 232)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.fill_rect(x - 6, base - 3, x + 6, base - 1, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # overlapping membrane petals around the rim — scalloped white shells
    for px in range(x0 + 2, x0 + width - 4, 5):
        c.fill_poly([(px, base - 5), (px + 2, base - 8), (px + 5, base - 5)], shell)
        c.line(px, base - 5, px + 2, base - 8, dark)
    # slim corner floodlights
    for fx in (x - 13, x + 13):
        c.line(fx, base - 4, fx, base - 10, dark)
        c.set(fx, base - 10, rgb(255, 240, 180))


def draw_tengzhou_pagoda(c, x, base):
    """Longquan Pagoda: tengzhou's tang-rooted brick pagoda — nine dense
    eaves stacked close on the tapering shaft, dark brick, the finial mast
    rising over longquan spring."""
    brick = rgb(132, 100, 76)
    dark = rgb(92, 70, 54)
    eaves = rgb(96, 96, 92)
    # tapering shaft — eight dense eaves stacked tight
    y = base
    half = 5
    for storey in range(8):
        # narrow brick body band
        c.fill_rect(x - half + 1, y - 2, x + half - 1, y, brick)
        if storey == 0:
            c.fill_rect(x - 1, y - 1, x + 1, y, INK)
        # close-stacked eave, wider than the body
        c.fill_rect(x - half - 1, y - 3, x + half + 1, y - 2, eaves)
        c.set(x - half - 1, y - 4, eaves)
        c.set(x + half + 1, y - 4, eaves)
        y -= 3
        if storey in (1, 4):
            half -= 1
    # finial mast with rings
    c.line(x, y - 2, x, y - 5, dark)
    c.set(x, y - 6, GOLD)


def draw_tengzhou_confucius_temple(c, x, base):
    """Tengzhou Confucius Temple: the county wenmiao — red dacheng hall on
    its white terrace, grey swallowtail ridge, ancient cypresses in the
    courtyard."""
    red = rgb(178, 60, 42)
    dark = rgb(120, 42, 30)
    roof = rgb(96, 96, 92)
    marble = rgb(228, 224, 214)
    cypress = rgb(74, 106, 66)
    width = 16
    x0 = x - width // 2
    # white terrace
    c.fill_rect(x0, base - 1, x0 + width, base, marble)
    # red hall — lattice doors between columns
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base - 1, red)
    for wx in range(x0 + 3, x0 + width - 2, 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 1, dark)
    # grey hip roof with lifted ridge ends
    hip_roof(c, x0, x0 + width, base - 5, 3, roof)
    c.line(x0 + 3, base - 8, x0 + width - 3, base - 8, rgb(70, 70, 66))
    c.set(x0 + 2, base - 8, GOLD)
    c.set(x0 + width - 2, base - 8, GOLD)
    # ancient cypresses flanking the courtyard
    for tx in (x - 10, x + 10):
        c.line(tx, base, tx, base - 3, rgb(96, 70, 40))
        c.fill_ellipse(tx, base - 5, 2, 2, cypress)


def draw_tengzhou_church(c, x, base):
    """Tengzhou Church: the red-brick protestant church of southern
    shandong — twin front towers flanking the gable, rose window, white
    stone trim."""
    brick = rgb(172, 84, 58)
    dark = rgb(120, 58, 40)
    trim = rgb(228, 224, 214)
    roof = rgb(96, 96, 92)
    width = 14
    x0 = x - width // 2
    # nave gable
    c.fill_rect(x0 + 3, base - 6, x0 + width - 3, base, brick)
    c.fill_poly([(x0 + 3, base - 6), (x, base - 10), (x0 + width - 3, base - 6)], brick)
    c.line(x0 + 3, base - 6, x, base - 10, dark)
    c.line(x, base - 10, x0 + width - 3, base - 6, dark)
    # rose window
    c.set(x, base - 7, trim)
    c.set(x - 1, base - 6, trim)
    c.set(x + 1, base - 6, trim)
    # arched door
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    c.set(x, base - 3, INK)
    # twin front towers with cross finials
    for tx in (x0, x0 + width - 2):
        c.fill_rect(tx, base - 8, tx + 2, base, brick)
        c.fill_rect(tx, base - 9, tx + 2, base - 8, trim)
        c.line(tx + 1, base - 9, tx + 1, base - 12, dark)
        c.line(tx, base - 11, tx + 2, base - 11, dark)


BESPOKE = {
    "chengtangcun": [
        ("tengzhou-museum", draw_tengzhou_museum, 20),
        ("tengzhou-olympic-center-stadium", draw_tengzhou_olympic_center_stadium, 56),
        ("tengzhou-pagoda", draw_tengzhou_pagoda, 94),
        ("tengzhou-confucius-temple", draw_tengzhou_confucius_temple, 130),
        ("tengzhou-church", draw_tengzhou_church, 162),
    ]
}
