"""Bespoke landmark portraits for Montreal — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade


CITY_ID = "montreal"


def draw_notre_dame_basilica(c, x, base):
    """Notre-Dame Basilica: Gothic Revival facade with two broad square
    towers, crenellated tops, central gable, rose window and pointed portals."""
    stone = rgb(176, 164, 142)
    dark = shade(stone, 0.62)
    # broad basilica front
    c.fill_rect(x - 11, base - 12, x + 11, base, stone)
    c.fill_poly([(x - 7, base - 12), (x, base - 17), (x + 7, base - 12)], stone)
    # twin flat-topped square towers — unlike spired Gothic cathedrals
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 3, base - 20, tx + 3, base, stone)
        c.line(tx + 3, base - 20, tx + 3, base, dark)
        for bx in (tx - 3, tx - 1, tx + 1):
            c.set(bx, base - 21, stone)
        c.fill_rect(tx - 1, base - 16, tx + 1, base - 12, INK)
    # rose window and triple pointed doors
    c.fill_circle(x, base - 11, 2, INK)
    c.set(x, base - 11, stone)
    for wx in (x - 5, x, x + 5):
        c.fill_rect(wx - 1, base - 4, wx + 1, base, INK)
        c.set(wx, base - 5, INK)
    c.line(x - 11, base - 12, x + 11, base - 12, dark)


def draw_olympic_stadium(c, x, base):
    """Montreal Olympic Stadium: the circular bowl and its extraordinary
    steeply inclined tower leaning over the suspended roof."""
    concrete = rgb(184, 180, 168)
    dark = shade(concrete, 0.62)
    roof = rgb(220, 218, 204)
    # low oval bowl with open dark mouth
    c.fill_rect(x - 13, base - 8, x + 13, base, concrete)
    c.fill_rect(x - 10, base - 9, x + 10, base - 7, INK)
    c.line(x - 12, base - 10, x + 12, base - 10, roof)
    # leaning tower — a continuous diagonal mast rising far over the bowl
    c.line(x + 8, base - 8, x - 3, base - 38, concrete)
    c.line(x + 10, base - 8, x - 1, base - 38, concrete)
    # tapered/curved impression through short cross sections
    for i in range(6, 31, 6):
        xx = x + 8 - round(i * 11 / 30)
        yy = base - i
        c.line(xx - 1, yy, xx + 2, yy, dark)
    # flared crown and cable lines back to the roof rim
    c.fill_rect(x - 5, base - 42, x + 1, base - 38, concrete)
    c.line(x - 2, base - 38, x - 10, base - 10, dark)
    c.line(x - 1, base - 38, x + 5, base - 10, dark)


def draw_st_joseph_oratory(c, x, base):
    """Saint Joseph's Oratory: monumental basilica dominated by one vast
    copper dome on a high drum, above a long terraced pilgrimage stair."""
    stone = rgb(204, 194, 168)
    dark = shade(stone, 0.66)
    copper = rgb(86, 142, 118)
    # terraced monumental approach
    for i in range(4):
        c.line(x - 14 + i, base - i, x + 14 - i, base - i, dark)
    # broad basilica front and columned portico
    c.fill_rect(x - 12, base - 8, x + 12, base - 4, stone)
    c.fill_rect(x - 5, base - 11, x + 5, base - 4, stone)
    c.fill_poly([(x - 6, base - 11), (x, base - 15), (x + 6, base - 11)], stone)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - 10, wx, base - 4, dark)
    # high arcaded drum, very large dome and lantern
    c.fill_rect(x - 5, base - 18, x + 5, base - 11, stone)
    for wx in (x - 3, x, x + 3):
        c.line(wx, base - 17, wx, base - 13, INK)
    paint_dome(c, x, base - 18, 7, copper, shade(copper, 0.58))
    c.fill_rect(x - 1, base - 26, x + 1, base - 24, copper)
    c.line(x, base - 26, x, base - 29, GOLD)


def draw_place_ville_marie(c, x, base):
    """Place Ville Marie: the cruciform modernist office tower — dark gridded
    shaft, broad podium and the rotating rooftop beacon."""
    glass = rgb(72, 92, 106)
    dark = shade(glass, 0.62)
    light = rgb(132, 154, 166)
    # low cruciform podium hint
    c.fill_rect(x - 11, base - 4, x + 11, base, dark)
    # tall slab with strongly regular horizontal strip windows
    c.fill_rect(x - 6, base - 38, x + 6, base - 4, glass)
    for yy in range(base - 8, base - 38, -5):
        c.line(x - 6, yy, x + 6, yy, light)
    for wx in (x - 3, x, x + 3):
        c.line(wx, base - 37, wx, base - 5, dark)
    # rooftop penthouse and sweeping beacon beam
    c.fill_rect(x - 3, base - 41, x + 3, base - 38, dark)
    c.line(x, base - 41, x, base - 44, light)
    c.line(x, base - 44, x + 8, base - 47, light)
    c.set(x + 9, base - 48, GOLD)


def draw_biosphere(c, x, base):
    """Montreal Biosphere: Buckminster Fuller's geodesic sphere — a visible
    lattice bubble standing over the low Expo island pavilion."""
    steel = rgb(190, 198, 198)
    dark = shade(steel, 0.58)
    # low platform/base
    c.fill_rect(x - 9, base - 2, x + 9, base, dark)
    # circular geodesic shell represented by meridians, parallels and diagonals
    cx, cy, r = x, base - 12, 10
    for dy in range(-r, r + 1):
        span = int((r * r - dy * dy) ** 0.5)
        if dy % 3 == 0:
            c.line(cx - span, cy + dy, cx + span, cy + dy, steel)
    for dx in (-6, -3, 0, 3, 6):
        top = cy - int((r * r - dx * dx) ** 0.5)
        bot = cy + int((r * r - dx * dx) ** 0.5)
        c.line(cx + dx, top, cx + dx, bot, steel)
    # triangulating lattice strokes and circular rim
    c.line(cx - 8, cy - 6, cx + 8, cy + 6, dark)
    c.line(cx + 8, cy - 6, cx - 8, cy + 6, dark)
    c.line(cx - 9, cy, cx + 9, cy, dark)
    for ang in range(16):
        # sparse rim pixels; enough to read as a circle at this scale
        import math
        px = round(cx + r * math.cos(ang * math.pi / 8))
        py = round(cy + r * math.sin(ang * math.pi / 8))
        c.set(px, py, steel)


BESPOKE = {
    CITY_ID: [
        ("notre-dame-basilica-of-montreal", draw_notre_dame_basilica, 20),
        ("olympic-stadium-montreal", draw_olympic_stadium, 56),
        ("saint-joseph-s-oratory", draw_st_joseph_oratory, 94),
        ("place-ville-marie", draw_place_ville_marie, 128),
        ("montreal-biosphere", draw_biosphere, 162),
    ]
}
