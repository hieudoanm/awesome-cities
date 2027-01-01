"""Shared East-Asian architecture builders for bespoke landmark modules.

Underscore-prefixed so the bespoke-module loader skips it — this is a
library, not a city module. Builders capture the regional grammar:
upturned eaves, tiered pagodas, hip-and-gable roofs, paifang gates —
parameterized so each city's portrait is distinct.
"""

from generate_capitals import GOLD, INK, rgb

# glazed roof palette
IMPERIAL_YELLOW = rgb(206, 166, 62)
TEMPLE_GREEN = rgb(78, 130, 88)
GREY_TILE = rgb(112, 110, 104)
RUST_TILE = rgb(150, 88, 58)
DARK_TILE = rgb(82, 80, 76)

# wall palette
RED_WALL = rgb(160, 62, 46)
WHITE_WALL = rgb(238, 236, 228)
RAMMED_EARTH = rgb(196, 164, 120)
STONE = rgb(198, 190, 172)


def shade(color, f):
    return rgb(
        min(255, int(color[0] * f)),
        min(255, int(color[1] * f)),
        min(255, int(color[2] * f)),
    )


def hip_roof(c, x0, x1, y, rise, color, ridge=True):
    """Broad chinese hip roof with lifted eave corners. The roof plane is
    a shallow trapezoid; corner tips flick upward one pixel."""
    xm = (x0 + x1) // 2
    c.fill_poly(
        [(x0, y), (xm, y - rise), (x1, y), (x1 - 1, y + 1), (x0 + 1, y + 1)],
        color,
    )
    # upturned eave tips
    c.set(x0, y - 1, color)
    c.set(x1, y - 1, color)
    # ridge line + end studs
    if ridge:
        rx = xm - (x1 - x0) // 4
        ry = y - rise + rise // 3
        c.line(rx, ry, xm + (x1 - x0) // 4, ry, shade(color, 0.72))
        c.set(xm - (x1 - x0) // 4 - 1, y - rise + rise // 3, GOLD)
        c.set(xm + (x1 - x0) // 4 + 1, y - rise + rise // 3, GOLD)


def pagoda(c, x, base, tiers, width, body, roof, taper=2):
    """Multi-eaved pagoda: stacked storeys, each narrower, with broad
    flying-eave roofs wider than the bodies they cap."""
    w = width
    y = base
    for t in range(tiers):
        body_h = 3
        # body with window slit
        c.fill_rect(x - w // 2, y - body_h, x + w // 2, y, body)
        c.set(x, y - body_h + 1, INK)
        y -= body_h
        # flying-eave roof — wider than the body
        rw = w // 2 + 2
        hip_roof(c, x - rw, x + rw, y, 2, roof, ridge=(t == tiers - 1))
        y -= 2
        w = max(2, w - taper)
    # finial mast
    c.line(x, y, x, y - 2, shade(roof, 0.6))
    c.set(x, y - 3, GOLD)


def temple_hall(c, x, base, width, body, roof, roof_rise=3, steps=True):
    """Chinese/japanese temple hall: heavy hip-and-gable roof dominating
    a columned body on a stone platform."""
    if steps:
        c.fill_rect(x - width // 2 - 1, base - 1, x + width // 2 + 1, base, STONE)
    top = base - 1
    body_h = 4
    c.fill_rect(x - width // 2, top - body_h, x + width // 2, top, body)
    # column rhythm
    for cx in range(x - width // 2 + 1, x + width // 2, 3):
        c.line(cx, top - body_h, cx, top, shade(body, 0.8))
    c.fill_rect(x - 1, top - 3, x, top, INK)
    hip_roof(c, x - width // 2 - 2, x + width // 2 + 2, top - body_h, roof_rise, roof)


def paifang(c, x, base, width, color=None, roof=None):
    color = color or RED_WALL
    roof = roof or IMPERIAL_YELLOW
    """Memorial arch: two pillars, two roofed lintels — the paifang /
    torii-like gateway."""
    half = width // 2
    for px in (x - half, x + half):
        c.fill_rect(px, base - 8, px + 1, base, color)
    # upper lintel + roof
    c.fill_rect(x - half - 1, base - 9, x + half + 2, base - 8, color)
    hip_roof(c, x - half - 2, x + half + 3, base - 9, 2, roof)
    # lower lintel
    c.fill_rect(x - half, base - 6, x + half + 1, base - 5, color)
    c.set(x, base - 7, GOLD)


def city_wall(c, x, base, width, height=6, gate=True):
    """Crenellated city wall section with an arched gate and a gate
    tower on top."""
    brick = rgb(150, 128, 102)
    c.fill_rect(x - width // 2, base - height, x + width // 2, base, brick)
    # crenellations
    for mx in range(x - width // 2, x + width // 2 + 1, 2):
        c.set(mx, base - height - 1, brick)
    c.line(x - width // 2, base, x + width // 2, base, shade(brick, 0.8))
    if gate:
        c.fill_rect(x - 1, base - 3, x + 1, base, INK)
        c.set(x - 1, base - 4, INK)
        c.set(x + 1, base - 4, INK)
        # gate tower
        c.fill_rect(x - 2, base - height - 4, x + 2, base - height, RED_WALL)
        hip_roof(c, x - 3, x + 3, base - height - 4, 2, GREY_TILE)


def tower_block(c, x, base, width, height, glass, accent=None, taper=None, crown=None):
    """Modern high-rise: glass curtain tower with vertical mullion
    rhythm. taper: 'needle' narrows toward top; crown: light cap."""
    y = base
    w = width
    for band in range(height):
        if taper == "needle":
            w = max(2, width - band * width // (height + 2))
        c.fill_rect(x - w // 2, y - 1, x + w // 2, y - 1, glass)
        if band % 3 == 1 and w > 2:
            c.set(x - w // 2, y - 1, shade(glass, 0.75))
            c.set(x + w // 2, y - 1, shade(glass, 0.75))
        y -= 1
    if crown == "spike":
        c.line(x, y, x, y - 3, accent or INK)
        c.set(x, y - 4, accent or GOLD)
    elif crown == "band" and accent:
        top_w = max(2, w)
        c.fill_rect(x - top_w // 2 - 1, y, x + top_w // 2 + 1, y, accent)


def stadium_bowl(c, x, base, width=28, roof_style="partial", shell=None, band=None):
    shell = shell or rgb(218, 212, 200)
    """Modern stadium ring: concrete tiers, partial or full roof shell,
    floodlight pylons. band colors the rim stripe."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    half = width // 2
    c.fill_rect(x - half, base - 6, x + half, base, concrete)
    c.line(x - half, base - 2, x + half, base - 2, dark)
    c.line(x - half, base - 4, x + half, base - 4, dark)
    if band:
        c.line(x - half, base - 5, x + half, base - 5, band)
    if roof_style == "partial":
        c.fill_rect(x - half + 1, base - 9, x + 2, base - 8, shell)
        c.line(x - half + 1, base - 9, x + 2, base - 9, dark)
    elif roof_style == "full":
        c.fill_rect(x - half, base - 9, x + half, base - 7, shell)
        c.line(x - half, base - 9, x + half, base - 9, dark)
    for fx in (x - half - 2, x + half + 2):
        c.line(fx, base, fx, base - 12, dark)
        c.fill_rect(fx - 1, base - 14, fx + 1, base - 12, rgb(240, 238, 230))


def museum_box(c, x, base, width, color, accent, roofline="flat"):
    """Civic museum: bold horizontal slab on a plinth, slit windows,
    optional pitched or curved roofline."""
    c.fill_rect(x - width // 2 - 1, base - 1, x + width // 2 + 1, base, STONE)
    c.fill_rect(x - width // 2, base - 7, x + width // 2, base - 1, color)
    # slit window band
    for wx in range(x - width // 2 + 2, x + width // 2 - 1, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 3, INK)
    if roofline == "pitch":
        c.fill_poly(
            [(x - width // 2, base - 7), (x, base - 10), (x + width // 2, base - 7)],
            accent,
        )
    elif roofline == "curve":
        for dx in range(-width // 2, width // 2 + 1):
            rise = 2 - abs(dx) * 2 // max(1, width // 2)
            c.line(x + dx, base - 7, x + dx, base - 7 - rise, accent)
    else:
        c.fill_rect(x - width // 2, base - 8, x + width // 2, base - 7, accent)
    c.fill_rect(x - 1, base - 3, x + 1, base - 1, INK)


def arch_bridge(c, x, base, width, arches, stone=None, water=True):
    stone = stone or rgb(200, 190, 172)
    """Multi-arched stone bridge over water."""
    dark = rgb(158, 148, 130)
    if water:
        c.fill_rect(
            x - width // 2 - 1, base - 1, x + width // 2 + 1, base, rgb(72, 116, 150)
        )
    c.fill_rect(x - width // 2, base - 4, x + width // 2, base - 2, stone)
    step = width // arches
    for i in range(arches):
        ax = x - width // 2 + step * i + step // 2
        c.fill_rect(
            ax - 1, base - 2, ax + 1, base - 1, rgb(72, 116, 150) if water else INK
        )
        c.set(ax - 1, base - 3, rgb(72, 116, 150) if water else INK)
        c.set(ax + 1, base - 3, rgb(72, 116, 150) if water else INK)
    c.fill_rect(x - width // 2, base - 5, x + width // 2, base - 4, stone)
    c.line(x - width // 2, base - 5, x + width // 2, base - 5, dark)


def cable_bridge(c, x, base, width, tower_h, cable_color=WHITE_WALL):
    """Modern cable-stayed bridge: twin towers, harp/fan cables, deck."""
    dark = rgb(120, 116, 110)
    deck = rgb(150, 146, 140)
    c.fill_rect(
        x - width // 2 - 1, base - 1, x + width // 2 + 1, base, rgb(72, 116, 150)
    )
    c.fill_rect(x - width // 2, base - 3, x + width // 2, base - 2, deck)
    for tx in (x - width // 4, x + width // 4):
        c.line(tx, base - 3, tx, base - tower_h, cable_color)
        c.line(tx + 1, base - 3, tx + 1, base - tower_h, cable_color)
        # fan cables
        for i in range(3):
            dy = tower_h - 2 - i * 2
            spread = 2 + i * 3
            c.line(tx - spread, base - 3, tx, base - dy, dark)
            c.line(tx + spread, base - 3, tx + 1, base - dy, dark)


def tv_tower(c, x, base, height, shaft, pod=True):
    """Lattice tv tower: tapering shaft, observation pod, antenna mast."""
    top = base - height
    c.fill_poly(
        [(x - 3, base), (x - 1, top + 4), (x + 1, top + 4), (x + 3, base)], shaft
    )
    # lattice cross-bracing
    for yy in range(base - 2, top + 4, -3):
        spread = 2 if yy < base - height // 2 else 3
        c.line(x - spread + 1, yy, x + spread - 1, yy - 1, shade(shaft, 0.75))
    if pod:
        c.fill_rect(x - 2, top + 2, x + 2, top + 4, shade(shaft, 1.2))
        c.line(x - 2, top + 3, x + 2, top + 3, INK)
    c.line(x, top + 2, x, top - 2, INK)
    c.set(x, top - 3, GOLD)


def mosque(c, x, base, dome_color, width=16):
    """Domed mosque with twin minarets — for hui-community mosques in the
    northwest."""
    c.fill_rect(x - width // 2, base - 6, x + width // 2, base, WHITE_WALL)
    for wx in range(x - width // 2 + 2, x + width // 2 - 1, 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, INK)
        c.set(wx, base - 5, INK)
    c.fill_circle(x, base - 8, 3, dome_color)
    c.set(x, base - 11, GOLD)
    for mx in (x - width // 2 - 2, x + width // 2 + 2):
        c.line(mx, base, mx, base - 10, WHITE_WALL)
        c.fill_circle(mx, base - 11, 1, dome_color)
        c.set(mx, base - 13, GOLD)


def church(c, x, base, body, spire_color, width=12):
    """Colonial-era church: gabled nave, single spire or twin towers."""
    c.fill_rect(x - width // 2, base - 6, x + width // 2, base, body)
    c.fill_poly(
        [(x - width // 2, base - 6), (x, base - 9), (x + width // 2, base - 6)],
        shade(body, 0.85),
    )
    c.fill_rect(x - 1, base - 12, x + 1, base - 6, body)
    c.fill_poly(
        [(x - 2, base - 12), (x, base - 15), (x + 2, base - 12)],
        spire_color,
    )
    c.set(x, base - 16, GOLD)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in (x - width // 2 + 2, x + width // 2 - 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, INK)
        c.set(wx, base - 5, INK)


def office_slab(c, x, base, width, height, color, lit=INK):
    """Government/office slab: horizontal block, regular window grid."""
    c.fill_rect(x - width // 2, base - height, x + width // 2, base, color)
    for wy in range(base - height + 2, base - 1, 3):
        for wx in range(x - width // 2 + 1, x + width // 2, 3):
            c.fill_rect(wx, wy, wx + 1, wy, lit)


def statue_on_plinth(c, x, base, figure_color, plinth_h=5):
    """Monumental statue on a tall plinth — the socialist-era figure."""
    stone = rgb(200, 192, 176)
    c.fill_rect(x - 2, base - plinth_h, x + 2, base, stone)
    c.fill_rect(x - 3, base - 1, x + 3, base, shade(stone, 0.85))
    # figure: torso + raised arm hint
    fy = base - plinth_h
    c.fill_rect(x - 1, fy - 3, x + 1, fy, figure_color)
    c.set(x, fy - 4, figure_color)
    c.set(x + 2, fy - 3, figure_color)


def gate_tower(c, x, base, width=7, tiers=2, body=None, roof=None):
    body = body or RED_WALL
    roof = roof or GREY_TILE
    """Multi-tier gate/drum/bell tower on a brick base with arch."""
    brick = rgb(150, 128, 102)
    c.fill_rect(x - width // 2 - 1, base - 3, x + width // 2 + 1, base, brick)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    y = base - 3
    w = width
    for _ in range(tiers):
        c.fill_rect(x - w // 2, y - 3, x + w // 2, y, body)
        c.set(x, y - 2, INK)
        hip_roof(c, x - w // 2 - 1, x + w // 2 + 1, y - 3, 2, roof)
        y -= 5
        w -= 2
    c.set(x, y - 1, GOLD)


def torii(c, x, base, color=None, width=10):
    color = color or rgb(190, 60, 40)
    """Japanese torii gate: curved top lintel, slightly splayed pillars."""
    half = width // 2
    for px in (x - half, x + half - 1):
        c.fill_rect(px, base - 7, px + 1, base, color)
    # curved kasagi top beam
    c.fill_rect(x - half - 1, base - 8, x + half + 1, base - 7, color)
    c.set(x - half - 2, base - 9, color)
    c.set(x + half + 2, base - 9, color)
    c.fill_rect(x - half - 1, base - 9, x + half + 1, base - 9, shade(color, 0.7))
    # lower beam
    c.fill_rect(x - half + 1, base - 5, x + half - 1, base - 4, color)


def castle_tenshu(c, x, base, tiers=3, width=10):
    """Japanese castle keep: white plaster tiers with black roofing on a
    stone wall base."""
    stone = rgb(150, 142, 128)
    c.fill_rect(x - width // 2 - 1, base - 2, x + width // 2 + 1, base, stone)
    y = base - 2
    w = width
    for _ in range(tiers):
        c.fill_rect(x - w // 2, y - 3, x + w // 2, y, WHITE_WALL)
        hip_roof(c, x - w // 2 - 1, x + w // 2 + 1, y - 3, 2, DARK_TILE)
        y -= 5
        w -= 2
    c.set(x, y - 1, GOLD)


def ferris_wheel(c, x, base, radius=9, rim=None):
    rim = rim or rgb(190, 60, 60)
    """Ferris wheel on support legs — rim circle, spokes, hub."""
    cy = base - radius - 1
    # support legs
    c.line(x - 3, base, x, cy, INK)
    c.line(x + 3, base, x, cy, INK)
    # rim — midpoint circle
    for dx in range(-radius, radius + 1):
        dy = int((radius * radius - dx * dx) ** 0.5)
        c.set(x + dx, cy - dy, rim)
        c.set(x + dx, cy + dy, rim)
    for dy in range(-radius, radius + 1):
        dx = int((radius * radius - dy * dy) ** 0.5)
        c.set(x - dx, cy + dy, rim)
        c.set(x + dx, cy + dy, rim)
    # spokes
    for d in range(1, radius - 1):
        c.set(x + d, cy - d, rim)
        c.set(x - d, cy - d, rim)
        c.set(x + d, cy + d, rim)
        c.set(x - d, cy + d, rim)
        c.set(x + d, cy, rim)
        c.set(x - d, cy, rim)
        c.set(x, cy + d, rim)
        c.set(x, cy - d, rim)
    c.fill_circle(x, cy, 1, GOLD)


def cliff_buddha(c, x, base, width=16, seated=True):
    """Giant buddha carved into a cliff face — the grotto icons of
    Yungang/Longmen/Leshan: cliff mass, niche, seated figure."""
    cliff = rgb(172, 140, 104)
    dark = rgb(132, 102, 72)
    half = width // 2
    c.fill_rect(x - half, base - 14, x + half, base, cliff)
    # cliff top irregularity
    for dx in range(-half, half + 1, 3):
        c.set(x + dx, base - 15, cliff)
    # the niche
    c.fill_rect(x - 3, base - 12, x + 3, base - 1, dark)
    # seated figure: head, shoulders, crossed legs
    c.set(x, base - 10, shade(cliff, 1.25))
    c.fill_rect(x - 1, base - 9, x + 1, base - 7, shade(cliff, 1.25))
    c.fill_rect(x - 2, base - 5, x + 2, base - 3, shade(cliff, 1.25))
    # side niches for attendants
    for nx in (x - half + 2, x + half - 2):
        c.fill_rect(nx, base - 8, nx + 1, base - 4, dark)


RED_BAND = rgb(190, 60, 50)


def lighthouse(c, x, base, height=13, bands=None):
    bands = bands or (WHITE_WALL, RED_BAND)
    """Banded lighthouse on rocks by the sea."""
    sea = rgb(72, 120, 158)
    c.fill_rect(x - 6, base - 1, x + 6, base, sea)
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, rgb(140, 132, 118))
    band_h = max(2, height // len(bands) // 1)
    y = base - 2
    w = 2
    for i in range(height // band_h + 1):
        col = bands[i % len(bands)]
        for yy in range(band_h):
            if y - yy < base - 2 - height:
                break
            spread = w if y - yy > base - height // 2 else max(1, w - 1)
            c.fill_rect(x - spread, y - yy, x + spread, y - yy, col)
        y -= band_h
    c.fill_rect(x - 1, base - 2 - height - 2, x + 1, base - 2 - height, INK)
    c.set(x, base - 2 - height - 3, GOLD)


def monument_column(c, x, base, height=13, color=None, star=True):
    """Memorial column/obelisk on a stepped plinth — the socialist
    monument type."""
    color = color or STONE
    c.fill_rect(x - 4, base - 1, x + 4, base, shade(color, 0.85))
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, color)
    for dy in range(height):
        spread = 1 if dy < height - 3 else 0
        c.fill_rect(x - spread, base - 2 - dy, x + spread, base - 2 - dy, color)
    if star:
        c.set(x, base - height - 3, GOLD)
    else:
        c.fill_poly(
            [
                (x - 1, base - height - 2),
                (x, base - height - 4),
                (x + 1, base - height - 2),
            ],
            shade(color, 0.8),
        )


def stilt_houses(c, x, base, width=16):
    """Hongya-cave style stilt houses climbing a hillside — stacked
    timber balconies with lit windows and roof tiers."""
    timber = rgb(146, 102, 66)
    dark = rgb(110, 74, 46)
    litwin = rgb(238, 196, 110)
    half = width // 2
    # stacked tiers climbing left-to-right
    for t in range(3):
        y0 = base - t * 5
        x0 = x - half + t * 3
        x1 = x + half - 1
        c.fill_rect(x0, y0 - 3, x1, y0, timber)
        for wx in range(x0 + 1, x1, 3):
            c.set(wx, y0 - 2, litwin)
        hip_roof(c, x0 - 1, x1 + 1, y0 - 3, 2, DARK_TILE, ridge=False)
    # stilts under the lowest tier
    for sx in range(x - half, x + half, 4):
        c.line(sx, base, sx, base + 1, dark)


def ancient_town(c, x, base, width=18):
    """Water-town skyline: whitewashed walls, dark tile roofs stepping at
    varied heights, a small arch bridge hint."""
    half = width // 2
    rng = [(4, 5), (3, 7), (5, 4), (3, 6)]
    pos = x - half
    i = 0
    while pos < x + half - 2:
        w, h = rng[i % len(rng)]
        w = min(w, x + half - pos)
        c.fill_rect(pos, base - h, pos + w - 1, base, WHITE_WALL)
        c.fill_poly(
            [(pos - 1, base - h), (pos + w // 2, base - h - 2), (pos + w, base - h)],
            DARK_TILE,
        )
        c.set(pos + 1, base - 2, INK)
        pos += w + 1
        i += 1


def grand_theatre(c, x, base, width=18, shell=None):
    shell = shell or WHITE_WALL
    """Modern grand theatre: sweeping curved shell — the harp-egg form."""
    half = width // 2
    dark = shade(shell, 0.8)
    for dx in range(-half, half + 1):
        rise = 7 - abs(dx) * 7 // max(1, half)
        c.line(x + dx, base, x + dx, base - rise, shell)
    for dx in range(-half + 1, half, 2):
        rise = 7 - abs(dx) * 7 // max(1, half)
        c.set(x + dx, base - rise + 1, dark)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def twin_pagodas(c, x, base, tiers=4, width=6, gap=6):
    """Twin pagodas side by side — sun/moon, east/west pairs."""
    for px in (x - gap // 2, x + gap // 2):
        pagoda(c, px, base, tiers, width, RED_WALL, GREY_TILE)


def big_wheel_tower(c, x, base):
    """Tianjin-Eye style: a ferris wheel straddling a bridge deck."""
    ferris_wheel(c, x, base - 2, 8, rgb(200, 200, 210))
    c.fill_rect(x - 10, base - 1, x + 10, base, rgb(150, 146, 140))
    c.fill_rect(x - 10, base, x + 10, base, rgb(72, 116, 150))
