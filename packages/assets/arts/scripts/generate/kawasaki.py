"""Bespoke landmark portraits for kawasaki — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, RED_WALL, STONE, TEMPLE_GREEN,
    museum_box, stadium_bowl, temple_hall, tv_tower,
    GOLD, IMPERIAL_YELLOW, INK, WHITE_WALL,
    hip_roof, pagoda, torii, rgb,
)


def draw_kawasaki_daishi_temple(c, x, base):
    """Kawasaki Daishi: the great vermilion prayer hall with sweeping dark
    roofs, accompanied by the temple's small pagoda."""
    red = rgb(172, 58, 42)
    dark = rgb(104, 38, 30)
    tile = rgb(68, 72, 70)
    # broad main hall
    c.fill_rect(x - 8, base - 6, x + 4, base, red)
    for cx in range(x - 7, x + 4, 2):
        c.line(cx, base - 5, cx, base, dark)
    hip_roof(c, x - 10, x + 6, base - 6, 3, tile)
    hip_roof(c, x - 6, x + 2, base - 9, 2, tile)
    # compact pagoda at the side
    px = x + 8
    c.fill_rect(px - 1, base - 7, px + 1, base, red)
    for yy in (base - 3, base - 5, base - 7):
        hip_roof(c, px - 3, px + 3, yy, 1, tile)
    c.line(px, base - 8, px, base - 10, GOLD)


def draw_fujiko_f_fujio_museum(c, x, base):
    """Fujiko F. Fujio Museum: low concrete-and-brick boxes in the green
    hills, manga-panel windows and a round blue Doraemon motif."""
    concrete = rgb(196, 192, 184)
    brick = rgb(154, 82, 56)
    blue = rgb(40, 154, 202)
    dark = rgb(126, 122, 116)
    # interlocking low volumes
    c.fill_rect(x - 9, base - 5, x + 1, base, concrete)
    c.fill_rect(x + 1, base - 7, x + 9, base, brick)
    # manga comic-frame window grid on the concrete wing
    for wx in (x - 8, x - 5, x - 2):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, INK)
    c.line(x - 9, base - 5, x + 1, base - 5, dark)
    # blue round face relief on the brick block
    c.fill_circle(x + 5, base - 4, 2, blue)
    c.fill_circle(x + 5, base - 4, 1, rgb(238, 238, 230))
    c.line(x + 1, base - 7, x + 9, base - 7, dark)


def draw_todoroki_stadium(c, x, base):
    """Todoroki Athletics Stadium: open-ended municipal ground dominated
    by the long cantilevered white roof over its main stand."""
    concrete = rgb(198, 194, 184)
    green = rgb(62, 130, 74)
    white = rgb(230, 230, 224)
    dark = rgb(140, 138, 132)
    width = 27
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 5, base - 3, x0 + width - 5, base - 1, green)
    # one bold flat cantilever, open at both ends
    c.fill_rect(x - 10, base - 9, x + 10, base - 7, white)
    c.line(x - 10, base - 9, x + 10, base - 9, dark)
    for sx in range(x - 8, x + 9, 4):
        c.line(sx, base - 7, sx, base - 5, dark)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)


def draw_kawasaki_marien_tower(c, x, base):
    """Kawasaki Marien: the port's triumphal-arch observatory — two white
    towers joined at the top by a bridge-like panoramic gallery."""
    white = rgb(226, 228, 224)
    glass = rgb(72, 142, 174)
    dark = rgb(144, 148, 150)
    # twin vertical legs
    c.fill_rect(x - 7, base - 12, x - 4, base, white)
    c.fill_rect(x + 4, base - 12, x + 7, base, white)
    # bridging observation room with flared corners
    c.fill_rect(x - 8, base - 15, x + 8, base - 11, white)
    c.fill_rect(x - 7, base - 14, x + 7, base - 12, glass)
    c.line(x - 8, base - 15, x + 8, base - 15, dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.set(x, base - 16, GOLD)


def draw_kawasaki_shrine(c, x, base):
    """Kawasaki shrine: a vermilion Inari neighbourhood shrine — torii in
    front, compact worship hall and paired stone fox guardians."""
    vermilion = rgb(194, 54, 38)
    dark = rgb(116, 40, 32)
    tile = rgb(72, 76, 72)
    # torii frame
    for px in (x - 6, x + 5):
        c.fill_rect(px, base - 7, px + 1, base, vermilion)
    c.fill_rect(x - 7, base - 8, x + 7, base - 7, vermilion)
    c.fill_rect(x - 8, base - 9, x + 8, base - 8, dark)
    # little shrine hall behind
    c.fill_rect(x - 3, base - 5, x + 3, base, rgb(148, 78, 46))
    hip_roof(c, x - 5, x + 5, base - 5, 2, tile)
    # fox guardians as tiny white seated triangles
    for fx in (x - 8, x + 8):
        c.fill_poly([(fx - 1, base), (fx, base - 3), (fx + 1, base)], rgb(226, 222, 208))


BESPOKE = {
    "kawasaki": [
        ("kawasaki-daishi-temple", draw_kawasaki_daishi_temple, 20),
        ("fujiko-f-fujio-museum", draw_fujiko_f_fujio_museum, 56),
        ("todoroki-stadium", draw_todoroki_stadium, 94),
        ("kawasaki-marien-tower", draw_kawasaki_marien_tower, 130),
        ("kawasaki-shrine", draw_kawasaki_shrine, 162),
    ]
}
