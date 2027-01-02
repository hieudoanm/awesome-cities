"""Bespoke landmark portraits for Ankara — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "ankara"


def draw_anitkabir(c, x, base):
    """Anitkabir: ataturk's mausoleum — the monumental travertine hall,
    the great colonnade of square piers, severe and symmetrical on its
    hill, approached by the road of lions."""
    travertine = rgb(224, 210, 184)
    dark = rgb(180, 166, 142)
    width = 22
    x0 = x - width // 2
    # stepped platform terraces
    c.fill_rect(x0 - 1, base - 1, x0 + width + 1, base, travertine)
    c.fill_rect(x0, base - 2, x0 + width, base - 1, travertine)
    # the monumental hall — severe flat mass
    c.fill_rect(x0 + 2, base - 8, x0 + width - 2, base - 2, travertine)
    # the great colonnade — square piers across the front
    for px in range(x0 + 3, x0 + width - 2, 2):
        c.line(px, base - 7, px, base - 2, dark)
    # heavy flat roof slab — the signature horizontal
    c.fill_rect(x0 + 1, base - 9, x0 + width - 1, base - 8, travertine)
    c.line(x0 + 1, base - 9, x0 + width - 1, base - 9, dark)
    # deep entrance void
    c.fill_rect(x - 1, base - 5, x + 1, base - 2, INK)


def draw_ankara_castle(c, x, base):
    """Ankara Castle: the hilltop citadel — ancient stone ramparts,
    square towers, climbing the rock above the old town."""
    stone = rgb(188, 164, 132)
    dark = rgb(152, 130, 102)
    # the rock hill — sloping base
    c.fill_poly([(x - 10, base), (x - 5, base - 4), (x + 4, base - 4), (x + 9, base)], rgb(148, 136, 118))
    # ramparts climbing the crest
    c.fill_rect(x - 7, base - 7, x + 6, base - 4, stone)
    c.line(x - 7, base - 7, x + 6, base - 7, dark)
    # crenellation
    for cx in range(x - 6, x + 6, 2):
        c.set(cx, base - 8, stone)
    # square towers — the castle's keep pair
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 10, tx + 2, base - 4, stone)
        c.line(tx, base - 10, tx, base - 4, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 11, stone)
    # small flag
    c.line(x + 6, base - 11, x + 6, base - 13, rgb(110, 110, 110))
    c.fill_rect(x + 6, base - 13, x + 8, base - 12, rgb(200, 60, 50))


def draw_kocatepe(c, x, base):
    """Kocatepe Mosque: the neo-ottoman giant — the great central dome
    ringed by cascading half-domes, four soaring pencil minarets,
    the largest mosque in ankara."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    lead = rgb(110, 116, 124)
    c.fill_rect(x - 9, base - 6, x + 9, base, white)
    c.line(x - 9, base - 6, x + 9, base - 6, dark)
    # cascading half-domes then the great central dome
    c.fill_ellipse(x - 5, base - 6, 2, 2, lead)
    c.fill_ellipse(x + 5, base - 6, 2, 2, lead)
    c.fill_rect(x - 3, base - 8, x + 3, base - 6, white)
    c.fill_ellipse(x, base - 8, 4, 3, lead)
    c.line(x, base - 11, x, base - 13, GOLD)
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    # four soaring minarets
    for tx in (x - 11, x - 10, x + 10, x + 11):
        c.fill_rect(tx, base - 16, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 12, tx + 2, base - 11, dark)
        c.fill_poly([(tx - 1, base - 16), (tx, base - 19), (tx + 2, base - 16)], lead)
        c.line(tx, base - 19, tx, base - 21, GOLD)


def draw_ankara_opera(c, x, base):
    """Ankara Opera House: the state opera — modernist white mass,
    curved fly-tower block, glass foyer."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    glass = rgb(110, 146, 170)
    width = 18
    x0 = x - width // 2
    # glass foyer — the transparent front
    c.fill_rect(x0, base - 5, x0 + 8, base, glass)
    c.line(x0, base - 5, x0 + 8, base - 5, dark)
    for wx in range(x0 + 1, x0 + 8, 2):
        c.line(wx, base - 1, wx, base - 4, dark)
    # fly tower — the tall blank stage block
    c.fill_rect(x0 + 8, base - 10, x0 + width, base, white)
    c.line(x0 + 8, base - 10, x0 + 8, base, dark)
    c.line(x0 + width, base - 10, x0 + width, base, dark)
    c.fill_rect(x0 + 7, base - 11, x0 + width + 1, base - 10, white)
    c.line(x0 + 7, base - 11, x0 + width + 1, base - 11, dark)


def draw_ankara_stadium(c, x, base):
    """Ankara 19 Mayis Stadium: the old national athletics bowl — open concrete terraces and four tall floodlight masts"""
    concrete = rgb(190, 184, 170)
    seat = rgb(126, 70, 58)
    shell = rgb(232, 230, 218)
    accent = rgb(190, 52, 48)
    dark = rgb(118, 122, 126)
    width = 27
    x0 = x - width // 2
    # stepped concrete bowl and colored seat tiers
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, concrete)
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 5, seat)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 4, x0 + width - 4, base - 4, dark)
    # open bowl with tall corner floodlight pylons
    for fx in (x0 - 1, x0 + width + 1):
        c.line(fx, base, fx, base - 12, dark)
        c.fill_rect(fx - 1, base - 14, fx + 1, base - 12, shell)
        c.line(fx - 1, base - 13, fx + 1, base - 13, accent)
    # identity stripe in the stadium livery
    c.line(x0 + 2, base - 6, x0 + width - 2, base - 6, accent)


LANDMARKS = [
    ("anitkabir-mausoleum", draw_anitkabir, 20),
    ("ankara-castle", draw_ankara_castle, 56),
    ("kocatepe-mosque", draw_kocatepe, 94),
    ("ankara-opera-house", draw_ankara_opera, 130),
    ("ankara-19-mayis-stadium", draw_ankara_stadium, 162),
]
