"""Bespoke landmark portraits for Kabul."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "kabul"


def draw_darul_aman_palace(c, x, base):
    """Darul Aman Palace: long neoclassical hilltop palace with columned center
    and domed central block."""
    stone = rgb(204, 190, 158)
    dark = rgb(126, 112, 88)
    roof = rgb(112, 104, 88)
    x0 = x - 17
    c.fill_poly([(x - 18, base), (x - 13, base - 5), (x + 13, base - 5), (x + 18, base)], rgb(112, 104, 78))
    c.fill_rect(x0, base - 15, x0 + 34, base - 5, stone)
    c.fill_rect(x0 + 11, base - 21, x0 + 23, base - 5, stone)
    c.fill_rect(x0 + 13, base - 24, x0 + 21, base - 21, roof)
    c.fill_circle(x, base - 24, 4, roof)
    c.line(x0, base - 15, x0 + 34, base - 15, dark)
    for wx in range(x0 + 2, x0 + 33, 4):
        c.fill_rect(wx, base - 12, wx + 1, base - 7, INK)
    for cx in range(x - 4, x + 5, 3):
        c.fill_rect(cx, base - 19, cx, base - 6, INK)
    c.fill_rect(x - 1, base - 8, x + 1, base - 5, INK)


def draw_shah_do_shamshira_mosque(c, x, base):
    """Shah-Do Shamshira Mosque: vivid yellow riverfront mosque with tall arched
    windows, narrow corner towers and small white domes."""
    yellow = rgb(218, 156, 48)
    cream = rgb(238, 218, 166)
    white = rgb(224, 222, 204)
    dark = rgb(132, 88, 34)
    c.fill_rect(x - 13, base - 18, x + 13, base, yellow)
    c.line(x - 13, base - 18, x + 13, base - 18, dark)
    for wx in range(x - 10, x + 11, 5):
        c.fill_rect(wx, base - 14, wx + 2, base - 4, INK)
        c.fill_circle(wx + 1, base - 14, 2, INK)
        c.line(wx - 1, base - 14, wx - 1, base - 3, cream)
    for tx in (x - 13, x + 13):
        c.fill_rect(tx - 2, base - 25, tx + 2, base, yellow)
        c.fill_circle(tx, base - 25, 3, white)
        c.set(tx, base - 29, GOLD)
    c.fill_circle(x, base - 19, 5, white)
    c.line(x, base - 24, x, base - 27, GOLD)


def draw_kabul_museum(c, x, base):
    """Kabul Museum: restrained modernist museum block with deep recessed entry
    and long regular window bands."""
    concrete = rgb(174, 162, 136)
    dark = rgb(104, 96, 78)
    glass = rgb(74, 112, 128)
    x0 = x - 16
    c.fill_rect(x0, base - 15, x0 + 32, base, concrete)
    c.fill_rect(x0 - 1, base - 17, x0 + 33, base - 15, dark)
    for wx in range(x0 + 2, x0 + 31, 5):
        c.fill_rect(wx, base - 12, wx + 2, base - 8, glass)
        c.line(wx, base - 10, wx + 2, base - 10, rgb(148, 190, 198))
    c.fill_rect(x - 3, base - 8, x + 3, base, INK)
    c.fill_rect(x - 4, base - 9, x + 4, base - 8, dark)
    c.line(x0, base - 5, x0 + 32, base - 5, dark)


def draw_ghazi_stadium(c, x, base):
    """Ghazi Stadium: aging concrete open bowl with tall floodlight pylons and
    a green pitch at its center."""
    concrete = rgb(158, 154, 140)
    dark = rgb(90, 88, 80)
    green = rgb(66, 132, 72)
    c.fill_ellipse(x, base - 6, 17, 7, concrete)
    c.fill_ellipse(x, base - 6, 14, 5, dark)
    c.fill_ellipse(x, base - 6, 10, 3, green)
    c.fill_rect(x - 9, base - 5, x + 9, base - 3, green)
    for lx in (x - 14, x + 14):
        c.line(lx, base - 4, lx, base - 22, dark)
        c.fill_rect(lx - 2, base - 23, lx + 2, base - 20, INK)
        for lx2 in range(lx - 1, lx + 2):
            c.set(lx2, base - 22, GOLD)
    for rx in range(-13, 14, 4):
        c.line(x + rx, base - 11 + abs(rx) // 5, x + rx, base - 6, concrete)


def draw_abdul_rahman_mosque(c, x, base):
    """Abdul Rahman Mosque: monumental white modern mosque with a huge central
    ribbed dome, arcaded facade and paired slim minarets."""
    white = rgb(226, 224, 208)
    shade = rgb(154, 152, 136)
    blue = rgb(84, 138, 164)
    c.fill_rect(x - 14, base - 12, x + 14, base, white)
    for ax in range(x - 11, x + 12, 5):
        c.fill_rect(ax, base - 7, ax + 2, base, INK)
        c.fill_circle(ax + 1, base - 7, 2, INK)
    c.fill_circle(x, base - 13, 8, white)
    c.fill_rect(x - 7, base - 14, x + 7, base - 12, white)
    for dx in range(-5, 6, 2):
        c.line(x + dx, base - 20 + abs(dx) // 2, x + dx, base - 13, shade)
    c.set(x, base - 22, GOLD)
    for mx in (x - 16, x + 16):
        c.fill_rect(mx - 1, base - 25, mx + 1, base, white)
        c.fill_circle(mx, base - 25, 2, white)
        c.line(mx, base - 27, mx, base - 31, shade)
        c.set(mx, base - 32, GOLD)
    c.fill_rect(x - 2, base - 8, x + 2, base, blue)


LANDMARKS = [
    ("darul-aman-palace", draw_darul_aman_palace, 20),
    ("shah-do-shamshira-mosque", draw_shah_do_shamshira_mosque, 56),
    ("kabul-museum", draw_kabul_museum, 94),
    ("ghazi-stadium", draw_ghazi_stadium, 130),
    ("abdul-rahman-mosque", draw_abdul_rahman_mosque, 162),
]
