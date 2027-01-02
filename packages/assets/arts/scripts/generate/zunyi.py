"""Bespoke landmark portraits for zunyi — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, INK, RED_WALL, city_wall,
    hip_roof, monument_column, rgb, stadium_bowl,
    temple_hall, GOLD, WHITE_WALL, pagoda,
)


def draw_zunyi_conference_hall(c, x, base):
    """Zunyi Conference Hall: the brick-and-timber house of the turning point —
    two-story grey-brick arcade with chinese roof."""
    brick = rgb(160, 148, 130)
    dark = rgb(122, 110, 94)
    c.fill_rect(x - 7, base - 6, x + 7, base, brick)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 5, wx + 1, base - 3, INK)
        c.fill_rect(wx, base - 2, wx + 1, base, INK)
    c.line(x - 7, base - 3, x + 7, base - 3, dark)
    hip_roof(c, x - 8, x + 8, base - 6, 2, GREY_TILE)


def draw_xiangshan_temple_zunyi(c, x, base):
    """Xiangshan Temple: the riverside hill temple of old Zunyi — halls
    stepping up a wooded slope above the Xiang river."""
    green = rgb(56, 108, 62)
    red = rgb(148, 54, 40)
    tile = rgb(72, 76, 72)
    water = rgb(66, 126, 158)
    # river foreground and hill behind
    c.fill_rect(x - 11, base - 1, x + 11, base, water)
    c.fill_poly([(x - 9, base - 1), (x - 1, base - 7), (x + 9, base - 1)], green)
    # ascending red-walled halls
    for i, hx in enumerate((x - 5, x, x + 5)):
        yy = base - 1 - i * 2
        c.fill_rect(hx - 2, yy - 3, hx + 2, yy, red)
        hip_roof(c, hx - 4, hx + 4, yy - 3, 1, tile)
    c.set(x + 5, base - 9, GOLD)


def draw_zunyi_city_wall_gate(c, x, base):
    """Zunyi city wall gate: the surviving Ming/Qing stone wall — rough
    blue-grey masonry climbing the slope, with a modest timber gatehouse."""
    stone = rgb(128, 130, 120)
    dark = rgb(86, 88, 82)
    timber = rgb(112, 72, 44)
    tile = rgb(70, 74, 70)
    # stepped rough stone rampart following the terrain
    c.fill_rect(x - 10, base - 4, x - 3, base, stone)
    c.fill_rect(x - 3, base - 6, x + 4, base, stone)
    c.fill_rect(x + 4, base - 3, x + 10, base, stone)
    # irregular masonry joints
    for yy in range(base - 5, base, 2):
        c.line(x - 9, yy, x + 9, yy, dark)
    # small timber tower over the central arch, not a grand northern gate
    c.fill_rect(x - 1, base - 10, x + 3, base - 6, timber)
    hip_roof(c, x - 3, x + 5, base - 10, 2, tile)
    c.fill_rect(x, base - 5, x + 2, base, INK)


def draw_zunyi_stadium(c, x, base):
    """Zunyi Olympic Sports Center stadium: a modern circular bowl marked
    by red ribbon-like roof petals — appropriate to the red city."""
    concrete = rgb(198, 194, 184)
    red = rgb(170, 56, 42)
    white = rgb(226, 228, 226)
    green = rgb(70, 128, 72)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 5, base - 3, x0 + width - 5, base - 1, green)
    # alternating red and silver ribbon petals around the rim
    for i in range(6):
        sx = x0 + 3 + i * 4
        col = red if i % 2 == 0 else white
        c.fill_poly([(sx, base - 5), (sx + 2, base - 10), (sx + 4, base - 5)], col)
        c.line(sx + 2, base - 10, sx + 4, base - 5, rgb(112, 82, 70))


def draw_phoenix_hill_monument_zunyi(c, x, base):
    """Phoenix Hill Red Army Martyrs Monument: a 30m sword-like stele
    crowned in gold, encircled by the great sculptural memorial ring."""
    stone = rgb(196, 192, 180)
    dark = rgb(132, 128, 118)
    red = rgb(148, 54, 40)
    # circular sculptural ring around the stele
    c.fill_circle(x, base - 7, 5, stone)
    c.fill_circle(x, base - 7, 3, rgb(32, 34, 42))
    # sword-like tapering stele piercing the ring
    c.fill_poly([(x - 2, base), (x, base - 17), (x + 2, base)], stone)
    c.line(x, base - 17, x + 2, base, dark)
    # gold sickle/hammer crest
    c.line(x, base - 17, x, base - 19, GOLD)
    c.set(x + 1, base - 19, GOLD)
    # four tiny red soldier-head supports at the ring base
    for sx in (x - 4, x - 2, x + 2, x + 4):
        c.fill_circle(sx, base - 2, 1, red)


BESPOKE = {
    "zunyi": [
        ("zunyi-conference-hall", draw_zunyi_conference_hall, 20),
        ("xiangshan-temple-zunyi", draw_xiangshan_temple_zunyi, 56),
        ("zunyi-city-wall-gate", draw_zunyi_city_wall_gate, 94),
        ("zunyi-stadium", draw_zunyi_stadium, 130),
        ("phoenix-hill-monument-zunyi", draw_phoenix_hill_monument_zunyi, 162),
    ]
}
