"""Bespoke landmark portraits for Prague — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, INK, rgb


CITY_ID = "prague"


def draw_charles_bridge(c, x, base):
    """Charles Bridge: the long stone deck across the Vltava — repeated round
    arches, a parapet punctuated by dark baroque statues, and Gothic bridge
    towers rising at either end."""
    stone = rgb(188, 166, 130)
    dark = rgb(138, 116, 86)
    water = rgb(42, 96, 142)
    statue = rgb(72, 66, 58)
    slate = rgb(82, 78, 72)
    # water beneath the span
    c.fill_rect(x - 17, base - 1, x + 17, base, water)
    c.line(x - 17, base - 1, x + 17, base - 1, rgb(78, 138, 178))
    # solid bridge body, then carve the three reading arches back to water
    c.fill_rect(x - 16, base - 8, x + 16, base - 3, stone)
    for cx in (x - 10, x, x + 10):
        c.fill_rect(cx - 3, base - 4, cx + 3, base - 1, water)
        c.fill_circle(cx, base - 4, 3, water)
    # pier noses and horizontal stone courses
    for px in (x - 5, x + 5):
        c.fill_rect(px, base - 6, px + 1, base - 1, dark)
    for wy in (base - 6, base - 4):
        c.line(x - 16, wy, x + 16, wy, dark)
    # parapet with the statue row — tiny dark saints on plinths
    c.line(x - 16, base - 9, x + 16, base - 9, dark)
    for sx in range(x - 13, x + 14, 5):
        c.fill_rect(sx - 1, base - 11, sx + 1, base - 9, stone)
        c.line(sx, base - 12, sx, base - 14, statue)
        c.set(sx - 1, base - 13, statue)
        c.set(sx + 1, base - 13, statue)
    # old town tower at the left: tall Gothic gate with pointed cap
    tx = x - 15
    c.fill_rect(tx - 2, base - 22, tx + 2, base - 8, stone)
    c.line(tx - 2, base - 22, tx - 2, base - 8, dark)
    c.line(tx + 2, base - 22, tx + 2, base - 8, dark)
    c.fill_rect(tx - 1, base - 13, tx + 1, base - 9, INK)
    for px in (tx - 2, tx, tx + 2):
        c.line(px, base - 22, px, base - 25, stone)
    c.fill_poly([(tx - 2, base - 22), (tx, base - 28), (tx + 2, base - 22)], slate)
    # lesser quarter tower at the right, lower and broader
    rx = x + 14
    c.fill_rect(rx - 2, base - 17, rx + 2, base - 8, stone)
    c.line(rx + 2, base - 17, rx + 2, base - 8, dark)
    c.fill_rect(rx - 1, base - 12, rx + 1, base - 9, INK)
    c.fill_poly([(rx - 2, base - 17), (rx, base - 21), (rx + 2, base - 17)], slate)


def draw_prague_castle(c, x, base):
    """Prague Castle: the horizontal hilltop complex — layered red roofs and
    cream palace ranges stretched wide above a green slope, with small towers
    and gates breaking the long silhouette."""
    cream = rgb(218, 202, 164)
    dark = rgb(168, 150, 114)
    roof = rgb(154, 68, 48)
    roof_dark = rgb(112, 48, 38)
    green = rgb(70, 116, 70)
    width = 34
    x0 = x - width // 2
    # stepped Hradcany hill under the whole complex
    c.fill_poly(
        [(x0 - 1, base), (x0 + 5, base - 5), (x0 + width - 5, base - 5), (x0 + width + 1, base)],
        green,
    )
    # long lower palace range
    c.fill_rect(x0, base - 10, x0 + width, base - 4, cream)
    c.fill_rect(x0 + width - 4, base - 10, x0 + width, base - 4, dark)
    c.fill_poly(
        [(x0 - 1, base - 10), (x0 + 3, base - 14), (x0 + width - 3, base - 14), (x0 + width + 1, base - 10)],
        roof,
    )
    c.line(x0 + 3, base - 14, x0 + width - 3, base - 14, roof_dark)
    # rear upper range stepping above the long roofline
    c.fill_rect(x - 11, base - 17, x + 8, base - 13, cream)
    c.fill_poly([(x - 12, base - 17), (x - 8, base - 20), (x + 7, base - 20), (x + 9, base - 17)], roof)
    # small castle towers — varied heights, none dominant like the cathedral
    for tx, height in ((x - 14, 18), (x + 12, 21), (x + 2, 23)):
        c.fill_rect(tx - 1, base - height, tx + 1, base - 10, cream)
        c.line(tx + 1, base - height, tx + 1, base - 10, dark)
        c.fill_poly([(tx - 2, base - height), (tx, base - height - 4), (tx + 2, base - height)], roof)
    # gate arch and the regular palace window rhythm
    c.fill_rect(x - 1, base - 7, x + 1, base - 4, INK)
    c.fill_circle(x, base - 7, 1, INK)
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 8, wx + 1, base - 6, INK)
        c.set(wx, base - 8, cream)


def draw_prague_astronomical_clock(c, x, base):
    """Prague Astronomical Clock: Old Town Hall's tall stone tower — the
    blue-and-gold astronomical dial low on the shaft, smaller calendar dial
    below, crenellated gallery and steep dark Gothic roof."""
    stone = rgb(190, 164, 124)
    dark = rgb(142, 118, 84)
    slate = rgb(76, 76, 78)
    blue = rgb(42, 82, 140)
    gold = rgb(224, 174, 64)
    height = 40
    top = base - height
    # slender rectangular shaft with stone edge shading
    c.fill_rect(x - 4, top + 12, x + 4, base, stone)
    c.line(x - 4, top + 12, x - 4, base, dark)
    c.line(x + 4, top + 12, x + 4, base, dark)
    # the astronomical dial — large, round, blue with a gold zodiac ring
    c.fill_circle(x, base - 18, 5, gold)
    c.fill_circle(x, base - 18, 4, blue)
    c.fill_circle(x, base - 18, 1, rgb(238, 224, 160))
    c.line(x, base - 18, x + 3, base - 20, gold)
    c.line(x, base - 18, x - 2, base - 16, gold)
    # smaller calendar roundel beneath it
    c.fill_circle(x, base - 9, 3, dark)
    c.fill_circle(x, base - 9, 2, rgb(224, 210, 176))
    # narrow lattice windows up the shaft
    for wy in (base - 27, base - 32):
        c.fill_rect(x - 1, wy - 1, x + 1, wy + 1, INK)
    # crenellated gallery flaring slightly beyond the shaft
    c.fill_rect(x - 5, top + 8, x + 5, top + 11, stone)
    for bx in range(x - 5, x + 6, 2):
        c.set(bx, top + 7, stone)
    c.line(x - 5, top + 11, x + 5, top + 11, dark)
    # steep Gothic roof and finial
    for i in range(8):
        span = max(0, 5 - i)
        y = top + 7 - i
        c.line(x - span, y, x + span, y, slate)
    c.line(x, top - 1, x, top - 3, dark)
    c.set(x, top - 4, GOLD)


def draw_st_vitus_cathedral(c, x, base):
    """St Vitus Cathedral: the grey Gothic mass inside the castle — long nave
    and flying buttresses, twin western spires, rose window, and the larger
    south tower rising asymmetrically beside the crossing."""
    stone = rgb(168, 166, 154)
    dark = rgb(122, 120, 110)
    slate = rgb(82, 86, 88)
    glass = rgb(54, 82, 112)
    # nave wall and steep plain roof
    c.fill_rect(x - 16, base - 8, x + 10, base, stone)
    c.fill_poly(
        [(x - 17, base - 8), (x - 11, base - 17), (x + 6, base - 17), (x + 11, base - 8)],
        slate,
    )
    c.line(x - 11, base - 17, x + 6, base - 17, dark)
    # flying buttresses as repeated angled ribs along the nave
    for bx in range(x - 13, x + 7, 5):
        c.line(bx, base - 8, bx + 2, base - 14, dark)
        c.line(bx + 2, base - 14, bx + 2, base - 7, stone)
    # twin western towers at the front/left
    for tx in (x - 15, x - 8):
        c.fill_rect(tx - 1, base - 24, tx + 1, base, stone)
        c.line(tx - 1, base - 24, tx - 1, base, dark)
        c.line(tx + 1, base - 24, tx + 1, base, dark)
        c.fill_rect(tx - 1, base - 20, tx + 1, base - 17, glass)
        c.fill_poly([(tx - 2, base - 24), (tx, base - 31), (tx + 2, base - 24)], slate)
        c.line(tx, base - 31, tx, base - 33, dark)
    # rose window centered on the west facade
    c.fill_circle(x - 11, base - 11, 3, dark)
    c.fill_circle(x - 11, base - 11, 2, glass)
    c.set(x - 11, base - 11, rgb(150, 178, 202))
    # great south tower on the right — broader and taller than the pair
    tx = x + 9
    c.fill_rect(tx - 3, base - 28, tx + 3, base, stone)
    c.line(tx - 3, base - 28, tx - 3, base, dark)
    c.line(tx + 3, base - 28, tx + 3, base, dark)
    for wy in (base - 10, base - 17, base - 23):
        c.fill_rect(tx - 1, wy - 1, tx + 1, wy + 1, glass)
    c.fill_rect(tx - 4, base - 30, tx + 4, base - 28, stone)
    c.fill_poly([(tx - 4, base - 30), (tx, base - 38), (tx + 4, base - 30)], slate)
    c.line(tx, base - 38, tx, base - 41, dark)
    c.set(tx, base - 42, GOLD)


def draw_petrin_lookout_tower(c, x, base):
    """Petřín Lookout Tower: Prague's small iron lattice tower — splayed legs
    with cross-bracing, two narrow decks, the broad octagonal observation
    gallery and a little domed cap above."""
    iron = rgb(92, 82, 72)
    dark = rgb(58, 52, 48)
    glass = rgb(92, 132, 158)
    green = rgb(66, 108, 66)
    # petrin hill footing
    c.fill_poly([(x - 12, base), (x, base - 4), (x + 12, base)], green)
    # four lattice legs converging toward the first platform
    for i in range(13):
        y = base - i
        spread = 9 - i // 2
        c.set(x - spread, y, iron)
        c.set(x + spread, y, iron)
        if i % 3 == 0:
            c.line(x - spread, y, x + spread, y, dark)
    # diagonal lattice crosses in the open legs
    c.line(x - 8, base - 1, x + 4, base - 11, dark)
    c.line(x + 8, base - 1, x - 4, base - 11, dark)
    # lower platform and narrowed waist
    c.fill_rect(x - 6, base - 14, x + 6, base - 12, iron)
    c.line(x - 6, base - 12, x + 6, base - 12, dark)
    c.fill_rect(x - 3, base - 24, x + 3, base - 14, iron)
    c.line(x - 3, base - 24, x - 3, base - 14, dark)
    c.line(x + 3, base - 24, x + 3, base - 14, dark)
    for wy in range(base - 22, base - 15, 3):
        c.line(x - 3, wy, x + 3, wy, dark)
    # broad octagonal observation gallery — the silhouette's signature
    c.fill_poly(
        [(x - 7, base - 28), (x - 5, base - 30), (x + 5, base - 30), (x + 7, base - 28), (x + 5, base - 25), (x - 5, base - 25)],
        iron,
    )
    for wx in range(x - 4, x + 5, 2):
        c.fill_rect(wx, base - 29, wx, base - 27, glass)
    c.line(x - 7, base - 28, x + 7, base - 28, dark)
    # small dome cap and mast
    c.fill_poly([(x - 5, base - 30), (x, base - 35), (x + 5, base - 30)], dark)
    c.line(x, base - 35, x, base - 39, iron)
    c.set(x, base - 40, GOLD)


LANDMARKS = [
    ("charles-bridge", draw_charles_bridge, 20),
    ("prague-castle", draw_prague_castle, 56),
    ("prague-astronomical-clock", draw_prague_astronomical_clock, 94),
    ("st-vitus-cathedral", draw_st_vitus_cathedral, 130),
    ("petrin-lookout-tower", draw_petrin_lookout_tower, 162),
]
