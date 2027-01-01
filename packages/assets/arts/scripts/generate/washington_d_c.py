"""Bespoke landmark portraits for Washington, D.C. — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade


CITY_ID = "washington-d-c"


def draw_us_capitol(c, x, base):
    """United States Capitol: long white neoclassical wings flanking the high
    central drum and great ribbed cast-iron dome, crowned by the Freedom statue."""
    white = rgb(238, 236, 226)
    dark = shade(white, 0.78)
    # long symmetrical wings and their columnar rhythm
    c.fill_rect(x - 14, base - 7, x + 14, base, white)
    c.line(x - 14, base - 7, x + 14, base - 7, dark)
    for wx in range(x - 12, x + 13, 3):
        c.line(wx, base - 5, wx, base - 1, dark)
    # projecting central portico and high drum
    c.fill_rect(x - 5, base - 9, x + 5, base, white)
    c.fill_poly([(x - 5, base - 9), (x, base - 12), (x + 5, base - 9)], white)
    c.fill_rect(x - 4, base - 15, x + 4, base - 9, white)
    c.line(x + 4, base - 15, x + 4, base - 9, dark)
    for wx in (x - 3, x, x + 3):
        c.line(wx, base - 14, wx, base - 10, dark)
    # broad cast-iron dome and lantern/statue
    paint_dome(c, x, base - 15, 6, white, dark)
    c.line(x - 2, base - 21, x + 2, base - 21, dark)
    c.fill_rect(x - 1, base - 24, x + 1, base - 21, white)
    c.line(x, base - 24, x, base - 27, dark)
    c.set(x, base - 28, GOLD)


def draw_white_house(c, x, base):
    """White House: the low white sandstone executive mansion — columned
    central portico, triangular pediment, balustraded roofline and symmetric wings."""
    white = rgb(242, 240, 230)
    dark = shade(white, 0.74)
    # wide low facade and side wings
    c.fill_rect(x - 14, base - 7, x + 14, base, white)
    c.line(x - 14, base - 7, x + 14, base - 7, dark)
    c.line(x - 14, base - 8, x + 14, base - 8, white)
    # central portico, triangular pediment, and evenly spaced columns
    c.fill_rect(x - 5, base - 9, x + 5, base, white)
    c.fill_poly([(x - 6, base - 9), (x, base - 13), (x + 6, base - 9)], white)
    c.line(x - 5, base - 9, x + 5, base - 9, dark)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - 8, wx, base - 1, dark)
    # dark entrance and regular sash windows
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in (x - 11, x - 8, x + 8, x + 11):
        c.fill_rect(wx - 1, base - 5, wx, base - 3, INK)
    # roof balustrade ticks
    for bx in range(x - 13, x + 14, 3):
        c.set(bx, base - 9, white)


def draw_washington_monument(c, x, base):
    """Washington Monument: the austere marble obelisk — a very tall tapering
    shaft with a pointed pyramidion and tiny red aircraft beacon."""
    marble = rgb(224, 220, 204)
    dark = shade(marble, 0.76)
    # tapering obelisk shaft, subtly wider at the base
    for i in range(39):
        y = base - i
        half = max(1, 3 - i // 14)
        c.line(x - half, y, x + half, y, marble)
        c.set(x - half, y, dark)
        c.set(x + half, y, dark)
    # pyramidion
    c.fill_poly([(x - 2, base - 39), (x, base - 45), (x + 2, base - 39)], marble)
    c.line(x, base - 45, x, base - 39, dark)
    c.set(x, base - 46, rgb(226, 86, 78))
    # slight color seam two-thirds up, visible in the real marble
    c.line(x - 2, base - 15, x + 2, base - 15, shade(marble, 0.88))
    # small circular plaza shadow at the foot
    c.line(x - 5, base, x + 5, base, shade(marble, 0.65))


def draw_lincoln_memorial(c, x, base):
    """Lincoln Memorial: a severe rectangular Greek temple — broad steps,
    twelve-column colonnade, high entablature and low attic roof."""
    marble = rgb(232, 226, 208)
    dark = shade(marble, 0.72)
    # triple broad ceremonial steps
    for i in range(3):
        c.line(x - 14 + i, base - i, x + 14 - i, base - i, dark)
    # colonnade screen and deep interior shadow
    c.fill_rect(x - 13, base - 10, x + 13, base - 3, marble)
    c.fill_rect(x - 11, base - 8, x + 11, base - 3, INK)
    for wx in range(x - 10, x + 11, 3):
        c.line(wx, base - 8, wx, base - 3, marble)
    # heavy entablature and low attic block
    c.fill_rect(x - 14, base - 12, x + 14, base - 10, marble)
    c.line(x - 14, base - 12, x + 14, base - 12, dark)
    c.fill_rect(x - 11, base - 14, x + 11, base - 12, marble)
    c.line(x - 11, base - 14, x + 11, base - 14, dark)


def draw_jefferson_memorial(c, x, base):
    """Jefferson Memorial: circular white marble temple — shallow dome over a
    colonnaded rotunda, triangular entrance portico and wide riverfront steps."""
    marble = rgb(236, 230, 214)
    dark = shade(marble, 0.73)
    # shallow circular dome behind the portico
    c.fill_rect(x - 7, base - 12, x + 7, base - 8, marble)
    paint_dome(c, x, base - 12, 7, marble, dark)
    c.set(x, base - 20, dark)
    # columned rotunda with dark intercolumniation
    c.fill_rect(x - 10, base - 8, x + 10, base - 2, marble)
    c.fill_rect(x - 8, base - 7, x + 8, base - 2, INK)
    for wx in range(x - 7, x + 8, 3):
        c.line(wx, base - 7, wx, base - 2, marble)
    # triangular pedimented entrance
    c.fill_poly([(x - 5, base - 9), (x, base - 13), (x + 5, base - 9)], marble)
    c.line(x - 5, base - 9, x + 5, base - 9, dark)
    # broad low steps
    for i in range(2):
        c.line(x - 12 + i, base - i, x + 12 - i, base - i, dark)


BESPOKE = {
    CITY_ID: [
        ("united-states-capitol", draw_us_capitol, 20),
        ("white-house", draw_white_house, 56),
        ("washington-monument", draw_washington_monument, 94),
        ("lincoln-memorial", draw_lincoln_memorial, 128),
        ("jefferson-memorial", draw_jefferson_memorial, 162),
    ]
}
