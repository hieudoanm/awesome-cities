"""Bespoke landmark portraits for Gujranwala — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "gujranwala"


def draw_st_marys(c, x, base):
    """St Mary's Catholic Church Gujranwala: the brick parish church —
    pointed gothic windows, small spired tower, cross."""
    brick = rgb(186, 112, 70)
    dark = rgb(148, 84, 50)
    c.fill_rect(x - 5, base - 5, x + 2, base, brick)
    c.line(x - 5, base - 5, x + 2, base - 5, dark)
    c.fill_poly([(x - 5, base - 5), (x - 2, base - 8), (x + 2, base - 5)], rgb(150, 92, 62))
    for wx in (x - 3, x):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
        c.set(wx, base - 4, INK)
    tx = x + 3
    c.fill_rect(tx, base - 10, tx + 2, base, brick)
    c.line(tx, base - 10, tx, base, dark)
    c.fill_rect(tx - 1, base - 8, tx + 3, base - 7, dark)
    c.fill_poly([(tx - 1, base - 10), (tx + 1, base - 13), (tx + 3, base - 10)], rgb(100, 104, 112))
    c.line(tx + 1, base - 13, tx + 1, base - 15, GOLD)


def draw_ranjit_haveli(c, x, base):
    """Haveli of Maharaja Ranjit Singh: the birthplace mansion of the
    lion of the punjab — carved wooden balconies, brick arches,
    the sikh empire's cradle."""
    brick = rgb(190, 124, 78)
    dark = rgb(152, 92, 56)
    wood = rgb(140, 96, 60)
    width = 14
    x0 = x - width // 2
    # two-storey haveli mass
    c.fill_rect(x0, base - 8, x0 + width, base, brick)
    c.line(x0, base - 8, x0 + width, base - 8, dark)
    # carved wooden balcony — the projecting jharoka band
    c.fill_rect(x0 + 2, base - 6, x0 + width - 2, base - 5, wood)
    for wx in range(x0 + 3, x0 + width - 2, 2):
        c.line(wx, base - 6, wx, base - 5, dark)
    # arched windows both floors
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # small rooftop chhatri
    c.fill_rect(x - 1, base - 9, x + 1, base - 8, brick)
    c.fill_ellipse(x, base - 9, 1, 1, rgb(168, 88, 70))


def draw_gujranwala_stadium(c, x, base):
    """Gujranwala Stadium: compact Punjab cricket ground — green oval, low
    concrete terraces and a small red-brick pavilion."""
    concrete = rgb(170, 166, 148)
    brick = rgb(164, 82, 52)
    green = rgb(58, 132, 72)
    dark = rgb(78, 84, 80)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 4, dark)
    c.fill_ellipse(x, base - 4, 8, 3, green)
    c.fill_rect(x - 8, base - 4, x + 8, base - 2, green)
    # unmistakable little brick pavilion behind the bowler's arm
    c.fill_rect(x - 5, base - 11, x + 5, base - 6, brick)
    c.fill_poly([(x - 6, base - 11), (x, base - 14), (x + 6, base - 11)], brick)
    c.fill_rect(x - 1, base - 9, x + 1, base - 7, INK)

def draw_central_mosque(c, x, base):
    """Gujranwala Central Mosque: the congregational mosque — domed
    prayer hall, twin pencil minarets."""
    cream = rgb(238, 232, 216)
    dark = rgb(192, 186, 172)
    lead = rgb(110, 116, 124)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    c.fill_rect(x - 2, base - 7, x + 2, base - 5, cream)
    c.fill_ellipse(x, base - 7, 3, 2, lead)
    c.line(x, base - 9, x, base - 11, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 12, tx + 1, base, cream)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], lead)


def draw_gujranwala_clock(c, x, base):
    """Gujranwala Clock Tower: the brick ghanta ghar — staged shaft,
    clock face, small dome cap."""
    brick = rgb(180, 100, 62)
    dark = rgb(142, 76, 44)
    cream = rgb(232, 222, 200)
    c.fill_rect(x - 2, base - 4, x + 2, base, brick)
    c.fill_rect(x - 1, base - 10, x + 1, base - 4, brick)
    c.line(x - 2, base - 4, x - 2, base, dark)
    c.line(x - 1, base - 10, x - 1, base - 4, dark)
    c.line(x + 1, base - 10, x + 1, base - 4, dark)
    c.line(x - 1, base - 6, x + 1, base - 6, cream)
    c.fill_circle(x, base - 9, 1, INK)
    c.set(x, base - 9, cream)
    c.fill_rect(x - 1, base - 11, x + 1, base - 10, brick)
    c.fill_ellipse(x, base - 11, 1, 1, rgb(100, 104, 112))
    c.line(x, base - 12, x, base - 14, GOLD)


LANDMARKS = [
    ("st-mary-s-catholic-church-gujranwala", draw_st_marys, 20),
    ("haveli-of-maharaja-ranjit-singh", draw_ranjit_haveli, 56),
    ("gujranwala-stadium", draw_gujranwala_stadium, 94),
    ("gujranwala-central-mosque", draw_central_mosque, 130),
    ("gujranwala-clock-tower", draw_gujranwala_clock, 162),
]
