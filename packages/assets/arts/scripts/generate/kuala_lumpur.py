"""Bespoke landmark portraits for Kuala Lumpur — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py. One file
per city so parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, INK, rgb


CITY_ID = "kuala-lumpur"


def draw_petronas_twin_towers(c, x, base):
    """Petronas Twin Towers: mirrored faceted steel towers tapering through
    repeated setbacks, linked by the mid-level skybridge and crowned by twin
    needle spires."""
    steel = rgb(168, 190, 190)
    light = rgb(220, 232, 224)
    dark = rgb(82, 112, 116)
    glass = rgb(88, 142, 154)
    for tx in (x - 9, x + 3):
        # stepped tapering shaft made from stacked narrowing blocks
        levels = [(6, 8), (5, 17), (4, 26), (3, 34), (2, 41)]
        for half, height in levels:
            top = base - height
            bottom = base if height == 8 else base - height + 8
            c.fill_rect(tx, top, tx + half * 2, bottom, steel)
            c.line(tx, top, tx, bottom, dark)
            c.line(tx + half * 2, top, tx + half * 2, bottom, dark)
            # bright vertical glass strips
            for wx in range(tx + 1, tx + half * 2, 2):
                c.line(wx, top + 1, wx, bottom - 1, glass)
        # pinnacle collar and sharp spire
        c.fill_circle(tx + 3, base - 42, 3, light)
        c.line(tx + 3, base - 42, tx + 3, base - 51, steel)
        c.set(tx + 3, base - 52, light)
    # signature double-decker skybridge midway between the towers
    c.fill_rect(x - 4, base - 20, x + 5, base - 18, light)
    c.fill_rect(x - 4, base - 17, x + 5, base - 16, steel)
    c.line(x - 4, base - 20, x + 5, base - 20, dark)
    # shared podium hint
    c.fill_rect(x - 13, base - 2, x + 15, base, dark)


def draw_kl_tower(c, x, base):
    """KL Tower: the very tall telecommunications needle — slim tapering
    concrete shaft, wide bulbous observation head with stacked windows and a
    long antenna mast."""
    concrete = rgb(204, 190, 164)
    dark = rgb(126, 112, 94)
    glass = rgb(78, 132, 156)
    # tapered shaft, broadening toward the ground
    c.fill_poly([(x - 3, base), (x - 1, base - 31), (x + 1, base - 31), (x + 3, base)], concrete)
    c.line(x - 2, base, x - 1, base - 31, dark)
    c.line(x + 2, base, x + 1, base - 31, dark)
    # small base footing
    c.fill_rect(x - 5, base - 1, x + 5, base, dark)
    # bulbous multi-storey observation head
    c.fill_circle(x, base - 34, 7, concrete)
    c.fill_rect(x - 6, base - 37, x + 6, base - 31, concrete)
    c.fill_rect(x - 5, base - 36, x + 5, base - 34, glass)
    c.fill_rect(x - 4, base - 33, x + 4, base - 32, glass)
    c.line(x - 6, base - 37, x + 6, base - 37, dark)
    c.line(x - 6, base - 31, x + 6, base - 31, dark)
    # upper collar and needle antenna
    c.fill_rect(x - 3, base - 41, x + 3, base - 38, concrete)
    c.line(x, base - 41, x, base - 52, dark)
    c.set(x, base - 53, GOLD)


def draw_batu_caves(c, x, base):
    """Batu Caves: towering limestone cliff with a black cave mouth, rainbow
    staircase climbing toward it and the monumental golden Murugan statue
    standing guard at the foot."""
    limestone = rgb(146, 132, 108)
    rockdark = rgb(82, 72, 60)
    gold = rgb(226, 170, 48)
    # jagged limestone massif
    c.fill_poly([(x - 16, base), (x - 13, base - 24), (x - 6, base - 32), (x + 3, base - 28), (x + 9, base - 18), (x + 13, base)], limestone)
    c.line(x - 13, base - 24, x - 6, base - 32, rockdark)
    c.line(x - 6, base - 32, x + 3, base - 28, rockdark)
    for rx, ry in [(-10, -12), (-4, -20), (5, -12)]:
        c.line(x + rx, base + ry, x + rx + 3, base + ry + 5, rockdark)
    # huge dark cave mouth high in the cliff
    c.fill_circle(x - 2, base - 17, 6, INK)
    c.fill_rect(x - 7, base - 17, x + 3, base - 7, INK)
    # rainbow staircase diagonal upward right-to-left
    colors = [rgb(210, 64, 48), rgb(224, 126, 42), rgb(230, 190, 52), rgb(76, 158, 82), rgb(64, 128, 184)]
    for i in range(10):
        sx = x + 9 - i
        sy = base - i
        c.fill_rect(sx, sy, sx + 2, sy, colors[i % len(colors)])
    # golden murugan statue at lower right: head, torso, arms and dhoti
    sx = x + 10
    c.fill_circle(sx, base - 13, 2, gold)
    c.fill_rect(sx - 1, base - 11, sx + 1, base - 4, gold)
    c.line(sx - 4, base - 9, sx + 4, base - 9, gold)
    c.fill_poly([(sx - 2, base - 4), (sx, base - 1), (sx + 2, base - 4)], gold)
    c.set(sx, base - 15, GOLD)


def draw_sultan_abdul_samad_building(c, x, base):
    """Sultan Abdul Samad Building: the long Moorish brick facade — continuous
    horseshoe arches, striped copper onion domes and a tall central clock
    tower with layered balconies."""
    brick = rgb(176, 82, 50)
    cream = rgb(226, 204, 164)
    copper = rgb(92, 116, 104)
    dark = rgb(102, 48, 34)
    width = 34
    x0 = x - width // 2
    # long symmetrical facade
    c.fill_rect(x0, base - 12, x0 + width, base, brick)
    c.line(x0, base - 12, x0 + width, base - 12, cream)
    # horseshoe arcade, alternating dark openings and cream voussoirs
    for ax in range(x0 + 2, x0 + width - 1, 5):
        c.fill_rect(ax, base - 7, ax + 2, base, INK)
        c.fill_circle(ax + 1, base - 7, 2, INK)
        c.set(ax - 1, base - 7, cream)
        c.set(ax + 3, base - 7, cream)
    # upper windows
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 11, wx + 1, base - 9, INK)
    # central clock tower
    c.fill_rect(x - 3, base - 25, x + 3, base, brick)
    c.line(x - 3, base - 25, x - 3, base, dark)
    c.line(x + 3, base - 25, x + 3, base, dark)
    c.fill_circle(x, base - 20, 2, cream)
    c.set(x, base - 20, INK)
    c.fill_rect(x - 4, base - 28, x + 4, base - 25, cream)
    # onion domes on tower and both end pavilions
    for dx, scale in ((0, 4), (-13, 3), (13, 3)):
        cx = x + dx
        cy = base - 28 if dx == 0 else base - 12
        c.fill_circle(cx, cy, scale, copper)
        c.fill_poly([(cx - scale, cy), (cx, cy - scale - 4), (cx + scale, cy)], copper)
        c.line(cx, cy - scale - 4, cx, cy - scale - 6, GOLD)


def draw_masjid_negara(c, x, base):
    """Masjid Negara: Malaysia's modern National Mosque — sharp folded blue
    umbrella roof like an open sixteen-point star, white colonnade and a tall
    pencil-thin minaret."""
    blue = rgb(62, 112, 158)
    bluedark = rgb(36, 72, 112)
    white = rgb(224, 222, 204)
    dark = rgb(104, 104, 94)
    # white prayer hall base with regular colonnade
    c.fill_rect(x - 13, base - 7, x + 9, base, white)
    for ax in range(x - 11, x + 8, 4):
        c.fill_rect(ax, base - 5, ax + 1, base, INK)
    # dramatic folded star/umbrella roof with alternating facets
    c.fill_poly([(x - 15, base - 7), (x - 8, base - 12), (x - 4, base - 9), (x, base - 15), (x + 4, base - 9), (x + 9, base - 12), (x + 13, base - 7)], blue)
    c.line(x - 8, base - 12, x, base - 7, bluedark)
    c.line(x, base - 15, x, base - 7, bluedark)
    c.line(x + 9, base - 12, x + 3, base - 7, bluedark)
    # slim modern minaret at right
    mx = x + 14
    c.fill_rect(mx - 1, base - 28, mx + 1, base, white)
    c.line(mx - 1, base - 28, mx - 1, base, dark)
    c.line(mx + 1, base - 28, mx + 1, base, dark)
    c.fill_circle(mx, base - 28, 3, white)
    c.fill_rect(mx - 2, base - 29, mx + 2, base - 27, blue)
    c.line(mx, base - 31, mx, base - 36, white)
    c.set(mx, base - 37, GOLD)


LANDMARKS = [
    ("petronas-twin-towers", draw_petronas_twin_towers, 20),
    ("kl-tower", draw_kl_tower, 56),
    ("batu-caves", draw_batu_caves, 94),
    ("sultan-abdul-samad-building", draw_sultan_abdul_samad_building, 130),
    ("masjid-negara", draw_masjid_negara, 162),
]
