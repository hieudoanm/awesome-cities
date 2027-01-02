"""Bespoke landmark portraits for liuzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, INK, rgb


def draw_liuzhou_museum(c, x, base):
    """Liuzhou Museum: the modern civic museum — long horizontal gallery slab
    with a projecting glass entrance atrium and vertical stone fins."""
    stone = rgb(196, 188, 168)
    dark = rgb(140, 134, 118)
    glass = rgb(110, 150, 180)
    # horizontal slab on pilotis shadow line
    c.fill_rect(x - 13, base - 8, x + 13, base - 2, stone)
    c.line(x - 13, base - 2, x + 13, base - 2, dark)
    c.fill_rect(x - 12, base - 1, x + 12, base, INK)
    # vertical fin rhythm
    for fx in range(x - 12, x + 13, 3):
        c.line(fx, base - 8, fx, base - 2, dark)
    # glass atrium projecting forward at the centre
    c.fill_rect(x - 3, base - 6, x + 3, base, glass)
    c.line(x - 3, base - 6, x + 3, base - 6, rgb(70, 100, 130))
    for wx in range(x - 2, x + 3, 2):
        c.line(wx, base - 6, wx, base, rgb(70, 100, 130))
    # roof parapet and entry canopy
    c.line(x - 13, base - 8, x + 13, base - 8, dark)
    c.fill_rect(x - 5, base - 3, x + 5, base - 2, stone)


def draw_yufeng_mountain_temple(c, x, base):
    """Yufeng Mountain Temple: little temple under fish peak — the sheer karst
    cone rising straight from the city, the tiny red temple perched at its
    foot against the rock."""
    rock = rgb(132, 150, 120)
    dark = rgb(96, 114, 88)
    red = rgb(170, 66, 46)
    tile = rgb(96, 94, 90)
    # the karst cone — steep, slightly asymmetric, green-grey
    c.fill_poly([(x - 8, base), (x - 4, base - 16), (x, base - 21), (x + 3, base - 14), (x + 6, base)], rock)
    # vertical karst striations
    c.line(x - 3, base - 13, x - 4, base - 4, dark)
    c.line(x + 1, base - 17, x + 1, base - 5, dark)
    c.line(x + 3, base - 12, x + 4, base - 3, dark)
    # vegetation cap at the summit
    c.set(x, base - 21, rgb(70, 110, 66))
    c.set(x - 1, base - 20, rgb(70, 110, 66))
    # the tiny temple at the foot — red walls, small hip roof
    c.fill_rect(x + 7, base - 4, x + 13, base, red)
    c.fill_rect(x + 9, base - 3, x + 10, base, INK)
    c.fill_poly([(x + 6, base - 4), (x + 10, base - 7), (x + 14, base - 4)], tile)
    c.set(x + 6, base - 5, tile)
    c.set(x + 14, base - 5, tile)


def draw_liuzhou_sports_center_stadium(c, x, base):
    """Liuzhou Sports Center Stadium: the riverside arena — oval stands ringed
    by a continuous silver shell roof dipping low over the bowl, floodlight
    pylons behind the rim."""
    concrete = rgb(176, 172, 158)
    dark = rgb(96, 100, 96)
    shell = rgb(216, 214, 206)
    green = rgb(74, 140, 80)
    # continuous ring shell — the dipped silver band
    c.fill_ellipse(x, base - 6, 14, 5, shell)
    c.fill_ellipse(x, base - 6, 11, 4, concrete)
    c.fill_ellipse(x, base - 5, 8, 3, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    c.line(x - 14, base - 6, x + 14, base - 6, dark)
    # floodlight pylons poking above the shell line
    for fx in (x - 12, x - 4, x + 4, x + 12):
        c.line(fx, base - 7, fx, base - 13, dark)
        c.fill_rect(fx - 1, base - 14, fx + 1, base - 12, shell)
        c.set(fx, base - 13, GOLD)


def draw_liuzhou_confucius_temple(c, x, base):
    """Liuzhou Confucius Temple: the riverside wenmiao — vermilion dacheng
    hall with sweeping twin eaves, green glazed tiles, stone terrace over
    the water steps."""
    red = rgb(168, 66, 46)
    tile = rgb(78, 130, 88)
    marble = rgb(222, 218, 206)
    dark = rgb(60, 100, 66)
    # terrace and water steps
    c.fill_rect(x - 9, base - 2, x + 9, base, marble)
    c.fill_rect(x - 3, base - 1, x + 3, base, rgb(72, 116, 150))
    # hall with column rhythm
    c.fill_rect(x - 7, base - 8, x + 7, base - 2, red)
    for cx in range(x - 6, x + 7, 3):
        c.line(cx, base - 8, cx, base - 2, rgb(128, 48, 34))
    c.fill_rect(x - 1, base - 5, x + 1, base - 2, INK)
    # lower eave, green glazed
    c.fill_poly([(x - 9, base - 8), (x, base - 11), (x + 9, base - 8)], tile)
    c.set(x - 10, base - 9, tile)
    c.set(x + 10, base - 9, tile)
    # upper eave — the double sweep
    c.fill_rect(x - 4, base - 13, x + 4, base - 11, red)
    c.fill_poly([(x - 6, base - 13), (x, base - 16), (x + 6, base - 13)], tile)
    c.line(x, base - 16, x, base - 17, GOLD)
    c.set(x - 7, base - 14, tile)
    c.set(x + 7, base - 14, tile)


def draw_xilai_temple(c, x, base):
    """Xilai Temple: the miaoyin bell pavilion on the liu riverbank — tall
    four-storey red riverside tower with stacked flying eaves housing the
    world-record bronze bell, the giant bronze ding tripod on the release
    platform below."""
    red = rgb(168, 66, 46)
    dark = rgb(128, 48, 34)
    tile = rgb(96, 94, 90)
    bronze = rgb(120, 100, 58)
    water = rgb(72, 116, 150)
    # river strip
    c.fill_rect(x - 15, base - 1, x - 8, base, water)
    c.fill_rect(x + 12, base - 1, x + 15, base, water)
    # the four-storey tower — each storey slightly narrower
    w = 7
    y = base
    for _ in range(4):
        c.fill_rect(x - w // 2 - 2, y - 3, x + w // 2 + 2, y, red)
        # open arch showing the bell level on the top storey
        c.set(x, y - 2, INK)
        c.fill_poly([(x - w // 2 - 4, y - 3), (x - 2, y - 6), (x + w // 2 + 2, y - 6), (x + w // 2 + 4, y - 3)], tile)
        y -= 5
        w = max(2, w - 1)
    # the great bell silhouette inside the open top storey
    c.fill_rect(x - 1, y + 4, x + 1, y + 6, bronze)
    c.line(x, y + 3, x, y + 2, GOLD)
    # giant bronze ding tripod on the platform before the tower
    c.fill_circle(x - 10, base - 3, 2, bronze)
    c.fill_rect(x - 12, base - 3, x - 8, base - 1, bronze)
    c.line(x - 11, base - 1, x - 11, base, bronze)
    c.line(x - 9, base - 1, x - 9, base, bronze)
    c.line(x - 11, base - 5, x - 11, base - 4, bronze)
    c.line(x - 9, base - 5, x - 9, base - 4, bronze)


BESPOKE = {
    "liuzhou": [
        ("liuzhou-museum", draw_liuzhou_museum, 20),
        ("yufeng-mountain-temple", draw_yufeng_mountain_temple, 56),
        ("liuzhou-sports-center-stadium", draw_liuzhou_sports_center_stadium, 94),
        ("liuzhou-confucius-temple", draw_liuzhou_confucius_temple, 130),
        ("xilai-temple", draw_xilai_temple, 162),
    ]
}
