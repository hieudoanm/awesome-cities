"""Bespoke landmark portraits for San Antonio — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate.landmark_kit import GOLD, INK, rgb, shade


CITY_ID = "san-antonio"


def draw_alamo(c, x, base):
    """Alamo Mission chapel: the world-famous curved and scalloped mission
    parapet above a plain limestone facade and deep arched doorway."""
    stone = rgb(196, 164, 112)
    dark = shade(stone, 0.60)
    # chapel wall
    c.fill_rect(x - 9, base - 11, x + 9, base, stone)
    # iconic shaped gable: stepped shoulders rising to a curved center scroll
    c.fill_poly([(x - 8, base - 11), (x - 6, base - 15), (x - 3, base - 15),
                 (x - 2, base - 18), (x + 2, base - 18), (x + 3, base - 15),
                 (x + 6, base - 15), (x + 8, base - 11)], stone)
    c.line(x - 8, base - 11, x + 8, base - 11, dark)
    # small upper niche/window, side openings and deep central arch
    c.fill_rect(x - 1, base - 15, x + 1, base - 13, INK)
    c.fill_rect(x - 2, base - 6, x + 2, base, INK)
    c.set(x - 1, base - 7, INK)
    c.set(x + 1, base - 7, INK)
    for wx in (x - 6, x + 5):
        c.fill_rect(wx, base - 8, wx + 1, base - 5, INK)
    c.line(x - 9, base, x + 9, base, dark)


def draw_tower_of_americas(c, x, base):
    """Tower of the Americas: concrete needle with a flared stem and stacked
    circular observation/restaurant cap."""
    concrete = rgb(190, 184, 168)
    dark = shade(concrete, 0.64)
    glass = rgb(78, 132, 158)
    # slightly tapering stem
    for i in range(36):
        y = base - i
        half = max(1, 3 - i // 15)
        c.line(x - half, y, x + half, y, concrete)
        c.set(x + half, y, dark)
    # round multistorey top house — broad disk, glass band and smaller crown
    c.fill_rect(x - 6, base - 38, x + 6, base - 35, concrete)
    c.fill_rect(x - 5, base - 37, x + 5, base - 36, glass)
    c.fill_rect(x - 4, base - 41, x + 4, base - 39, concrete)
    c.line(x - 4, base - 39, x + 4, base - 39, dark)
    c.line(x, base - 41, x, base - 45, dark)


def draw_sama(c, x, base):
    """San Antonio Museum of Art: castle-like former brewery — red brick
    industrial hall, crenellations and a square corner tower."""
    brick = rgb(148, 82, 62)
    dark = shade(brick, 0.58)
    # long brewery block
    c.fill_rect(x - 13, base - 9, x + 13, base, brick)
    c.line(x - 13, base - 9, x + 13, base - 9, dark)
    for bx in range(x - 12, x + 13, 3):
        c.set(bx, base - 10, brick)
    for wx in range(x - 10, x + 11, 5):
        c.fill_rect(wx, base - 6, wx + 1, base - 3, INK)
    # square tower with higher crenellated cap and arched entry
    c.fill_rect(x + 7, base - 15, x + 12, base, brick)
    for bx in (x + 7, x + 9, x + 11):
        c.set(bx, base - 16, brick)
    c.fill_rect(x + 9, base - 12, x + 10, base - 9, INK)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)


def draw_san_fernando(c, x, base):
    """Cathedral of San Fernando: colonial stone cathedral with a high central
    gable and twin dark square towers."""
    stone = rgb(154, 132, 102)
    dark = shade(stone, 0.58)
    # central nave and steep gable
    c.fill_rect(x - 8, base - 11, x + 8, base, stone)
    c.fill_poly([(x - 8, base - 11), (x, base - 17), (x + 8, base - 11)], stone)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.set(x, base - 6, INK)
    c.fill_circle(x, base - 10, 2, INK)
    # heavy twin towers with small pyramidal caps
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 2, base - 18, tx + 2, base, stone)
        c.line(tx + 2, base - 18, tx + 2, base, dark)
        c.fill_rect(tx - 1, base - 14, tx + 1, base - 10, INK)
        c.fill_poly([(tx - 2, base - 18), (tx, base - 23), (tx + 2, base - 18)], dark)
        c.set(tx, base - 24, GOLD)


def draw_att_center(c, x, base):
    """AT&T Center: broad modern arena bowl with a low curved roof, glass
    entry and repetitive concrete perimeter fins."""
    concrete = rgb(166, 164, 154)
    dark = shade(concrete, 0.62)
    roof = rgb(210, 208, 196)
    # low broad arena mass
    c.fill_rect(x - 14, base - 9, x + 14, base, concrete)
    c.fill_rect(x - 11, base - 10, x + 11, base - 8, INK)
    # gently arched roofline
    c.line(x - 13, base - 10, x - 6, base - 13, roof)
    c.line(x - 6, base - 13, x + 6, base - 13, roof)
    c.line(x + 6, base - 13, x + 13, base - 10, roof)
    # perimeter fins and central glass entrance
    for fx in range(x - 12, x + 13, 4):
        c.line(fx, base - 7, fx, base - 1, dark)
    c.fill_rect(x - 3, base - 5, x + 3, base, rgb(66, 120, 150))


BESPOKE = {
    CITY_ID: [
        ("alamo-mission", draw_alamo, 20),
        ("tower-of-the-americas", draw_tower_of_americas, 56),
        ("san-antonio-museum-of-art", draw_sama, 94),
        ("cathedral-of-san-fernando", draw_san_fernando, 128),
        ("at-t-center", draw_att_center, 162),
    ]
}
