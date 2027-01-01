"""Bespoke landmark portraits for Vienna."""

import math

from generate.landmark_kit import GLASS, GOLD, INK, paint_dome, rgb


def draw_stephansdom(c, x, base):
    """Stephansdom: the asymmetric Gothic cathedral — long steep roof with
    its colourful zigzag tile pattern, a small north cupola, and the very
    tall filigree south tower needle."""
    stone = rgb(178, 166, 142)
    dark = rgb(132, 120, 100)
    roof = rgb(62, 105, 82)
    roof_dark = rgb(42, 78, 62)
    tile_red = rgb(178, 83, 55)
    tile_gold = rgb(220, 174, 73)
    # low nave wall with buttress rhythm
    c.fill_rect(x - 17, base - 8, x + 7, base, stone)
    c.line(x - 17, base - 8, x - 17, base, dark)
    c.line(x + 7, base - 8, x + 7, base, dark)
    for bx in range(x - 15, x + 7, 5):
        c.line(bx, base - 7, bx, base, dark)
    # the vast steeply pitched roof mass
    c.fill_poly(
        [
            (x - 18, base - 8),
            (x - 12, base - 21),
            (x + 2, base - 21),
            (x + 8, base - 8),
        ],
        roof,
    )
    c.line(x - 12, base - 21, x + 2, base - 21, roof_dark)
    c.line(x - 18, base - 8, x - 12, base - 21, roof_dark)
    c.line(x + 8, base - 8, x + 2, base - 21, roof_dark)
    # zigzag glazed tiles — the roof's unmistakable mosaic
    for row in range(4):
        y = base - 11 - row * 3
        offset = -15 + row * 2
        for k in range(5):
            zx = x + offset + k * 4
            color = tile_gold if (k + row) % 2 == 0 else tile_red
            c.line(zx, y, zx + 1, y - 1, color)
            c.line(zx + 1, y - 1, zx + 2, y, color)
    # small north tower cupola at the left end
    c.fill_rect(x - 20, base - 15, x - 16, base, stone)
    c.line(x - 20, base - 15, x - 20, base, dark)
    paint_dome(c, x - 18, base - 15, 3, rgb(72, 132, 104), roof_dark)
    c.line(x - 18, base - 18, x - 18, base - 21, GOLD)
    # south tower: tall stone shaft with paired lancet openings
    tx = x + 12
    c.fill_rect(tx - 3, base - 32, tx + 3, base, stone)
    c.line(tx - 3, base - 32, tx - 3, base, dark)
    c.line(tx + 3, base - 32, tx + 3, base, dark)
    for wy in (base - 8, base - 15, base - 22):
        c.line(tx - 1, wy - 2, tx - 1, wy, INK)
        c.line(tx + 1, wy - 2, tx + 1, wy, INK)
    # openwork crown and steep needle
    c.fill_rect(tx - 4, base - 35, tx + 4, base - 32, stone)
    for wx in (tx - 2, tx, tx + 2):
        c.line(wx, base - 34, wx, base - 33, INK)
    for i in range(9):
        span = max(0, 3 - i // 2)
        y = base - 36 - i
        c.line(tx - span, y, tx + span, y, stone)
    c.line(tx, base - 45, tx, base - 48, dark)
    c.set(tx, base - 49, GOLD)


def draw_schonbrunn_palace(c, x, base):
    """Schönbrunn Palace: the wide imperial-yellow baroque facade — long
    repetitive wings, a taller central projection, triangular pediment,
    mansard roof strips and strict rows of white-framed windows."""
    yellow = rgb(226, 184, 78)
    dark = rgb(178, 136, 52)
    cream = rgb(246, 232, 190)
    slate = rgb(108, 99, 82)
    glass = rgb(74, 116, 142)
    width = 36
    x0 = x - width // 2
    # long symmetrical palace wings
    c.fill_rect(x0, base - 9, x0 + width, base, yellow)
    c.fill_rect(x0 + width - 4, base - 9, x0 + width, base, dark)
    # mansard roof strips and balustrade
    c.fill_rect(x0 - 1, base - 11, x0 + width + 1, base - 9, slate)
    for wx in range(x0, x0 + width + 1, 2):
        c.set(wx, base - 12, cream)
    # taller central projection
    c.fill_rect(x - 5, base - 13, x + 5, base, yellow)
    c.line(x - 5, base - 13, x - 5, base, dark)
    c.line(x + 5, base - 13, x + 5, base, dark)
    c.fill_rect(x - 6, base - 14, x + 6, base - 13, cream)
    c.fill_poly([(x - 5, base - 14), (x, base - 18), (x + 5, base - 14)], yellow)
    c.line(x - 5, base - 14, x, base - 18, dark)
    c.line(x, base - 18, x + 5, base - 14, dark)
    # central entrance arch and upper windows
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x, base - 5, INK)
    for wx in (x - 3, x, x + 3):
        c.fill_rect(wx - 1, base - 10, wx, base - 8, cream)
        c.set(wx - 1, base - 9, glass)
    # repetitive white-framed windows across both wings
    for wy in (base - 4, base - 7):
        for wx in range(x0 + 2, x0 + width - 1, 4):
            if x - 5 <= wx <= x + 5:
                continue
            c.fill_rect(wx, wy - 1, wx + 1, wy, cream)
            c.set(wx, wy - 1, glass)
    # corner pavilion emphasis
    for px in (x0, x0 + width - 3):
        c.fill_rect(px, base - 12, px + 3, base - 11, yellow)
        c.line(px, base - 12, px + 3, base - 12, cream)


def draw_hofburg_palace(c, x, base):
    """Hofburg Palace: the Michaelertrakt — a sweeping palace facade organized
    around the great verdigris dome, with a deep arched ceremonial entrance
    below and smaller copper roofs stepping away at the wings."""
    stone = rgb(224, 214, 190)
    dark = rgb(178, 166, 142)
    copper = rgb(82, 142, 112)
    copper_dark = rgb(58, 108, 86)
    width = 34
    x0 = x - width // 2
    # sweeping curved wings, stepped inward toward the dome
    c.fill_rect(x0, base - 7, x0 + width, base, stone)
    c.fill_rect(x0 + width - 4, base - 7, x0 + width, base, dark)
    c.fill_rect(x0 + 3, base - 9, x0 + width - 3, base - 7, stone)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    # small copper roof caps over the wings
    c.fill_rect(x0 + 1, base - 10, x0 + 8, base - 9, copper)
    c.fill_rect(x0 + width - 8, base - 10, x0 + width - 1, base - 9, copper)
    # central projecting rotunda base
    c.fill_rect(x - 7, base - 12, x + 7, base, stone)
    c.line(x - 7, base - 12, x - 7, base, dark)
    c.line(x + 7, base - 12, x + 7, base, dark)
    # ceremonial arch — the dark semicircular entry is the center of the facade
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.fill_circle(x, base - 5, 2, INK)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    # column rhythm and upper windows
    for wx in range(x - 5, x + 6, 2):
        c.line(wx, base - 11, wx, base - 8, dark)
    for wx in range(x0 + 2, x0 + width - 2, 4):
        if abs(wx - x) < 7:
            continue
        c.fill_rect(wx, base - 5, wx + 1, base - 3, INK)
        c.set(wx, base - 5, stone)
    # drum and the great green dome
    c.fill_rect(x - 4, base - 16, x + 4, base - 12, stone)
    c.line(x + 4, base - 16, x + 4, base - 12, dark)
    paint_dome(c, x, base - 16, 5, copper, copper_dark)
    c.fill_rect(x - 1, base - 23, x + 1, base - 21, stone)
    c.line(x, base - 23, x, base - 26, GOLD)


def draw_vienna_state_opera(c, x, base):
    """Vienna State Opera: neo-Renaissance opera house — rusticated stone
    base, five tall arched loggia openings, projecting central bay, broad
    hipped roof and small winged figures along the crown."""
    stone = rgb(218, 198, 164)
    dark = rgb(170, 150, 116)
    roof = rgb(112, 96, 78)
    width = 34
    x0 = x - width // 2
    # rusticated ground floor
    c.fill_rect(x0, base - 4, x0 + width, base, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.set(wx, base - 2, rgb(80, 68, 54))
    # piano nobile and arched loggia
    c.fill_rect(x0, base - 10, x0 + width, base - 4, stone)
    for ax in range(x - 10, x + 11, 5):
        c.fill_rect(ax, base - 8, ax + 2, base - 5, INK)
        c.fill_circle(ax + 1, base - 8, 1, INK)
        c.line(ax, base - 4, ax + 2, base - 4, dark)
    # pilasters and entablature
    for px in range(x0 + 1, x0 + width, 4):
        c.line(px, base - 10, px, base - 4, dark)
    c.fill_rect(x0 - 1, base - 12, x0 + width + 1, base - 10, stone)
    c.line(x0 - 1, base - 12, x0 + width + 1, base - 12, dark)
    # broad hipped roof, taller over the auditorium center
    c.fill_poly(
        [
            (x0 + 1, base - 12),
            (x0 + 5, base - 15),
            (x0 + width - 5, base - 15),
            (x0 + width - 1, base - 12),
        ],
        roof,
    )
    c.fill_rect(x - 8, base - 17, x + 8, base - 15, roof)
    c.line(x - 8, base - 17, x + 8, base - 17, dark)
    # small winged roof statues at the front corners and center
    for sx in (x - 13, x, x + 13):
        c.line(sx, base - 15, sx, base - 17, stone)
        c.line(sx - 1, base - 17, sx + 1, base - 17, stone)


def draw_wiener_riesenrad(c, x, base):
    """Wiener Riesenrad: the Prater Ferris wheel — a huge thin dark steel
    rim with radial spokes, red passenger cabins hung around the outside,
    and two splayed lattice supports meeting at the hub."""
    iron = rgb(58, 62, 68)
    dark = rgb(34, 38, 44)
    red = rgb(188, 48, 42)
    hub_y = base - 19
    radius = 15
    # splayed support legs and cross braces behind the wheel
    c.line(x - 9, base, x, hub_y, iron)
    c.line(x + 9, base, x, hub_y, iron)
    c.line(x - 6, base - 6, x + 6, base - 6, dark)
    c.line(x - 4, base - 11, x + 4, base - 11, dark)
    # rim as a dense sampled circle, with a second inner highlight line
    for i in range(96):
        angle = 2 * math.pi * i / 96
        px = x + int(round(math.cos(angle) * radius))
        py = hub_y + int(round(math.sin(angle) * radius))
        c.set(px, py, iron)
        if i % 2 == 0:
            ix = x + int(round(math.cos(angle) * (radius - 1)))
            iy = hub_y + int(round(math.sin(angle) * (radius - 1)))
            c.set(ix, iy, dark)
    # spokes every 30 degrees
    for degree in range(0, 360, 30):
        angle = math.radians(degree)
        ex = x + int(round(math.cos(angle) * (radius - 1)))
        ey = hub_y + int(round(math.sin(angle) * (radius - 1)))
        c.line(x, hub_y, ex, ey, iron)
    # hub axle
    c.fill_circle(x, hub_y, 2, dark)
    c.set(x, hub_y, rgb(190, 192, 194))
    # red cabins hanging outside the rim
    for degree in range(0, 360, 30):
        angle = math.radians(degree)
        cx = x + int(round(math.cos(angle) * (radius + 1)))
        cy = hub_y + int(round(math.sin(angle) * (radius + 1)))
        c.fill_rect(cx - 1, cy, cx + 1, cy + 2, red)
        c.line(cx - 1, cy, cx + 1, cy, dark)


BESPOKE = {
    "vienna": [
        ("stephansdom", draw_stephansdom, 20),
        ("schonbrunn-palace", draw_schonbrunn_palace, 56),
        ("hofburg-palace", draw_hofburg_palace, 94),
        ("vienna-state-opera", draw_vienna_state_opera, 130),
        ("wiener-riesenrad", draw_wiener_riesenrad, 162),
    ]
}
