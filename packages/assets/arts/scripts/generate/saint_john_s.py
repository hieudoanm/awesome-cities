"""Bespoke landmark portraits for Saint John S — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GLASS_DARK, rgb, paint_dome


CITY_ID = "saint-john-s"


def draw_st_johns_cathedral_ag(c, x, base):
    """St. John's Cathedral: the white baroque twin towers on the hill —
    dark stone faces with white plaster trim, twin pyramid caps."""
    white = rgb(242, 240, 234)
    dark = rgb(120, 112, 102)
    stone = rgb(150, 142, 130)
    width = 22
    x0 = x - width // 2
    # white nave mass
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, white)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, rgb(204, 202, 196))
    # central gable
    for i in range(3):
        span = 4 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, white)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    # twin towers — dark stone lower stages, white belfries
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 9, tx + 5, base, stone)
        c.line(tx + 4, base - 9, tx + 4, base, dark)
        # white belfry stage with dark arched openings
        c.fill_rect(tx, base - 14, tx + 5, base - 9, white)
        c.fill_rect(tx + 1, base - 13, tx + 3, base - 10, INK)
        c.line(tx + 2, base - 13, tx + 2, base - 10, white)
        # pyramid cap
        for i in range(3):
            span = max(0, 1 - i // 2)
            y = base - 15 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, rgb(96, 106, 116))
        c.line(tx + 2, base - 18, tx + 2, base - 19, INK)

def draw_museum_antigua(c, x, base):
    """Museum of Antigua and Barbuda: the old courthouse — white colonial
    block with columned portico, pediment, external stone stair."""
    white = rgb(238, 236, 230)
    dark = rgb(198, 196, 190)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # ground floor arches
    for ax in range(x0 + 2, x0 + width - 2, 5):
        c.fill_rect(ax, base - 3, ax + 2, base, INK)
        c.set(ax + 1, base - 3, white)
    # upper windows
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.line(wx, base - 6, wx, base - 4, INK)
    # central pediment
    for i in range(3):
        span = width // 2 - i * 2
        y = base - 9 - i
        c.line(x - span, y, x + span, y, white)
    # clock hint in gable
    c.set(x, base - 10, INK)

def draw_government_house_ag(c, x, base):
    """Government House, Antigua: the white georgian mansion in its gardens —
    two-storey sash windows, central portico, hipped roof."""
    white = rgb(240, 238, 232)
    dark = rgb(200, 198, 192)
    roof = rgb(140, 98, 68)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # sash windows two tiers
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.line(wx, base - 7, wx, base - 5, INK)
        c.line(wx, base - 3, wx, base - 1, INK)
    # central portico with columns
    c.fill_rect(x - 3, base - 9, x + 3, base - 8, white)
    for cxn in range(x - 2, x + 3, 2):
        c.line(cxn, base - 6, cxn, base, dark)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    # hipped roof
    for i in range(3):
        span = width // 2 + 1 - i * 3
        y = base - 9 - i
        c.line(x - span, y, x + span, y, roof)

def draw_fort_james_ag(c, x, base):
    """Fort James: the harbour-mouth fort — low stone rampart ring with
    cannon embrasures guarding the turquoise channel."""
    stone = rgb(196, 182, 156)
    dark = rgb(152, 138, 114)
    width = 24
    x0 = x - width // 2
    # low rampart — squat thick walls
    c.fill_rect(x0, base - 4, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 4, x0 + width, base, dark)
    # crenellated gun line
    for bx in range(x0, x0 + width + 1, 3):
        c.line(bx, base - 4, bx, base - 6, stone)
    # cannon silhouettes peering over the parapet
    for gx in range(x0 + 2, x0 + width - 2, 6):
        c.line(gx, base - 4, gx + 2, base - 5, INK)
    # small powder magazine — arched stone hut inside
    c.fill_rect(x - 2, base - 7, x + 2, base - 4, stone)
    paint_dome(c, x, base - 7, 2, dark, dark)

def draw_cathedral_holy_family_ag(c, x, base):
    """Cathedral of the Holy Family: the modern octagonal catholic cathedral —
    angular fan-folded concrete crown rising over the glassed drum."""
    concrete = rgb(212, 206, 196)
    dark = rgb(166, 160, 150)
    width = 18
    x0 = x - width // 2
    # drum base with window band
    c.fill_rect(x0, base - 4, x0 + width, base, concrete)
    c.line(x0 + 1, base - 2, x0 + width - 1, base - 2, GLASS_DARK)
    # fan-folded angular crown — radiating concrete fins
    for fx in range(x0 + 1, x0 + width, 3):
        rise = abs(fx - x) // 2
        c.line(
            fx,
            base - 5 - (width // 2 - abs(fx - x)) // 3,
            fx,
            base - 4 - rise,
            concrete,
        )
    for i in range(5):
        span = width // 2 - i
        y = base - 5 - i
        c.line(x - span, y, x + span, y, concrete)
        c.set(x - span, y, dark)
    # lantern spire
    c.line(x, base - 10, x, base - 12, INK)

LANDMARKS = [
    ("st-john-s-cathedral-antigua", draw_st_johns_cathedral_ag, 20),
    ("museum-of-antigua-and-barbuda", draw_museum_antigua, 56),
    ("government-house-antigua", draw_government_house_ag, 92),
    ("fort-james-antigua", draw_fort_james_ag, 128),
    ("cathedral-of-the-holy-family", draw_cathedral_holy_family_ag, 160),
]
