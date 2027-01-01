"""Bespoke landmark portraits for New York City — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb


CITY_ID = "new-york-city"


def draw_statue_of_liberty(c, x, base):
    """Statue of Liberty: copper-green figure — flowing robes, the raised
    torch arm, and the seven-rayed crown, standing on the stone pedestal."""
    copper = rgb(118, 176, 156)
    dark = rgb(84, 138, 120)
    stone = rgb(198, 188, 168)
    # fort wood pedestal
    c.fill_rect(x - 5, base - 3, x + 5, base, stone)
    c.fill_rect(x - 3, base - 5, x + 3, base - 3, rgb(178, 168, 148))
    # robes — tapering draped mass, left foot forward
    c.fill_rect(x - 2, base - 16, x + 2, base - 5, copper)
    c.fill_poly([(x - 4, base - 5), (x + 2, base - 5), (x + 2, base - 9), (x - 2, base - 12)], copper)
    c.line(x - 1, base - 14, x - 1, base - 6, dark)
    c.line(x + 1, base - 15, x + 1, base - 7, dark)
    # tablet arm — held against the left side
    c.fill_rect(x - 3, base - 15, x - 2, base - 12, dark)
    # head
    c.fill_rect(x - 1, base - 19, x + 1, base - 17, copper)
    # crown rays — the seven spikes fanning outward
    for dx in (-2, -1, 0, 1, 2):
        c.line(x + dx, base - 19, x + dx * 2, base - 22, dark)
    # raised torch arm — angled up to the right, the signature gesture
    c.line(x + 1, base - 15, x + 4, base - 21, copper)
    c.line(x + 2, base - 15, x + 5, base - 21, copper)
    c.set(x + 5, base - 22, GOLD)
    c.set(x + 5, base - 23, GOLD)
    c.set(x + 4, base - 22, GOLD)

def draw_empire_state(c, x, base):
    """Empire State Building: art-deco limestone wedding cake — broad base,
    stepped setbacks to the slender upper shaft, mooring-mast crown and
    broadcast antenna."""
    stone = rgb(206, 196, 176)
    dark = rgb(168, 158, 138)
    height = 44
    top = base - height
    # five-story base filling the block
    c.fill_rect(x - 9, base - 4, x + 9, base, stone)
    c.line(x - 9, base - 4, x + 9, base - 4, dark)
    # main shaft with setbacks — the stepping is the deco signature
    c.fill_rect(x - 6, base - 16, x + 6, base - 4, stone)
    c.fill_rect(x - 4, base - 30, x + 4, base - 16, stone)
    c.fill_rect(x - 3, base - 36, x + 3, base - 30, stone)
    # window banding — vertical striping reads as deco piers
    for wx in range(x - 5, x + 6, 2):
        c.line(wx, base - 15, wx, base - 6, dark)
    for wx in range(x - 3, x + 4, 2):
        c.line(wx, base - 29, wx, base - 17, dark)
    # mooring mast crown — the stepped observatory cap
    c.fill_rect(x - 2, base - 39, x + 2, base - 36, rgb(188, 178, 158))
    c.fill_rect(x - 1, base - 41, x + 1, base - 39, stone)
    c.line(x, base - 41, x, top, dark)
    c.set(x, top, rgb(226, 96, 96))

def draw_chrysler_building(c, x, base):
    """Chrysler Building: the stainless crown — terraced radiating arches
    with triangular windows, lanced by the needle spire. The crown is the
    whole portrait; the shaft is a simple brick grid."""
    brick = rgb(188, 164, 140)
    dark = rgb(148, 126, 104)
    steel = rgb(196, 200, 206)
    height = 40
    top = base - height
    # brick shaft with regular windows
    c.fill_rect(x - 4, top + 12, x + 4, base, brick)
    for wy in range(base - 3, top + 13, -4):
        for wx in range(x - 3, x + 4, 2):
            c.set(wx, wy, dark)
    # the crown — seven terraced arches stepping inward
    for i, (half, dy) in enumerate([(4, 0), (4, 2), (3, 4), (3, 6), (2, 8), (2, 10), (1, 12)]):
        y = top + 12 - dy
        c.line(x - half, y, x + half, y, steel)
        if half > 1:
            # triangular window piercing the arch
            c.set(x, y - 1, INK)
    # arc silhouette sides curving inward
    c.fill_poly([(x - 4, top + 12), (x - 1, top + 1), (x - 1, top + 12)], steel)
    c.fill_poly([(x + 4, top + 12), (x + 1, top + 1), (x + 1, top + 12)], steel)
    for dx in (-2, -1, 1, 2):
        c.set(x + dx, top + 8, INK)
    # needle spire
    c.line(x, top + 2, x, top - 2, steel)
    c.set(x, top - 3, steel)

def draw_brooklyn_bridge(c, x, base):
    """Brooklyn Bridge: masonry gothic towers with their twin pointed-arch
    openings, the main cables swooping low at mid-span, and the diagonal
    cable web radiating from the towers."""
    stone = rgb(172, 148, 120)
    dark = rgb(136, 114, 90)
    steel = rgb(110, 114, 122)
    # deck
    c.fill_rect(x - 20, base - 2, x + 20, base, rgb(84, 88, 96))
    for tx in (x - 11, x + 11):
        # masonry tower
        c.fill_rect(tx - 3, base - 20, tx + 3, base - 2, stone)
        # twin gothic arches — the negative-space signature
        for ax in (tx - 2, tx + 1):
            c.fill_rect(ax, base - 12, ax + 1, base - 3, rgb(60, 64, 72))
            c.set(ax, base - 13, rgb(60, 64, 72))
        c.line(tx - 3, base - 20, tx + 3, base - 20, dark)
        # capitals
        c.fill_rect(tx - 4, base - 22, tx + 4, base - 20, stone)
        for px in (tx - 3, tx + 3):
            c.line(px, base - 22, px, base - 24, dark)
    # main cables — parabolic swoop between tower tops
    for i in range(21):
        t = i / 20.0
        cx = x - 10 + i
        cy = int(round(base - 21 + 9 * (1 - (2 * t - 1) ** 2) * 0.7))
        c.set(cx, cy, steel)
    # outer cables
    for sgn in (-1, 1):
        c.line(x + sgn * 10, base - 21, x + sgn * 20, base - 2, steel)
    # diagonal web hint
    for dx in (-6, -3, 3, 6):
        c.line(x + dx, base - 13, x + dx // 2, base - 19, steel)

def draw_one_world_trade(c, x, base):
    """One World Trade Center: the tapered glass prism — square base
    morphing through chamfered corners into the octagonal summit, silver-
    blue glass, crowned by the beacon spire."""
    glass = rgb(148, 178, 200)
    dark = rgb(108, 138, 160)
    light = rgb(190, 212, 226)
    height = 46
    top = base - height
    # tapered shaft — wider at base, the isosceles triangle facets
    for i in range(height - 8):
        y = base - 3 - i
        half = 7 - i * 3 // (height - 8)
        c.line(x - half, y, x + half, y, glass)
        c.set(x - half, y, dark)
        c.set(x + half, y, light)
    # horizontal floor banding
    for wy in range(base - 6, top + 8, -5):
        half = 7 - (base - 3 - wy) * 3 // (height - 8)
        c.line(x - half, wy, x + half, wy, dark)
    # chamfer edges — diagonal facet lines converging upward
    c.line(x - 7, base - 3, x - 4, top + 8, dark)
    c.line(x + 7, base - 3, x + 4, top + 8, light)
    # parapet ring + beacon spire
    c.fill_rect(x - 3, top + 6, x + 3, top + 8, dark)
    c.line(x, top + 6, x, top, rgb(210, 214, 218))
    c.set(x, top - 1, rgb(226, 96, 96))

LANDMARKS = [
    ("statue-of-liberty", draw_statue_of_liberty, 18),
    ("empire-state-building", draw_empire_state, 55),
    ("chrysler-building", draw_chrysler_building, 95),
    ("brooklyn-bridge", draw_brooklyn_bridge, 128),
    ("one-world-trade-center", draw_one_world_trade, 164),
]
