"""Bespoke landmark portraits for Giza — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "giza"


def draw_great_pyramid(c, x, base):
    """Great Pyramid of Giza: Khufu's mountain — the vast stepped-core
    mass, courses visible in horizontal strata, apex slightly missing."""
    stone = rgb(214, 186, 138)
    dark = rgb(172, 146, 104)
    light = rgb(232, 206, 158)
    height = 22
    width = 30
    x0 = x - width // 2
    # the pyramid mass — triangle filled by course lines
    for row in range(height):
        y = base - row
        half = int(round((width / 2) * (1 - row / height)))
        if half <= 0:
            break
        color = light if row % 3 else stone
        c.fill_rect(x - half, y, x + half, y, color)
        # course joints
        if row % 2 == 0:
            for jx in range(x - half + 2, x + half, 4):
                c.set(jx, y, dark)
    # the missing apex — flat truncation
    c.fill_rect(x - 1, base - height, x + 1, base - height, dark)
    # edge shadows — the two visible faces split at the arris
    for row in range(1, height - 2, 1):
        y = base - row
        half = int(round((width / 2) * (1 - row / height)))
        if half <= 0:
            break
        c.set(x + half - 1, y, dark)


def draw_sphinx(c, x, base):
    """The Sphinx: recumbent lion body stretched forward, the human head
    rising with the nemes headdress, paws extended."""
    stone = rgb(208, 180, 134)
    dark = rgb(166, 140, 100)
    # the lion body — long horizontal mass
    c.fill_rect(x - 10, base - 4, x + 6, base, stone)
    # extended paws — forward projection
    c.fill_rect(x + 6, base - 2, x + 11, base, stone)
    c.line(x + 6, base - 1, x + 11, base - 1, dark)
    # the head rising at the front
    c.fill_rect(x + 5, base - 8, x + 8, base - 4, stone)
    # nemes headdress — the flaring sides
    c.fill_poly([(x + 4, base - 8), (x + 6, base - 11), (x + 9, base - 11), (x + 9, base - 8)], stone)
    c.line(x + 4, base - 8, x + 6, base - 11, dark)
    c.line(x + 9, base - 8, x + 9, base - 11, dark)
    # face shadow
    c.set(x + 8, base - 9, INK)
    # back haunch
    c.fill_rect(x - 11, base - 5, x - 8, base, stone)
    c.line(x - 11, base - 5, x - 8, base - 5, dark)


def draw_pyramid_khafre(c, x, base):
    """Pyramid of Khafre: slightly smaller than Khufu but keeping its
    smooth casing stones at the peak — the pale cap is the signature."""
    stone = rgb(210, 182, 134)
    dark = rgb(168, 142, 100)
    casing = rgb(238, 224, 190)
    height = 19
    width = 26
    # pyramid mass
    for row in range(height):
        y = base - row
        half = int(round((width / 2) * (1 - row / height)))
        if half <= 0:
            break
        c.fill_rect(x - half, y, x + half, y, stone)
        if row % 2 == 0:
            for jx in range(x - half + 2, x + half, 4):
                c.set(jx, y, dark)
    # the casing cap — smooth pale peak surviving at the top
    for row in range(height - 5, height):
        y = base - row
        half = int(round((width / 2) * (1 - row / height)))
        if half <= 0:
            half = 0
        c.fill_rect(x - half, y, x + half, y, casing)
    c.line(x - 3, base - height + 5, x + 3, base - height + 5, dark)


def draw_egyptian_museum_annex(c, x, base):
    """Egyptian Museum Annex: the modern sandstone exhibition hall —
    wide shallow-pyramid roofline echoing the plateau, deep entrance."""
    stone = rgb(206, 178, 130)
    dark = rgb(164, 138, 96)
    width = 22
    x0 = x - width // 2
    # hall mass
    c.fill_rect(x0, base - 7, x0 + width, base, stone)
    # shallow pyramid roofline echo
    c.fill_poly([(x0 - 1, base - 7), (x, base - 12), (x0 + width + 1, base - 7)], stone)
    c.line(x0 - 1, base - 7, x, base - 12, dark)
    c.line(x, base - 12, x0 + width + 1, base - 7, dark)
    # deep entrance
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    # clerestory slit
    c.fill_rect(x0 + 2, base - 6, x0 + width - 2, base - 5, rgb(100, 130, 152))


def draw_30_june_stadium(c, x, base):
    """30 June Stadium: the Cairo air-defense bowl — crisp white ring over dark blue seats"""
    concrete = rgb(202, 200, 192)
    seat = rgb(54, 76, 122)
    shell = rgb(236, 236, 230)
    accent = rgb(52, 96, 150)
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
    ("great-pyramid-of-giza", draw_great_pyramid, 20),
    ("sphinx-of-giza", draw_sphinx, 56),
    ("pyramid-of-khafre", draw_pyramid_khafre, 94),
    ("egyptian-museum-annex", draw_egyptian_museum_annex, 130),
    ("30-june-stadium-cairo", draw_30_june_stadium, 162),
]
