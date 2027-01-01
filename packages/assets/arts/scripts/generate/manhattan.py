"""Bespoke landmark portraits for Manhattan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate.landmark_kit import GOLD, INK, rgb, shade


CITY_ID = "manhattan"


def draw_empire_state(c, x, base):
    """Empire State Building: limestone art-deco massing stepping inward in
    setbacks to the narrow mooring mast and antenna."""
    stone = rgb(190, 174, 148)
    dark = shade(stone, 0.70)
    glass = rgb(78, 112, 132)
    # broad five-storey base
    c.fill_rect(x - 8, base - 6, x + 8, base, stone)
    # long stepped shaft: each setback narrower than the last
    for x0, x1, top in ((-7, 7, 18), (-6, 6, 28), (-4, 4, 36), (-3, 3, 41)):
        c.fill_rect(x + x0, base - top, x + x1, base - 6, stone)
        c.line(x + x1, base - top, x + x1, base - 6, dark)
    # vertical window ribs emphasize the soaring uniform shaft
    for wx in range(x - 5, x + 6, 2):
        c.line(wx, base - 32, wx, base - 8, glass)
    # observatory tier, narrow mooring mast, and antenna
    c.fill_rect(x - 2, base - 44, x + 2, base - 41, stone)
    c.fill_rect(x - 1, base - 47, x + 1, base - 44, stone)
    c.line(x, base - 47, x, base - 52, INK)
    c.set(x, base - 53, rgb(222, 82, 72))
    c.line(x - 8, base, x + 8, base, dark)


def draw_chrysler_building(c, x, base):
    """Chrysler Building: dark brick shaft crowned by the stainless-steel
    terraced sunburst arches and needle-like spire."""
    brick = rgb(104, 94, 86)
    dark = shade(brick, 0.68)
    steel = rgb(198, 204, 204)
    sd = shade(steel, 0.64)
    # narrow office shaft with subtle vertical striping
    c.fill_rect(x - 5, base - 29, x + 5, base, brick)
    c.line(x + 5, base - 29, x + 5, base, dark)
    for wx in (x - 3, x, x + 3):
        c.line(wx, base - 27, wx, base - 2, dark)
    # seven receding semicircular stainless terraces
    tiers = [(7, 3), (6, 3), (5, 3), (4, 2), (3, 2)]
    yy = base - 29
    for half, h in tiers:
        c.fill_rect(x - half, yy - h, x + half, yy, steel)
        c.line(x - half + 1, yy - h + 1, x + half - 1, yy - h + 1, sd)
        # triangular crown windows piercing each tier
        for wx in range(x - half + 2, x + half - 1, 3):
            c.set(wx, yy - 1, INK)
        yy -= h
    c.fill_poly([(x - 2, yy), (x, yy - 5), (x + 2, yy)], steel)
    c.line(x, yy - 5, x, yy - 10, INK)


def draw_one_world_trade(c, x, base):
    """One World Trade Center: a tapering glass prism whose square plan twists
    into chamfered triangular facets, capped by the tall broadcast spire."""
    glass = rgb(92, 150, 178)
    light = rgb(146, 196, 216)
    dark = rgb(45, 94, 126)
    # tapered prism drawn row by row; alternating edge colors suggest the
    # building's twisting triangular facets
    for i in range(40):
        y = base - i
        half = max(3, 7 - i // 8)
        c.line(x - half, y, x + half, y, glass)
        c.set(x - half, y, light if i % 2 else dark)
        c.set(x + half, y, dark if i % 2 else light)
    # central vertical arris and glass floor lines
    c.line(x, base - 38, x, base, light)
    for yy in range(base - 6, base - 38, -6):
        half = max(3, 7 - (base - yy) // 8)
        c.line(x - half + 1, yy, x + half - 1, yy, dark)
    # parapet ring and slender spire
    c.fill_rect(x - 3, base - 42, x + 3, base - 40, glass)
    c.line(x, base - 42, x, base - 53, INK)
    c.set(x, base - 54, rgb(226, 86, 78))


def draw_metropolitan_museum(c, x, base):
    """Metropolitan Museum of Art: the Beaux-Arts Fifth Avenue facade — broad
    steps, paired columned pavilions, arched entrances and low stone attic."""
    stone = rgb(204, 188, 156)
    dark = shade(stone, 0.68)
    # broad facade across three pavilions
    c.fill_rect(x - 15, base - 8, x + 15, base, stone)
    c.line(x - 15, base - 8, x + 15, base - 8, dark)
    # central and side columned pavilions with tall dark arches
    for cx in (x - 10, x, x + 10):
        c.fill_rect(cx - 4, base - 10, cx + 4, base, stone)
        c.fill_rect(cx - 2, base - 6, cx + 2, base, INK)
        c.set(cx - 1, base - 7, INK)
        c.set(cx + 1, base - 7, INK)
        for wx in (cx - 3, cx + 3):
            c.line(wx, base - 8, wx, base, dark)
    # attic inscription band and low roof blocks
    c.fill_rect(x - 13, base - 11, x + 13, base - 10, shade(stone, 1.08))
    c.line(x - 13, base - 11, x + 13, base - 11, dark)
    # wide front steps
    for i in range(3):
        c.line(x - 15 + i, base - i, x + 15 - i, base - i, dark)


def draw_st_patricks(c, x, base):
    """St Patrick's Cathedral: white marble neo-Gothic front — central gable,
    rose window, pointed portal and twin openwork spires."""
    marble = rgb(230, 228, 216)
    dark = shade(marble, 0.64)
    # nave facade and steep central gable
    c.fill_rect(x - 8, base - 12, x + 8, base, marble)
    c.fill_poly([(x - 8, base - 12), (x, base - 19), (x + 8, base - 12)], marble)
    c.line(x, base - 19, x, base - 12, dark)
    # rose window and pointed main portal
    c.fill_circle(x, base - 12, 2, INK)
    c.set(x, base - 12, marble)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.set(x - 1, base - 6, INK)
    c.set(x + 1, base - 6, INK)
    c.set(x, base - 7, INK)
    # twin square towers and multi-stage pointed spires
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 2, base - 20, tx + 2, base, marble)
        c.line(tx + 2, base - 20, tx + 2, base, dark)
        c.fill_rect(tx - 1, base - 17, tx + 1, base - 14, INK)
        c.fill_poly([(tx - 3, base - 20), (tx, base - 30), (tx + 3, base - 20)], marble)
        c.line(tx, base - 30, tx, base - 20, dark)
        c.set(tx, base - 31, GOLD)
    # pinnacles along the front edges
    for px in (x - 7, x + 7):
        c.fill_poly([(px - 1, base - 12), (px, base - 16), (px + 1, base - 12)], marble)


BESPOKE = {
    CITY_ID: [
        ("empire-state-building", draw_empire_state, 20),
        ("chrysler-building", draw_chrysler_building, 56),
        ("one-world-trade-center", draw_one_world_trade, 94),
        ("metropolitan-museum-of-art", draw_metropolitan_museum, 128),
        ("st-patrick-s-cathedral", draw_st_patricks, 162),
    ]
}
