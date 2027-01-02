"""Bespoke landmark portraits for Amman — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "amman"


def draw_roman_theatre(c, x, base):
    """Roman Theatre of Amman: the great hillside amphitheatre —
    three tiers of curved seating carved into the jabal al-joufa slope,
    six thousand seats of pale limestone."""
    stone = rgb(224, 208, 178)
    dark = rgb(180, 166, 138)
    width = 22
    x0 = x - width // 2
    # the cavea — three curved seating tiers, stepping up in rings
    for tier in range(3):
        ty = base - tier * 3
        inset = tier * 2
        c.fill_rect(x0 + inset, ty - 1, x0 + width - inset, ty, stone)
        c.line(x0 + inset, ty - 1, x0 + width - inset, ty - 1, dark)
    # seat rows hint — horizontal lines
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 5, x0 + width - 4, base - 5, dark)
    # stage mass at the front
    c.fill_rect(x - 4, base, x + 4, base, stone)
    # central aisle
    c.line(x, base - 8, x, base, rgb(200, 188, 162))


def draw_citadel_temple(c, x, base):
    """Amman Citadel — the Temple of Hercules: the last great columns
    of the roman temple standing on the citadel hill — the towering
    architrave-bearing pair against the sky."""
    stone = rgb(230, 216, 186)
    dark = rgb(186, 172, 144)
    # citadel hill footing
    c.fill_poly([(x - 9, base), (x - 4, base - 2), (x + 4, base - 2), (x + 9, base)], rgb(170, 158, 134))
    # the great standing columns — towering pair with capitals
    for px in (x - 5, x - 2, x + 1, x + 4):
        c.fill_rect(px, base - 11, px, base - 2, stone)
        c.line(px, base - 11, px, base - 2, dark)
        c.fill_rect(px - 1, base - 12, px + 1, base - 11, stone)
    # the surviving architrave — spanning the two middle columns
    c.fill_rect(x - 3, base - 13, x + 2, base - 12, stone)
    c.line(x - 3, base - 13, x + 2, base - 13, dark)


def draw_king_abdullah_mosque(c, x, base):
    """King Abdullah I Mosque: the great blue mosaic dome — the vast
    azure cap over the octagonal prayer hall, twin minarets — amman's
    most photographed mosque."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    blue = rgb(64, 110, 176)
    dark_blue = rgb(44, 84, 144)
    width = 16
    x0 = x - width // 2
    # octagonal prayer hall — stepped drawing
    c.fill_poly([(x0, base), (x0 - 1, base - 5), (x0 + 2, base - 7), (x0 + width - 2, base - 7), (x0 + width + 1, base - 5), (x0 + width, base)], white)
    c.line(x0 - 1, base - 5, x0 + 2, base - 7, dark)
    c.line(x0 + width - 2, base - 7, x0 + width + 1, base - 5, dark)
    # the great blue mosaic dome — the azure signature
    c.fill_ellipse(x, base - 7, 4, 3, blue)
    c.line(x - 3, base - 7, x - 3, base - 9, dark_blue)
    c.line(x + 3, base - 7, x + 3, base - 9, dark_blue)
    c.line(x, base - 10, x, base - 12, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # twin minarets
    for tx in (x0 - 3, x0 + width + 1):
        c.fill_rect(tx, base - 13, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], rgb(100, 104, 112))
        c.line(tx, base - 16, tx, base - 18, GOLD)


def draw_blue_mosque(c, x, base):
    """Blue Mosque Amman — King Hussein bin Talal Mosque: the pink-stone
    mosque of the abdali quarter, four towering corner minarets around
    the leaded cascade."""
    pink = rgb(224, 196, 172)
    dark = rgb(180, 154, 132)
    lead = rgb(110, 116, 124)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, pink)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    c.fill_ellipse(x - 4, base - 6, 2, 2, lead)
    c.fill_ellipse(x + 4, base - 6, 2, 2, lead)
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, pink)
    c.fill_ellipse(x, base - 8, 3, 2, lead)
    c.line(x, base - 10, x, base - 12, GOLD)
    # four corner minaret rank
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 15, tx + 1, base, pink)
        c.fill_rect(tx - 1, base - 11, tx + 2, base - 10, dark)
        c.fill_poly([(tx - 1, base - 15), (tx, base - 18), (tx + 2, base - 15)], lead)
        c.line(tx, base - 18, tx, base - 20, GOLD)


def draw_amman_stadium(c, x, base):
    """Amman International Stadium: the low open Jordanian national bowl, pale concrete tiers beneath a thin continuous white roof ring"""
    concrete = rgb(204, 200, 188)
    seat = rgb(62, 96, 132)
    shell = rgb(232, 232, 226)
    accent = rgb(42, 112, 154)
    dark = rgb(118, 122, 126)
    width = 28
    x0 = x - width // 2
    # stepped concrete bowl and colored seat tiers
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, concrete)
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 5, seat)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 4, x0 + width - 4, base - 4, dark)
    # continuous floating roof ring
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, shell)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)
    # identity stripe in the stadium livery
    c.line(x0 + 2, base - 6, x0 + width - 2, base - 6, accent)


LANDMARKS = [
    ("roman-theatre-amman", draw_roman_theatre, 20),
    ("amman-citadel-temple", draw_citadel_temple, 56),
    ("king-abdullah-i-mosque", draw_king_abdullah_mosque, 94),
    ("blue-mosque-amman", draw_blue_mosque, 130),
    ("amman-international-stadium", draw_amman_stadium, 162),
]
