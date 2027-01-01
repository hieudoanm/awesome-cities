"""Shared Mexican colonial and civic drawing vocabulary for bespoke modules."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade


def stadium_bowl(c, x, base, concrete, roof=None, fins=True):
    """Compact circular Mexican football stadium bowl."""
    dark = shade(concrete, 0.60)
    c.fill_rect(x - 14, base - 9, x + 14, base, concrete)
    c.fill_rect(x - 11, base - 10, x + 11, base - 7, INK)
    c.line(x - 13, base - 11, x + 13, base - 11, roof or dark)
    if fins:
        for fx in range(x - 12, x + 13, 4):
            c.line(fx, base - 6, fx, base - 1, dark)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)


def neoclassical_front(c, x, base, stone, width=27, height=8, pediment=True):
    """Columned neoclassical theater/library/museum front."""
    dark = shade(stone, 0.62)
    half = width // 2
    c.fill_rect(x - half, base - height, x + half, base, stone)
    c.line(x - half, base - height, x + half, base - height, dark)
    c.fill_rect(x - 5, base - height - 3, x + 5, base, stone)
    if pediment:
        c.fill_poly([(x - 6, base - height - 3), (x, base - height - 7),
                     (x + 6, base - height - 3)], stone)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - height - 2, wx, base, dark)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    for wx in (x - half + 3, x + half - 4):
        c.fill_rect(wx, base - height + 2, wx + 1, base - 2, INK)


def colonial_church(c, x, base, stone, twin=True, dome_color=None, spires=False):
    """Mexican colonial church with central gable and one or two towers."""
    dark = shade(stone, 0.58)
    c.fill_rect(x - 9, base - 10, x + 9, base, stone)
    c.fill_poly([(x - 9, base - 10), (x, base - 16), (x + 9, base - 10)], stone)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.set(x, base - 6, INK)
    c.fill_circle(x, base - 10, 2, INK)
    towers = (x - 11, x + 11) if twin else (x + 10,)
    for tx in towers:
        c.fill_rect(tx - 2, base - 17, tx + 2, base, stone)
        c.line(tx + 2, base - 17, tx + 2, base, dark)
        c.fill_rect(tx - 1, base - 13, tx + 1, base - 9, INK)
        if spires:
            c.fill_poly([(tx - 2, base - 17), (tx, base - 24), (tx + 2, base - 17)], stone)
            c.set(tx, base - 25, GOLD)
        else:
            c.fill_poly([(tx - 2, base - 17), (tx, base - 21), (tx + 2, base - 17)], dark)
    if dome_color is not None:
        c.fill_rect(x - 3, base - 18, x + 3, base - 15, stone)
        paint_dome(c, x, base - 18, 4, dome_color, shade(dome_color, 0.58))
        c.line(x, base - 23, x, base - 25, GOLD)


def mission_front(c, x, base, adobe):
    """Simple Mexican adobe mission with shaped parapet and arched entry."""
    dark = shade(adobe, 0.58)
    c.fill_rect(x - 9, base - 9, x + 9, base, adobe)
    c.fill_poly([(x - 7, base - 9), (x - 4, base - 13), (x, base - 15),
                 (x + 4, base - 13), (x + 7, base - 9)], adobe)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.set(x, base - 6, INK)
    c.fill_rect(x - 1, base - 12, x + 1, base - 10, INK)
    c.line(x - 9, base, x + 9, base, dark)


def monumental_arch(c, x, base, stone):
    """Compact freestanding civic triumphal arch with attic."""
    dark = shade(stone, 0.55)
    c.fill_rect(x - 8, base - 12, x + 8, base - 9, stone)
    c.fill_rect(x - 9, base - 15, x + 9, base - 12, stone)
    c.fill_rect(x - 7, base - 9, x - 4, base, stone)
    c.fill_rect(x + 4, base - 9, x + 7, base, stone)
    # arched void and a little side masonry shadow
    c.fill_rect(x - 2, base - 7, x + 2, base, INK)
    c.set(x - 3, base - 8, INK)
    c.set(x + 3, base - 8, INK)
    c.line(x - 9, base - 15, x + 9, base - 15, dark)
    c.line(x - 7, base, x + 7, base, dark)
