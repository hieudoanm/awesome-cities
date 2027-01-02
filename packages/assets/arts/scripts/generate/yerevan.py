"""Bespoke landmark portraits for Yerevan — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "yerevan"


def draw_mother_armenia(c, x, base):
    """Mother Armenia: the colossal copper statue in victory park —
    the stern robed mother gripping her sword hilt-down before her
    shield, atop the great basalt pedestal-museum."""
    copper = rgb(168, 118, 82)
    dark = rgb(134, 90, 60)
    basalt = rgb(118, 112, 110)
    # the great basalt pedestal-museum — broad tapering mass
    c.fill_poly([(x - 5, base), (x - 3, base - 7), (x + 3, base - 7), (x + 5, base)], basalt)
    c.line(x - 4, base - 2, x + 4, base - 2, rgb(96, 90, 88))
    # the robed figure — columnar mass rising from the pedestal
    c.fill_poly([(x - 2, base - 7), (x - 1, base - 15), (x + 1, base - 15), (x + 2, base - 7)], copper)
    # head + stern crown
    c.fill_circle(x, base - 16, 1, copper)
    c.line(x - 1, base - 17, x + 1, base - 17, dark)
    # the sword — gripped hilt-down before the body
    c.line(x, base - 9, x, base - 13, dark)
    # shield arm — the held round shield edge
    c.set(x + 2, base - 10, copper)
    c.set(x + 2, base - 9, copper)


def draw_cascade(c, x, base):
    """The Cascade: the great limestone stairway of yerevan — five
    hundred seventy-two steps climbing in monumental terraces, fountains
    and gardens, ararat theoretically beyond."""
    lime = rgb(232, 220, 196)
    dark = rgb(186, 176, 154)
    water = rgb(130, 180, 210)
    width = 20
    x0 = x - width // 2
    # the monumental terraces — five rising steps
    for tier in range(5):
        ty = base - tier * 3
        inset = tier * 2
        c.fill_rect(x0 + inset, ty - 1, x0 + width - inset, ty, lime)
        c.line(x0 + inset, ty - 1, x0 + width - inset, ty - 1, dark)
    # fountain streams at the terrace noses
    for tier in range(1, 4):
        ty = base - tier * 3
        fx = x0 + width - tier * 2 - 2
        c.set(fx, ty - 1, water)
        c.set(fx, ty, water)


def draw_blue_mosque_yerevan(c, x, base):
    """Blue Mosque of Yerevan — Goy Jami: the persian mosque of the
    khanate era — turquoise-tiled dome, the single tiled minaret,
    the vaulted iwan portal."""
    cream = rgb(238, 232, 218)
    dark = rgb(192, 186, 172)
    teal = rgb(84, 140, 160)
    dark_teal = rgb(60, 110, 128)
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # the tiled iwan portal — tall arched recess
    c.fill_rect(x - 1, base - 8, x + 1, base, teal)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.line(x - 1, base - 8, x + 1, base - 8, dark_teal)
    # the turquoise dome
    c.fill_rect(x - 4, base - 7, x - 2, base - 5, cream)
    c.fill_ellipse(x - 3, base - 7, 2, 2, teal)
    c.line(x - 3, base - 9, x - 3, base - 11, GOLD)
    # the single tiled minaret — banded turquoise shaft
    tx = x + width // 2 + 3
    c.fill_rect(tx, base - 12, tx + 1, base, teal)
    c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark_teal)
    c.line(tx, base - 6, tx + 1, base - 6, dark_teal)
    c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], rgb(100, 104, 112))


def draw_yerevan_opera(c, x, base):
    """Yerevan Opera Theatre: tamanian's masterpiece — the twin-drum
    rotunda of armenian tuff, curved masses wrapping the twin halls."""
    tuff = rgb(206, 168, 142)
    dark = rgb(166, 130, 106)
    width = 18
    x0 = x - width // 2
    # the twin drums — two curved masses joined at the waist
    c.fill_rect(x0, base - 6, x0 + width // 2 + 1, base, tuff)
    c.fill_rect(x0 + width // 2, base - 5, x0 + width, base, tuff)
    # curved crowns — the rotunda caps
    c.fill_ellipse(x0 + width // 4 + 1, base - 6, 4, 2, tuff)
    c.fill_ellipse(x0 + width - width // 4, base - 5, 3, 2, tuff)
    c.line(x0, base - 6, x0 + width // 2 + 1, base - 6, dark)
    # arched colonnade base
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)


def draw_vazgen_stadium(c, x, base):
    """Vazgen Sargsyan Republican Stadium: Yerevan's hillside bowl —
    curved concrete shell carved into the slope, Armenian tricolour seats."""
    concrete = rgb(204, 198, 186)
    dark = rgb(148, 142, 132)
    width = 27
    x0 = x - width // 2
    # hillside shoulder behind the bowl
    c.fill_poly([(x0 - 1, base), (x - 5, base - 7), (x + 4, base - 5), (x0 + width + 1, base)], rgb(126, 122, 104))
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    # red-blue-orange seating bands inside the open ring
    c.line(x0 + 4, base - 4, x0 + width - 4, base - 4, rgb(188, 48, 48))
    c.line(x0 + 4, base - 3, x0 + width - 4, base - 3, rgb(50, 92, 160))
    c.line(x0 + 4, base - 2, x0 + width - 4, base - 2, rgb(218, 132, 44))
    # curved shell roof only on the high side
    c.fill_poly([(x - 10, base - 7), (x - 3, base - 10), (x + 8, base - 9), (x + 10, base - 7)], rgb(226, 224, 216))
    c.line(x - 10, base - 7, x + 10, base - 7, dark)


LANDMARKS = [
    ("mother-armenia-statue", draw_mother_armenia, 20),
    ("cascade-steps-yerevan", draw_cascade, 56),
    ("blue-mosque-yerevan", draw_blue_mosque_yerevan, 94),
    ("yerevan-opera-theatre", draw_yerevan_opera, 130),
    ("vazgen-sargsyan-stadium", draw_vazgen_stadium, 162),
]
