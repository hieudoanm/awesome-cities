"""Bespoke landmark portraits for Sydney — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, WHITE, rgb


CITY_ID = "sydney"


def draw_sydney_opera_house(c, x, base):
    """Sydney Opera House: the cluster of white shell sails billowing over
    the low podium — overlapping arcs from small to large."""
    shell = rgb(244, 242, 236)
    shade_shell = rgb(204, 200, 190)
    # low dark podium
    c.fill_rect(x - 14, base - 2, x + 14, base, rgb(120, 110, 100))

    # two shell clusters: small pair left, tall trio right. each sail is a
    # filled quarter-arc leaning right, tallest at the back.
    def sail(cx0, h, w):
        for i in range(h):
            y = base - 3 - i
            t = i / max(1, h - 1)
            span = max(1, int(round(w * (1 - t * t))))
            lean = int(round(t * w * 0.8))
            c.line(cx0 - span + lean, y, cx0 + lean, y, shell)
            c.set(cx0 - span + lean, y, shade_shell)

    # small left cluster
    sail(x - 10, 6, 4)
    sail(x - 8, 8, 5)
    # tall right cluster
    sail(x - 2, 9, 5)
    sail(x + 1, 12, 6)
    sail(x + 4, 14, 7)

def draw_sydney_harbour_bridge(c, x, base):
    """Sydney Harbour Bridge: the great steel coat-hanger — the single
    parabolic arch springing from granite pylons, deck hanging beneath."""
    steel = rgb(104, 110, 118)
    dark = rgb(72, 78, 86)
    width = 34
    x0 = x - width // 2
    height = 13
    # pylons at both ends
    for px in (x0, x0 + width - 3):
        c.fill_rect(px, base - 7, px + 3, base, rgb(168, 158, 144))
        c.line(px + 2, base - 7, px + 2, base, dark)
    # deck spanning between the pylons
    c.fill_rect(x0, base - 3, x0 + width, base - 2, steel)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    # the arch — solid parabola two pixels thick, rising above the deck
    for dx in range(-width // 2 + 2, width // 2 - 1):
        t = dx / (width / 2 - 2)
        y = base - 4 - int(round(height * (1 - t * t)))
        c.set(x + dx, y, steel)
        c.set(x + dx, y - 1, steel)
        # vertical hangers from arch to deck in the central span
        if dx % 2 == 0 and y < base - 7:
            c.line(x + dx, y + 1, x + dx, base - 5, dark)

def draw_sydney_tower(c, x, base):
    """Sydney Tower: the golden-turreted spike — slender stem with the
    stacked golden observation turret, needle antenna."""
    stem = rgb(196, 192, 184)
    dark = rgb(150, 146, 138)
    gold = rgb(216, 176, 92)
    gold_dk = rgb(172, 134, 60)
    height = 30
    top = base - height
    # slender stem
    c.fill_rect(x - 1, top + 8, x + 1, base, stem)
    c.line(x + 1, top + 8, x + 1, base, dark)
    # golden turret — stacked bulging rings
    rings = [(top + 6, 3), (top + 4, 4), (top + 2, 4), (top, 3)]
    for ry, half in rings:
        c.fill_rect(x - half, ry, x + half, ry + 1, gold)
        c.line(x - half, ry + 1, x + half, ry + 1, gold_dk)
    # glazed band within the turret
    c.fill_rect(x - 3, top + 3, x + 3, top + 4, rgb(120, 90, 60))
    # needle antenna
    c.line(x, top, x, top - 4, INK)

def draw_st_marys_sydney(c, x, base):
    """St Mary's Cathedral, Sydney: twin-spired sandstone gothic revival —
    long nave, twin towers with spires, rose window in the gable."""
    sand = rgb(206, 176, 130)
    dark = rgb(160, 130, 88)
    width = 24
    x0 = x - width // 2
    # nave body
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, sand)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    # gable
    for i in range(4):
        span = 6 - i
        c.line(x - span, base - 9 - i, x + span, base - 9 - i, sand)
    # rose window
    c.fill_circle(x, base - 10, 1, INK)
    # twin towers + spires — the identity
    for tx in (x0, x0 + width - 6):
        c.fill_rect(tx, base - 16, tx + 6, base, sand)
        c.line(tx + 5, base - 16, tx + 5, base, dark)
        # paired lancet openings
        c.fill_rect(tx + 1, base - 14, tx + 2, base - 10, INK)
        c.fill_rect(tx + 3, base - 14, tx + 4, base - 10, INK)
        # spire
        for i in range(6):
            span = max(0, 2 - i // 2)
            y = base - 17 - i
            c.line(tx + 3 - span, y, tx + 3 + span, y, sand)
        c.line(tx + 3, base - 23, tx + 3, base - 25, INK)

def draw_sydney_town_hall(c, x, base):
    """Sydney Town Hall: victorian sandstone pile — long ornate facade,
    mansard corner pavilions and the tall central clock tower."""
    sand = rgb(214, 188, 146)
    dark = rgb(168, 142, 102)
    slate = rgb(110, 118, 128)
    width = 26
    x0 = x - width // 2
    # long facade
    c.fill_rect(x0, base - 7, x0 + width, base, sand)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # arcade rhythm
    for ax in range(x0 + 2, x0 + width - 3, 4):
        c.fill_rect(ax, base - 4, ax + 1, base, INK)
    # corner mansard pavilions
    for px in (x0, x0 + width - 4):
        c.fill_rect(px, base - 10, px + 4, base - 7, sand)
        for i in range(3):
            span = 2 - i // 2
            y = base - 11 - i
            c.line(px + 2 - span, y, px + 2 + span, y, slate)
    # central clock tower — the tall signature
    c.fill_rect(x - 2, base - 17, x + 2, base - 7, sand)
    c.line(x + 2, base - 17, x + 2, base - 7, dark)
    c.fill_rect(x - 1, base - 15, x + 1, base - 13, WHITE)
    c.set(x, base - 14, INK)
    # tower cap
    for i in range(4):
        span = max(0, 1 - i // 2)
        y = base - 18 - i
        c.line(x - span, y, x + span, y, slate)
    c.line(x, base - 22, x, base - 24, INK)

LANDMARKS = [
    ("sydney-opera-house", draw_sydney_opera_house, 22),
    ("sydney-harbour-bridge", draw_sydney_harbour_bridge, 58),
    ("sydney-tower", draw_sydney_tower, 95),
    ("st-mary-s-cathedral-sydney", draw_st_marys_sydney, 130),
    ("sydney-town-hall", draw_sydney_town_hall, 162),
]
