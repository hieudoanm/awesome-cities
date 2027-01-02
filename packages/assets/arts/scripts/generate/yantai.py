"""Bespoke landmark portraits for yantai — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, INK, RED_WALL, TEMPLE_GREEN, rgb, temple_hall


def draw_penglai_pavilion(c, x, base):
    """Penglai Pavilion: the mirage pavilion of the northern sea — red halls and
    terraces on the cliff above the waves."""
    cliff = rgb(158, 138, 108)
    sea = rgb(60, 110, 155)
    c.fill_rect(x - 10, base - 1, x + 10, base, sea)
    c.fill_rect(x - 5, base - 3, x + 6, base - 1, cliff)
    temple_hall(c, x, base - 3, 8, RED_WALL, TEMPLE_GREEN, steps=False)


def draw_yantai_hill_lighthouse(c, x, base):
    """Yantai Hill Lighthouse: the white inverted-conch tower of 1988 —
    flared twelve-sided shaft swelling toward the castle-style base,
    red lantern dome, standing on the green beacon hill over the harbour."""
    white = rgb(240, 240, 234)
    shade_w = rgb(200, 200, 192)
    red = rgb(178, 60, 44)
    green = rgb(86, 132, 72)
    sea = rgb(72, 116, 150)
    # sea at the foot of the hill
    c.fill_rect(x - 13, base - 1, x + 13, base, sea)
    # the green hill shoulder
    c.fill_poly([(x - 9, base), (x - 2, base - 4), (x + 4, base - 3), (x + 9, base)], green)
    # castle-style base block
    c.fill_rect(x - 4, base - 6, x + 4, base - 3, white)
    for mx in range(x - 4, x + 5, 2):
        c.set(mx, base - 7, white)
    c.line(x - 4, base - 6, x + 4, base - 6, shade_w)
    # the flared shaft — narrow at bottom, swelling upward, inverted conch
    for dy in range(10):
        spread = 2 + dy // 5
        y = base - 7 - dy
        c.line(x - spread, y, x + spread, y, white)
    # gallery ring and red lantern dome
    c.fill_rect(x - 4, base - 19, x + 4, base - 17, shade_w)
    c.fill_rect(x - 2, base - 22, x + 2, base - 19, white)
    c.fill_circle(x, base - 23, 2, red)
    c.set(x, base - 25, red)


def draw_nanshan_temple(c, x, base):
    """Nanshan Temple: the tang-style monastery of the longkou hills — grand
    twin-eaved red hall on high stone terraces climbing the slope, bronze
    incense burner before the upper stair."""
    red = rgb(158, 60, 44)
    tile = rgb(96, 94, 90)
    stone = rgb(200, 192, 174)
    bronze = rgb(120, 100, 58)
    # high stepped terraces
    c.fill_rect(x - 12, base - 2, x + 12, base, stone)
    c.fill_rect(x - 9, base - 4, x + 9, base - 2, stone)
    c.line(x - 12, base - 2, x + 12, base - 2, rgb(160, 152, 134))
    c.line(x - 9, base - 4, x + 9, base - 4, rgb(160, 152, 134))
    # grand red hall with twin sweeping eaves
    c.fill_rect(x - 7, base - 9, x + 7, base - 4, red)
    for cx in range(x - 6, x + 7, 3):
        c.line(cx, base - 9, cx, base - 4, rgb(120, 44, 32))
    c.fill_rect(x - 1, base - 7, x + 1, base - 4, INK)
    c.fill_poly([(x - 9, base - 9), (x, base - 12), (x + 9, base - 9)], tile)
    c.set(x - 10, base - 10, tile)
    c.set(x + 10, base - 10, tile)
    c.fill_rect(x - 4, base - 14, x + 4, base - 12, red)
    c.fill_poly([(x - 6, base - 14), (x, base - 17), (x + 6, base - 14)], tile)
    c.set(x, base - 17, GOLD)
    # bronze incense burner on the terrace
    c.fill_circle(x - 11, base - 4, 1, bronze)
    c.set(x - 11, base - 6, bronze)


def draw_yantai_sports_park_stadium(c, x, base):
    """Yantai Sports Park Stadium: the seaside arena — open oval bowl wrapped
    by sweeping wing roofs over both grandstands, slim light masts at the
    open ends."""
    concrete = rgb(176, 172, 158)
    dark = rgb(96, 100, 96)
    shell = rgb(222, 220, 212)
    green = rgb(74, 140, 80)
    # bowl and field
    c.fill_ellipse(x, base - 4, 13, 4, concrete)
    c.fill_ellipse(x, base - 4, 10, 3, green)
    c.fill_rect(x - 9, base - 4, x + 9, base - 2, green)
    # twin sweeping wing roofs — left and right grandstand covers
    c.fill_poly([(x - 14, base - 8), (x - 8, base - 11), (x - 2, base - 9), (x - 8, base - 6)], shell)
    c.fill_poly([(x + 14, base - 8), (x + 8, base - 11), (x + 2, base - 9), (x + 8, base - 6)], shell)
    c.line(x - 8, base - 11, x - 2, base - 9, dark)
    c.line(x + 8, base - 11, x + 2, base - 9, dark)
    # light masts at the open ends
    for fx in (x - 1, x + 1):
        pass
    for fx in (x - 15, x + 15):
        c.line(fx, base - 4, fx, base - 11, dark)
        c.fill_rect(fx - 1, base - 12, fx + 1, base - 11, shell)
        c.set(fx, base - 12, GOLD)


def draw_yantai_museum(c, x, base):
    """Yantai Museum: the hill-foot civic museum — broad stepped mass of warm
    stone bands rising in three shallow stages, recessed glass entry cut
    into the centre."""
    stone = rgb(202, 188, 158)
    dark = rgb(160, 148, 122)
    glass = rgb(104, 146, 178)
    # three shallow stages stepping back
    c.fill_rect(x - 13, base - 3, x + 13, base, stone)
    c.fill_rect(x - 11, base - 6, x + 11, base - 3, stone)
    c.fill_rect(x - 8, base - 9, x + 8, base - 6, stone)
    for sy in (base - 3, base - 6, base - 9):
        xw = {base - 3: 13, base - 6: 11, base - 9: 8}[sy]
        c.line(x - xw, sy, x + xw, sy, dark)
    # band slit windows on each stage
    for wx in range(x - 10, x + 10, 4):
        c.fill_rect(wx, base - 5, wx + 2, base - 4, INK)
    for wx in range(x - 6, x + 6, 4):
        c.fill_rect(wx, base - 8, wx + 2, base - 7, INK)
    # recessed glass entry
    c.fill_rect(x - 2, base - 3, x + 2, base, glass)
    c.line(x - 2, base - 3, x + 2, base - 3, rgb(70, 100, 130))


BESPOKE = {
    "yantai": [
        ("penglai-pavilion", draw_penglai_pavilion, 20),
        ("yantai-hill-lighthouse", draw_yantai_hill_lighthouse, 56),
        ("nanshan-temple", draw_nanshan_temple, 94),
        ("yantai-sports-park-stadium", draw_yantai_sports_park_stadium, 130),
        ("yantai-museum", draw_yantai_museum, 162),
    ]
}
