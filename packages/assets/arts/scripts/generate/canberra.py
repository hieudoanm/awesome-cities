"""Bespoke landmark portraits for Canberra — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "canberra"


def draw_parliament_house(c, x, base):
    """Parliament House, Canberra: the building buried in the hill —
    sweeping grassed ramps curling over the facade, all dominated by the
    colossal four-legged stainless flag mast."""
    white = rgb(232, 232, 228)
    green = rgb(96, 142, 88)
    dark = rgb(150, 150, 146)
    steel = rgb(190, 194, 198)
    # grassed ramparts — the buried building's green shoulders
    c.fill_poly([(x - 16, base), (x - 10, base - 4), (x + 10, base - 4), (x + 16, base)], green)
    # white facade glimpsed between the ramps
    c.fill_rect(x - 8, base - 5, x + 8, base, white)
    for wx in range(x - 6, x + 7, 3):
        c.line(wx, base - 4, wx, base - 1, dark)
    # the great flag mast — four inclined legs meeting at the peak
    apex_y = base - 26
    c.line(x - 4, base - 4, x, apex_y, steel)
    c.line(x + 4, base - 4, x, apex_y, steel)
    c.line(x - 1, base - 4, x, apex_y, steel)
    c.line(x + 1, base - 4, x, apex_y, steel)
    # cross-bracing
    c.line(x - 3, base - 12, x + 3, base - 12, steel)
    c.line(x - 2, base - 18, x + 2, base - 18, steel)
    # the flag itself — small fly at the peak
    c.line(x, apex_y, x, apex_y - 3, steel)
    c.fill_rect(x, apex_y - 3, x + 3, apex_y - 2, rgb(60, 70, 140))


def draw_war_memorial(c, x, base):
    """Australian War Memorial: the Byzantine Hall of Memory — sandstone
    cloister facade and the great copper-sheathed dome with its
    stepped drum."""
    stone = rgb(212, 196, 164)
    dark = rgb(172, 156, 126)
    copper = rgb(108, 148, 122)
    cdark = rgb(82, 118, 96)
    # long facade with the arched cloister
    c.fill_rect(x - 13, base - 6, x + 13, base, stone)
    for ax in range(x - 11, x + 12, 4):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(72, 62, 50))
    # central Hall of Memory — stepped drum + copper dome
    c.fill_rect(x - 4, base - 9, x + 4, base - 6, stone)
    c.line(x - 4, base - 9, x + 4, base - 9, dark)
    c.fill_ellipse(x, base - 9, 4, 4, copper)
    c.line(x - 3, base - 11, x + 3, base - 11, cdark)
    c.line(x, base - 13, x, base - 15, INK)
    # flanking cypress hints
    for tx in (x - 12, x + 12):
        c.fill_poly([(tx - 1, base), (tx, base - 7), (tx + 1, base)], rgb(52, 96, 62))


def draw_telstra_tower(c, x, base):
    """Telstra Tower: the concrete needle over Black Mountain — flared
    stem, the fat circular drum of the public galleries, spike antenna."""
    concrete = rgb(200, 196, 188)
    dark = rgb(160, 156, 148)
    height = 40
    top = base - height
    # stem — slight flare at the foot
    c.fill_poly([(x - 2, base), (x - 1, base - 4), (x + 1, base - 4), (x + 2, base)], concrete)
    c.fill_rect(x - 1, base - 20, x + 1, base - 4, concrete)
    # the fat drum — two decks
    c.fill_rect(x - 4, base - 26, x + 4, base - 21, concrete)
    c.line(x - 4, base - 23, x + 4, base - 23, rgb(110, 146, 168))
    c.line(x - 4, base - 21, x + 4, base - 21, dark)
    # upper stem + antenna
    c.fill_rect(x - 1, base - 30, x + 1, base - 26, concrete)
    c.line(x, base - 30, x, top, dark)
    c.set(x, top - 1, rgb(226, 96, 96))


def draw_national_carillon(c, x, base):
    """National Carillon: the brutalist concrete sail — a tall triangular
    blade rising from the lake, vertical slots for the bells."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    height = 34
    top = base - height
    # triangular blade — three tapering fins
    c.fill_poly([(x - 4, base), (x - 1, top + 6), (x + 1, top + 6), (x + 4, base)], concrete)
    c.fill_poly([(x - 1, base), (x, top), (x + 1, top), (x + 2, base)], concrete)
    # vertical bell slots
    for sy in range(base - 4, top + 8, -4):
        c.set(x - 1, sy, dark)
        c.set(x + 1, sy, dark)
    c.line(x, top, x, top - 2, INK)


def draw_national_gallery(c, x, base):
    """National Gallery of Australia: brutalist concrete — a cluster of
    angular off-form concrete boxes, sharp cantilevered corners, slit
    windows."""
    concrete = rgb(172, 172, 166)
    dark = rgb(132, 132, 126)
    # stacked angular masses
    c.fill_rect(x - 12, base - 5, x + 2, base, concrete)
    c.fill_rect(x - 8, base - 9, x + 8, base - 5, concrete)
    c.fill_rect(x - 1, base - 12, x + 10, base - 9, concrete)
    # sharp cantilever shadow lines
    c.line(x - 12, base - 5, x + 2, base - 5, dark)
    c.line(x - 8, base - 9, x + 8, base - 9, dark)
    c.line(x - 1, base - 12, x + 10, base - 12, dark)
    # slit windows
    for wx in (x - 9, x - 5, x + 1, x + 5):
        c.line(wx, base - 1, wx, base - 3, INK)


LANDMARKS = [
    ("parliament-house-canberra", draw_parliament_house, 20),
    ("australian-war-memorial", draw_war_memorial, 56),
    ("telstra-tower", draw_telstra_tower, 94),
    ("national-carillon", draw_national_carillon, 130),
    ("national-gallery-of-australia", draw_national_gallery, 162),
]
