"""Bespoke landmark portraits for Ho Chi Minh City — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, WHITE, GLASS_DARK, rgb, shade


CITY_ID = "ho-chi-minh-city"


def draw_notre_dame_saigon(c, x, base):
    """Notre-Dame Cathedral Basilica of Saigon: red brick, twin bell towers."""
    brick = rgb(178, 84, 58)
    brick_dark = rgb(146, 64, 44)
    cream = rgb(240, 230, 208)
    width = 30
    x0, x1 = x - width // 2, x + width // 2
    top = base - 12
    # nave body
    c.fill_rect(x0 + 4, top + 4, x1 - 4, base, brick)
    c.fill_rect(x1 - 8, top + 4, x1 - 4, base, brick_dark)
    # twin towers
    for tx in (x0 + 1, x1 - 6):
        c.fill_rect(tx, base - 22, tx + 5, base, brick)
        c.fill_rect(tx + 4, base - 22, tx + 5, base, brick_dark)
        # belfry openings
        c.fill_rect(tx + 1, base - 20, tx + 3, base - 16, INK)
        c.fill_rect(tx + 2, base - 20, tx + 2, base - 16, brick)
        # white tower caps with cross
        c.fill_rect(tx - 1, base - 24, tx + 6, base - 22, cream)
        c.line(tx + 2, base - 24, tx + 2, base - 28, cream)
        c.line(tx + 1, base - 26, tx + 3, base - 26, cream)
        # brick horizontal banding
        for by in range(base - 14, base, 4):
            c.line(tx, by, tx + 4, by, brick_dark)
    # triangular gable rising between the towers
    for i in range(6):
        span = 9 - i
        c.line(x - span, top + 4 - i, x + span, top + 4 - i, brick)
        if i >= 4:
            c.line(x - span, top + 4 - i, x + span, top + 4 - i, brick_dark)
    # rose window set into the gable face
    c.fill_circle(x, top + 3, 2, cream)
    c.set(x, top + 3, brick_dark)
    c.line(x - 1, top + 3, x + 1, top + 3, brick_dark)
    c.line(x, top + 2, x, top + 4, brick_dark)
    # arched doorway
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.set(x - 2, base - 5, brick_dark)
    c.set(x + 2, base - 5, brick_dark)

def draw_independence_palace(c, x, base):
    """Reunification/Independence Palace: horizontal white modernist slab with
    the signature concrete lattice facade and rooftop pavilion."""
    wall = rgb(238, 234, 222)
    shade = rgb(206, 200, 184)
    lattice = rgb(172, 166, 150)
    width = 44
    x0, x1 = x - width // 2, x + width // 2
    top = base - 16
    # recessed continuous glazing wall first — dark, so the fins stand proud
    c.fill_rect(x0, top, x1, base, GLASS_DARK)
    # spandrel bands floor by floor: pale concrete eyebrows shading the glass
    for fy in range(top + 3, base - 1, 4):
        c.line(x0, fy, x1, fy, wall)
    # the signature vertical concrete fins — the bamboo-screen brise-soleil
    # that is the whole point of the facade, bright against the dark glazing
    for cx in range(x0 + 1, x1, 4):
        c.line(cx, top, cx, base, wall)
        c.line(cx + 1, top, cx + 1, base, lattice)
    # pale parapet and shaded right edge close the slab
    c.line(x0, top, x1, top, wall)
    c.fill_rect(x1 - 1, top, x1, base, shade)
    # central entrance portico
    c.fill_rect(x - 3, base - 6, x + 3, base, shade)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    # rooftop pavilion and flag
    c.fill_rect(x - 6, top - 3, x + 6, top - 1, wall)
    c.line(x, top - 3, x, top - 8, INK)
    c.line(x, top - 8, x + 3, top - 7, rgb(196, 42, 48))

def draw_ben_thanh_market(c, x, base):
    """Ben Thanh Market: long cream market hall, arched entries, and the
    signature clock tower over the south entrance."""
    cream = rgb(240, 228, 192)
    shade = rgb(212, 196, 158)
    roof = rgb(150, 84, 56)
    width = 46
    x0, x1 = x - width // 2, x + width // 2
    hall_top = base - 8
    # main hall
    c.fill_rect(x0, hall_top, x1, base, cream)
    c.fill_rect(x1 - 4, hall_top, x1, base, shade)
    # long roof ridge
    c.fill_rect(x0 - 1, hall_top - 2, x1 + 1, hall_top - 1, roof)
    c.line(x0 + 2, hall_top - 3, x1 - 2, hall_top - 3, roof)
    # repeating arched entrances along the facade
    for ax in range(x0 + 3, x1 - 3, 6):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax, base - 4, shade)
        c.set(ax + 2, base - 4, shade)
    # clock tower over the centre entrance
    tw = 6
    tx0 = x - tw // 2
    c.fill_rect(tx0, base - 18, tx0 + tw, hall_top, cream)
    c.fill_rect(tx0 + tw - 2, base - 18, tx0 + tw, hall_top, shade)
    c.fill_rect(tx0 - 1, base - 20, tx0 + tw + 1, base - 18, roof)
    # pyramid cap + flag
    for i in range(3):
        c.line(tx0 + 1 + i, base - 21 - i, tx0 + tw - 1 - i, base - 21 - i, roof)
    c.line(x, base - 24, x, base - 27, INK)
    c.line(x, base - 27, x + 2, base - 26, rgb(196, 42, 48))
    # the clock face — the single most recognisable detail
    c.fill_rect(tx0 + 1, base - 17, tx0 + tw - 1, base - 14, WHITE)
    c.set(x, base - 16, INK)
    c.line(x, base - 15, x, base - 16, INK)
    c.line(x, base - 15, x + 1, base - 15, INK)

def draw_bitexco_tower(c, x, base):
    """Bitexco Financial Tower: tapering glass shaft with the cantilevered
    helipad jutting out near the top — the detail that makes it Bitexco."""
    glass = rgb(74, 140, 180)
    glass_dark = rgb(52, 108, 146)
    glass_light = rgb(120, 186, 216)
    height = 42
    top = base - height
    # tapering shaft: 11 wide at base stepping to 7 at crown
    for yy in range(top, base + 1):
        t = (yy - top) / height
        half = int(3.5 + (1 - t) * 2)
        c.line(x - half, yy, x + half, yy, glass)
        c.line(x + max(0, half - 1), yy, x + half, yy, glass_dark)
    # vertical glazing lines
    for dx in (-2, 0, 2):
        c.line(x + dx, top + 2, x + dx, base - 1, glass_dark)
    # floor banding
    for fy in range(top + 4, base, 5):
        c.line(x - 3, fy, x + 3, fy, glass_light)
    # crown
    c.fill_rect(x - 2, top - 2, x + 2, top, glass_dark)
    c.line(x, top - 2, x, top - 5, INK)
    # helipad — the dramatic cantilevered skydeck jutting off the right face
    # about 3/4 up: long flat disc, lit rim, dark underside, angled strut
    hy = top + 9
    deck = rgb(140, 152, 164)
    dark = rgb(64, 74, 86)
    c.fill_rect(x + 3, hy, x + 13, hy + 1, deck)
    c.line(x + 3, hy, x + 13, hy, rgb(196, 206, 216))
    c.line(x + 3, hy + 2, x + 13, hy + 2, dark)
    # the white H marking on the pad
    c.line(x + 7, hy, x + 7, hy + 1, WHITE)
    c.line(x + 9, hy, x + 9, hy + 1, WHITE)
    c.set(x + 8, hy + 1, WHITE)
    # angled support strut back to the shaft
    c.line(x + 5, hy + 3, x + 2, hy + 6, dark)
    c.set(x + 12, hy + 3, dark)
    # lobby podium
    c.fill_rect(x - 8, base - 4, x + 8, base, rgb(226, 230, 234))
    c.fill_rect(x - 7, base - 3, x + 7, base - 1, GLASS_DARK)

def draw_landmark81(c, x, base):
    """Landmark 81: supertall cluster of stepped tiers closing into a mast."""
    glass = rgb(88, 128, 168)
    glass_dark = rgb(62, 96, 132)
    glass_light = rgb(138, 180, 214)
    height = 46
    # central spine — full height, narrowing in tiers
    tiers = [
        (base, base - 12, 8),
        (base - 12, base - 24, 6),
        (base - 24, base - 36, 5),
        (base - 36, base - height, 3),
    ]
    for y0, y1, half in tiers:
        c.fill_rect(x - half, y1, x + half, y0, glass)
        c.fill_rect(x + half - 1, y1, x + half, y0, glass_dark)
    # stepped shoulder blocks flanking the spine
    c.fill_rect(x - 12, base - 6, x - 8, base, glass)
    c.fill_rect(x + 8, base - 6, x + 12, base, glass_dark)
    c.fill_rect(x - 10, base - 10, x - 7, base - 6, glass)
    c.fill_rect(x + 7, base - 10, x + 10, base - 6, glass_dark)
    c.fill_rect(x - 9, base - 16, x - 6, base - 10, glass)
    c.fill_rect(x + 6, base - 16, x + 9, base - 10, glass_dark)
    # glazing grid on the spine
    for fy in range(base - height + 2, base - 1, 4):
        c.line(x - 3, fy, x + 3, fy, glass_light)
    for dx in (-1, 1):
        c.line(x + dx, base - height + 1, x + dx, base - 2, glass_dark)
    # mast + beacon
    c.line(x, base - height, x, base - height - 4, INK)
    c.set(x, base - height - 5, rgb(226, 96, 96))

LANDMARKS = [
    ("notre-dame-cathedral-basilica", draw_notre_dame_saigon, 20),
    ("independence-palace", draw_independence_palace, 54),
    ("ben-thanh-market", draw_ben_thanh_market, 95),
    ("bitexco-financial-tower", draw_bitexco_tower, 138),
    ("landmark-81", draw_landmark81, 166),
]
