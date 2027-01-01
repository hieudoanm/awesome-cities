"""Bespoke landmark portraits for Nassau — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, rgb


CITY_ID = "nassau"


def draw_queens_staircase(c, x, base):
    """Queen's Staircase: the 66 steps carved through solid limestone —
    steep stone channel walls with the cascade stair descending between."""
    stone = rgb(214, 204, 184)
    dark = rgb(168, 158, 138)
    green = rgb(86, 132, 80)
    width = 16
    x0 = x - width // 2
    # sheer carved channel walls flanking the stair
    c.fill_rect(x0, base - 14, x0 + 3, base, stone)
    c.fill_rect(x0 + width - 3, base - 14, x0 + width, base, stone)
    c.line(x0 + 3, base - 14, x0 + 3, base, dark)
    c.line(x0 + width - 3, base - 14, x0 + width - 3, base, dark)
    # ferns and greenery spilling over the walls — the grotto feel
    for gx in range(x0, x0 + 3):
        c.set(gx, base - 15, green)
    for gx in range(x0 + width - 3, x0 + width):
        c.set(gx, base - 15, green)
    c.set(x0 + 3, base - 10, green)
    c.set(x0 + width - 4, base - 8, green)
    # the descending staircase — visible treads down the channel
    for i in range(6):
        y = base - i * 2
        c.fill_rect(x0 + 4, y, x0 + width - 4, y, stone)
        c.line(x0 + 4, y, x0 + width - 4, y, dark)

def draw_fort_fincastle(c, x, base):
    """Fort Fincastle: the paddle-wheeler-shaped fort — limestone walls cut
    like a ship's bow riding the hilltop, small guns on the deck."""
    stone = rgb(212, 202, 182)
    dark = rgb(166, 156, 136)
    width = 20
    x0 = x - width // 2
    # ship-shaped profile — prow cutting left
    c.fill_rect(x0 + 3, base - 6, x0 + width, base, stone)
    for i in range(4):
        c.line(x0 + 3 - i, base - 5 + i // 2, x0 + 3, base - 5 + i // 2, stone)
    c.fill_rect(x0 + width - 3, base - 6, x0 + width, base, dark)
    # deck line + parapet
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    for bx in range(x0 + 2, x0 + width, 4):
        c.line(bx, base - 6, bx, base - 8, stone)
    # cannon silhouettes on the deck
    for gx in range(x0 + 5, x0 + width - 3, 6):
        c.line(gx, base - 5, gx + 2, base - 6, INK)
    # small wooden water tank tower behind — the odd landmark partner
    tx = x0 + width - 6
    c.fill_rect(tx, base - 12, tx + 3, base - 8, rgb(150, 110, 72))
    c.line(tx + 1, base - 12, tx + 1, base - 13, INK)

def draw_parliament_nassau(c, x, base):
    """Parliament Square, Nassau: the pastel pink colonial government houses —
    white-columned porticos, green shutters, central pediment."""
    pink = rgb(232, 186, 178)
    white = rgb(246, 244, 238)
    dark = rgb(192, 150, 142)
    green = rgb(96, 140, 92)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, pink)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # green shuttered windows in rhythm
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 3, green)
        c.fill_rect(wx, base - 2, wx + 1, base, green)
    # central white portico + pediment
    c.fill_rect(x - 4, base - 8, x + 4, base, white)
    for cxn in range(x - 3, x + 4, 2):
        c.line(cxn, base - 6, cxn, base - 1, dark)
    for i in range(3):
        span = 4 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, white)

def draw_government_house_bs(c, x, base):
    """Government House, Nassau: the pink colonial governor's mansion —
    columned portico, shuttered sash windows, conch-pink under palms."""
    pink = rgb(236, 180, 170)
    white = rgb(246, 244, 238)
    dark = rgb(196, 144, 134)
    width = 20
    x0 = x - width // 2
    # two-storey mansion
    c.fill_rect(x0, base - 9, x0 + width, base, pink)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # sash windows — white framed
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 8, wx + 1, base - 6, white)
        c.fill_rect(wx, base - 4, wx + 1, base - 2, white)
    # columned central portico with curved front steps
    c.fill_rect(x - 3, base - 10, x + 3, base - 9, white)
    for cxn in range(x - 2, x + 3, 2):
        c.line(cxn, base - 7, cxn, base - 1, white)
    c.fill_rect(x - 2, base, x + 2, base, white)
    # hip roof
    for i in range(3):
        span = width // 2 - i * 2
        y = base - 10 - i
        c.line(x - span, y, x + span, y, rgb(148, 96, 62))

def draw_atlantis_towers(c, x, base):
    """Atlantis Royal Towers: the rose-pink resort towers joined by the
    high bridge suite arch — Paradise Island's fantasy silhouette."""
    pink = rgb(224, 164, 152)
    dark = rgb(184, 128, 116)
    glass = rgb(120, 150, 170)
    height = 18
    # twin towers — separated by a clear gap so the bridge arch reads
    for tx in (x - 8, x + 4):
        top = base - height
        c.fill_rect(tx, top, tx + 4, base, pink)
        c.line(tx + 3, top, tx + 3, base, dark)
        # balcony rhythm
        for wy in range(top + 2, base, 3):
            c.line(tx, wy, tx + 3, wy, dark)
    # the bridge suite — high span joining the towers, arch beneath
    c.fill_rect(x - 6, base - height + 3, x + 6, base - height + 5, pink)
    c.line(x - 6, base - height + 5, x + 6, base - height + 5, dark)
    # glazed band in the bridge
    c.line(x - 5, base - height + 4, x + 5, base - height + 4, glass)

LANDMARKS = [
    ("queen-s-staircase", draw_queens_staircase, 20),
    ("fort-fincastle", draw_fort_fincastle, 56),
    ("parliament-square-nassau", draw_parliament_nassau, 92),
    ("government-house-nassau", draw_government_house_bs, 128),
    ("atlantis-royal-towers", draw_atlantis_towers, 160),
]
