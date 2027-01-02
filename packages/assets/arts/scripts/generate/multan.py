"""Bespoke landmark portraits for Multan — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "multan"


def draw_bahauddin_shrine(c, x, base):
    """Shrine of Bahauddin Zakariya: the sufi saint's tomb — the square
    brick mass rising into the octagonal drum, tiled in multani blue,
    the small white dome — prototype of multan's sacred geometry."""
    brick = rgb(186, 120, 74)
    dark = rgb(148, 90, 52)
    blue = rgb(84, 130, 172)
    white = rgb(240, 238, 232)
    # square base mass
    c.fill_rect(x - 5, base - 6, x + 5, base, brick)
    c.line(x - 5, base - 6, x + 5, base - 6, dark)
    # multani blue tile band — the famous glazed frieze
    c.line(x - 5, base - 3, x + 5, base - 3, blue)
    c.line(x - 5, base - 5, x + 5, base - 5, blue)
    # octagonal drum — stepped taper
    c.fill_poly([(x - 4, base - 6), (x - 3, base - 9), (x + 3, base - 9), (x + 4, base - 6)], brick)
    c.line(x - 3, base - 9, x + 3, base - 9, dark)
    # the small white dome
    c.fill_ellipse(x, base - 9, 2, 2, white)
    c.line(x, base - 11, x, base - 13, GOLD)
    # arched entry
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_multan_fort(c, x, base):
    """Multan Fort ruins: the ancient citadel mound — broken ramparts
    on the great oval earthwork, ruined drum towers, the fort the
    city outgrew but never forgot."""
    earth = rgb(196, 164, 122)
    dark = rgb(158, 128, 92)
    brick = rgb(180, 112, 68)
    # the great citadel mound
    c.fill_poly([(x - 10, base), (x - 5, base - 4), (x + 4, base - 4), (x + 9, base)], earth)
    c.line(x - 8, base - 1, x + 8, base - 1, dark)
    # broken ramparts — ruined wall segments on the crest
    c.fill_rect(x - 6, base - 6, x - 2, base - 4, brick)
    c.fill_rect(x + 1, base - 6, x + 4, base - 4, brick)
    c.set(x - 1, base - 5, brick)
    # ruined drum tower — broken off mid-height
    c.fill_rect(x + 5, base - 8, x + 7, base - 4, brick)
    c.line(x + 5, base - 8, x + 5, base - 4, dark)
    c.set(x + 6, base - 9, brick)


def draw_ghanta_ghar(c, x, base):
    """Ghanta Ghar Multan: the clock tower — the red-brick raj tower
    of the cantonment, arched openings, the four-dial clock stage."""
    brick = rgb(180, 100, 62)
    dark = rgb(142, 76, 44)
    cream = rgb(232, 222, 200)
    # staged square shaft
    c.fill_rect(x - 2, base - 4, x + 2, base, brick)
    c.fill_rect(x - 2, base - 10, x + 1, base - 4, brick)
    c.line(x - 2, base - 10, x - 2, base, dark)
    c.line(x + 1, base - 10, x + 1, base - 4, dark)
    # arched belfry openings
    c.fill_rect(x - 1, base - 12, x + 1, base - 10, brick)
    c.line(x, base - 11, x, base - 10, INK)
    # cream banding
    c.line(x - 2, base - 6, x + 1, base - 6, cream)
    # clock face
    c.fill_circle(x, base - 13, 1, INK)
    c.set(x, base - 13, cream)
    # pyramid cap
    c.fill_poly([(x - 2, base - 14), (x, base - 17), (x + 2, base - 14)], rgb(100, 104, 112))


def draw_shah_rukn(c, x, base):
    """Shah Rukn-e-Alam Tomb: the colossal sufi octagon — the vast
    brick octagon ringed by turrets, tapering walls inward-sloping,
    the second-largest tomb in the world after the royal necropolises,
    multan's unmissable silhouette."""
    brick = rgb(190, 122, 74)
    dark = rgb(152, 92, 52)
    blue = rgb(84, 130, 172)
    white = rgb(240, 238, 232)
    # the vast octagon — massive stepped mass
    c.fill_poly([(x - 6, base), (x - 7, base - 5), (x - 5, base - 11), (x + 5, base - 11), (x + 7, base - 5), (x + 6, base)], brick)
    c.line(x - 7, base - 5, x - 5, base - 11, dark)
    c.line(x + 5, base - 11, x + 7, base - 5, dark)
    # multani blue tile banding — the glazed friezes
    c.line(x - 6, base - 3, x + 6, base - 3, blue)
    c.line(x - 6, base - 7, x + 6, base - 7, blue)
    # corner turrets — the eight slender angle towers
    for tx in (x - 7, x + 6):
        c.fill_rect(tx, base - 13, tx + 1, base - 5, brick)
        c.line(tx, base - 13, tx, base - 5, dark)
        c.fill_ellipse(tx, base - 13, 1, 1, white)
    # the great white dome crowning the octagon
    c.fill_rect(x - 2, base - 13, x + 2, base - 11, brick)
    c.fill_ellipse(x, base - 13, 3, 2, white)
    c.line(x, base - 15, x, base - 17, GOLD)
    # blind arches on the faces
    for wx in range(x - 4, x + 5, 4):
        c.fill_rect(wx, base - 5, wx, base - 3, INK)


def draw_multan_cricket(c, x, base):
    """Multan Cricket Stadium: the southern punjab oval — low ring of stands
    around the green outfield, tall slim floodlight pylons in a row, curved
    pavilion roof."""
    green = rgb(84, 140, 88)
    concrete = rgb(206, 202, 194)
    dark = rgb(160, 156, 150)
    width = 26
    x0 = x - width // 2
    # green outfield apron — cricket ground first
    c.fill_rect(x0 + 1, base - 1, x0 + width - 1, base, green)
    # low ring of stands
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base - 1, concrete)
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    # curved pavilion roof on one flank
    c.fill_ellipse(x - 4, base - 6, 6, 1, concrete)
    c.line(x0 + 4, base - 6, x0 + 12, base - 6, dark)
    # tall slim floodlight pylons — cricket's row of light masts
    for px in range(x0 + 3, x0 + width - 1, 7):
        c.line(px, base - 4, px, base - 12, dark)
        c.fill_rect(px - 1, base - 13, px + 1, base - 12, INK)

LANDMARKS = [
    ("shrine-of-bahauddin-zakariya", draw_bahauddin_shrine, 20),
    ("multan-fort-ruins", draw_multan_fort, 56),
    ("ghanta-ghar-multan", draw_ghanta_ghar, 94),
    ("shah-rukn-e-alam-tomb", draw_shah_rukn, 130),
    ("multan-cricket-stadium", draw_multan_cricket, 162),
]
