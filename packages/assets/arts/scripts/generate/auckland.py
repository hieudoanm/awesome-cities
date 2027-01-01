"""Bespoke landmark portraits for Auckland — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "auckland"


def draw_sky_tower(c, x, base):
    """Sky Tower Auckland: the southern hemisphere's tallest needle —
    flared concrete base, slim shaft, the multi-level crow's nest pod
    with its lattice antenna mast."""
    concrete = rgb(206, 202, 194)
    dark = rgb(166, 162, 154)
    glass = rgb(120, 156, 178)
    height = 46
    top = base - height
    # flared base skirt
    c.fill_poly([(x - 4, base), (x - 1, base - 8), (x + 1, base - 8), (x + 4, base)], concrete)
    # slim shaft
    c.fill_rect(x - 1, base - 24, x + 1, base - 8, concrete)
    c.line(x - 1, base - 24, x - 1, base - 8, dark)
    # crow's nest — the bulging multi-level pod
    c.fill_rect(x - 4, base - 29, x + 4, base - 25, concrete)
    c.fill_rect(x - 4, base - 28, x + 4, base - 27, glass)
    c.line(x - 4, base - 25, x + 4, base - 25, dark)
    c.fill_rect(x - 3, base - 32, x + 3, base - 29, concrete)
    c.line(x - 3, base - 30, x + 3, base - 30, glass)
    # upper shaft + lattice antenna
    c.fill_rect(x - 1, base - 36, x + 1, base - 32, concrete)
    c.line(x, base - 36, x, top, dark)
    c.line(x - 1, base - 39, x + 1, base - 39, dark)
    c.line(x - 1, base - 42, x + 1, base - 42, dark)
    c.set(x, top - 1, rgb(226, 96, 96))


def draw_harbour_bridge(c, x, base):
    """Auckland Harbour Bridge: the box-girder arch — a single steel arch
    springing under the deck, with the clip-on lane widenings."""
    steel = rgb(146, 152, 160)
    dark = rgb(110, 116, 124)
    # deck
    c.fill_rect(x - 18, base - 4, x + 18, base - 2, rgb(80, 84, 92))
    c.line(x - 18, base - 4, x + 18, base - 4, dark)
    # the main arch rib — connected swoop rising from the water to mid-deck
    px, py = x - 16, base
    for t10 in range(1, 25):
        t = t10 / 24.0
        ax = x - 16 + int(round(t * 32))
        ay = int(round(base - (6 * (1 - (2 * t - 1) ** 2))))
        c.line(px, py, ax, ay, steel)
        px, py = ax, ay
    # vertical hangers from arch to deck
    for hx in range(x - 12, x + 13, 4):
        depth = 3 if abs(hx - x) < 6 else 2
        c.line(hx, base - 4 - depth, hx, base - 4, steel)
    # clip-on boxes hint — doubled lines below the deck edge
    c.line(x - 16, base - 1, x + 16, base - 1, steel)


def draw_auckland_museum(c, x, base):
    """Auckland War Memorial Museum: the neoclassical temple on the Domain
    hill — full-width Doric colonnade, deep entablature, wide stepped
    approach."""
    stone = rgb(226, 220, 204)
    dark = rgb(186, 180, 164)
    width = 30
    x0 = x - width // 2
    # stepped approach terraces
    c.fill_rect(x0 - 2, base - 1, x0 + width + 2, base, stone)
    c.fill_rect(x0 - 1, base - 2, x0 + width + 1, base - 1, stone)
    # full-width colonnade
    c.fill_rect(x0, base - 9, x0 + width, base - 2, stone)
    for cx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(cx, base - 8, cx + 1, base - 3, rgb(70, 64, 56))
    # deep entablature + low attic
    c.fill_rect(x0 - 1, base - 11, x0 + width + 1, base - 9, stone)
    c.fill_rect(x0 + 2, base - 13, x0 + width - 2, base - 11, stone)
    c.line(x0 - 1, base - 11, x0 + width + 1, base - 11, dark)


def draw_eden_park(c, x, base):
    """Eden Park: the redeveloped bowl — sharp modern grandstand shells
    with their cantilevered roof wings, open corners."""
    white = rgb(226, 228, 230)
    dark = rgb(182, 186, 192)
    steel = rgb(148, 152, 158)
    width = 30
    x0 = x - width // 2
    # bowl tiers
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, white)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(88, 94, 104))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # sweeping cantilever roof wings on both flanks
    c.fill_poly([(x0, base - 7), (x0 + 8, base - 10), (x0 + width - 8, base - 10), (x0 + width, base - 7), (x0 + width - 4, base - 7), (x0 + 4, base - 7)], white)
    c.line(x0, base - 7, x0 + 8, base - 10, dark)
    c.line(x0 + width, base - 7, x0 + width - 8, base - 10, dark)


def draw_holy_trinity_auckland(c, x, base):
    """Holy Trinity Cathedral, Auckland: the wooden nave — soaring
    timber-vaulted interior expressed as a long gabled hall, with the
    stained-glass rose end and detached bell tower."""
    timber = rgb(172, 130, 88)
    dark = rgb(134, 96, 62)
    slate = rgb(96, 100, 108)
    # long timber nave — the gabled hall
    c.fill_rect(x - 11, base - 8, x + 5, base, timber)
    c.fill_poly([(x - 11, base - 8), (x - 3, base - 15), (x + 5, base - 8)], slate)
    c.line(x - 11, base - 8, x - 3, base - 15, dark)
    # rose window at the west end
    c.fill_circle(x - 7, base - 5, 2, rgb(110, 140, 180))
    c.line(x - 8, base - 5, x - 6, base - 5, INK)
    c.line(x - 7, base - 6, x - 7, base - 4, INK)
    # vertical timber ribs
    for wx in range(x - 9, x + 5, 3):
        c.line(wx, base - 7, wx, base - 1, dark)
    # detached bell tower
    c.fill_rect(x + 8, base - 13, x + 11, base, timber)
    c.fill_poly([(x + 7, base - 13), (x + 9, base - 19), (x + 12, base - 13)], slate)
    c.line(x + 9, base - 19, x + 9, base - 21, INK)


LANDMARKS = [
    ("sky-tower", draw_sky_tower, 20),
    ("auckland-harbour-bridge", draw_harbour_bridge, 56),
    ("auckland-war-memorial-museum", draw_auckland_museum, 94),
    ("eden-park", draw_eden_park, 130),
    ("holy-trinity-cathedral-auckland", draw_holy_trinity_auckland, 162),
]
