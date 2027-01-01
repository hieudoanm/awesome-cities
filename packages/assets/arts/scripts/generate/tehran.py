"""Bespoke landmark portraits for Tehran — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, paint_dome, rgb


def draw_azadi_tower(c, x, base):
    """Azadi Tower: Tehran's white marble gateway — four flared legs curve
    inward into the pointed Persian arch void beneath the broad cap."""
    marble = rgb(236, 234, 224)
    dark = rgb(198, 196, 186)
    tile = rgb(78, 142, 158)
    # the paired curving legs: outer edges flare wide at the ground and
    # converge until they almost meet below the cap, leaving the tall pointed
    # negative-space arch as the silhouette's center
    for i in range(20):
        y = base - i
        spread = 10 - int(7 * (i / 19) ** 0.72)
        thick = 2 if i < 13 else 1
        for sgn in (-1, 1):
            edge = x + sgn * spread
            inner = edge - sgn * thick
            c.line(min(edge, inner), y, max(edge, inner), y, marble)
            c.set(edge, y, dark)
    # springing lines of the inner arch, picked out in the tower's turquoise
    # tilework rather than filled so the void remains legible
    for i in range(4, 17, 3):
        y = base - i
        spread = 10 - int(7 * (i / 19) ** 0.72)
        c.set(x - spread + 2, y, tile)
        c.set(x + spread - 2, y, tile)
    # broad square cap and its recessed central arch panel
    c.fill_rect(x - 10, base - 25, x + 10, base - 20, marble)
    c.line(x - 10, base - 20, x + 10, base - 20, dark)
    c.line(x - 10, base - 25, x + 10, base - 25, dark)
    c.fill_rect(x - 3, base - 24, x + 3, base - 21, tile)
    c.set(x, base - 24, marble)
    # small ribs across the cap echo the facade's stone joints
    for wx in range(x - 8, x + 9, 4):
        c.line(wx, base - 24, wx, base - 21, dark)


def draw_milad_tower(c, x, base):
    """Milad Tower: the tall concrete telecommunications needle — a long
    tapering shaft swelling into the stacked polygonal head, then a fine
    antenna mast."""
    concrete = rgb(190, 188, 176)
    dark = rgb(142, 142, 134)
    glass = rgb(74, 126, 158)
    # tapering shaft, broadest at the ground
    for i in range(31):
        y = base - i
        half = max(1, 4 - i // 9)
        c.line(x - half, y, x + half, y, concrete)
        c.set(x - half, y, dark)
        c.set(x + half, y, dark)
    # flare into the multi-storey observation head
    c.fill_rect(x - 4, base - 33, x + 4, base - 31, concrete)
    c.fill_rect(x - 6, base - 36, x + 6, base - 34, concrete)
    c.fill_rect(x - 7, base - 38, x + 7, base - 37, concrete)
    c.fill_rect(x - 5, base - 41, x + 5, base - 39, concrete)
    # dark glass bands in the head — the tower's horizontal cap layers
    c.fill_rect(x - 6, base - 35, x + 6, base - 34, glass)
    c.fill_rect(x - 5, base - 39, x + 5, base - 38, glass)
    c.line(x - 7, base - 37, x + 7, base - 37, dark)
    c.line(x - 5, base - 41, x + 5, base - 41, dark)
    # upper equipment neck and the long antenna
    c.fill_rect(x - 2, base - 44, x + 2, base - 42, concrete)
    c.line(x, base - 44, x, base - 53, dark)
    c.set(x, base - 54, rgb(226, 96, 96))


def draw_golestan_palace(c, x, base):
    """Golestan Palace: the Qajar ceremonial facade — rose-cream plaster,
    a deep central arched iwan, twin ornate towers and tiled pavilion roofs."""
    plaster = rgb(226, 190, 142)
    dark = rgb(178, 140, 96)
    cream = rgb(242, 224, 184)
    tile = rgb(72, 130, 150)
    roof = rgb(154, 82, 64)
    # symmetrical wings with arched niches
    c.fill_rect(x - 14, base - 8, x + 14, base, plaster)
    c.line(x - 14, base - 8, x + 14, base - 8, dark)
    for wx in (x - 11, x - 7, x + 7, x + 11):
        c.fill_rect(wx - 1, base - 5, wx, base, INK)
        c.set(wx - 1, base - 6, cream)
    # central iwan rising high and opening in a pointed Persian arch
    c.fill_rect(x - 5, base - 14, x + 5, base, cream)
    c.line(x - 5, base - 14, x + 5, base - 14, dark)
    c.fill_rect(x - 2, base - 8, x + 2, base, INK)
    c.set(x - 1, base - 9, INK)
    c.set(x + 1, base - 9, INK)
    c.set(x, base - 10, INK)
    # mosaic band and small pediment over the iwan
    c.line(x - 4, base - 12, x + 4, base - 12, tile)
    c.fill_poly([(x - 5, base - 14), (x, base - 17), (x + 5, base - 14)], roof)
    c.set(x, base - 18, GOLD)
    # twin slim ornamental towers with tiled caps
    for tx in (x - 8, x + 8):
        c.fill_rect(tx - 1, base - 16, tx + 1, base - 8, plaster)
        c.line(tx + 1, base - 16, tx + 1, base - 8, dark)
        c.set(tx, base - 13, INK)
        c.fill_poly([(tx - 2, base - 16), (tx, base - 20), (tx + 2, base - 16)], tile)
        c.set(tx, base - 21, GOLD)


def draw_shah_mosque_tehran(c, x, base):
    """Shah Mosque Tehran: bazaar-quarter Persian mosque — a high arched
    iwan framed by twin minarets, turquoise dome and tilework behind."""
    brick = rgb(190, 132, 86)
    dark = rgb(148, 96, 62)
    cream = rgb(224, 190, 138)
    tile = rgb(48, 132, 158)
    td = rgb(34, 100, 126)
    # prayer-hall mass and side arcades
    c.fill_rect(x - 13, base - 7, x + 13, base, brick)
    c.line(x - 13, base - 7, x + 13, base - 7, dark)
    for wx in (x - 10, x - 7, x + 7, x + 10):
        c.fill_rect(wx - 1, base - 4, wx, base, INK)
        c.set(wx - 1, base - 5, cream)
    # high central iwan with pointed recessed arch and turquoise edging
    c.fill_rect(x - 5, base - 15, x + 5, base, cream)
    c.line(x - 5, base - 15, x + 5, base - 15, tile)
    c.line(x - 5, base - 15, x - 5, base, tile)
    c.line(x + 5, base - 15, x + 5, base, tile)
    c.fill_rect(x - 2, base - 8, x + 2, base, INK)
    c.set(x - 1, base - 9, INK)
    c.set(x + 1, base - 9, INK)
    c.set(x, base - 10, INK)
    # tiled dome rising behind the iwan
    c.fill_rect(x - 3, base - 17, x + 3, base - 15, brick)
    paint_dome(c, x, base - 17, 4, tile, td)
    c.line(x, base - 22, x, base - 24, GOLD)
    # twin minarets, plain shafts with small balconied turquoise caps
    for tx in (x - 14, x + 14):
        c.fill_rect(tx - 1, base - 20, tx + 1, base, cream)
        c.line(tx + 1, base - 20, tx + 1, base, dark)
        c.line(tx - 2, base - 13, tx + 2, base - 13, tile)
        c.fill_poly([(tx - 1, base - 20), (tx, base - 25), (tx + 1, base - 20)], td)
        c.set(tx, base - 26, GOLD)


def draw_azadi_stadium(c, x, base):
    """Azadi Stadium: the enormous concrete national bowl — a broad oval
    ring of repetitive vertical fins, dark open mouth and low roof lip."""
    concrete = rgb(178, 176, 166)
    dark = rgb(130, 128, 120)
    shadow = rgb(52, 58, 64)
    seat = rgb(58, 112, 152)
    # thick outer bowl, slightly stepped at the ends
    c.fill_rect(x - 14, base - 9, x + 14, base, concrete)
    c.fill_rect(x - 12, base - 11, x + 12, base - 9, concrete)
    c.line(x - 14, base, x + 14, base, dark)
    # the dark inner mouth and a narrow band of blue seats
    c.fill_rect(x - 11, base - 9, x + 11, base - 7, shadow)
    c.line(x - 10, base - 7, x + 10, base - 7, seat)
    # vertical concrete fins — the repetitive exterior structure is the
    # stadium's most recognizable elevation at pixel scale
    for fx in range(x - 13, x + 14, 3):
        c.line(fx, base - 6, fx, base - 1, dark)
    c.line(x - 12, base - 11, x + 12, base - 11, dark)
    c.line(x - 14, base - 4, x + 14, base - 4, rgb(150, 148, 140))
    # squat floodlight pylons behind the rim
    for fx in (x - 12, x + 12):
        c.line(fx, base - 5, fx, base - 15, dark)
        c.fill_rect(fx - 1, base - 16, fx + 1, base - 15, rgb(238, 238, 226))


BESPOKE = {
    "tehran": [
        ("azadi-tower", draw_azadi_tower, 20),
        ("milad-tower", draw_milad_tower, 56),
        ("golestan-palace", draw_golestan_palace, 94),
        ("shah-mosque-tehran", draw_shah_mosque_tehran, 128),
        ("azadi-stadium", draw_azadi_stadium, 164),
    ]
}
