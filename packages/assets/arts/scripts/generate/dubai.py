"""Bespoke landmark portraits for Dubai — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GLASS_DARK, rgb


CITY_ID = "dubai"


def draw_burj_khalifa(c, x, base):
    """Burj Khalifa: needle of stepped telescoping tiers, the signature
    setbacks climbing to the world's tallest spire."""
    glass = rgb(150, 188, 208)
    dark = rgb(108, 148, 172)
    light = rgb(196, 222, 234)
    height = 48
    # stepped telescoping tiers — narrower with height
    tiers = [(0, 10, 6), (10, 20, 5), (20, 29, 4), (29, 37, 3), (37, 43, 2)]
    for y0d, y1d, half in tiers:
        for y in range(base - y1d, base - y0d + 1):
            c.line(x - half, y, x + half, y, glass)
            c.line(x + half - 1, y, x + half, y, dark)
            c.line(x - half, y, x - half + 1, y, light)
    # central spine continuing as the spire
    c.line(x, base - 43, x, base - height, dark)
    c.line(x, base - height, x, base - height - 3, INK)
    # floor banding
    for fy in range(base - 40, base, 5):
        c.line(x - 5, fy, x + 5, fy, dark)
    # triple-lobed footprint wings at the base
    c.fill_rect(x - 9, base - 4, x + 9, base, glass)
    c.fill_rect(x + 6, base - 4, x + 9, base, dark)
    c.fill_rect(x - 8, base - 2, x + 8, base - 1, GLASS_DARK)

def draw_burj_al_arab(c, x, base):
    """Burj Al Arab: the sail — curved white membrane swelling between two
    arms of the V-frame, mast rising off the peak."""
    white = rgb(240, 240, 234)
    dark = rgb(198, 200, 198)
    glass = rgb(90, 130, 160)
    height = 26
    # island plinth
    c.fill_rect(x - 10, base - 1, x + 10, base, rgb(210, 214, 218))
    # the sail: left edge near-vertical, right edge curving out then in —
    # widest low, closing to the mast peak at top-left
    for i in range(height - 2):
        y = base - 2 - i
        t = i / (height - 3)
        left = x - 4 + int(t * 3)
        right = x + int(8 * (1 - t * t)) - int(t * 2)
        if right <= left:
            right = left + 1
        c.line(left, y, right, y, white)
        c.set(right, y, dark)
    # glazed horizontal floor stripes
    for fy in range(base - 5, base - height + 4, 4):
        t = (base - 2 - fy) / (height - 3)
        left = x - 4 + int(t * 3)
        right = x + int(8 * (1 - t * t)) - int(t * 2)
        c.line(left + 1, fy, right - 1, fy, glass)
    # mast peak
    c.line(x - 1, base - height, x - 1, base - height - 3, INK)
    # helipad disc cantilevered right near the top
    hy = base - height + 6
    c.fill_rect(x + 1, hy, x + 8, hy + 1, white)
    c.line(x + 1, hy + 1, x + 8, hy + 1, dark)

def draw_dubai_frame(c, x, base):
    """Dubai Frame: the giant golden picture frame — two parallel towers
    joined by a bridge at the crown, gold lattice cladding."""
    gold = rgb(212, 172, 84)
    dark = rgb(166, 130, 56)
    width = 22
    x0 = x - width // 2
    height = 24
    top = base - height
    # twin towers
    for tx in (x0, x0 + width - 4):
        c.fill_rect(tx, top, tx + 4, base, gold)
        c.line(tx + 3, top, tx + 3, base, dark)
        # lattice texture
        for wy in range(top + 2, base, 4):
            c.line(tx, wy, tx + 3, wy, dark)
    # top bridge joining them — the frame's crossbar
    c.fill_rect(x0, top - 1, x0 + width, top + 3, gold)
    c.line(x0, top + 3, x0 + width, top + 3, dark)
    c.line(x0 + 2, top, x0 + width - 2, top, dark)
    # glass floor strip in the bridge
    c.fill_rect(x - 3, top + 1, x + 3, top + 2, GLASS_DARK)

def draw_cayan_tower(c, x, base):
    """Cayan Tower: the twisted tower — floor plates rotating as they climb,
    drawn as a glass shaft whose highlights spiral."""
    glass = rgb(140, 178, 200)
    dark = rgb(102, 142, 166)
    height = 30
    top = base - height
    width = 9
    x0 = x - width // 2
    c.fill_rect(x0, top, x0 + width, base, glass)
    c.fill_rect(x0 + width - 2, top, x0 + width, base, dark)
    # spiralling highlight — shifts sideways as it rises
    for i in range(height - 2):
        y = base - 1 - i
        off = int(3 * (i % 10) / 10) - 1
        c.set(x + off, y, rgb(200, 226, 238))
        c.set(x - off - 1, y, dark)
    # floor slabs twisting — staggered horizontal ticks
    for fy in range(top + 2, base, 3):
        shift = (fy // 3) % 2
        c.line(x0 + shift, fy, x0 + width - 2, fy, dark)
    c.line(x, top, x, top - 2, INK)

def draw_emirates_towers(c, x, base):
    """Emirates Towers: twin triangular glass blades rising side by side,
    equilateral silhouettes narrowing to the tips."""
    glass = rgb(130, 172, 196)
    dark = rgb(94, 136, 162)
    for cx0, height in ((x - 5, 26), (x + 5, 22)):
        top = base - height
        for i in range(height):
            y = base - i
            span = max(0, 4 - int(i * 4 / height))
            c.line(cx0 - span, y, cx0 + span, y, glass)
            if span:
                c.set(cx0 + span, y, dark)
        # glazed verticals
        c.line(cx0, base, cx0, top + 2, dark)
        c.line(cx0, top, cx0, top - 1, INK)
    # shared podium
    c.fill_rect(x - 9, base - 2, x + 9, base, rgb(200, 204, 210))

LANDMARKS = [
    ("burj-khalifa", draw_burj_khalifa, 20),
    ("burj-al-arab", draw_burj_al_arab, 56),
    ("dubai-frame", draw_dubai_frame, 94),
    ("cayan-tower", draw_cayan_tower, 130),
    ("emirates-towers", draw_emirates_towers, 162),
]
