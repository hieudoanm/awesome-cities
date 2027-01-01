"""Shared East Asian temple, pagoda, civic, and infrastructure drawing vocabulary."""

from generate.landmark_kit import GOLD, INK, rgb, shade


def upturned_roof(c, x, y, half, color, dark=None):
    """Chinese roof tier with deep eaves and lifted corners."""
    dark = dark or shade(color, 0.55)
    c.fill_poly(
        [(x - half - 2, y), (x - half + 1, y - 2), (x + half - 1, y - 2),
         (x + half + 2, y)], color
    )
    c.set(x - half - 2, y - 1, color)
    c.set(x + half + 2, y - 1, color)
    c.line(x - half + 1, y - 2, x + half - 1, y - 2, dark)
    c.set(x - half - 3, y - 1, dark)
    c.set(x + half + 3, y - 1, dark)


def chinese_pagoda(c, x, base, tiers=5, body=None, roof=None, width=6, slim=1):
    """Multi-storey East Asian pagoda with shrinking tiers and flying eaves."""
    body = body or rgb(166, 106, 66)
    roof = roof or rgb(72, 106, 91)
    y = base
    for i in range(tiers):
        w = max(2, width - i * slim)
        h = 3 if i else 4
        c.fill_rect(x - w, y - h, x + w, y, body)
        for wx in (x - max(1, w // 2), x + max(1, w // 2)):
            c.set(wx, y - h + 1, INK)
        upturned_roof(c, x, y - h, w + 1, roof)
        y -= h + 4
    c.line(x, y + 2, x, y - 2, GOLD)
    c.line(x - width, base, x + width, base, shade(body, 0.55))


def temple_hall(c, x, base, width=20, height=10, wall=None, roof=None, tiers=1):
    """Columned Chinese hall on a plinth with one or two broad tiled roofs."""
    wall = wall or rgb(168, 68, 48)
    roof = roof or rgb(67, 105, 88)
    half = width // 2
    c.fill_rect(x - half - 1, base - 1, x + half + 1, base, rgb(142, 134, 116))
    c.fill_rect(x - half, base - height, x + half, base, wall)
    for cx in range(x - half + 2, x + half, 5):
        c.line(cx, base - height, cx, base, shade(wall, 0.55))
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    yy = base - height
    for i in range(tiers):
        upturned_roof(c, x, yy, half + 2 - i * 3, roof)
        yy -= 4
    c.line(x, yy + 1, x, yy - 2, GOLD)
    c.line(x - half, base, x + half, base, shade(wall, 0.55))


def gate_tower(c, x, base, width=18, wall=None, roof=None, tiers=2):
    """Traditional city gate: masonry base with arched portal and roofed pavilion."""
    wall = wall or rgb(154, 75, 55)
    roof = roof or rgb(61, 96, 86)
    half = width // 2
    c.fill_rect(x - half, base - 8, x + half, base, shade(wall, 0.82))
    c.fill_poly([(x - 4, base), (x - 3, base - 5), (x + 3, base - 5), (x + 4, base)], INK)
    c.fill_rect(x - half + 2, base - 15, x + half - 2, base - 8, wall)
    for wx in (x - 4, x + 4):
        c.fill_rect(wx - 1, base - 13, wx + 1, base - 10, INK)
    yy = base - 15
    for i in range(tiers):
        upturned_roof(c, x, yy, half - 1 - i * 3, roof)
        yy -= 4
    c.line(x, yy + 1, x, yy - 2, GOLD)


def city_wall(c, x, base, width=28, height=8, stone=None, gatehouse=True):
    """Massive crenellated city wall with optional central gate tower."""
    stone = stone or rgb(145, 129, 103)
    dark = shade(stone, 0.55)
    half = width // 2
    c.fill_rect(x - half, base - height, x + half, base, stone)
    for bx in range(x - half, x + half + 1, 3):
        c.set(bx, base - height - 1, stone)
    for yy in range(base - height + 2, base, 3):
        c.line(x - half, yy, x + half, yy, dark)
    c.fill_poly([(x - 3, base), (x - 2, base - 4), (x + 2, base - 4), (x + 3, base)], INK)
    if gatehouse:
        gate_tower(c, x, base - height, width=11, wall=rgb(162, 72, 50), roof=rgb(68, 98, 82), tiers=1)
    c.line(x - half, base, x + half, base, dark)


def courtyard_house(c, x, base, width=25, wall=None, roof=None, hall=True):
    """Grey-brick walled courtyard residence with tiled wings and central hall."""
    wall = wall or rgb(172, 170, 154)
    roof = roof or rgb(74, 88, 88)
    half = width // 2
    c.fill_rect(x - half, base - 5, x + half, base, wall)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    upturned_roof(c, x, base - 5, half + 1, roof)
    if hall:
        temple_hall(c, x, base - 5, width=max(10, width - 12), height=5,
                    wall=shade(wall, 0.9), roof=roof, tiers=1)


def modern_museum(c, x, base, width=27, body=None, accent=None, mode="slab"):
    """Contemporary museum/cultural-center massing."""
    body = body or rgb(178, 174, 158)
    accent = accent or rgb(88, 112, 124)
    dark = shade(body, 0.55)
    half = width // 2
    if mode == "books":
        heights = (7, 10, 8, 6)
        offsets = (-10, -3, 4, 10)
        for ox, h in zip(offsets, heights):
            c.fill_rect(x + ox - 3, base - h, x + ox + 3, base, body)
            c.line(x + ox - 3, base - h, x + ox + 3, base - h, accent)
    elif mode == "angular":
        c.fill_poly([(x - half, base), (x - half + 2, base - 8),
                     (x - 2, base - 12), (x + half, base - 7), (x + half, base)], body)
        c.line(x - 2, base - 12, x + half, base - 7, accent)
    elif mode == "curved":
        c.fill_rect(x - half, base - 7, x + half, base, body)
        for ox, yy in [(-9, -8), (-4, -9), (2, -9), (8, -8)]:
            c.line(x + ox, base + yy, x + ox + 4, base + yy, accent)
    else:
        c.fill_rect(x - half, base - 8, x + half, base, body)
        c.fill_rect(x - half + 2, base - 10, x + half - 2, base - 8, accent)
    for wx in range(x - half + 3, x + half - 1, 5):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.line(x - half, base, x + half, base, dark)


def cable_bridge(c, x, base, width=30, deck=None, pylon=None, towers=2, arch=False, suspension=False):
    """Wide bridge: cable-stayed, suspension, or tied-arch silhouette."""
    deck = deck or rgb(112, 128, 138)
    pylon = pylon or rgb(176, 178, 168)
    half = width // 2
    dark = shade(deck, 0.55)
    c.line(x - half, base - 4, x + half, base - 4, deck)
    c.line(x - half, base, x + half, base, rgb(40, 104, 148))
    if suspension:
        ts = (x - 8, x + 8) if towers == 2 else (x,)
        for tx in ts:
            c.fill_rect(tx - 1, base - 22, tx + 1, base - 4, pylon)
        pts = []
        for px in range(x - half, x + half + 1):
            # high at the towers, dipping between them and at the outer anchorages
            tower_term = min(abs(px - tx) for tx in ts)
            cable_y = base - 21 + min(8, tower_term // 2)
            if px < min(ts) or px > max(ts):
                cable_y = base - 18 + min(5, abs(px - x) // 5)
            pts.append((px, cable_y))
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            c.line(x0, y0, x1, y1, pylon)
        for px, py in pts[::4]:
            c.line(px, py, px, base - 4, dark)
    elif arch:
        for px in range(x - half, x + half + 1):
            t = (px - x) / max(1, half)
            yy = base - 5 - int(11 * max(0, 1 - t * t))
            c.set(px, yy, pylon)
            if px % 4 == 0:
                c.line(px, yy, px, base - 4, dark)
    else:
        ts = (x - 8, x + 8) if towers == 2 else (x,)
        for tx in ts:
            c.fill_rect(tx - 1, base - 23, tx + 1, base - 4, pylon)
            c.line(tx - 2, base - 18, tx + 2, base - 18, pylon)
            for anchor in range(tx - 10, tx + 11, 5):
                if anchor != tx and x - half <= anchor <= x + half:
                    c.line(tx, base - 21, anchor, base - 4, dark)
    c.fill_rect(x - half, base - 3, x + half, base - 2, dark)


def memorial_column(c, x, base, stone=None, height=20, star=False):
    """Memorial monument with stepped plinth and tapering shaft."""
    stone = stone or rgb(168, 164, 148)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 6, base - 2, x + 6, base, stone)
    c.fill_rect(x - 4, base - 5, x + 4, base - 2, stone)
    c.fill_poly([(x - 2, base - 5), (x - 1, base - height), (x + 1, base - height),
                 (x + 2, base - 5)], stone)
    if star:
        c.fill_rect(x - 1, base - height - 2, x + 1, base - height, rgb(190, 44, 38))
        c.set(x - 2, base - height - 1, rgb(190, 44, 38))
        c.set(x + 2, base - height - 1, rgb(190, 44, 38))
    else:
        c.fill_poly([(x - 1, base - height), (x, base - height - 4),
                     (x + 1, base - height)], stone)
    c.line(x - 6, base, x + 6, base, dark)


def garden_pavilion(c, x, base, wall=None, roof=None, water=True):
    """Small lakeside pavilion and arched footbridge."""
    wall = wall or rgb(190, 176, 148)
    roof = roof or rgb(74, 101, 88)
    c.fill_rect(x - 5, base - 8, x + 5, base - 2, wall)
    for px in (x - 4, x, x + 4):
        c.line(px, base - 8, px, base - 2, INK)
    upturned_roof(c, x, base - 8, 7, roof)
    c.line(x, base - 14, x, base - 16, GOLD)
    if water:
        for bx in range(x - 14, x + 15):
            rise = 3 - abs(bx - x) // 5
            c.set(bx, base - rise, rgb(120, 106, 82))
        c.line(x - 14, base, x + 14, base, rgb(42, 114, 156))


def cliff_grotto(c, x, base, rock=None, niches=4):
    """Sandstone grotto cliff with recessed arched niches and Buddha silhouettes."""
    rock = rock or rgb(174, 125, 82)
    dark = shade(rock, 0.55)
    c.fill_poly([(x - 14, base), (x - 12, base - 22), (x - 2, base - 27),
                 (x + 10, base - 21), (x + 14, base)], rock)
    xs = [x - 8, x - 2, x + 5, x + 10][:niches]
    for nx in xs:
        c.fill_poly([(nx - 2, base - 7), (nx - 1, base - 13), (nx + 1, base - 13),
                     (nx + 2, base - 7)], INK)
        c.fill_rect(nx - 1, base - 10, nx + 1, base - 8, shade(rock, 1.12))
    c.line(x - 14, base, x + 14, base, dark)


def wind_turbine(c, x, base, height=18):
    """White three-blade wind turbine."""
    c.line(x, base, x, base - height, rgb(222, 226, 220))
    hub_y = base - height
    c.set(x, hub_y, rgb(222, 226, 220))
    c.line(x, hub_y, x, hub_y - 5, rgb(222, 226, 220))
    c.line(x, hub_y, x - 5, hub_y + 3, rgb(222, 226, 220))
    c.line(x, hub_y, x + 5, hub_y + 3, rgb(222, 226, 220))
