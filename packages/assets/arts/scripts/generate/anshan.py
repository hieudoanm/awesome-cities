"""Bespoke landmark portraits for anshan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,
    INK,
    GOLD,
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    cliff_buddha,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_jade_buddha_garden(c, x, base):
    """Jade Buddha Garden: home of the world's largest jade buddha — the great
    green-glazed tile hall on its stone terrace, grand hip roof of imperial
    green, housing the carved emerald-toned colossus."""
    wall = rgb(190, 84, 60)
    green = rgb(78, 130, 88)
    green_d = rgb(56, 96, 66)
    stone = rgb(170, 166, 158)
    jade = rgb(120, 190, 150)
    # stone terrace
    c.fill_rect(x - 8, base - 1, x + 8, base, stone)
    c.line(x - 8, base - 1, x + 8, base - 1, rgb(130, 126, 120))
    # the hall body — red walls behind columns
    c.fill_rect(x - 6, base - 6, x + 6, base - 1, wall)
    for px in range(x - 5, x + 6, 2):
        c.line(px, base - 6, px, base - 1, rgb(150, 62, 44))
    # emerald doorway — the jade buddha within
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, jade)
    # grand green-glazed hip roof — the signature colour
    c.fill_poly([(x - 8, base - 6), (x - 6, base - 11), (x + 6, base - 11), (x + 8, base - 6)], green)
    c.line(x - 8, base - 6, x - 6, base - 11, green_d)
    c.line(x + 6, base - 11, x + 8, base - 6, green_d)
    c.line(x - 5, base - 11, x + 5, base - 11, green_d)
    # ridge ornaments
    c.set(x - 5, base - 12, GOLD)
    c.set(x + 5, base - 12, GOLD)


def draw_qianshan_temple(c, x, base):
    """Qianshan Temple: the monastery among the thousand lotus peaks — temple
    roofs nestled between jagged granite summits, pine tufts on stone."""
    granite = rgb(150, 146, 142)
    dark = rgb(110, 106, 102)
    roof = rgb(88, 90, 96)
    ochre = rgb(200, 150, 90)
    pine = rgb(70, 110, 76)
    # jagged granite peaks — three sharp summits behind
    c.fill_poly([(x - 9, base), (x - 5, base - 8), (x - 2, base)], granite)
    c.fill_poly([(x - 3, base), (x + 2, base - 10), (x + 6, base)], granite)
    c.line(x - 5, base - 8, x - 2, base, dark)
    c.line(x + 2, base - 10, x + 6, base, dark)
    # the temple roof nestled between the peaks
    c.fill_rect(x - 2, base - 4, x + 2, base - 1, ochre)
    c.fill_poly([(x - 3, base - 4), (x, base - 6), (x + 3, base - 4)], roof)
    c.line(x - 3, base - 4, x, base - 6, INK)
    # pine tufts on the stone
    c.fill_circle(x - 6, base - 3, 1, pine)
    c.fill_circle(x + 6, base - 2, 1, pine)


def draw_anshan_stadium(c, x, base):
    """Anshan Stadium: the steel city's arena — ring bowl with a blue seat
    sweep and a white steel truss canopy over the main stand."""
    white = rgb(230, 232, 234)
    dark = rgb(176, 178, 182)
    blue = rgb(70, 110, 170)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(120, 126, 132))
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    # blue seat sweep
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, blue)
    # steel truss canopy — zigzag truss over the left half
    c.fill_poly([(x0 + 2, base - 5), (x0 + 3, base - 9), (x0 + 13, base - 9), (x0 + 12, base - 5)], white)
    for px in range(x0 + 4, x0 + 12, 3):
        c.line(px, base - 5, px + 1, base - 9, dark)
    c.line(x0 + 3, base - 9, x0 + 13, base - 9, dark)


def draw_anshan_museum(c, x, base):
    """Anshan Museum: the steel-city regional museum — sloped stone facade
    rising like an ingot mould, deep slit windows, industrial-grey mass."""
    stone = rgb(180, 176, 170)
    dark = rgb(138, 134, 128)
    glass = rgb(90, 120, 150)
    width = 16
    x0 = x - width // 2
    # sloped facade — battered walls leaning inward
    c.fill_poly([(x0, base), (x0 + 2, base - 8), (x0 + width - 2, base - 8), (x0 + width, base)], stone)
    c.line(x0, base, x0 + 2, base - 8, dark)
    c.line(x0 + width - 2, base - 8, x0 + width, base, dark)
    # deep slit windows — vertical cuts
    for px in range(x0 + 3, x0 + width - 2, 4):
        c.line(px, base - 6, px, base - 2, glass)
    # flat coped roof line
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_yufoshan_temple(c, x, base):
    """Yufoshan Temple: the jade buddha mountain gate — triple-arched paifang
    entrance in green-glazed tile, incense steps rising to the halls above."""
    green = rgb(78, 130, 88)
    green_d = rgb(56, 96, 66)
    wall = rgb(200, 150, 90)
    stone = rgb(160, 156, 150)
    # incense steps rising
    for i in range(3):
        c.line(x - 6 + i, base - i, x + 6 - i, base - i, stone)
    # the paifang gate — three openings, green tile roofs
    for px in (x - 4, x, x + 4):
        c.line(px - 1, base - 3, px - 1, base - 7, wall)
        c.line(px + 1, base - 3, px + 1, base - 7, wall)
    # three green roof caps — big centre, small flanks
    c.fill_poly([(x - 3, base - 7), (x, base - 10), (x + 3, base - 7)], green)
    c.line(x - 3, base - 7, x, base - 10, green_d)
    c.fill_poly([(x - 6, base - 7), (x - 4, base - 9), (x - 2, base - 7)], green)
    c.fill_poly([(x + 2, base - 7), (x + 4, base - 9), (x + 6, base - 7)], green)



BESPOKE = {
    "anshan": [
        ("jade-buddha-garden", draw_jade_buddha_garden, 20),
        ("qianshan-temple", draw_qianshan_temple, 56),
        ("anshan-stadium", draw_anshan_stadium, 94),
        ("anshan-museum", draw_anshan_museum, 130),
        ("yufoshan-temple", draw_yufoshan_temple, 162),
    ]
}
