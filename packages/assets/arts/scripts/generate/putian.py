"""Bespoke landmark portraits for putian — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,
    INK,
    GOLD,
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    gate_tower,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_meizhou_mazu_temple(c, x, base):
    """Meizhou Mazu Temple: the ancestral shrine of the sea goddess — great
    red halls climbing the island hill, the giant mazu statue at the summit
    gazing to sea."""
    red = rgb(160, 62, 46)
    dark = rgb(120, 44, 34)
    roof = rgb(80, 82, 88)
    stone = rgb(200, 196, 188)
    sea = rgb(70, 110, 148)
    # the sea ring — island base
    c.fill_rect(x - 9, base - 1, x - 6, base, sea)
    c.fill_rect(x + 6, base - 1, x + 9, base, sea)
    # climbing red halls — two stacked
    c.fill_rect(x - 6, base - 4, x - 1, base, red)
    c.fill_poly([(x - 7, base - 4), (x - 4, base - 6), (x, base - 4)], roof)
    c.fill_rect(x - 1, base - 6, x + 4, base, red)
    c.fill_poly([(x - 2, base - 6), (x + 1, base - 8), (x + 5, base - 6)], roof)
    # the giant mazu statue at the summit — white robed figure
    c.fill_poly([(x + 3, base - 6), (x + 4, base - 11), (x + 5, base - 13), (x + 6, base - 11), (x + 7, base - 6)], stone)
    c.fill_circle(x + 5, base - 13, 0, stone)
    # her crown hint
    c.line(x + 4, base - 14, x + 6, base - 14, GOLD)


def draw_putian_museum(c, x, base):
    """Putian Museum: the xinghua-culture museum — white walls with deep red
    swallow-tail roofs, minnan craft made modern."""
    white = rgb(240, 238, 232)
    dark = rgb(192, 188, 180)
    red = rgb(168, 70, 48)
    red_d = rgb(128, 50, 36)
    width = 16
    x0 = x - width // 2
    # white modern mass
    c.fill_rect(x0, base - 5, x0 + width, base, white)
    c.line(x0 + 1, base - 2, x0 + width - 1, base - 2, rgb(100, 130, 155))
    # deep red swallow-tail roof — minnan signature
    c.fill_poly([(x0 - 1, base - 5), (x0 + 2, base - 9), (x0 + width - 2, base - 9), (x0 + width + 1, base - 5)], red)
    c.line(x0 - 1, base - 5, x0 + 2, base - 9, red_d)
    c.line(x0 + width - 2, base - 9, x0 + width + 1, base - 5, red_d)
    # swallow-tail flicks at the ridge ends
    c.line(x0 - 1, base - 5, x0 - 2, base - 7, red_d)
    c.line(x0 + width + 1, base - 5, x0 + width + 2, base - 7, red_d)


def draw_putian_sports_center_stadium(c, x, base):
    """Putian Sports Center Stadium: the coastal arena — white ring with
    wave-notched canopy edge echoing the meizhou surf."""
    white = rgb(234, 236, 238)
    dark = rgb(180, 182, 186)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, rgb(130, 136, 142))
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    # wave-notched canopy — scalloped shell edge
    for px in range(x0 + 2, x0 + width - 2, 4):
        c.fill_ellipse(px + 2, base - 7, 2, 2, white)
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base - 4, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base - 4, rgb(32, 34, 42))


def draw_guanghua_temple(c, x, base):
    """Guanghua Temple: the tang-dynasty shakya monastery — ancient halls in
    phoenix-tree shade, the stone shakyamuni pagoda with carved bands."""
    ochre = rgb(200, 150, 90)
    dark = rgb(156, 110, 62)
    roof = rgb(88, 90, 96)
    stone = rgb(190, 186, 178)
    tree = rgb(80, 120, 80)
    # the ancient hall
    c.fill_rect(x - 6, base - 4, x - 1, base, ochre)
    c.fill_poly([(x - 7, base - 4), (x - 4, base - 7), (x, base - 4)], roof)
    c.line(x - 7, base - 4, x - 4, base - 7, INK)
    # the stone pagoda — square shaft with carved bands, stacked-eave cap
    c.fill_rect(x + 3, base - 8, x + 5, base, stone)
    for yy in range(base - 7, base - 1, 2):
        c.line(x + 3, yy, x + 5, yy, dark)
    c.fill_poly([(x + 2, base - 8), (x + 4, base - 10), (x + 6, base - 8)], roof)
    c.line(x + 4, base - 10, x + 4, base - 11, GOLD)
    # phoenix tree shade — spreading canopy
    c.fill_circle(x - 8, base - 4, 2, tree)
    c.line(x - 8, base - 2, x - 8, base, rgb(110, 84, 54))


def draw_putian_bell_tower(c, x, base):
    """Putian Bell Tower: the old-city drum-and-bell tower — brick podium
    astride the lane, double-eaved timber belfry, the great bronze bell."""
    brick = rgb(160, 96, 68)
    dark = rgb(122, 68, 46)
    timber = rgb(150, 84, 52)
    roof = rgb(84, 86, 92)
    bronze = rgb(150, 110, 60)
    # brick podium — arched lane passage
    c.fill_rect(x - 5, base - 4, x + 5, base, brick)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_ellipse(x, base - 3, 1, 1, INK)
    c.line(x - 5, base - 4, x + 5, base - 4, dark)
    # double-eaved belfry
    c.fill_rect(x - 3, base - 7, x + 3, base - 4, timber)
    c.fill_poly([(x - 4, base - 7), (x - 3, base - 9), (x + 3, base - 9), (x + 4, base - 7)], roof)
    c.fill_rect(x - 2, base - 11, x + 2, base - 9, timber)
    c.fill_poly([(x - 3, base - 11), (x, base - 13), (x + 3, base - 11)], roof)
    # the great bronze bell hanging in the lower opening
    c.fill_ellipse(x, base - 6, 1, 1, bronze)
    c.line(x, base - 7, x, base - 6, dark)



BESPOKE = {
    "putian": [
        ("meizhou-mazu-temple", draw_meizhou_mazu_temple, 20),
        ("putian-museum", draw_putian_museum, 56),
        ("putian-sports-center-stadium", draw_putian_sports_center_stadium, 94),
        ("guanghua-temple", draw_guanghua_temple, 130),
        ("putian-bell-tower", draw_putian_bell_tower, 162),
    ]
}
