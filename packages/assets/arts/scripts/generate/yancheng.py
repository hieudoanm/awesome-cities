"""Bespoke landmark portraits for yancheng — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, INK, hip_roof, rgb


def draw_yancheng_museum(c, x, base):
    """Yancheng Museum: the yellow-sea wetland city's museum — long low
    horizontal mass floating over a glass base, milu-deer bronze at the
    forecourt, salt-white cladding."""
    white = rgb(232, 230, 224)
    dark = rgb(150, 150, 144)
    glass = rgb(108, 142, 160)
    bronze = rgb(150, 116, 66)
    width = 20
    x0 = x - width // 2
    # glass base — the floating effect
    c.fill_rect(x0 + 1, base - 2, x0 + width - 1, base, glass)
    c.line(x0 + 1, base - 2, x0 + width - 1, base - 2, dark)
    # long salt-white horizontal mass floating above
    c.fill_rect(x0, base - 5, x0 + width, base - 2, white)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 5, px, base - 2, rgb(200, 198, 192))
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # milu deer bronze silhouette at the forecourt — antlered head
    c.line(x0 - 2, base, x0 - 2, base - 2, bronze)
    c.line(x0 - 2, base - 2, x0 - 4, base - 4, bronze)
    c.line(x0 - 2, base - 2, x0, base - 4, bronze)


def draw_yancheng_stadium(c, x, base):
    """Yancheng Stadium: the coastal sports park arena — white membrane
    ring shell on slender perimeter masts, blue seats, crane-wing roof
    curve honouring the red-crowned cranes of the reserve."""
    concrete = rgb(200, 196, 188)
    dark = rgb(140, 140, 136)
    blue = rgb(90, 120, 178)
    shell = rgb(240, 240, 236)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 3, base - 5, x0 + width - 3, base - 4, blue)
    c.fill_rect(x - 6, base - 3, x + 6, base - 1, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # the crane-wing membrane — one sweeping curved shell dipping at centre
    c.fill_poly([
        (x - 12, base - 8), (x - 6, base - 7), (x, base - 6), (x + 6, base - 7), (x + 12, base - 8),
        (x + 11, base - 6), (x + 5, base - 5), (x - 5, base - 5), (x - 11, base - 6),
    ], shell)
    c.line(x - 12, base - 8, x, base - 6, dark)
    c.line(x, base - 6, x + 12, base - 8, dark)
    # slender perimeter masts
    for fx in (x - 12, x + 12):
        c.line(fx, base - 5, fx, base - 10, dark)
        c.set(fx, base - 10, shell)


def draw_yancheng_confucius_temple(c, x, base):
    """Yancheng Confucius Temple: the coastal wenmiao — pale grey brick
    hall with dark trim, grey tiled roof on white terrace, the panchen
    pool's arc before the gate."""
    grey = rgb(168, 166, 160)
    dark = rgb(118, 116, 110)
    roof = rgb(96, 96, 92)
    marble = rgb(228, 224, 214)
    water = rgb(96, 146, 158)
    width = 14
    x0 = x - width // 2
    # white terrace
    c.fill_rect(x0, base - 1, x0 + width, base, marble)
    # grey brick hall — jiangsu sober palette
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base - 1, grey)
    c.fill_rect(x - 1, base - 3, x + 1, base - 1, INK)
    for cx in range(x0 + 3, x0 + width - 2, 4):
        c.line(cx, base - 5, cx, base - 1, dark)
    # grey hip roof, modest lift
    hip_roof(c, x0 + 1, x0 + width - 1, base - 5, 2, roof)
    c.line(x0 + 3, base - 8, x0 + width - 3, base - 8, rgb(70, 70, 66))
    # the arc of the pan pool in front — half-moon water with balustrade
    c.fill_ellipse(x, base, 7, 1, water)
    for bx in range(x - 7, x + 8, 3):
        c.set(bx, base - 1, marble)


def draw_yancheng_mosque(c, x, base):
    """Yancheng Mosque: the jiangsu hui mosque — chinese-palatial prayer
    hall with grey tiled roof, green arabesque band, crescent finial,
    low dome behind the chinese roofline."""
    grey = rgb(168, 166, 160)
    dark = rgb(118, 116, 110)
    green = rgb(74, 132, 96)
    roof = rgb(96, 96, 92)
    width = 15
    x0 = x - width // 2
    # chinese-palatial prayer hall
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, grey)
    for wx in range(x0 + 3, x0 + width - 3, 4):
        c.fill_rect(wx, base - 3, wx + 1, base - 1, INK)
        c.set(wx, base - 4, INK)
    # green arabesque band under the eaves
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base - 4, green)
    # grey chinese roof with modest lift
    hip_roof(c, x0 + 1, x0 + width - 1, base - 5, 2, roof)
    # low green dome rising behind the roofline + crescent finial
    c.fill_ellipse(x, base - 8, 3, 2, green)
    c.line(x, base - 10, x, base - 12, GOLD)
    c.set(x, base - 13, GOLD)


def draw_yancheng_christian_church(c, x, base):
    """Yancheng Christian Church: the tall modern riverside church — white
    sweeping sail wall rising to the cross, narrow vertical glass slit."""
    white = rgb(236, 234, 226)
    dark = rgb(170, 168, 160)
    glass = rgb(108, 142, 160)
    width = 12
    x0 = x - width // 2
    # low hall base
    c.fill_rect(x0, base - 3, x0 + width, base, white)
    c.line(x0, base - 3, x0 + width, base - 3, dark)
    # the great sweeping sail wall — asymmetric curved white plane rising
    c.fill_poly([
        (x - 2, base - 3), (x - 2, base - 12), (x + 1, base - 10), (x + 3, base - 6), (x + 3, base - 3),
    ], white)
    c.line(x - 2, base - 12, x + 1, base - 10, dark)
    c.line(x + 1, base - 10, x + 3, base - 6, dark)
    # narrow vertical glass slit in the sail
    c.line(x, base - 5, x, base - 10, glass)
    # cross at the peak
    c.line(x - 2, base - 12, x - 2, base - 15, dark)
    c.line(x - 3, base - 14, x - 1, base - 14, dark)


BESPOKE = {
    "yancheng": [
        ("yancheng-museum", draw_yancheng_museum, 20),
        ("yancheng-stadium", draw_yancheng_stadium, 56),
        ("yancheng-confucius-temple", draw_yancheng_confucius_temple, 94),
        ("yancheng-mosque", draw_yancheng_mosque, 130),
        ("yancheng-christian-church", draw_yancheng_christian_church, 162),
    ]
}
