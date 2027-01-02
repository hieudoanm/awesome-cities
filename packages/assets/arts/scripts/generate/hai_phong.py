"""Bespoke landmark portraits for Hai Phong."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import stadium

CITY_ID = "hai-phong"

WATER = rgb(52, 112, 154)


def vn_roof(c, x, y, half, color):
    """Vietnamese curved tile roof: concave sweep, hard-lifted eave corners."""
    dark = shade(color, 0.5)
    c.line(x - half + 3, y - 3, x + half - 3, y - 3, color)
    c.line(x - half + 2, y - 2, x + half - 2, y - 2, color)
    c.line(x - half + 1, y - 1, x + half - 1, y - 1, color)
    c.line(x - half, y, x + half, y, color)
    for sx in (-1, 1):
        c.set(x + sx * (half + 1), y - 1, color)
        c.set(x + sx * half, y - 2, color)
        c.set(x + sx * (half + 1), y - 2, dark)
    c.line(x - half + 4, y - 4, x + half - 4, y - 4, dark)
    c.line(x - half + 1, y - 1, x + half - 1, y - 1, dark)
    return y - 4


def draw_opera(c, x, base):
    """Hai Phong Opera House: Palais Garnier copy — full-width column portico,
    flat parapet with flag row, triple arched entry."""
    plaster = rgb(224, 190, 108)
    dark = shade(plaster, 0.55)
    lite = rgb(240, 214, 140)
    half = 12
    # main hall mass
    c.fill_rect(x - half, base - 11, x + half, base, plaster)
    # full-width upper colonnade: light columns over dark recesses
    for cxp in range(x - half + 2, x + half - 1, 4):
        c.fill_rect(cxp, base - 10, cxp + 1, base - 5, INK)
        c.line(cxp - 1, base - 10, cxp - 1, base - 5, lite)
    # entablature band separating the colonnade from the ground floor
    c.line(x - half, base - 4, x + half, base - 4, dark)
    # flat parapet with balustrade rhythm
    c.line(x - half, base - 11, x + half, base - 11, dark)
    for bx in range(x - half + 1, x + half, 2):
        c.set(bx, base - 12, plaster)
    # row of small red flags along the parapet — the civic signature
    for fx in range(x - half + 2, x + half - 1, 5):
        c.line(fx, base - 12, fx, base - 15, dark)
        c.fill_rect(fx, base - 15, fx + 1, base - 14, rgb(196, 52, 44))
    # triple arched doorways at ground floor
    for dx in (x - 8, x - 1, x + 6):
        c.fill_rect(dx, base - 3, dx + 2, base, INK)
        c.set(dx + 1, base - 4, INK)
    c.line(x - half, base, x + half, base, dark)


def draw_binh_bridge(c, x, base):
    """Binh Bridge: cable-stayed harbor bridge with twin H-shaped pylons."""
    concrete = rgb(202, 200, 184)
    c.line(x - 15, base - 3, x + 15, base - 3, concrete)
    for tx in (x - 5, x + 5):
        c.fill_rect(tx - 2, base - 19, tx - 1, base - 3, concrete)
        c.fill_rect(tx + 1, base - 19, tx + 2, base - 3, concrete)
        c.line(tx - 2, base - 17, tx + 2, base - 17, concrete)
        for dx in (-9, -5, 5, 9):
            c.line(tx, base - 17, tx + dx, base - 3, concrete)
    c.line(x - 15, base, x + 15, base, WATER)


def draw_lach_tray(c, x, base):
    """Lach Tray Stadium: compact aging concrete football bowl."""
    stadium(c, x, base, rgb(170, 172, 156), fins=True)


def draw_du_hang(c, x, base):
    """Du Hang Pagoda: triple curved brick-red roofs over ochre halls."""
    wall = rgb(198, 146, 82)
    roof = rgb(138, 58, 44)
    # open columned hall
    c.fill_rect(x - 8, base - 8, x + 8, base, wall)
    for cxp in (x - 6, x - 2, x + 2, x + 6):
        c.line(cxp, base - 8, cxp, base, shade(wall, 0.55))
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    # three stacked curved roofs
    y1 = vn_roof(c, x, base - 9, 10, roof)
    c.fill_rect(x - 6, y1 - 4, x + 6, y1, wall)
    y2 = vn_roof(c, x, y1 - 4, 7, roof)
    c.fill_rect(x - 4, y2 - 3, x + 4, y2, wall)
    y3 = vn_roof(c, x, y2 - 3, 5, roof)
    c.line(x, y3 - 1, x, y3 - 4, GOLD)
    c.line(x - 8, base, x + 8, base, shade(wall, 0.5))


def draw_museum(c, x, base):
    """Hai Phong Museum: colonial archetype — round-arched ground arcade,
    red-shuttered upper windows, flat parapet."""
    plaster = rgb(220, 196, 130)
    dark = shade(plaster, 0.55)
    red = rgb(158, 62, 48)
    half = 11
    # two-storey mass with flat parapet
    c.fill_rect(x - half, base - 11, x + half, base, plaster)
    c.line(x - half, base - 11, x + half, base - 11, dark)
    # upper floor: rectangular windows with red shutters
    for wx in range(x - half + 2, x + half - 1, 4):
        c.fill_rect(wx, base - 10, wx + 1, base - 7, red)
        c.fill_rect(wx, base - 9, wx + 1, base - 7, shade(red, 0.6))
    # string course between floors
    c.line(x - half, base - 6, x + half, base - 6, dark)
    # ground floor: round-arched arcade of dark openings
    for wx in range(x - half + 2, x + half - 1, 4):
        c.fill_rect(wx, base - 4, wx + 1, base, INK)
        c.set(wx, base - 5, INK)
        c.set(wx + 1, base - 5, INK)
    c.line(x - half, base, x + half, base, dark)


BESPOKE = {
    CITY_ID: [
        ("hai-phong-opera-house", draw_opera, 20),
        ("binh-bridge", draw_binh_bridge, 56),
        ("lach-tray-stadium", draw_lach_tray, 94),
        ("du-hang-pagoda", draw_du_hang, 128),
        ("hai-phong-museum", draw_museum, 162),
    ]
}
