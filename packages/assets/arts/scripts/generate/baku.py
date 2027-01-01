"""Bespoke landmark portraits for Baku — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "baku"


def draw_flame_towers(c, x, base):
    """Flame Towers: the three glass flames of the caspian ridge —
    curved tongue-shaped towers flickering in a row, their blue glass
    skins running light shows by night — baku's emblem."""
    glass = rgb(96, 140, 176)
    dark = rgb(72, 108, 142)
    flame = rgb(220, 150, 60)
    # three flame tongues — staggered heights, curved tips leaning
    specs = [(-8, 14, -1), (0, 18, 0), (8, 12, 1)]
    for off, h, lean in specs:
        tx = x + off
        # flame body — tapering curved slab
        c.fill_poly([(tx - 2, base), (tx - 2, base - h // 2), (tx - 1, base - h), (tx + 1 + lean, base - h - 2), (tx + 2, base - h // 2), (tx + 2, base)], glass)
        c.line(tx - 2, base, tx - 2, base - h // 2, dark)
        c.line(tx + 2, base, tx + 2, base - h // 2, dark)
        c.line(tx - 1, base - h, tx + 1 + lean, base - h - 2, dark)
        # flame-glow accents — the night light-show hint
        c.set(tx, base - h + 1, flame)
        c.set(tx, base - h // 2, flame)


def draw_maiden_tower(c, x, base):
    """Maiden Tower — Qiz Qalasi: the ancient cylindrical tower of the
    walled city — the massive round shaft with its projecting stone
    buttress rib, crenellated crown, eight centuries on the caspian."""
    stone = rgb(216, 198, 166)
    dark = rgb(172, 156, 126)
    # the massive cylindrical shaft — broad drum
    c.fill_rect(x - 4, base - 14, x + 3, base, stone)
    c.fill_ellipse(x, base - 14, 4, 1, stone)
    c.line(x - 4, base - 14, x - 4, base, dark)
    c.line(x + 3, base - 14, x + 3, base, dark)
    # the projecting buttress rib — the tower's strange spur wall
    c.fill_rect(x + 3, base - 8, x + 5, base, stone)
    c.line(x + 5, base - 8, x + 5, base, dark)
    # coursing lines — the ancient masonry
    c.line(x - 4, base - 5, x + 3, base - 5, dark)
    c.line(x - 4, base - 9, x + 3, base - 9, dark)
    # crenellated crown
    for cx in range(x - 3, x + 4, 2):
        c.set(cx, base - 16, stone)


def draw_heydar_mosque(c, x, base):
    """Heydar Mosque: the caucasus' largest mosque — vast white marble
    mass, the great ribbed central dome soaring, twin towering
    minarets with double balconies."""
    marble = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, marble)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    c.fill_ellipse(x - 5, base - 7, 2, 2, rgb(218, 216, 210))
    c.fill_ellipse(x + 5, base - 7, 2, 2, rgb(218, 216, 210))
    # the great ribbed dome — soaring high drum
    c.fill_rect(x - 3, base - 10, x + 3, base - 7, marble)
    c.fill_ellipse(x, base - 10, 4, 3, rgb(218, 216, 210))
    for rx in range(x - 3, x + 4, 2):
        c.line(rx, base - 10, rx, base - 13, dark)
    c.line(x, base - 13, x, base - 15, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    # towering twin minarets
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 17, tx + 1, base, marble)
        c.fill_rect(tx - 1, base - 13, tx + 2, base - 12, dark)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 17), (tx, base - 20), (tx + 2, base - 17)], rgb(100, 104, 112))
        c.line(tx, base - 20, tx, base - 22, GOLD)


def draw_crystal_hall(c, x, base):
    """Baku Crystal Hall: the caspian concert crystal — faceted glass
    drum glittering in prismatic panels on the waterfront."""
    glass = rgb(130, 160, 186)
    dark = rgb(100, 128, 152)
    width = 20
    x0 = x - width // 2
    # faceted drum — angled panel silhouette
    c.fill_poly([(x0, base), (x0 + 1, base - 7), (x0 + 3, base - 9), (x0 + width - 3, base - 9), (x0 + width - 1, base - 7), (x0 + width, base)], glass)
    c.line(x0, base, x0 + 1, base - 7, dark)
    c.line(x0 + width, base, x0 + width - 1, base - 7, dark)
    c.line(x0 + 3, base - 9, x0 + width - 3, base - 9, dark)
    # prismatic facet lines — the crystal geometry
    for fx in range(x0 + 2, x0 + width - 1, 4):
        c.line(fx, base - 1, fx + 1, base - 8, dark)
    c.line(x0 + 1, base - 4, x0 + width - 1, base - 4, dark)


def draw_baku_olympic_stadium(c, x, base):
    """Baku Olympic Stadium: the flame-ringed bowl — continuous ring,
    sweeping white cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


LANDMARKS = [
    ("flame-towers", draw_flame_towers, 20),
    ("maiden-tower-baku", draw_maiden_tower, 56),
    ("heydar-mosque", draw_heydar_mosque, 94),
    ("baku-crystal-hall", draw_crystal_hall, 130),
    ("baku-olympic-stadium", draw_baku_olympic_stadium, 162),
]
