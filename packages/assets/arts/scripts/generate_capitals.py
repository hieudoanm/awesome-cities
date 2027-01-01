#!/usr/bin/env python3
"""Generate 180x60 colored pixel-art scenes for the awesome-cities corpus.

The renderer uses only integer coordinates and nearest-neighbor pixels. Each output is
a transparent-background RGBA PNG: the skyline silhouette touches the bottom edge and
everything behind the buildings stays fully transparent.
"""

import argparse
import json
import random
import re
import struct
import unicodedata
import zlib
from pathlib import Path

W, H = 180, 60
BASE_Y = H - 1  # buildings touch the bottom edge; no ground strip
ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "cities"


def rgb(r, g, b, a=255):
    return (r, g, b, a)


def shade(color, factor):
    """Scale an rgb tuple by factor, clamped: <1 darkens toward black for
    shadow faces, >1 lightens toward white for lit faces."""
    r, g, b = color[0], color[1], color[2]
    return (
        min(255, int(r * factor)),
        min(255, int(g * factor)),
        min(255, int(b * factor)),
        color[3],
    )


INK = rgb(31, 42, 55)
WHITE = rgb(250, 252, 255)
CLOUD = rgb(246, 251, 255)
CLOUD_SHADE = rgb(215, 232, 242)
SUN = rgb(255, 213, 77)
SUN_EDGE = rgb(245, 166, 47)
STONE = rgb(190, 151, 101)
STONE_DARK = rgb(119, 88, 59)
SAND = rgb(220, 183, 105)
SAND_DARK = rgb(177, 132, 73)
BRICK = rgb(159, 82, 62)
ROOF = rgb(69, 94, 101)
GOLD = rgb(228, 175, 55)
GLASS = rgb(75, 153, 190)
GLASS_LIGHT = rgb(151, 215, 232)
GLASS_DARK = rgb(39, 94, 132)
CONCRETE = rgb(170, 178, 178)
CONCRETE_DARK = rgb(105, 116, 120)
GREEN = rgb(62, 132, 83)
DARK_GREEN = rgb(35, 88, 59)
WATER = rgb(35, 117, 177)
WATER_DARK = rgb(20, 80, 137)
WATER_LIGHT = rgb(96, 181, 219)
RED = rgb(196, 55, 55)
BLUE = rgb(63, 105, 174)


class Canvas:
    def __init__(self):
        self.pixels = bytearray(W * H * 4)

    def set(self, x, y, color):
        x = int(round(x))
        y = int(round(y))
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 4
            self.pixels[i : i + 4] = bytes(color)

    def line(self, x0, y0, x1, y1, color):
        x0 = int(round(x0))
        y0 = int(round(y0))
        x1 = int(round(x1))
        y1 = int(round(y1))
        dx = abs(x1 - x0)
        sx = 1 if x0 < x1 else -1
        dy = -abs(y1 - y0)
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def fill_rect(self, x0, y0, x1, y1, color):
        for y in range(max(0, int(y0)), min(H - 1, int(y1)) + 1):
            for x in range(max(0, int(x0)), min(W - 1, int(x1)) + 1):
                self.set(x, y, color)

    def rect(self, x0, y0, x1, y1, color):
        self.line(x0, y0, x1, y0, color)
        self.line(x1, y0, x1, y1, color)
        self.line(x1, y1, x0, y1, color)
        self.line(x0, y1, x0, y0, color)

    def fill_poly(self, points, color):
        pts = [(int(round(x)), int(round(y))) for x, y in points]
        min_y = max(0, min(y for _, y in pts))
        max_y = min(H - 1, max(y for _, y in pts))
        for y in range(min_y, max_y + 1):
            nodes = []
            j = len(pts) - 1
            for i, (xi, yi) in enumerate(pts):
                xj, yj = pts[j]
                if (yi < y and yj >= y) or (yj < y and yi >= y):
                    nodes.append(int(xi + (y - yi) / (yj - yi) * (xj - xi)))
                j = i
            nodes.sort()
            for k in range(0, len(nodes) - 1, 2):
                for x in range(nodes[k], nodes[k + 1] + 1):
                    self.set(x, y, color)

    def circle(self, cx, cy, r, color):
        x = int(r)
        y = 0
        err = 0
        while x >= y:
            for px, py in [
                (x, y),
                (y, x),
                (-y, x),
                (-x, y),
                (-x, -y),
                (-y, -x),
                (y, -x),
                (x, -y),
            ]:
                self.set(cx + px, cy + py, color)
            y += 1
            if err <= 0:
                err += 2 * y + 1
            if err > 0:
                x -= 1
                err -= 2 * x + 1

    def fill_circle(self, cx, cy, r, color):
        for y in range(-int(r), int(r) + 1):
            span = int((r * r - y * y) ** 0.5)
            self.line(cx - span, cy + y, cx + span, cy + y, color)

    def fill_ellipse(self, cx, cy, rx, ry, color):
        for yy in range(-ry, ry + 1):
            if ry:
                span = int(rx * ((1 - (yy / ry) ** 2) ** 0.5))
                self.line(cx - span, cy + yy, cx + span, cy + yy, color)

    def write_png(self, path):
        raw = b"".join(
            b"\x00" + self.pixels[y * W * 4 : (y + 1) * W * 4] for y in range(H)
        )

        def chunk(tag, payload):
            return (
                struct.pack(">I", len(payload))
                + tag
                + payload
                + struct.pack(">I", zlib.crc32(tag + payload) & 0xFFFFFFFF)
            )

        png = b"\x89PNG\r\n\x1a\n"
        png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 6, 0, 0, 0))
        png += chunk(b"IDAT", zlib.compress(raw, 9))
        png += chunk(b"IEND", b"")
        Path(path).write_bytes(png)


def slugify(name):
    normalized = (
        unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii")
    )
    out = []
    dash = False
    for ch in normalized.lower():
        if ch.isalnum():
            out.append(ch)
            dash = False
        elif not dash:
            out.append("-")
            dash = True
    return "".join(out).strip("-")


def building_colors(env):
    if env in {"desert", "savanna", "dry"}:
        return [
            rgb(191, 155, 99),
            rgb(174, 138, 91),
            rgb(207, 174, 116),
            rgb(154, 112, 78),
        ]
    if env in {"mountain", "snow"}:
        return [
            rgb(133, 153, 159),
            rgb(154, 170, 173),
            rgb(111, 136, 145),
            rgb(184, 194, 194),
        ]
    if env in {"tropical", "island", "forest"}:
        return [
            rgb(91, 137, 132),
            rgb(111, 151, 139),
            rgb(78, 119, 116),
            rgb(139, 163, 148),
        ]
    if env in {"hills", "plains"}:
        return [
            rgb(112, 139, 128),
            rgb(134, 151, 136),
            rgb(99, 125, 121),
            rgb(151, 159, 143),
        ]
    return [
        rgb(103, 137, 157),
        rgb(126, 153, 169),
        rgb(91, 121, 147),
        rgb(147, 166, 178),
    ]


def draw_roof(c, x, top, bw, color, rng):
    """Add small roof silhouettes without overwhelming the landmark layer."""
    right = min(x + bw, W - 1)
    style = rng.choices(
        ["flat", "stepped", "pitched", "antenna", "dome"],
        weights=[46, 18, 16, 12, 8],
        k=1,
    )[0]
    dark = CONCRETE_DARK
    if style == "flat":
        if rng.random() < 0.65:
            c.line(x, top, right, top, dark)
        # rooftop clutter — the water tanks and plant boxes that make a roof
        # read as a roof instead of the top of a slab
        if bw >= 6 and top >= 3 and rng.random() < 0.5:
            clutter_x = x + rng.randint(1, max(1, bw - 4))
            c.fill_rect(clutter_x, top - 2, clutter_x + 1, top, shade(color, 0.6))
        if bw >= 7 and top >= 4 and rng.random() < 0.3:
            tank_x = x + rng.randint(1, max(1, bw - 3))
            c.fill_rect(tank_x, top - 3, tank_x + 2, top, CONCRETE_DARK)
    elif style == "stepped" and bw >= 6 and top >= 3:
        inset = 2 if bw >= 8 else 1
        c.fill_rect(x + inset, top - 2, right - inset, top, color)
        c.line(x + inset, top - 2, right - inset, top - 2, dark)
    elif style == "pitched" and bw >= 5 and top >= 4:
        mid = x + bw // 2
        c.fill_poly([(x, top), (mid, top - 3), (right, top)], ROOF)
    elif style == "antenna" and top >= 5:
        antenna_x = x + bw // 2
        c.line(antenna_x, top, antenna_x, top - 4, dark)
        c.set(antenna_x, top - 5, RED)
    elif style == "dome" and bw >= 7 and top >= 4:
        mid = x + bw // 2
        c.fill_ellipse(mid, top, max(2, bw // 3), 3, color)
        c.line(mid, top - 3, mid, top - 5, GOLD)


def window_color(rng):
    if rng.random() < 0.18:
        return rgb(255, 214, 124)
    return GLASS_LIGHT


def draw_skyline(c, env, features, rng, landmark_xs=None):
    modern = bool(
        {
            "towers",
            "skyscraper",
            "twintowers",
            "needle",
            "mbs",
            "flame",
            "orb_tower",
            "tv_tower",
        }
        & set(features)
    )
    colors = building_colors(env)
    # landmarks stand proud: filler towers thin out around the positions the
    # feature layer will occupy, and occasional gaps open elsewhere — the
    # fabric frames the monuments instead of walling them in
    if landmark_xs is None:
        landmark_xs = positions_for(min(len(features), 5)) if features else []
    x = 2
    while x < W - 4:
        bw = rng.randint(5, 10)
        near_landmark = any(abs((x + bw // 2) - lx) < 15 for lx in landmark_xs)
        gap_chance = 0.45 if near_landmark else 0.10
        if rng.random() < gap_chance:
            x += bw + rng.randint(2, 5)
            continue
        bh = rng.randint(10, 24) + (rng.randint(6, 18) if modern else 0)
        if near_landmark:
            bh = min(bh, rng.randint(8, 15))
        top = BASE_Y - bh
        color = rng.choice(colors)
        right = min(x + bw, W - 1)
        # setback silhouette on tall towers: the upper third steps narrower,
        # the art-deco taper that keeps a row of slabs from reading identical
        if bh >= 26 and bw >= 7:
            step_in = 1 if bw < 9 else 2
            notch = bh // 3
            c.fill_rect(x + step_in, top, right - step_in, top + notch, color)
            c.fill_rect(x, top + notch + 1, right, BASE_Y, color)
        else:
            c.fill_rect(x, top, right, BASE_Y, color)
        # shadow face: the rightmost columns fall a half-tone darker, an
        # instant sense of light direction across the whole skyline
        shadow = shade(color, 0.72)
        if right - x >= 4:
            c.fill_rect(right - 1, top + 1, right, BASE_Y, shadow)
        draw_roof(c, x, top, bw, color, rng)
        # windows: aligned storeys with a per-building vertical phase, denser
        # fill, and an occasional fully-lit column for sparkle
        lit_column = rng.randint(0, 2) if bw >= 6 else -1
        for column_index, wx in enumerate(range(x + 2, x + bw - 1, 3)):
            for wy in range(top + 3, BASE_Y - 2, 4):
                if column_index == lit_column or rng.random() < 0.55:
                    c.set(wx, wy, window_color(rng))
                    if rng.random() < 0.2:
                        c.set(wx, wy + 1, window_color(rng))
        x += bw + rng.randint(1, 4)


def draw_tree(c, x, y, palm=False):
    if palm:
        trunk = rgb(121, 82, 50)
        trunk_dark = rgb(94, 62, 36)
        c.line(x, y, x + 1, y - 8, trunk)
        c.line(x + 1, y, x + 1, y - 8, trunk)
        # ring ridges up the trunk — the palm's segmented bark
        for ry in (y - 2, y - 4, y - 6):
            c.set(x, ry, trunk_dark)
        # coconuts tucked under the crown
        c.set(x, y - 7, rgb(88, 58, 32))
        c.set(x + 2, y - 7, rgb(88, 58, 32))
        for dx, dy, color in [
            (-6, -1, DARK_GREEN),
            (-4, -4, GREEN),
            (0, -5, DARK_GREEN),
            (4, -4, GREEN),
            (6, -1, DARK_GREEN),
        ]:
            c.line(x + 1, y - 8, x + dx, y - 8 + dy, color)
            c.line(x + 1, y - 7, x + dx + 1, y - 7 + dy, color)
    else:
        c.fill_rect(x - 1, y - 5, x, y, rgb(104, 69, 43))
        c.line(x - 1, y - 2, x, y - 4, rgb(80, 51, 30))
        c.set(x - 1, y, rgb(80, 51, 30))
        c.fill_circle(x, y - 8, 4, GREEN)
        c.fill_circle(x - 3, y - 6, 3, DARK_GREEN)
        c.fill_circle(x + 3, y - 6, 3, DARK_GREEN)
        c.fill_circle(x, y - 5, 2, rgb(38, 96, 60))
        # leaf-cluster dithering: bright flecks on the lit upper-left, deep
        # shadow flecks lower-right — flat circles become foliage
        for hx, hy in [(-1, -10), (2, -8), (-3, -7), (1, -11), (-2, -9), (0, -7)]:
            c.set(x + hx, y + hy, rgb(96, 160, 96))
        for hx, hy in [(3, -6), (1, -5), (-4, -5), (2, -10)]:
            c.set(x + hx, y + hy, rgb(26, 84, 48))


def draw_bush(c, x, y):
    c.fill_circle(x - 3, y - 1, 2, DARK_GREEN)
    c.fill_circle(x, y - 2, 3, GREEN)
    c.fill_circle(x + 3, y - 1, 2, DARK_GREEN)
    c.fill_rect(x - 5, y - 1, x + 5, y, DARK_GREEN)
    # sunlit leaf flecks on the dome, shadow flecks near the ground
    for hx, hy in [(-2, -3), (0, -4), (2, -3), (-4, -2)]:
        c.set(x + hx, y + hy, rgb(92, 158, 94))
    for hx in (-3, 0, 3):
        c.set(x + hx, y, rgb(22, 66, 38))


def draw_cactus(c, x, y):
    cactus = rgb(55, 132, 82)
    c.fill_rect(x - 1, y - 9, x + 1, y, cactus)
    c.fill_rect(x - 5, y - 6, x - 3, y - 4, cactus)
    c.line(x - 3, y - 4, x - 1, y - 4, cactus)
    c.fill_rect(x + 3, y - 7, x + 5, y - 5, cactus)
    c.line(x + 1, y - 5, x + 3, y - 5, cactus)
    c.set(x, y - 10, rgb(91, 164, 96))
    c.set(x, y - 11, rgb(226, 96, 122))
    for sy in (y - 8, y - 5, y - 2):
        c.set(x - 2, sy, rgb(91, 164, 96))
        c.set(x + 2, sy, rgb(91, 164, 96))


def draw_rock(c, x, y):
    c.fill_poly(
        [(x - 5, y), (x - 3, y - 3), (x + 1, y - 4), (x + 5, y)],
        rgb(126, 119, 105),
    )
    c.line(x - 3, y - 2, x + 2, y - 2, rgb(101, 95, 84))
    c.line(x - 2, y - 3, x + 1, y - 3, rgb(158, 150, 134))
    c.line(x - 1, y - 2, x - 1, y - 1, rgb(101, 95, 84))


def draw_pine(c, x, y, snow=False):
    """Conifer: layered triangular boughs over a short trunk — the tree of
    mountain, snow and northern forest scenes."""
    trunk = rgb(96, 64, 40)
    bough = rgb(34, 94, 58)
    bough_dark = rgb(24, 72, 45)
    c.fill_rect(x, y - 4, x + 1, y, trunk)
    rows = [(y - 5, 5), (y - 7, 4), (y - 9, 3), (y - 11, 2), (y - 13, 1)]
    for row_y, half in rows:
        for dx in range(-half, half + 1):
            color = bough if dx <= 0 else bough_dark
            c.set(x + dx, row_y, color)
            if half > 1:
                c.set(x + dx, row_y + 1, color)
    c.set(x, y - 14, bough)
    if snow:
        for hx, hy in [(0, -14), (-2, -11), (1, -9), (-3, -7), (2, -7)]:
            c.set(x + hx, y + hy, WHITE)


def draw_dead_tree(c, x, y):
    """Bare spreading branches — dry-season and desert scrubland."""
    bark = rgb(112, 88, 62)
    dark = rgb(88, 68, 47)
    c.line(x, y, x, y - 7, bark)
    c.line(x, y - 4, x - 4, y - 8, bark)
    c.line(x - 4, y - 8, x - 6, y - 8, dark)
    c.line(x - 4, y - 8, x - 5, y - 10, dark)
    c.line(x, y - 5, x + 4, y - 9, bark)
    c.line(x + 4, y - 9, x + 6, y - 8, dark)
    c.line(x + 4, y - 9, x + 4, y - 11, dark)
    c.line(x, y - 7, x - 1, y - 10, bark)
    c.set(x + 1, y, dark)


def draw_flowers(c, x, y):
    """A small patch of wildflowers on green stems."""
    stem = rgb(46, 118, 60)
    petals = [
        rgb(226, 84, 92),
        rgb(246, 205, 82),
        rgb(178, 124, 220),
        rgb(238, 238, 240),
    ]
    # leafy base first so the patch reads as a plant, not floating dots
    for bx in range(x - 5, x + 6):
        c.set(bx, y, stem)
    c.set(x - 3, y - 1, stem)
    c.set(x + 3, y - 1, stem)
    c.set(x, y - 1, stem)
    for i, (dx, height) in enumerate([(-4, 3), (-1, 4), (1, 3), (4, 4), (2, 2)]):
        c.line(x + dx, y, x + dx, y - height, stem)
        color = petals[i % len(petals)]
        # two-petal blooms: a bright pair at the stem tip
        c.set(x + dx, y - height - 1, color)
        c.set(x + dx - 1, y - height, color)
        c.set(x + dx + 1, y - height, shade(color, 0.85))


def draw_grass(c, x, y):
    green = rgb(64, 148, 72)
    dark = rgb(42, 110, 52)
    for dx, height, color in [
        (-4, 3, dark),
        (-2, 4, green),
        (0, 5, green),
        (2, 4, green),
        (4, 3, dark),
    ]:
        c.line(
            x + dx,
            y,
            x + dx + (1 if dx < 0 else -1 if dx > 0 else 0),
            y - height,
            color,
        )


def draw_streetlamp(c, x, y):
    pole = rgb(52, 58, 66)
    lamp = rgb(255, 214, 124)
    glow = rgb(255, 233, 164)
    c.line(x, y, x, y - 10, pole)
    c.line(x - 1, y, x + 1, y, rgb(36, 40, 48))
    c.line(x, y - 10, x + 3, y - 10, pole)
    # cobra head: dark housing over a bright lamp, glow pooling underneath
    c.line(x + 2, y - 10, x + 4, y - 10, rgb(36, 40, 48))
    c.fill_rect(x + 2, y - 9, x + 4, y - 9, lamp)
    c.set(x + 3, y - 8, glow)
    c.set(x + 2, y - 7, glow)
    c.set(x + 3, y - 7, glow)
    c.set(x + 4, y - 7, glow)
    c.set(x + 3, y - 6, glow)


def draw_bench(c, x, y):
    wood = rgb(146, 100, 58)
    wood_dark = rgb(110, 74, 42)
    iron = rgb(44, 48, 56)
    # backrest: two horizontal slats with air between them, held by the end frames
    c.line(x - 5, y - 7, x + 5, y - 7, wood)
    c.line(x - 5, y - 6, x + 5, y - 6, wood_dark)
    c.line(x - 5, y - 5, x + 5, y - 5, wood)
    # seat slats with a gap so it reads as slats, not a crate
    c.line(x - 5, y - 3, x + 5, y - 3, wood)
    c.line(x - 5, y - 2, x + 5, y - 2, wood_dark)
    # cast-iron end frames: back legs rise into the backrest posts, front
    # legs drop from the seat edge, feet touch the ground
    for sx in (x - 5, x + 5):
        c.line(sx, y - 7, sx, y, iron)
        c.line(sx + (1 if sx < x else -1), y - 2, sx + (1 if sx < x else -1), y, iron)
        c.set(sx, y - 8, iron)


def draw_bin(c, x, y):
    body = rgb(70, 98, 74)
    dark = rgb(52, 74, 56)
    # domed lid overhanging the body, ribbed sides, recessed top opening
    c.fill_rect(x - 2, y - 5, x + 2, y, body)
    c.fill_rect(x - 3, y - 6, x + 3, y - 5, dark)
    c.set(x, y - 7, dark)
    c.line(x - 2, y, x + 2, y, dark)
    for rx in (x - 1, x + 1):
        c.line(rx, y - 4, rx, y - 1, dark)
    c.set(x, y - 5, rgb(28, 42, 32))
    c.set(x - 2, y - 5, rgb(96, 126, 98))


def draw_signpost(c, x, y):
    post = rgb(96, 104, 112)
    board = rgb(42, 110, 170)
    board_dark = rgb(28, 78, 124)
    c.line(x, y, x, y - 10, post)
    c.line(x - 1, y, x + 1, y, rgb(70, 76, 84))
    # top arrow pointing right — long board with a small triangular tip
    c.fill_rect(x - 1, y - 10, x + 5, y - 9, board)
    c.fill_poly([(x + 5, y - 10), (x + 7, y - 9), (x + 5, y - 8)], board)
    c.line(x - 1, y - 8, x + 5, y - 8, board_dark)
    for bx in range(x, x + 4):
        c.set(bx, y - 9, WHITE)
    # lower arrow pointing left, well separated
    c.fill_rect(x - 5, y - 6, x + 1, y - 5, rgb(196, 55, 55))
    c.fill_poly([(x - 5, y - 6), (x - 7, y - 5), (x - 5, y - 4)], rgb(196, 55, 55))
    c.line(x - 5, y - 4, x + 1, y - 4, rgb(140, 38, 38))
    for bx in range(x - 4, x):
        c.set(bx, y - 5, WHITE)


def draw_flagpole(c, x, y):
    c.line(x, y, x, y - 14, rgb(160, 168, 176))
    c.set(x, y - 15, rgb(200, 206, 212))
    flag = rgb(196, 55, 55)
    c.fill_rect(x + 1, y - 14, x + 6, y - 12, flag)
    c.set(x + 6, y - 11, flag)
    c.set(x + 1, y - 13, WHITE)
    c.set(x + 2, y - 13, WHITE)


def draw_fountain(c, x, y):
    stone = rgb(178, 182, 188)
    stone_dark = rgb(140, 144, 150)
    water = rgb(120, 190, 228)
    spray = rgb(208, 236, 250)
    # octagonal basin: thick rim with shading, bright water surface inside
    c.fill_rect(x - 6, y - 2, x + 6, y, stone)
    c.set(x - 7, y - 1, stone)
    c.set(x + 7, y - 1, stone)
    c.line(x - 6, y - 2, x + 6, y - 2, stone_dark)
    c.line(x - 6, y, x + 6, y, stone_dark)
    c.fill_rect(x - 5, y - 1, x + 5, y - 1, water)
    for sx in (-4, -1, 2, 4):
        c.set(x + sx, y - 1, spray)
    # central pedestal with a small upper tier
    c.fill_rect(x - 1, y - 4, x + 1, y - 2, stone)
    c.line(x - 2, y - 4, x + 2, y - 4, stone_dark)
    c.fill_rect(x - 2, y - 5, x + 2, y - 5, stone)
    # the jet: a bright column breaking into spray and fall arcs
    c.line(x, y - 6, x, y - 9, spray)
    c.set(x, y - 10, spray)
    c.set(x - 1, y - 9, spray)
    c.set(x + 1, y - 9, spray)
    c.set(x - 2, y - 8, water)
    c.set(x + 2, y - 8, water)
    c.set(x - 3, y - 6, water)
    c.set(x + 3, y - 6, water)


def draw_car(c, x, y, color=None):
    color = color or RED
    dark = shade(color, 0.68)
    light = shade(color, 1.18)
    # lower body with a darker sill line, upper glasshouse stepping back at
    # both ends — the two-box sedan silhouette
    c.fill_rect(x - 5, y - 3, x + 5, y - 1, color)
    c.line(x - 5, y - 1, x + 5, y - 1, dark)
    c.line(x - 5, y - 3, x + 5, y - 3, light)
    c.fill_rect(x - 3, y - 5, x + 2, y - 4, color)
    # glass band: front and rear pillars frame a continuous window strip
    c.fill_rect(x - 2, y - 5, x + 1, y - 4, GLASS_LIGHT)
    c.set(x - 3, y - 4, GLASS_LIGHT)
    c.set(x + 2, y - 4, GLASS_LIGHT)
    c.line(x - 2, y - 5, x + 1, y - 5, shade(GLASS_LIGHT, 1.2))
    # wheels as chunky pairs tucked under the body
    for wx in (x - 3, x + 3):
        c.fill_rect(wx - (1 if wx > x else 0), y - 1, wx + (0 if wx > x else 1), y, INK)
    # headlight and taillight
    c.set(x + 5, y - 3, rgb(255, 226, 128))
    c.set(x - 5, y - 3, rgb(196, 42, 48))


def draw_boat(c, x, y):
    hull = rgb(128, 77, 48)
    c.fill_poly(
        [(x - 8, y - 2), (x + 8, y - 2), (x + 5, y), (x - 5, y)],
        hull,
    )
    c.line(x - 7, y - 2, x + 7, y - 2, rgb(96, 55, 32))
    c.line(x - 5, y - 1, x + 5, y - 1, rgb(96, 55, 32))
    # plank lines and a lighter gunwale give the hull its wooden read
    for px_ in (-2, 2):
        c.set(x + px_, y - 1, rgb(105, 62, 38))
    c.line(x - 8, y - 2, x + 8, y - 2, rgb(170, 110, 70))
    c.line(x, y - 2, x, y - 11, INK)
    c.set(x + 1, y - 12, RED)
    c.line(x + 1, y - 12, x + 3, y - 11, RED)
    c.fill_poly([(x + 1, y - 11), (x + 1, y - 3), (x + 7, y - 3)], WHITE)
    c.fill_poly([(x - 1, y - 10), (x - 1, y - 3), (x - 6, y - 3)], CLOUD_SHADE)
    c.line(x - 1, y - 6, x - 5, y - 4, rgb(226, 232, 240))
    c.line(x + 1, y - 7, x + 5, y - 4, rgb(226, 232, 240))


def draw_bus(c, x, y, color=None):
    color = color or rgb(219, 128, 43)
    dark = shade(color, 0.66)
    light = shade(color, 1.15)
    c.fill_rect(x - 7, y - 6, x + 7, y - 1, color)
    # roof highlight and skirt shading give the slab its volume
    c.line(x - 7, y - 6, x + 7, y - 6, light)
    c.line(x - 7, y - 1, x + 7, y - 1, dark)
    # big windshield at the nose, then a rhythm of passenger windows
    c.fill_rect(x + 5, y - 5, x + 6, y - 3, GLASS_LIGHT)
    for wx in range(x - 5, x + 4, 3):
        c.fill_rect(wx, y - 5, wx + 1, y - 4, GLASS_LIGHT)
    # waist band and door seam
    c.line(x - 7, y - 3, x + 7, y - 3, dark)
    c.line(x + 4, y - 6, x + 4, y - 1, INK)
    # chunky wheel pairs
    for wx in (x - 5, x + 4):
        c.fill_rect(wx, y - 1, wx + 1, y, INK)
    c.set(x + 7, y - 2, rgb(255, 226, 128))
    c.set(x - 7, y - 2, rgb(196, 42, 48))


def draw_doubledecker(c, x, y):
    red = rgb(196, 42, 48)
    dark = rgb(146, 28, 34)
    c.fill_rect(x - 7, y - 8, x + 7, y - 1, red)
    # roof highlight, skirt shading, white band between the decks
    c.line(x - 7, y - 8, x + 7, y - 8, rgb(226, 96, 100))
    c.line(x - 7, y - 1, x + 7, y - 1, dark)
    for wx in range(x - 5, x + 5, 3):
        c.fill_rect(wx, y - 7, wx + 1, y - 6, GLASS_LIGHT)
        c.fill_rect(wx, y - 4, wx + 1, y - 3, GLASS_LIGHT)
    # driver's cab glass at the lower nose
    c.set(x + 6, y - 4, GLASS_LIGHT)
    c.set(x + 6, y - 3, GLASS_LIGHT)
    c.line(x - 7, y - 5, x + 7, y - 5, WHITE)
    # grille and chunky wheel pairs
    c.set(x + 7, y - 1, INK)
    for wx in (x - 5, x + 4):
        c.fill_rect(wx, y - 1, wx + 1, y, INK)
    c.set(x + 7, y - 2, rgb(255, 226, 128))


def draw_taxi(c, x, y, color=None):
    color = color or rgb(242, 201, 57)
    draw_car(c, x, y, color)
    c.fill_rect(x - 1, y - 6, x + 1, y - 6, INK)
    for dx in (-4, -1, 2, 4):
        c.set(x + dx, y - 2, INK)


def draw_tuktuk(c, x, y, body=None):
    body = body or rgb(49, 116, 173)
    roof = rgb(240, 189, 65)
    dark = shade(body, 0.66)
    # canvas roof with its slight overhang — the tuktuk signature
    c.fill_rect(x - 3, y - 6, x + 3, y - 5, roof)
    c.set(x - 4, y - 5, roof)
    c.set(x + 4, y - 5, roof)
    c.line(x - 3, y - 6, x + 3, y - 6, shade(roof, 1.15))
    # open cabin: dark interior behind the windshield pillar
    c.fill_rect(x - 3, y - 4, x + 3, y - 1, body)
    c.fill_rect(x - 2, y - 4, x + 1, y - 2, dark)
    c.fill_rect(x + 2, y - 4, x + 3, y - 2, GLASS_LIGHT)
    c.line(x - 3, y - 1, x + 3, y - 1, dark)
    # single front wheel centered, two rears at the corners
    c.set(x + 3, y, INK)
    c.set(x + 2, y, INK)
    c.set(x - 3, y, INK)
    c.set(x - 2, y, INK)
    c.set(x + 3, y - 3, rgb(255, 226, 128))


def draw_scooter(c, x, y):
    teal = rgb(38, 130, 140)
    # wheels first: chunky paired pixels front and back
    c.fill_rect(x - 4, y - 1, x - 3, y, INK)
    c.fill_rect(x + 3, y - 1, x + 4, y, INK)
    # vespa silhouette: curved front leg shield rising to the handlebar,
    # low floorboard, stepped seat over the rear wheel
    c.line(x + 3, y - 1, x + 2, y - 4, teal)
    c.set(x + 2, y - 5, INK)
    c.line(x - 2, y - 1, x + 2, y - 1, teal)
    c.fill_rect(x - 3, y - 3, x - 1, y - 2, teal)
    c.line(x - 3, y - 3, x - 1, y - 3, INK)
    # rider seated upright: dark jacket, small bright helmet flush on top,
    # arm reaching forward to the handlebar
    c.fill_rect(x - 2, y - 6, x - 1, y - 4, rgb(52, 76, 110))
    c.fill_rect(x - 2, y - 8, x - 1, y - 7, rgb(238, 238, 240))
    c.set(x - 1, y - 8, rgb(210, 214, 220))
    c.line(x - 1, y - 5, x + 1, y - 4, rgb(52, 76, 110))


def draw_bicycle(c, x, y):
    frame = rgb(196, 60, 50)
    # paired wheel pixels front and back — chunky enough to read as tires
    c.fill_rect(x - 4, y - 1, x - 3, y, INK)
    c.fill_rect(x + 2, y - 1, x + 3, y, INK)
    # diamond frame in red so it separates from the black wheels
    c.line(x - 3, y - 1, x, y - 3, frame)
    c.line(x + 2, y - 1, x, y - 3, frame)
    c.line(x - 3, y - 1, x + 2, y - 1, frame)
    c.line(x + 2, y - 1, x + 1, y - 4, INK)
    c.set(x, y - 4, INK)
    # rider hunched forward over the bars
    c.fill_rect(x - 1, y - 6, x, y - 4, rgb(62, 92, 128))
    c.set(x + 1, y - 5, rgb(62, 92, 128))
    c.set(x, y - 7, rgb(226, 178, 132))
    c.set(x + 1, y - 7, rgb(226, 178, 132))


def draw_jeepney(c, x, y):
    silver = rgb(196, 204, 208)
    chrome = rgb(232, 238, 242)
    c.fill_rect(x - 8, y - 5, x + 8, y - 1, silver)
    # long hood at the nose — the jeepney's unmistakable frontage
    c.fill_rect(x + 8, y - 3, x + 10, y - 1, silver)
    c.line(x + 8, y - 3, x + 10, y - 3, chrome)
    c.fill_rect(x + 9, y - 2, x + 10, y - 2, INK)
    c.set(x + 10, y - 3, rgb(255, 226, 128))
    # open side windows — dark glass with chrome dividers
    for wx in range(x - 6, x + 6, 3):
        c.fill_rect(wx, y - 4, wx + 1, y - 3, GLASS_DARK)
    # the flamboyant trim: red waist band, blue roof stripe, crown ornament
    c.line(x - 8, y - 2, x + 8, y - 2, rgb(214, 48, 49))
    c.line(x - 8, y - 6, x + 8, y - 6, rgb(45, 112, 178))
    c.set(x + 6, y - 7, rgb(240, 200, 70))
    c.line(x - 8, y - 5, x - 8, y - 1, chrome)
    # chunky wheels under both ends
    c.fill_rect(x - 7, y - 1, x - 6, y, INK)
    c.fill_rect(x + 5, y - 1, x + 6, y, INK)


def draw_tram(c, x, y, color=None):
    color = color or rgb(228, 175, 55)
    dark = shade(color, 0.64)
    c.fill_rect(x - 8, y - 7, x + 8, y - 1, color)
    c.line(x - 8, y - 7, x + 8, y - 7, shade(color, 1.15))
    c.line(x - 8, y - 1, x + 8, y - 1, dark)
    for wx in range(x - 6, x + 6, 4):
        c.fill_rect(wx, y - 6, wx + 2, y - 4, GLASS_LIGHT)
    # big front windshield at the nose
    c.fill_rect(x + 6, y - 6, x + 7, y - 4, GLASS_LIGHT)
    # waist band and door seams
    c.line(x - 8, y - 2, x + 8, y - 2, INK)
    c.line(x - 1, y - 7, x - 1, y - 1, dark)
    # pantograph: proper diamond shape reaching up to the wire
    c.line(x - 1, y - 8, x + 1, y - 10, INK)
    c.line(x + 3, y - 8, x + 1, y - 10, INK)
    c.line(x + 1, y - 10, x + 2, y - 11, INK)
    # bogie wheel pairs at both ends
    for wx in (x - 6, x + 5):
        c.fill_rect(wx, y - 1, wx + 1, y, INK)


def draw_pickup(c, x, y, color=None):
    color = color or rgb(232, 236, 238)
    dark = shade(color, 0.72)
    # nose right: hood, tall cab with glass, then the open bed with a dark
    # interior and a visible rear wheel pair
    c.fill_rect(x + 3, y - 3, x + 6, y - 1, color)
    c.fill_rect(x, y - 5, x + 3, y - 1, color)
    c.fill_rect(x + 1, y - 4, x + 2, y - 3, GLASS_LIGHT)
    c.line(x + 3, y - 3, x + 6, y - 3, dark)
    # bed walls with hollow dark interior
    c.fill_rect(x - 6, y - 3, x - 1, y - 1, color)
    c.fill_rect(x - 5, y - 4, x - 1, y - 3, dark)
    c.line(x - 6, y - 4, x - 6, y - 3, color)
    # wheel arches and chunky wheels
    for wx in (x - 4, x + 4):
        c.fill_rect(wx - 1, y - 1, wx + 1, y, INK)
    c.set(x + 6, y - 2, rgb(255, 226, 128))
    c.set(x - 6, y - 2, rgb(196, 42, 48))


def draw_phonebox(c, x, y):
    red = rgb(176, 32, 40)
    dark = rgb(132, 22, 30)
    glass = rgb(238, 231, 213)
    # K2 kiosk: domed roof stepping in, glazing bars grid, solid door bottom
    c.fill_rect(x - 2, y - 8, x + 2, y, red)
    c.set(x - 1, y - 9, red)
    c.set(x, y - 9, red)
    c.set(x + 1, y - 9, red)
    c.set(x, y - 10, red)
    c.line(x - 2, y - 8, x + 2, y - 8, dark)
    # window grid: cream panes in two columns with a red mullion
    for wy in (y - 7, y - 5):
        c.set(x - 1, wy, glass)
        c.set(x + 1, wy, glass)
    c.set(x - 1, y - 6, glass)
    c.set(x + 1, y - 6, glass)
    # door: lower solid panel with a tiny handle
    c.fill_rect(x - 1, y - 3, x + 1, y - 1, dark)
    c.set(x + 1, y - 2, rgb(240, 210, 120))
    c.line(x - 2, y, x + 2, y, dark)


def draw_postbox(c, x, y, color=None):
    color = color or rgb(196, 42, 48)
    dark = shade(color, 0.66)
    # pillar box: domed cap, black posting aperture, collection-times plate,
    # base rim — the british silhouette even at five pixels
    c.fill_rect(x - 1, y - 5, x + 1, y, color)
    c.line(x - 1, y, x + 1, y, dark)
    c.set(x - 1, y - 6, color)
    c.set(x, y - 6, color)
    c.set(x + 1, y - 6, color)
    c.set(x, y - 7, shade(color, 1.2))
    c.line(x - 1, y - 4, x + 1, y - 4, INK)
    c.set(x, y - 3, rgb(255, 230, 150))
    c.set(x - 1, y - 5, shade(color, 1.15))


def draw_hydrant(c, x, y):
    red = rgb(210, 60, 48)
    dark = rgb(156, 40, 34)
    brass = rgb(240, 210, 90)
    # flanged base, barrel body, side nozzle caps, domed bonnet with brass nut
    c.line(x - 2, y, x + 2, y, dark)
    c.fill_rect(x - 1, y - 4, x + 1, y - 1, red)
    c.line(x - 1, y - 1, x + 1, y - 1, dark)
    c.set(x - 2, y - 3, red)
    c.set(x + 2, y - 3, red)
    c.set(x - 2, y - 2, dark)
    c.set(x + 2, y - 2, dark)
    c.set(x - 1, y - 5, red)
    c.set(x, y - 5, red)
    c.set(x + 1, y - 5, red)
    c.set(x, y - 6, brass)
    c.set(x - 1, y - 4, rgb(238, 130, 110))


def draw_vendingmachine(c, x, y):
    body = rgb(214, 64, 56)
    dark = rgb(150, 38, 36)
    glass = rgb(158, 206, 228)
    # red body with a darker plinth, lit glass front showing two rows of
    # tiny colorful drinks, white brand band across the top
    c.fill_rect(x - 2, y - 9, x + 2, y - 1, body)
    c.line(x - 2, y, x + 2, y, rgb(40, 44, 52))
    c.line(x - 2, y - 9, x + 2, y - 9, rgb(240, 244, 248))
    c.line(x - 2, y - 1, x + 2, y - 1, dark)
    c.fill_rect(x - 1, y - 7, x, y - 3, glass)
    drinks = [
        rgb(240, 180, 60), rgb(90, 190, 110), rgb(240, 240, 240), rgb(90, 140, 220)
    ]
    for i, wy in enumerate((y - 7, y - 5)):
        for j, wx in enumerate((x - 1, x)):
            c.set(wx, wy, drinks[(i * 2 + j) % len(drinks)])
    c.line(x - 1, y - 4, x, y - 4, rgb(240, 250, 252))
    # dispensing slot and coin panel
    c.fill_rect(x - 1, y - 2, x + 1, y - 2, rgb(40, 44, 52))
    c.set(x + 1, y - 6, rgb(30, 34, 40))
    c.set(x + 1, y - 4, rgb(240, 210, 90))


def draw_trafficlight(c, x, y):
    housing = rgb(34, 38, 46)
    c.line(x, y, x, y - 8, rgb(90, 96, 104))
    c.line(x - 1, y, x + 1, y, rgb(70, 76, 84))
    # three-lamp head with visor shadows over each lamp; red lit bright,
    # amber and green dark-but-present, the way a stopped light reads
    c.fill_rect(x - 1, y - 12, x + 1, y - 8, housing)
    c.line(x - 1, y - 12, x + 1, y - 12, rgb(18, 20, 26))
    c.set(x, y - 11, rgb(255, 88, 70))
    c.set(x, y - 10, rgb(120, 88, 30))
    c.set(x, y - 9, rgb(40, 96, 52))
    c.set(x - 1, y - 12, rgb(60, 66, 76))
    c.set(x, y - 13, rgb(60, 66, 76))


def draw_lantern(c, x, y):
    red = rgb(224, 60, 52)
    red_dark = rgb(168, 38, 36)
    gold = rgb(245, 196, 66)
    glow = rgb(255, 150, 110)
    # bracket arm out from the post, lantern hanging from its end
    c.line(x, y, x, y - 10, INK)
    c.line(x, y - 10, x + 4, y - 10, INK)
    c.line(x + 4, y - 10, x + 4, y - 9, INK)
    # gold caps top and bottom, ribbed round body, warm-lit center
    c.line(x + 3, y - 8, x + 5, y - 8, gold)
    lx = x + 4
    # hand-built roundness: rows widen toward the middle, rib lines at the
    # edges, warm glow down the center column
    c.line(lx - 1, y - 7, lx + 1, y - 7, red)
    c.line(lx - 2, y - 6, lx + 2, y - 6, red)
    c.line(lx - 2, y - 5, lx + 2, y - 5, red)
    c.line(lx - 2, y - 4, lx + 2, y - 4, red)
    c.line(lx - 1, y - 3, lx + 1, y - 3, red)
    for ry in (y - 6, y - 5, y - 4):
        c.set(lx - 2, ry, red_dark)
        c.set(lx + 2, ry, red_dark)
        c.set(lx, ry, glow)
    c.line(x + 3, y - 2, x + 5, y - 2, gold)
    # tassel
    c.line(lx, y - 1, lx, y, red)


def draw_airplane(c, x, y):
    """Jet airliner in side view, nose right; y is the fuselage center line."""
    body = rgb(236, 240, 244)
    belly = rgb(178, 190, 200)
    fin = rgb(196, 55, 55)
    # fuselage three rows tall with a tapered nose cone and tail cone
    c.fill_rect(x - 7, y - 1, x + 4, y + 1, body)
    c.line(x - 7, y + 1, x + 4, y + 1, belly)
    c.set(x + 5, y - 1, body)
    c.set(x + 5, y, body)
    c.set(x + 6, y, body)
    c.set(x + 5, y + 1, belly)
    c.set(x - 8, y, body)
    c.set(x - 8, y + 1, belly)
    # cockpit glass and a row of passenger windows
    c.set(x + 4, y - 1, GLASS_DARK)
    c.set(x + 3, y - 1, GLASS_DARK)
    for wx in range(x - 5, x + 2, 2):
        c.set(wx, y - 1, GLASS_DARK)
    # tail fin sweeping up at the rear, horizontal stabilizer below it
    c.line(x - 7, y - 2, x - 5, y - 5, fin)
    c.line(x - 8, y - 2, x - 7, y - 4, fin)
    c.set(x - 5, y - 5, fin)
    c.line(x - 8, y - 1, x - 11, y - 3, body)
    # main wing sweeping down-back from the fuselage, engine pod on it
    c.fill_poly(
        [(x + 1, y + 1), (x - 1, y + 1), (x - 5, y + 5), (x - 3, y + 5)],
        body,
    )
    c.fill_rect(x - 3, y + 3, x - 1, y + 4, belly)
    c.set(x - 3, y + 4, rgb(120, 132, 144))


def draw_helicopter(c, x, y):
    """Light helicopter, nose right; y is the skid line."""
    body = rgb(214, 84, 60)
    dark = rgb(31, 42, 55)
    # wide main rotor disc on its mast — the single most important read
    c.line(x - 8, y - 9, x + 6, y - 9, dark)
    c.line(x - 1, y - 8, x - 1, y - 6, dark)
    # cabin: rounded body with a big bubble canopy glass at the nose
    c.fill_rect(x - 3, y - 5, x + 1, y - 2, body)
    c.fill_rect(x + 1, y - 5, x + 2, y - 2, GLASS_LIGHT)
    c.set(x + 3, y - 4, GLASS_LIGHT)
    c.set(x + 3, y - 3, GLASS_LIGHT)
    c.line(x - 3, y - 5, x + 1, y - 5, shade(body, 1.15))
    # tail boom tapering back, vertical fin, small tail rotor cross
    c.line(x - 4, y - 4, x - 9, y - 5, body)
    c.line(x - 4, y - 3, x - 9, y - 4, shade(body, 0.7))
    c.line(x - 9, y - 6, x - 9, y - 3, body)
    c.line(x - 10, y - 4, x - 8, y - 4, dark)
    c.set(x - 9, y - 4, dark)
    # skids on struts
    c.line(x - 2, y - 1, x - 2, y, dark)
    c.line(x + 1, y - 1, x + 1, y, dark)
    c.line(x - 4, y, x + 3, y, dark)


def draw_motorcycle(c, x, y):
    frame = rgb(196, 55, 55)
    frame_dark = rgb(148, 36, 40)
    leathers = rgb(40, 48, 60)
    # wheels stay visible: everything else lives above the tire rows
    c.fill_rect(x - 4, y - 1, x - 3, y, INK)
    c.fill_rect(x + 2, y - 1, x + 3, y, INK)
    # frame rail bridging the wheels, tank hump, kicked-up tail cowl
    c.line(x - 2, y - 2, x + 1, y - 2, frame)
    c.set(x, y - 3, frame)
    c.set(x - 1, y - 3, frame)
    c.set(x - 2, y - 3, frame_dark)
    c.set(x - 3, y - 2, frame_dark)
    # nose fairing over the front wheel and the fork angling to its axle
    c.line(x + 1, y - 3, x + 2, y - 2, frame)
    c.line(x + 1, y - 3, x + 2, y - 1, INK)
    c.set(x, y - 4, INK)
    # rider in the racer crouch: torso leaning forward along the tank,
    # bright full-face helmet low over the bars
    c.line(x - 2, y - 4, x, y - 4, leathers)
    c.set(x - 2, y - 5, leathers)
    c.set(x + 1, y - 5, rgb(232, 238, 242))
    c.set(x + 1, y - 4, rgb(210, 216, 222))
    c.line(x - 3, y - 4, x - 2, y - 3, leathers)
    c.set(x + 1, y - 8, GLASS_DARK)


VEHICLE_DRAW = {
    "car": draw_car,
    "bus": draw_bus,
    "doubledecker": draw_doubledecker,
    "taxi": draw_taxi,
    "tuktuk": lambda c, x, y: draw_tuktuk(c, x, y, rgb(49, 116, 173)),
    "rickshaw": lambda c, x, y: draw_tuktuk(c, x, y, rgb(60, 60, 64)),
    "scooter": draw_scooter,
    "bicycle": draw_bicycle,
    "jeepney": draw_jeepney,
    "tram": draw_tram,
    "pickup": draw_pickup,
    "motorcycle": draw_motorcycle,
}

STREET_DRAW = {
    "streetlamp": draw_streetlamp,
    "bench": draw_bench,
    "bin": draw_bin,
    "signpost": draw_signpost,
    "flagpole": draw_flagpole,
    "fountain": draw_fountain,
    "phonebox": draw_phonebox,
    "postbox_red": lambda c, x, y: draw_postbox(c, x, y, rgb(196, 42, 48)),
    "postbox_yellow": lambda c, x, y: draw_postbox(c, x, y, rgb(240, 196, 60)),
    "postbox_blue": lambda c, x, y: draw_postbox(c, x, y, rgb(50, 84, 160)),
    "hydrant": draw_hydrant,
    "vendingmachine": draw_vendingmachine,
    "trafficlight": draw_trafficlight,
    "lantern": draw_lantern,
}


def draw_waves(c, rng):
    for x in (12, 44, 76, 108, 140, 166):
        y = H - 2 - (x // 32) % 2
        length = 4 + rng.randint(0, 3)
        c.line(x, y, min(W - 1, x + length), y, WATER_LIGHT)
        if x + 7 < W:
            c.set(x + 7, min(H - 1, y + 1), WATER_DARK)


def artifact_positions(rng, inner_left, inner_right):
    """Choose deterministic side positions while varying which inner side is used."""
    positions = [8, 171]
    if rng.random() < 0.75:
        positions.append(inner_left if rng.random() < 0.5 else inner_right)
    return positions


def draw_backdrop(c, env, rng):
    """Distant landforms visible above the skyline without filling the sky."""
    base = BASE_Y
    if env in {"mountain", "snow"}:
        mountain = rgb(104, 128, 139)
        mountain_dark = rgb(75, 101, 113)
        for left, peak, height in [(-24, 34, 39), (54, 100, 31), (116, 158, 35)]:
            c.fill_poly(
                [(left, base), (peak, base - height), (peak + 54, base)],
                mountain,
            )
            c.fill_poly(
                [
                    (peak - 5, base - height + 8),
                    (peak, base - height),
                    (peak + 5, base - height + 8),
                ],
                WHITE,
            )
            c.line(peak, base - height, peak + 22, base - 5, mountain_dark)
    elif env in {"hills", "forest"}:
        hill = rgb(68, 114, 82)
        c.fill_poly([(-20, base), (35, base - 22), (95, base)], hill)
        c.fill_poly([(70, base), (132, base - 18), (202, base)], rgb(83, 128, 91))
    elif env in {"desert", "savanna", "dry"}:
        dune = rgb(205, 166, 94)
        c.fill_poly([(-15, base), (42, base - 13), (105, base)], dune)
        c.fill_poly([(82, base), (143, base - 10), (205, base)], rgb(187, 145, 82))


def draw_foreground(c, env, rng):
    """Add small environmental artifacts in front of the skyline.

    These details sit between the generic buildings and the landmark layer, so
    authored landmarks can still overdraw them when they share the same x range.
    """
    base = H - 1
    water_envs = {"river", "canal", "sea", "harbor", "lake"}
    arid_envs = {"desert", "savanna", "dry"}
    green_envs = {"forest", "hills", "mountain", "plains", "snow"}
    tropical_envs = {"tropical", "island"}

    if env in arid_envs:
        for x in artifact_positions(rng, 28, 150):
            draw_cactus(c, x, base)
        draw_rock(c, rng.choice([48, 132]), base)
        if rng.random() < 0.5:
            draw_dead_tree(c, rng.choice([35, 145]), base)
        else:
            draw_bush(c, rng.choice([35, 145]), base)
    elif env in tropical_envs:
        for x in artifact_positions(rng, 27, 153):
            draw_tree(c, x, base, palm=True)
        draw_bush(c, rng.choice([48, 132]), base)
        if rng.random() < 0.5:
            draw_flowers(c, rng.choice([60, 120]), base)
    elif env in green_envs:
        coniferous = env in {"mountain", "snow", "forest"}
        for x in artifact_positions(rng, 28, 151):
            if coniferous and rng.random() < 0.65:
                draw_pine(c, x, base, snow=env == "snow")
            else:
                draw_tree(c, x, base)
        draw_bush(c, rng.choice([46, 134]), base)
        if rng.random() < 0.5:
            draw_flowers(c, rng.choice([60, 118]), base)
        if rng.random() < 0.5:
            draw_grass(c, rng.choice([75, 105]), base)
    else:
        draw_tree(c, 8, base)
        draw_tree(c, 171, base)
        if rng.random() < 0.4:
            draw_grass(c, rng.choice([60, 120]), base)

    if env in water_envs:
        draw_waves(c, rng)


def windows(c, x0, y0, x1, y1, step=4, color=GLASS_LIGHT):
    for x in range(x0, x1 + 1, step):
        for y in range(y0, y1 + 1, step):
            c.set(x, y, color)


def feature_aqueduct(c, x, base, rng):
    """Roman-tier arches — Segovia, Nîmes. The voids are the point: light
    passes through the arches, so the pillars stand alone and only the arch
    caps are filled."""
    stone = rgb(204, 180, 138)
    stone_dark = rgb(168, 145, 106)
    span = 7
    left = x - 14
    right = x + 14
    lower_top = base - 15
    upper_top = base - 24
    # lower arcade: 2px pillars; arch caps curve into the voids
    for px in range(left, right + 1, span):
        c.fill_rect(px, lower_top, px + 1, base, stone)
        cap = [
            (px + 2, lower_top + 2),
            (px + 3, lower_top + 1),
            (px + 4, lower_top + 1),
            (px + 5, lower_top + 2),
        ]
        for cx, cy in cap:
            c.set(cx, cy, stone)
        c.set(px + 2, lower_top + 3, stone)
        c.set(px + 5, lower_top + 3, stone)
    c.fill_rect(left, lower_top, right, lower_top + 1, stone)
    # upper arcade: smaller, same rhythm
    for px in range(left, right + 1, span):
        c.fill_rect(px, upper_top, px + 1, lower_top - 1, stone)
        for cx, cy in [
            (px + 2, upper_top + 2),
            (px + 3, upper_top + 1),
            (px + 4, upper_top + 1),
            (px + 5, upper_top + 2),
        ]:
            c.set(cx, cy, stone)
    c.fill_rect(left, upper_top, right, upper_top + 1, stone)
    c.fill_rect(left, upper_top - 1, right, upper_top - 1, stone_dark)
    # weathered foot shadow
    for px in range(left, right + 1, span):
        c.set(px, base, stone_dark)
        c.set(px + 1, base, stone_dark)


def feature_stilthouse(c, x, base, rng):
    """Stilt houses of the water villages — SE Asia, Melanesia, the Amazon."""
    wood = rgb(146, 100, 58)
    dark = rgb(104, 69, 43)
    roof = rgb(168, 84, 52)
    left, right = x - 12, x + 12
    floor = base - 6
    for sx in range(left + 1, right, 4):
        c.line(sx, base, sx, floor, dark)
    c.fill_rect(left, floor - 5, right, floor, wood)
    for wx in range(left + 2, right - 1, 5):
        c.fill_rect(wx, floor - 4, wx + 1, floor - 3, rgb(58, 44, 32))
    c.fill_poly([(left - 1, floor - 5), (x, floor - 11), (right + 1, floor - 5)], roof)
    c.line(left, floor - 5, x, floor - 11, dark)
    c.line(x, floor - 11, right, floor - 5, dark)
    c.set(x, floor - 12, roof)


def feature_adobe(c, x, base, rng):
    """Mudbrick massing with protruding vigas — the Sahel, the Maghreb,
    the American Southwest."""
    mud = rgb(196, 148, 94)
    dark = rgb(150, 106, 62)
    left, right = x - 10, x + 10
    height = 14
    c.fill_rect(left, base - height, right, base, mud)
    c.fill_rect(left + 2, base - height - 4, right - 4, base - height, mud)
    c.fill_rect(x + 2, base - height + 2, x + 8, base - height - 1, mud)
    for bx in range(left + 1, right, 4):
        c.set(bx, base - height - 1, dark)
    for wx, wy, ww in [
        (x - 6, base - 8, 2),
        (x + 2, base - 8, 2),
        (x - 2, base - 12, 2),
    ]:
        c.fill_rect(wx, wy, wx + ww, wy + 1, rgb(72, 50, 30))
    c.fill_rect(x - 1, base - 5, x + 1, base, rgb(72, 50, 30))
    c.line(left, base - height, right, base - height, dark)


def feature_observatory(c, x, base, rng):
    """Domed telescope observatory on a drum — hilltop science."""
    drum = rgb(214, 210, 200)
    dome = rgb(160, 168, 180)
    dark = rgb(112, 120, 132)
    left, right = x - 7, x + 7
    height = 12
    c.fill_rect(left, base - height, right, base, drum)
    for wy in range(base - height + 3, base - 1, 4):
        c.line(left + 1, wy, right - 1, wy, rgb(188, 184, 172))
    c.fill_rect(x - 1, base - 5, x + 1, base, rgb(72, 60, 48))
    for row in range(5):
        half = [7, 6, 5, 3, 1][row]
        c.fill_rect(
            x - half, base - height - 1 - row, x + half, base - height - 1 - row, dome
        )
    c.fill_rect(x - 1, base - height - 5, x + 1, base - height - 1, dark)
    c.set(x, base - height - 6, dark)


def feature_towers(c, x, base, rng):
    for index, (dx, w, h) in enumerate([(-14, 9, 26), (-3, 10, 35), (10, 8, 22)]):
        c.fill_rect(x + dx, base - h, x + dx + w, base, GLASS_DARK)
        c.fill_rect(x + dx + 1, base - h + 1, x + dx + w - 1, base, GLASS)
        # spandrel banding every few storeys gives the curtain wall its rhythm
        for band in range(base - h + 5, base - 2, 7):
            c.line(x + dx + 1, band, x + dx + w - 1, band, GLASS_DARK)
        windows(c, x + dx + 2, base - h + 4, x + dx + w - 2, base - 3, 4)
        crown_x = x + dx + w // 2
        if index == 0:
            c.line(crown_x, base - h, crown_x, base - h - 4, CONCRETE_DARK)
            c.set(crown_x, base - h - 5, RED)
        elif index == 1:
            c.fill_rect(x + dx + 2, base - h - 2, x + dx + w - 2, base - h, GLASS_DARK)
            c.line(crown_x, base - h - 2, crown_x, base - h - 6, CONCRETE_DARK)
            c.set(crown_x, base - h - 7, RED)
        else:
            c.fill_poly(
                [
                    (x + dx + 1, base - h),
                    (crown_x, base - h - 4),
                    (x + dx + w - 1, base - h),
                ],
                GLASS_DARK,
            )


def feature_skyscraper(c, x, base, rng):
    c.fill_poly(
        [(x - 7, base), (x - 5, base - 33), (x + 5, base - 33), (x + 7, base)],
        GLASS_DARK,
    )
    c.fill_poly(
        [(x - 3, base), (x - 2, base - 35), (x + 3, base - 35), (x + 5, base)], GLASS
    )
    c.line(x, base - 35, x, base, GLASS_LIGHT)
    for y in range(base - 29, base - 2, 5):
        c.line(x - 3, y, x + 3, y, GLASS_LIGHT)


def feature_twintowers(c, x, base, rng):
    for tx in [x - 8, x + 5]:
        c.fill_rect(tx, base - 34, tx + 4, base, CONCRETE)
        c.line(tx, base - 34, tx + 2, base - 41, CONCRETE_DARK)
        c.line(tx + 4, base - 34, tx + 2, base - 41, CONCRETE_DARK)
        windows(c, tx + 1, base - 30, tx + 3, base - 3, 4, WHITE)
    c.line(x - 5, base - 20, x + 8, base - 20, CONCRETE_DARK)
    c.line(x - 5, base - 19, x + 8, base - 19, CONCRETE_DARK)


def feature_needle(c, x, base, rng):
    c.line(x, base, x, base - 38, CONCRETE_DARK)
    c.line(x - 1, base, x, base - 30, CONCRETE)
    c.line(x + 1, base, x, base - 30, CONCRETE)
    c.fill_ellipse(x, base - 28, 6, 3, CONCRETE)
    c.rect(x - 4, base - 29, x + 4, base - 27, INK)
    c.line(x, base - 38, x, base - 44, CONCRETE_DARK)


def feature_eiffel(c, x, base, rng):
    iron = rgb(91, 76, 68)
    c.line(x - 11, base, x, base - 40, iron)
    c.line(x + 11, base, x, base - 40, iron)
    c.line(x - 5, base, x, base - 30, iron)
    c.line(x + 5, base, x, base - 30, iron)
    for y, half in [(base - 8, 9), (base - 18, 6), (base - 28, 4), (base - 35, 2)]:
        c.line(x - half, y, x + half, y, iron)
    c.line(x - 8, base - 13, x + 8, base - 23, iron)
    c.line(x + 8, base - 13, x - 8, base - 23, iron)
    c.line(x, base - 40, x, base - 44, iron)


def feature_arch(c, x, base, rng):
    c.fill_rect(x - 10, base - 14, x - 6, base, STONE)
    c.fill_rect(x + 6, base - 14, x + 10, base, STONE)
    c.fill_rect(x - 12, base - 18, x + 12, base - 14, STONE_DARK)
    c.fill_rect(x - 9, base - 21, x + 9, base - 18, STONE)
    c.line(x - 5, base, x - 5, base - 9, STONE_DARK)
    c.line(x + 5, base, x + 5, base - 9, STONE_DARK)
    c.line(x - 5, base - 9, x + 5, base - 9, STONE_DARK)


def feature_gate(c, x, base, rng):
    c.fill_rect(x - 15, base - 17, x + 15, base - 14, STONE_DARK)
    c.fill_rect(x - 13, base - 20, x + 13, base - 17, STONE)
    for dx in [-11, -7, -3, 3, 7, 11]:
        c.line(x + dx, base - 14, x + dx, base, STONE)
    c.fill_rect(x - 15, base, x + 15, base, STONE_DARK)


def feature_clocktower(c, x, base, rng):
    c.fill_rect(x - 5, base - 29, x + 5, base, STONE)
    c.fill_poly([(x - 6, base - 29), (x, base - 40), (x + 6, base - 29)], ROOF)
    c.line(x, base - 40, x, base - 43, ROOF)
    c.rect(x - 4, base - 26, x + 4, base - 19, STONE_DARK)
    c.fill_circle(x, base - 22, 3, rgb(246, 235, 190))
    c.line(x, base - 22, x, base - 25, INK)
    c.line(x, base - 22, x + 2, base - 21, INK)
    windows(c, x - 2, base - 15, x + 2, base - 4, 4, WHITE)


def feature_parliament(c, x, base, rng):
    c.fill_rect(x - 17, base - 12, x + 17, base, STONE)
    c.fill_rect(x - 15, base - 15, x + 15, base - 12, STONE_DARK)
    for dx in range(-13, 14, 5):
        c.line(x + dx, base - 11, x + dx, base - 4, WHITE)
    c.fill_rect(x - 4, base - 22, x + 4, base - 12, STONE)
    c.fill_poly([(x - 5, base - 22), (x, base - 28), (x + 5, base - 22)], ROOF)


def feature_wheel(c, x, base, rng):
    cy = base - 17
    r = 16
    c.circle(x, cy, r, INK)
    c.circle(x, cy, r - 1, GLASS_DARK)
    for ex, ey in [
        (x, cy - r),
        (x + 11, cy - 11),
        (x + r, cy),
        (x + 11, cy + 11),
        (x, cy + r),
        (x - 11, cy + 11),
        (x - r, cy),
        (x - 11, cy - 11),
    ]:
        c.line(x, cy, ex, ey, GLASS_DARK)
        c.fill_rect(ex - 1, ey - 1, ex + 1, ey + 1, RED)
    c.fill_circle(x, cy, 2, INK)
    c.line(x - 6, base, x, cy, INK)
    c.line(x + 6, base, x, cy, INK)


def feature_bridge(c, x, base, rng):
    steel = rgb(96, 102, 112)
    stone = rgb(148, 142, 130)
    c.fill_rect(x - 19, base - 7, x + 19, base - 4, rgb(64, 70, 80))
    c.line(x - 20, base - 8, x + 20, base - 8, WATER_DARK)
    for tx in [x - 11, x + 11]:
        c.fill_rect(tx - 2, base - 22, tx + 2, base - 4, stone)
        c.fill_rect(tx - 2, base - 24, tx + 2, base - 22, stone)
    c.line(x - 19, base - 8, x - 11, base - 21, steel)
    c.line(x - 11, base - 21, x + 11, base - 21, steel)
    c.line(x + 11, base - 21, x + 19, base - 8, steel)
    for dx in [-15, -5, 0, 5, 15]:
        c.line(
            x + dx, base - 16 if abs(dx) < 12 else base - 12, x + dx, base - 8, steel
        )


def feature_cathedral(c, x, base, rng):
    c.fill_rect(x - 11, base - 14, x + 11, base, STONE)
    c.fill_poly([(x - 12, base - 14), (x, base - 22), (x + 12, base - 14)], STONE_DARK)
    for tx in [x - 9, x + 5]:
        c.fill_rect(tx, base - 24, tx + 4, base, STONE)
        c.fill_poly(
            [(tx - 1, base - 24), (tx + 2, base - 34), (tx + 5, base - 24)], ROOF
        )
    c.circle(x, base - 11, 3, GOLD)
    # rose-window tracery: spokes over the gold disc
    c.line(x - 2, base - 11, x + 2, base - 11, INK)
    c.line(x, base - 13, x, base - 9, INK)
    for wx in (x - 6, x + 6):
        c.line(wx, base - 3, wx, base - 7, INK)
        c.set(wx, base - 8, INK)
    windows(c, x - 6, base - 9, x + 6, base - 4, 5, WHITE)


def feature_church(c, x, base, rng):
    c.fill_rect(x - 8, base - 13, x + 8, base, STONE)
    c.fill_poly([(x - 9, base - 13), (x, base - 20), (x + 9, base - 13)], ROOF)
    # lancet doorway and windows — tall pointed openings read as ecclesiastic
    # even at four pixels
    c.line(x, base, x, base - 5, INK)
    c.set(x - 1, base - 5, INK)
    c.set(x + 1, base - 5, INK)
    c.set(x, base - 6, INK)
    for wx in (x - 5, x + 5):
        c.line(wx, base - 4, wx, base - 8, INK)
        c.set(wx, base - 9, INK)
    c.fill_rect(x - 2, base - 25, x + 2, base - 13, STONE)
    c.line(x, base - 16, x, base - 21, INK)
    c.fill_poly([(x - 3, base - 25), (x, base - 36), (x + 3, base - 25)], ROOF)
    c.line(x, base - 36, x, base - 39, GOLD)
    c.line(x - 1, base - 38, x + 1, base - 38, GOLD)


def feature_modern_church(c, x, base, rng):
    c.fill_poly(
        [
            (x - 10, base),
            (x - 7, base - 18),
            (x - 3, base - 25),
            (x, base - 38),
            (x + 3, base - 25),
            (x + 7, base - 18),
            (x + 10, base),
        ],
        CONCRETE,
    )
    c.line(x, base - 38, x, base, CONCRETE_DARK)
    for dx in [-5, 0, 5]:
        c.line(x + dx, base - 12, x + dx, base - 3, GLASS_DARK)


def feature_dome(c, x, base, rng):
    c.fill_rect(x - 14, base - 10, x + 14, base, STONE)
    for dx in range(-11, 12, 5):
        c.line(x + dx, base - 9, x + dx, base - 2, WHITE)
    c.fill_rect(x - 7, base - 15, x + 7, base - 10, STONE_DARK)
    c.fill_ellipse(x, base - 15, 8, 6, DOME if (DOME := rgb(99, 137, 151)) else BLUE)
    c.line(x, base - 21, x, base - 25, GOLD)


def feature_basilica(c, x, base, rng):
    c.fill_rect(x - 18, base - 11, x + 18, base, rgb(205, 190, 151))
    c.fill_rect(x - 11, base - 15, x + 11, base - 11, STONE_DARK)
    c.fill_ellipse(x, base - 17, 11, 9, rgb(169, 166, 148))
    c.fill_rect(x - 2, base - 29, x + 2, base - 24, rgb(169, 166, 148))
    c.line(x, base - 29, x, base - 33, GOLD)
    for dx in range(-15, 16, 5):
        c.line(x + dx, base - 10, x + dx, base - 2, WHITE)


def feature_mosque(c, x, base, rng):
    wall = rgb(212, 199, 163)
    c.fill_rect(x - 12, base - 10, x + 12, base, wall)
    # arched doorway and flanking arched windows — the openings that make a
    # prayer hall read as a mosque rather than a warehouse with a dome
    c.line(x - 2, base, x - 2, base - 5, INK)
    c.line(x + 2, base, x + 2, base - 5, INK)
    c.line(x - 2, base - 5, x, base - 7, INK)
    c.line(x + 2, base - 5, x, base - 7, INK)
    for wx in (x - 8, x + 8):
        c.line(wx, base - 3, wx, base - 6, INK)
        c.set(wx, base - 7, INK)
    # drum band, then the dome with its finial
    c.fill_rect(x - 7, base - 12, x + 7, base - 10, shade(wall, 0.82))
    c.fill_ellipse(x, base - 12, 9, 7, rgb(91, 143, 151))
    c.line(x, base - 19, x, base - 23, GOLD)
    c.set(x, base - 24, GOLD)
    c.set(x - 1, base - 23, GOLD)
    c.set(x + 1, base - 23, GOLD)
    for tx in [x - 16, x + 16]:
        c.line(tx, base, tx, base - 25, wall)
        c.line(tx - 1, base - 17, tx + 1, base - 17, STONE_DARK)
        c.line(tx - 1, base - 21, tx + 1, base - 21, STONE_DARK)
        c.fill_poly([(tx - 2, base - 25), (tx, base - 30), (tx + 2, base - 25)], ROOF)
        c.set(tx, base - 31, GOLD)


def feature_minaret(c, x, base, rng):
    c.fill_rect(x - 2, base - 30, x + 2, base, rgb(210, 194, 155))
    c.line(x - 3, base - 19, x + 3, base - 19, STONE_DARK)
    c.fill_poly([(x - 3, base - 30), (x, base - 37), (x + 3, base - 30)], ROOF)
    c.line(x, base - 37, x, base - 40, GOLD)


def feature_pagoda(c, x, base, rng):
    colors = [rgb(159, 66, 51), rgb(190, 91, 55)]
    for level in range(4):
        y = base - level * 8
        half = 13 - level * 2
        c.fill_rect(x - half + 3, y - 6, x + half - 3, y, colors[level % 2])
        c.line(x - half, y - 6, x + half, y - 6, ROOF)
        c.line(x - half, y - 6, x - half + 3, y - 9, ROOF)
        c.line(x + half, y - 6, x + half - 3, y - 9, ROOF)
    c.line(x, base - 31, x, base - 36, GOLD)


def feature_temple(c, x, base, rng):
    c.fill_rect(x - 12, base - 7, x + 12, base, rgb(180, 87, 56))
    c.line(x - 15, base - 7, x + 15, base - 7, GOLD)
    c.line(x - 15, base - 7, x - 10, base - 11, GOLD)
    c.line(x + 15, base - 7, x + 10, base - 11, GOLD)
    c.fill_rect(x - 8, base - 15, x + 8, base - 7, rgb(197, 108, 62))
    c.line(x - 11, base - 15, x + 11, base - 15, GOLD)
    c.fill_poly([(x - 8, base - 15), (x, base - 22), (x + 8, base - 15)], ROOF)
    c.line(x, base - 22, x, base - 26, GOLD)


def feature_castle(c, x, base, rng):
    c.fill_rect(x - 15, base - 12, x + 15, base, rgb(142, 133, 119))
    for tx, h in [(x - 15, 20), (x + 10, 20), (x - 3, 16)]:
        c.fill_rect(tx, base - h, tx + 5, base, rgb(142, 133, 119))
        c.fill_poly(
            [(tx - 1, base - h), (tx + 2, base - h - 6), (tx + 6, base - h)], ROOF
        )
    for dx in range(-14, 15, 5):
        c.fill_rect(x + dx, base - 15, x + dx + 2, base - 12, rgb(142, 133, 119))


def feature_fort(c, x, base, rng):
    wall = rgb(154, 119, 83)
    c.fill_rect(x - 17, base - 10, x + 17, base, wall)
    c.fill_rect(x - 19, base - 14, x - 12, base, wall)
    c.fill_rect(x + 12, base - 14, x + 19, base, wall)
    for dx in range(-16, 17, 6):
        c.fill_rect(x + dx, base - 13, x + dx + 3, base - 10, wall)
    for tx in (x - 19, x + 12):
        for dx in range(0, 7, 3):
            c.fill_rect(tx + dx, base - 16, tx + dx + 1, base - 14, wall)
    for sx in range(x - 14, x + 15, 5):
        c.set(sx, base - 7, shade(wall, 0.55))
        c.set(sx, base - 6, shade(wall, 0.55))
    c.line(x - 1, base, x - 1, base - 4, shade(wall, 0.5))
    c.line(x + 1, base, x + 1, base - 4, shade(wall, 0.5))
    c.line(x - 1, base - 4, x + 1, base - 4, shade(wall, 0.5))
    c.fill_rect(x + 16, base - 9, x + 17, base, shade(wall, 0.78))
    c.fill_rect(x + 18, base - 13, x + 19, base, shade(wall, 0.78))


def feature_palace(c, x, base, rng):
    c.fill_rect(x - 18, base - 12, x + 18, base, rgb(205, 181, 130))
    c.fill_rect(x - 20, base - 14, x + 20, base - 12, STONE_DARK)
    c.fill_rect(x - 6, base - 18, x + 6, base - 12, rgb(205, 181, 130))
    c.fill_ellipse(x, base - 18, 7, 5, rgb(98, 132, 145))
    c.line(x, base - 23, x, base - 27, GOLD)
    for dx in range(-15, 16, 5):
        c.line(x + dx, base - 10, x + dx, base - 3, WHITE)


def feature_colosseum(c, x, base, rng):
    c.fill_ellipse(x, base - 8, 17, 10, rgb(177, 139, 91))
    c.fill_ellipse(x, base - 8, 13, 6, rgb(133, 96, 64))
    c.fill_ellipse(x, base - 10, 16, 7, rgb(198, 160, 105))
    for dx in range(-12, 13, 6):
        c.line(x + dx, base - 11, x + dx, base - 5, rgb(112, 79, 52))


def feature_pyramid(c, x, base, rng):
    c.fill_poly([(x - 20, base), (x - 5, base - 25), (x + 10, base)], rgb(207, 166, 92))
    c.fill_poly([(x - 5, base - 25), (x + 10, base), (x + 1, base)], rgb(174, 130, 73))
    c.fill_poly(
        [(x + 7, base), (x + 18, base - 14), (x + 28, base)], rgb(215, 177, 104)
    )


def feature_kremlin(c, x, base, rng):
    c.fill_rect(x - 18, base - 10, x + 18, base, rgb(157, 58, 49))
    for tx in [x - 13, x, x + 13]:
        c.fill_rect(tx - 3, base - 18, tx + 3, base, rgb(157, 58, 49))
        c.fill_poly([(tx - 4, base - 18), (tx, base - 27), (tx + 4, base - 18)], GREEN)
        c.fill_circle(tx, base - 29, 2, GOLD)


def feature_onion(c, x, base, rng):
    c.fill_rect(x - 11, base - 10, x + 11, base, rgb(202, 172, 120))
    for tx, col in [(x - 8, RED), (x, BLUE), (x + 8, GREEN)]:
        c.fill_rect(tx - 2, base - 18, tx + 2, base - 8, rgb(202, 172, 120))
        c.fill_circle(tx, base - 22, 4, col)
        c.fill_poly([(tx - 3, base - 22), (tx, base - 30), (tx + 3, base - 22)], col)
        c.line(tx, base - 30, tx, base - 33, GOLD)


def feature_obelisk(c, x, base, rng):
    c.fill_poly(
        [
            (x - 3, base),
            (x - 2, base - 31),
            (x, base - 35),
            (x + 2, base - 31),
            (x + 3, base),
        ],
        CONCRETE,
    )
    c.line(x, base - 34, x, base, CONCRETE_DARK)
    c.fill_rect(x - 6, base, x + 6, base, CONCRETE_DARK)


def feature_monument(c, x, base, rng):
    c.fill_rect(x - 5, base - 3, x + 5, base, STONE_DARK)
    c.fill_rect(x - 3, base - 7, x + 3, base - 3, STONE)
    c.line(x - 3, base - 6, x + 3, base - 6, INK)
    # tapered column — wider at the foot like a real commemorative pillar
    c.fill_rect(x - 2, base - 10, x + 2, base - 7, CONCRETE)
    c.fill_rect(x - 1, base - 25, x + 1, base - 10, shade(CONCRETE, 1.0))
    c.line(x - 1, base - 24, x + 1, base - 24, CONCRETE_DARK)
    c.fill_circle(x, base - 28, 3, GOLD)
    c.set(x, base - 31, GOLD)


def feature_statue(c, x, base, rng):
    c.fill_rect(x - 5, base - 5, x + 5, base, CONCRETE_DARK)
    c.fill_rect(x - 2, base - 15, x + 2, base - 5, rgb(83, 125, 109))
    c.fill_circle(x, base - 18, 3, rgb(83, 125, 109))
    c.line(x - 2, base - 13, x - 7, base - 18, rgb(83, 125, 109))
    c.line(x + 2, base - 13, x + 6, base - 10, rgb(83, 125, 109))


def feature_buddha(c, x, base, rng):
    bronze = rgb(168, 134, 74)
    dark = rgb(134, 104, 56)
    c.fill_rect(x - 7, base - 3, x + 7, base, CONCRETE_DARK)
    # crossed-leg seated base, wider than the body
    c.fill_poly(
        [(x - 6, base - 3), (x - 4, base - 10), (x + 4, base - 10), (x + 6, base - 3)],
        dark,
    )
    # torso with shoulders
    c.fill_poly(
        [
            (x - 4, base - 10),
            (x - 5, base - 12),
            (x - 3, base - 19),
            (x + 3, base - 19),
            (x + 5, base - 12),
            (x + 4, base - 10),
        ],
        bronze,
    )
    # head with the ushnisha crown bump
    c.fill_circle(x, base - 21, 2, bronze)
    c.fill_rect(x - 1, base - 25, x + 1, base - 23, bronze)


def feature_atomium(c, x, base, rng):
    pts = [
        (x, base - 33),
        (x - 10, base - 23),
        (x + 10, base - 23),
        (x, base - 13),
        (x - 10, base - 3),
        (x + 10, base - 3),
    ]
    for a, b in [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5), (1, 4), (2, 5)]:
        c.line(*pts[a], *pts[b], CONCRETE_DARK)
    for px, py in pts:
        c.fill_circle(px, py, 4, CONCRETE)
        c.circle(px, py, 4, CONCRETE_DARK)


def feature_flame(c, x, base, rng):
    for dx, h in [(-10, 30), (0, 39), (10, 34)]:
        c.fill_poly(
            [
                (x + dx - 4, base),
                (x + dx - 2, base - h),
                (x + dx + 2, base - h - 3),
                (x + dx + 4, base),
            ],
            GLASS_DARK,
        )
        c.line(x + dx, base - h - 2, x + dx, base, GLASS_LIGHT)


def feature_orb_tower(c, x, base, rng):
    c.line(x, base, x, base - 30, CONCRETE_DARK)
    c.fill_circle(x, base - 32, 5, GOLD)
    c.circle(x, base - 32, 5, STONE_DARK)
    c.line(x, base - 37, x, base - 41, GOLD)
    c.fill_rect(x - 5, base, x + 5, base, CONCRETE_DARK)


def feature_lotus(c, x, base, rng):
    c.fill_poly([(x - 2, base), (x, base - 31), (x + 2, base)], rgb(111, 150, 105))
    c.fill_circle(x, base - 32, 5, rgb(185, 80, 112))
    c.fill_poly(
        [(x - 7, base - 32), (x, base - 39), (x + 7, base - 32), (x, base - 28)],
        rgb(217, 114, 143),
    )


def feature_mbs(c, x, base, rng):
    for tx in [x - 12, x, x + 12]:
        c.fill_rect(tx - 3, base - 27, tx + 3, base, GLASS)
        windows(c, tx - 1, base - 23, tx + 1, base - 3, 4, WHITE)
    c.fill_ellipse(x, base - 29, 18, 4, rgb(205, 213, 211))
    c.fill_rect(x - 16, base - 31, x + 16, base - 28, rgb(205, 213, 211))


def feature_brasilia(c, x, base, rng):
    c.fill_rect(x - 4, base - 30, x + 4, base, CONCRETE)
    c.fill_rect(x - 12, base - 7, x + 12, base, CONCRETE_DARK)
    c.fill_ellipse(x - 15, base - 11, 8, 5, CONCRETE)
    c.fill_ellipse(x + 15, base - 14, 8, 8, CONCRETE)
    c.line(x - 15, base - 16, x - 15, base - 7, CONCRETE_DARK)


def feature_faisal(c, x, base, rng):
    c.fill_poly([(x - 16, base), (x, base - 28), (x + 16, base)], WHITE)
    c.line(x - 16, base, x, base - 28, CONCRETE_DARK)
    c.line(x + 16, base, x, base - 28, CONCRETE_DARK)
    for tx in [x - 21, x + 21]:
        feature_minaret(c, tx, base, rng)


def feature_opera(c, x, base, rng):
    """Sydney Opera House: white shell cluster on a terraced harbour podium."""
    # stepped podium — the building sits on a broad stone platform
    c.fill_rect(x - 19, base - 3, x + 19, base, rgb(202, 186, 160))
    c.fill_rect(x - 17, base - 5, x + 17, base - 3, rgb(220, 205, 180))
    c.line(x - 19, base - 3, x + 19, base - 3, rgb(160, 144, 120))
    shell_edge = rgb(170, 191, 199)
    # three overlapping shells, tallest mid-right, each ribbed
    c.fill_poly(
        [
            (x - 15, base - 5),
            (x - 11, base - 15),
            (x - 5, base - 5),
        ],
        WHITE,
    )
    c.fill_poly(
        [
            (x - 6, base - 5),
            (x + 1, base - 22),
            (x + 8, base - 5),
        ],
        WHITE,
    )
    c.fill_poly(
        [
            (x + 6, base - 5),
            (x + 12, base - 13),
            (x + 16, base - 5),
        ],
        WHITE,
    )
    # shell ribs fan from each apex; shadowed inner seams give depth
    for foot in (x + 4, x + 6, x + 8):
        c.line(x + 1, base - 22, foot, base - 5, shell_edge)
    c.line(x - 11, base - 15, x - 7, base - 5, shell_edge)
    c.line(x - 11, base - 15, x - 9, base - 5, shell_edge)
    c.line(x + 12, base - 13, x + 13, base - 5, shell_edge)
    c.line(x + 1, base - 22, x + 1, base - 5, rgb(200, 214, 220))


def feature_cityhall(c, x, base, rng):
    c.fill_rect(x - 14, base - 12, x + 14, base, BRICK)
    c.fill_rect(x - 3, base - 28, x + 3, base, BRICK)
    c.fill_poly([(x - 4, base - 28), (x, base - 35), (x + 4, base - 28)], GREEN)
    windows(c, x - 10, base - 9, x + 10, base - 3, 5, GOLD)


def feature_towerhouses(c, x, base, rng):
    for dx, w, h in [(-14, 8, 25), (-4, 9, 32), (7, 8, 22)]:
        c.fill_rect(x + dx, base - h, x + dx + w, base, rgb(159, 101, 67))
        for yy in range(base - h + 4, base - 2, 5):
            c.line(x + dx, yy, x + dx + w, yy, WHITE)


def feature_steps(c, x, base, rng):
    for i in range(6):
        c.fill_rect(
            x - 18 + i * 2, base - i * 4, x + 18 - i * 2, base - i * 4 + 2, CONCRETE
        )
    c.fill_rect(x - 3, base - 27, x + 3, base - 21, STONE)


def feature_rock(c, x, base, rng):
    c.fill_poly(
        [
            (x - 20, base),
            (x - 14, base - 12),
            (x - 7, base - 19),
            (x + 4, base - 23),
            (x + 14, base - 12),
            (x + 20, base),
        ],
        rgb(144, 112, 82),
    )
    c.line(x - 7, base - 19, x + 4, base - 23, rgb(112, 84, 62))


def feature_lighthouse(c, x, base, rng):
    c.fill_poly(
        [(x - 5, base), (x - 3, base - 25), (x + 3, base - 25), (x + 5, base)], WHITE
    )
    for y in [base - 20, base - 12]:
        c.line(x - 4, y, x + 4, y, RED)
    c.fill_rect(x - 3, base - 29, x + 3, base - 25, INK)
    c.fill_circle(x, base - 27, 2, YELLOW if (YELLOW := rgb(255, 205, 83)) else GOLD)


def feature_stadium(c, x, base, rng):
    c.fill_ellipse(x, base - 3, 14, 4, CONCRETE)
    c.fill_ellipse(x, base - 4, 11, 3, rgb(78, 148, 82))
    c.line(x, base - 5, x, base - 1, WHITE)
    c.fill_circle(x, base - 3, 1, WHITE)
    for fx in (x - 13, x + 13):
        c.line(fx, base - 5, fx, base - 14, INK)
        c.fill_rect(fx - 1, base - 15, fx + 1, base - 14, rgb(238, 240, 226))


def feature_museum(c, x, base, rng):
    width = 11
    top = base - 10
    c.fill_rect(x - 13, base - 1, x + 13, base, CONCRETE_DARK)
    c.fill_rect(x - 12, base - 2, x + 12, base - 2, CONCRETE)
    c.fill_rect(x - width, top + 2, x + width, base - 3, STONE)
    for cx in range(x - width + 2, x + width - 1, 4):
        c.line(cx, top + 3, cx, base - 3, STONE_DARK)
    c.fill_poly(
        [(x - width - 1, top + 2), (x + width + 1, top + 2), (x, top - 4)],
        STONE,
    )
    c.line(x - width - 1, top + 2, x, top - 4, STONE_DARK)
    c.line(x + width + 1, top + 2, x, top - 4, STONE_DARK)
    c.set(x, top - 2, GOLD)


def feature_windmill(c, x, base, rng):
    c.fill_poly(
        [(x - 5, base), (x - 3, base - 18), (x + 3, base - 18), (x + 5, base)],
        rgb(143, 101, 68),
    )
    cx, cy = x, base - 20
    c.fill_circle(cx, cy, 2, INK)
    for x1, y1 in [
        (cx - 10, cy - 8),
        (cx + 10, cy + 8),
        (cx + 8, cy - 10),
        (cx - 8, cy + 10),
    ]:
        c.line(cx, cy, x1, y1, INK)


def feature_government(c, x, base, rng):
    c.fill_rect(x - 15, base - 15, x + 15, base, CONCRETE)
    c.line(x - 15, base - 15, x + 15, base - 15, CONCRETE_DARK)
    windows(c, x - 11, base - 11, x + 11, base - 3, 5, GLASS_LIGHT)


def feature_tower(c, x, base, rng):
    c.fill_rect(x - 5, base - 31, x + 5, base, STONE)
    c.fill_rect(x - 7, base - 34, x + 7, base - 31, STONE_DARK)
    windows(c, x - 2, base - 27, x + 2, base - 4, 5, WHITE)


def feature_canalhouses(c, x, base, rng):
    for i, dx in enumerate([-15, -5, 5]):
        col = [rgb(157, 75, 63), rgb(190, 126, 70), rgb(105, 126, 142)][i]
        c.fill_rect(x + dx, base - 22 - i * 2, x + dx + 9, base, col)
        c.fill_poly(
            [
                (x + dx, base - 22 - i * 2),
                (x + dx + 4, base - 29 - i * 2),
                (x + dx + 9, base - 22 - i * 2),
            ],
            INK,
        )
        windows(c, x + dx + 2, base - 17, x + dx + 7, base - 4, 4, WHITE)


def feature_dome_rock(c, x, base, rng):
    c.fill_poly(
        [
            (x - 12, base),
            (x - 12, base - 9),
            (x - 8, base - 13),
            (x + 8, base - 13),
            (x + 12, base - 9),
            (x + 12, base),
        ],
        rgb(105, 144, 165),
    )
    c.fill_ellipse(x, base - 15, 10, 7, GOLD)
    c.line(x, base - 22, x, base - 26, GOLD)


def feature_acropolis(c, x, base, rng):
    c.fill_poly(
        [(x - 20, base), (x - 13, base - 8), (x + 12, base - 8), (x + 20, base)],
        rgb(135, 112, 84),
    )
    c.fill_rect(x - 13, base - 19, x + 13, base - 16, rgb(216, 203, 166))
    for dx in range(-10, 11, 4):
        c.line(x + dx, base - 16, x + dx, base - 8, rgb(216, 203, 166))
    c.fill_poly(
        [(x - 14, base - 19), (x, base - 25), (x + 14, base - 19)], rgb(216, 203, 166)
    )


FEATURES = {
    "acropolis": feature_acropolis,
    "adobe": feature_adobe,
    "aqueduct": feature_aqueduct,
    "arch": feature_arch,
    "atomium": feature_atomium,
    "basilica": feature_basilica,
    "brasilia": feature_brasilia,
    "bridge": feature_bridge,
    "canalhouses": feature_canalhouses,
    "castle": feature_castle,
    "cathedral": feature_cathedral,
    "church": feature_church,
    "cityhall": feature_cityhall,
    "clocktower": feature_clocktower,
    "colosseum": feature_colosseum,
    "dome": feature_dome,
    "dome_rock": feature_dome_rock,
    "eiffel": feature_eiffel,
    "faisal": feature_faisal,
    "flame": feature_flame,
    "fort": feature_fort,
    "gate": feature_gate,
    "government": feature_government,
    "kremlin": feature_kremlin,
    "lighthouse": feature_lighthouse,
    "lotus": feature_lotus,
    "mbs": feature_mbs,
    "minaret": feature_minaret,
    "modern_church": feature_modern_church,
    "monument": feature_monument,
    "mosque": feature_mosque,
    "museum": feature_museum,
    "needle": feature_needle,
    "obelisk": feature_obelisk,
    "observatory": feature_observatory,
    "onion": feature_onion,
    "opera": feature_opera,
    "orb_tower": feature_orb_tower,
    "pagoda": feature_pagoda,
    "palace": feature_palace,
    "parliament": feature_parliament,
    "pyramid": feature_pyramid,
    "rock": feature_rock,
    "skyscraper": feature_skyscraper,
    "statue": feature_statue,
    "buddha": feature_buddha,
    "stadium": feature_stadium,
    "stilthouse": feature_stilthouse,
    "steps": feature_steps,
    "temple": feature_temple,
    "tower": feature_tower,
    "towerhouses": feature_towerhouses,
    "towers": feature_towers,
    "twintowers": feature_twintowers,
    "wheel": feature_wheel,
    "windmill": feature_windmill,
}


def feature_golden_gate(c, x, base, rng):
    """Golden Gate: international-orange suspension span, tall towers."""
    orange = rgb(205, 92, 52)
    orange_dark = rgb(168, 70, 38)
    c.fill_rect(x - 20, base - 9, x + 20, base - 6, orange)
    c.line(x - 20, base - 6, x + 20, base - 6, orange_dark)
    for tx in (x - 9, x + 9):
        c.fill_rect(tx - 1, base - 30, tx + 1, base - 6, orange)
        # portal cross-bracing — the tower's distinctive horizontal struts
        for by in (base - 26, base - 19, base - 12):
            c.line(tx - 2, by, tx + 2, by, orange_dark)
    # main cables sag between towers and rise to anchorages
    for px in range(x - 20, x - 9):
        t = (px - (x - 20)) / 11
        c.set(px, int(base - 12 - t * 16), orange_dark)
    for px in range(x + 10, x + 21):
        t = ((x + 20) - px) / 10
        c.set(px, int(base - 12 - t * 16), orange_dark)
    for px in range(x - 9, x + 10):
        mid = abs(px - x) / 9
        c.set(px, int(base - 28 + (1 - mid) * 14), orange_dark)
    # vertical suspender lines
    for dx in range(-18, 19, 3):
        cable_y = base - 16 - abs(dx) // 2
        c.line(x + dx, min(cable_y, base - 10), x + dx, base - 9, orange_dark)


def feature_redeemer(c, x, base, rng):
    """Christ the Redeemer, Rio: robed figure, arms outstretched horizontally."""
    stone = rgb(214, 218, 210)
    stone_dark = rgb(172, 178, 168)
    # pedestal on the corcovado peak
    c.fill_rect(x - 4, base - 6, x + 4, base, CONCRETE_DARK)
    c.fill_rect(x - 3, base - 8, x + 3, base - 6, stone_dark)
    # robe: a flared column wider at the hem
    c.fill_poly(
        [
            (x - 1, base - 22),
            (x - 3, base - 8),
            (x + 3, base - 8),
            (x + 1, base - 22),
        ],
        stone,
    )
    c.line(x, base - 20, x, base - 9, stone_dark)  # robe fold
    # outstretched arms — the single most recognizable silhouette on earth
    c.line(x - 1, base - 20, x - 8, base - 21, stone)
    c.line(x + 1, base - 20, x + 8, base - 21, stone)
    c.line(x - 1, base - 19, x - 8, base - 20, stone_dark)
    c.line(x + 1, base - 19, x + 8, base - 20, stone_dark)
    # head
    c.fill_rect(x - 1, base - 25, x + 1, base - 22, stone)


def feature_brasilia_cathedral(c, x, base, rng):
    """Cathedral of Brasilia: crown of curved concrete ribs, glass between."""
    concrete = rgb(226, 224, 214)
    glass = rgb(96, 150, 184)
    # glass drum at ground level
    c.fill_rect(x - 12, base - 7, x + 12, base, glass)
    c.line(x - 12, base - 7, x + 12, base - 7, concrete)
    for mx in range(x - 9, x + 10, 4):
        c.line(mx, base - 6, mx, base - 1, rgb(70, 116, 148))
    # sixteen hyperboloid ribs curving inward then out — the crown of thorns
    for dx in (-11, -8, -5, -2, 1, 4, 7, 10):
        sign = 1 if dx > 0 else -1
        peak_x = x + dx + sign * 3
        # lower sweep: bows outward, upper sweep: converges to the ring
        c.line(x + dx, base - 7, peak_x, base - 16, concrete)
        c.line(peak_x, base - 16, x + sign * 2, base - 26, concrete)
    # the small ring crown at the apex
    c.fill_rect(x - 3, base - 26, x + 3, base - 25, concrete)


def feature_congress(c, x, base, rng):
    """National Congress, Brasilia: twin slab towers flanked by dome and bowl."""
    concrete = rgb(232, 232, 224)
    concrete_dark = rgb(188, 190, 182)
    sky = rgb(96, 150, 184)
    # the great dome (senate) left, upturned bowl (chamber) right
    for row, half in ((2, 6), (4, 5)):
        c.fill_rect(x - 16 - half, base - row, x - 16 + half, base - row + 1, concrete)
    c.fill_rect(x - 23, base - 1, x - 9, base, concrete_dark)
    c.fill_poly(
        [(x + 10, base - 4), (x + 22, base - 4), (x + 20, base), (x + 12, base)],
        concrete,
    )
    c.line(x + 10, base - 4, x + 22, base - 4, concrete_dark)
    c.fill_rect(x + 9, base - 1, x + 23, base, concrete_dark)
    # twin slab towers — parallel verticals with slit glazing
    for tx in (x - 4, x + 2):
        c.fill_rect(tx, base - 30, tx + 2, base, concrete)
        for yy in range(base - 27, base - 2, 5):
            c.line(tx, yy, tx + 2, yy, sky)
    c.line(x - 1, base - 30, x - 1, base, concrete_dark)


def feature_q1(c, x, base, rng):
    """Q1, Gold Coast: tall blue glass shaft, curved white crown, long spire."""
    glass = rgb(110, 170, 205)
    glass_dark = rgb(74, 128, 166)
    white = rgb(232, 238, 242)
    # shaft with a slight taper and vertical mullion strips
    c.fill_rect(x - 5, base - 34, x + 5, base, glass)
    c.fill_rect(x - 4, base - 38, x + 4, base - 34, glass)
    for dx in (-3, 0, 3):
        c.line(x + dx, base - 36, x + dx, base - 2, glass_dark)
    # floor banding
    for yy in range(base - 32, base - 2, 6):
        c.line(x - 5, yy, x + 5, yy, glass_dark)
    # curved white shoulders — the crown shell wrapping the top
    c.fill_poly(
        [
            (x - 6, base - 34),
            (x - 4, base - 41),
            (x + 4, base - 41),
            (x + 6, base - 34),
            (x + 4, base - 37),
            (x - 4, base - 37),
        ],
        white,
    )
    # spire
    c.fill_rect(x, base - 48, x, base - 41, white)
    c.set(x, base - 49, rgb(220, 60, 60))


def feature_arch_bridge(c, x, base, rng):
    """Sydney Harbour Bridge / Story Bridge: steel through-arch 'coat-hanger'."""
    steel = rgb(96, 110, 118)
    steel_dark = rgb(66, 78, 86)
    # deck
    c.fill_rect(x - 20, base - 7, x + 20, base - 4, steel)
    c.line(x - 20, base - 4, x + 20, base - 4, steel_dark)
    # granite-faced end pylons — the arch reads through them
    for tx in (x - 17, x + 17):
        c.fill_rect(tx - 2, base - 16, tx + 2, base - 4, rgb(196, 188, 172))
        c.line(tx - 2, base - 16, tx + 2, base - 16, steel_dark)
    # the arch rib: flat-bottomed curve peaking mid-span, chord bracing below
    span = 15
    peak = 26
    for px in range(x - span, x + span + 1):
        t = 1 - (abs(px - x) / span) ** 1.6
        top = int(base - 8 - t * (peak - 8))
        c.set(px, top, steel_dark)
        c.set(px, top + 1, steel)
        c.set(px, top + 2, steel_dark) if t > 0.55 else None
        # vertical hangers from rib to deck
        if (px - x) % 3 == 0 and top + 2 < base - 9:
            c.line(px, top + 2, px, base - 8, steel)
    # braced top chord doubling — the coat-hanger silhouette
    for dx in range(-span + 2, span - 1, 2):
        t = 1 - (abs(dx) / span) ** 1.6
        ty = int(base - 8 - t * (peak - 8))
        nx = dx + 2
        t2 = 1 - (abs(nx) / span) ** 1.6
        ny = int(base - 8 - t2 * (peak - 8))
        c.line(x + dx, ty + 1, x + nx, ny + 4, steel)


def feature_tower_bridge(c, x, base, rng):
    """Tower Bridge: two Gothic towers in pale blue and white, twin walkway."""
    stone = rgb(226, 218, 196)
    blue = rgb(64, 124, 172)
    c.fill_rect(x - 20, base - 6, x + 20, base - 3, blue)
    for tx in (x - 10, x + 6):
        c.fill_rect(tx, base - 26, tx + 5, base - 3, stone)
        c.fill_rect(tx + 3, base - 26, tx + 5, base - 3, rgb(196, 186, 160))
        # blue gothic pinnacle caps
        c.fill_poly(
            [(tx - 1, base - 26), (tx + 2, base - 32), (tx + 6, base - 26)], blue
        )
        c.line(tx + 2, base - 32, tx + 2, base - 34, blue)
        # tower windows
        for wy in range(base - 22, base - 6, 5):
            c.fill_rect(tx + 1, wy, tx + 2, wy + 2, GLASS_DARK)
    # high-level walkways — the signature horizontal bars between towers
    c.fill_rect(x - 5, base - 22, x + 6, base - 20, stone)
    c.line(x - 5, base - 22, x + 6, base - 22, blue)
    # suspension side-spans
    for dx in range(-20, -4):
        t = (dx + 20) / 16
        c.set(x + dx, int(base - 8 - t * 12), blue)
    for dx in range(7, 21):
        t = (20 - dx) / 13
        c.set(x + dx, int(base - 8 - t * 12), blue)


def feature_empire_state(c, x, base, rng):
    """Empire State Building: stepped art-deco massing, mooring mast crown."""
    stone = rgb(196, 186, 166)
    shade = rgb(160, 150, 130)
    # broad five-storey base
    c.fill_rect(x - 9, base - 8, x + 9, base, stone)
    # main shaft with two step-backs — the silhouette everyone knows
    c.fill_rect(x - 6, base - 28, x + 6, base - 8, stone)
    c.fill_rect(x - 4, base - 36, x + 4, base - 28, stone)
    c.fill_rect(x - 3, base - 40, x + 3, base - 36, stone)
    # shadow face
    c.fill_rect(x + 4, base - 36, x + 6, base - 8, shade)
    c.fill_rect(x + 7, base - 8, x + 9, base, shade)
    # uniform window grid
    for wy in range(base - 34, base - 3, 4):
        for wx in (x - 4, x - 1, x + 2):
            c.set(wx, wy, GLASS_DARK)
    # mooring mast + antenna
    c.fill_rect(x - 1, base - 44, x + 1, base - 40, stone)
    c.line(x, base - 44, x, base - 49, INK)


def feature_chrysler(c, x, base, rng):
    """Chrysler Building: terraced stainless crown with triangular windows."""
    stone = rgb(178, 176, 172)
    c.fill_rect(x - 4, base - 30, x + 4, base, stone)
    c.fill_rect(x + 2, base - 30, x + 4, base, rgb(148, 146, 142))
    for wy in range(base - 26, base - 2, 5):
        for wx in (x - 2, x + 1):
            c.set(wx, wy, GLASS_DARK)
    # sunburst crown — concentric shrinking arches
    crown = rgb(214, 216, 220)
    for i, w in enumerate((4, 3, 2)):
        yy = base - 31 - i * 3
        c.fill_rect(x - w, yy, x + w, yy + 1, crown)
        # triangular crown windows
        c.set(x, yy, GLASS_DARK)
    c.line(x, base - 39, x, base - 46, crown)


def feature_capitol(c, x, base, rng):
    """US Capitol: great white dome on a tholobate, columned wings either side."""
    white = rgb(238, 238, 232)
    shade = rgb(202, 202, 194)
    width = 22
    # columned wings
    c.fill_rect(x - width, base - 8, x + width, base, white)
    c.fill_rect(x + width - 6, base - 8, x + width, base, shade)
    for cx in range(x - width + 2, x + width - 1, 4):
        c.line(cx, base - 7, cx, base - 2, shade)
    c.line(x - width, base - 8, x + width, base - 8, shade)
    # central rotunda drum
    c.fill_rect(x - 5, base - 14, x + 5, base - 8, white)
    for cx in range(x - 4, x + 5, 2):
        c.set(cx, base - 12, GLASS_DARK)
    # the dome — hemispheric ribs converging on the lantern
    for i in range(6):
        span = 5 - i + (1 if i < 2 else 0)
        c.fill_rect(x - span, base - 15 - i, x + span, base - 14 - i, white)
        c.line(x, base - 15 - i, x - span + 1, base - 15 - i, shade)
    # statue of freedom lantern
    c.fill_rect(x - 1, base - 23, x + 1, base - 21, white)
    c.line(x, base - 23, x, base - 26, INK)


def feature_white_house(c, x, base, rng):
    """White House: low white neoclassical block, columned portico, flag."""
    white = rgb(240, 240, 234)
    shade = rgb(206, 206, 198)
    width = 18
    c.fill_rect(x - width, base - 7, x + width, base, white)
    c.fill_rect(x + width - 5, base - 7, x + width, base, shade)
    c.line(x - width, base - 7, x + width, base - 7, shade)
    # evenly spaced tall windows
    for cx in range(x - width + 2, x + width - 2, 4):
        c.fill_rect(cx, base - 5, cx + 1, base - 2, GLASS_DARK)
    # central portico with columns + triangular pediment
    c.fill_rect(x - 4, base - 9, x + 4, base, white)
    c.fill_poly([(x - 5, base - 9), (x, base - 12), (x + 5, base - 9)], white)
    for cx in (x - 3, x - 1, x + 1, x + 3):
        c.line(cx, base - 8, cx, base - 1, shade)
    # rooftop flag
    c.line(x, base - 12, x, base - 16, INK)
    c.line(x, base - 16, x + 3, base - 15, rgb(196, 42, 48))


def feature_dragon_bridge(c, x, base, rng):
    """Da Nang's Dragon Bridge: golden arching dragon body spanning the deck."""
    gold = rgb(240, 186, 60)
    gold_dark = rgb(202, 148, 40)
    deck = rgb(96, 108, 120)
    c.fill_rect(x - 20, base - 4, x + 20, base - 2, deck)
    # dragon body: undulating golden spine arching over the deck
    points = []
    for i in range(25):
        t = i / 24
        px = x - 18 + int(t * 36)
        py = base - 5 - int(8 * (1 - abs(2 * t - 1) ** 1.4))
        points.append((px, py))
    for i in range(len(points) - 1):
        c.line(points[i][0], points[i][1], points[i + 1][0], points[i + 1][1], gold)
        c.line(
            points[i][0],
            points[i][1] + 1,
            points[i + 1][0],
            points[i + 1][1] + 1,
            gold_dark,
        )
    # spine ridges along the back
    for px, py in points[2::3]:
        c.set(px, py - 1, gold)
    # dragon head rearing at the right end
    hx, hy = points[-1]
    c.fill_rect(hx, hy - 3, hx + 3, hy - 1, gold)
    c.set(hx + 3, hy - 3, gold)
    c.set(hx + 1, hy - 2, rgb(196, 42, 48))
    # legs descending to the deck
    for px, py in points[5::8]:
        c.line(px, py + 1, px, base - 4, gold_dark)


def feature_turtle_tower(c, x, base, rng):
    """Hanoi's Turtle Tower: small tiered tower on a lake islet."""
    stone = rgb(198, 188, 166)
    shade = rgb(158, 148, 126)
    # islet base
    c.fill_rect(x - 6, base - 1, x + 6, base, rgb(96, 130, 90))
    # three shrinking tiers with curved roof lines
    w = 5
    yy = base - 1
    for _tier in range(3):
        c.fill_rect(x - w + 1, yy - 3, x + w - 1, yy, stone)
        c.fill_rect(x + w - 2, yy - 3, x + w - 1, yy, shade)
        # sweeping hip roof wider than the tier
        c.fill_rect(x - w, yy - 4, x + w, yy - 3, rgb(120, 82, 54))
        c.set(x - w, yy - 5, rgb(120, 82, 54))
        c.set(x + w, yy - 5, rgb(120, 82, 54))
        c.set(x, yy - 2, GLASS_DARK)
        yy -= 4
        w -= 1
    c.line(x, yy, x, yy - 2, shade)


def feature_thien_mu(c, x, base, rng):
    """Thien Mu Pagoda (Hue): seven-storey octagonal brick tower."""
    brick = rgb(196, 118, 74)
    brick_dark = rgb(158, 90, 54)
    roof = rgb(90, 78, 68)
    yy = base
    w = 6
    for tier in range(7):
        h = 3
        c.fill_rect(x - w + 1, yy - h, x + w - 1, yy, brick)
        c.fill_rect(x + w - 2, yy - h, x + w - 1, yy, brick_dark)
        # flared eaves wider than the storey — the pagoda rhythm
        c.fill_rect(x - w, yy - h - 1, x + w, yy - h, roof)
        c.set(x - w - 1, yy - h, roof)
        c.set(x + w + 1, yy - h, roof)
        # arched niche
        if w > 2:
            c.set(x, yy - h + 1, brick_dark)
        yy -= h + 1
        w = max(2, w - 1) if tier % 2 else w
    c.line(x, yy, x, yy - 2, brick_dark)


def feature_one_wtc(c, x, base, rng):
    """One World Trade Center: tapering glass prism twisting to the parapet."""
    glass = rgb(118, 168, 200)
    glass_dark = rgb(88, 132, 164)
    height = 44
    top = base - height
    # isosceles taper: wide square base narrowing to a smaller rotated top
    for yy in range(top, base + 1):
        t = (yy - top) / height
        half = int(2.5 + (1 - t) * 3.5)
        c.line(x - half, yy, x + half, yy, glass)
        c.line(x + half - 1, yy, x + half, yy, glass_dark)
    # diagonal corner seams — the twisted-triangle geometry
    c.line(x - 6, base, x - 2, top, glass_dark)
    c.line(x + 6, base, x + 2, top, glass_dark)
    # horizontal floor bands
    for fy in range(top + 4, base, 5):
        c.line(x - 4, fy, x + 4, fy, rgb(158, 200, 226))
    # parapet ring + spire
    c.fill_rect(x - 2, top - 1, x + 2, top, glass_dark)
    c.line(x, top - 1, x, top - 8, INK)
    c.set(x, top - 8, rgb(226, 96, 96))


def feature_transamerica(c, x, base, rng):
    """Transamerica Pyramid: white tapering pyramid tower with the winged
    shoulder fins and a spire — SF's unmistakable silhouette."""
    white = rgb(232, 230, 224)
    shade = rgb(198, 195, 186)
    height = 40
    top = base - height
    half0 = 7
    for yy in range(top, base + 1):
        t = (yy - top) / height
        half = max(1, int(half0 * (1 - t) + 0.5))
        c.line(x - half, yy, x + half, yy, white)
        c.line(x + half, yy, x + half, yy, shade)
    # horizontal floor banding
    for fy in range(top + 6, base, 6):
        half = max(1, int(half0 * (fy - top) / height))
        c.line(x - half + 1, fy, x + half - 1, fy, shade)
    # the two vertical fins — elevator/stair wings on opposing faces
    fin_top = base - int(height * 0.55)
    c.line(x - 2, fin_top, x - 2, base, shade)
    c.line(x + 2, fin_top, x + 2, base, shade)
    # spire
    c.fill_rect(x - 1, top - 2, x + 1, top, white)
    c.line(x, top - 2, x, top - 6, INK)


FEATURES["transamerica"] = feature_transamerica

FEATURES["golden_gate"] = feature_golden_gate
FEATURES["tower_bridge"] = feature_tower_bridge
FEATURES["arch_bridge"] = feature_arch_bridge
FEATURES["q1"] = feature_q1
FEATURES["redeemer"] = feature_redeemer
FEATURES["brasilia_cathedral"] = feature_brasilia_cathedral
FEATURES["congress"] = feature_congress
FEATURES["empire_state"] = feature_empire_state
FEATURES["chrysler"] = feature_chrysler
FEATURES["capitol"] = feature_capitol
FEATURES["white_house"] = feature_white_house
FEATURES["dragon_bridge"] = feature_dragon_bridge
FEATURES["turtle_tower"] = feature_turtle_tower
FEATURES["thien_mu"] = feature_thien_mu
FEATURES["one_wtc"] = feature_one_wtc


def feature_football_stadium(c, x, base, rng):
    """English football ground: rectangular four-stand bowl, corner floodlight
    pylons with distinctive light banks — Anfield, Old Trafford and friends."""
    stand = rgb(168, 172, 178)
    stand_dark = rgb(128, 132, 140)
    roof = rgb(96, 104, 114)
    pitch = rgb(78, 148, 82)
    half = 16
    # tall rear stand — two seating tiers with a horizontal division,
    # executive boxes strip between them, roof cantilevered over the top
    c.fill_rect(x - half, base - 11, x + half, base, stand)
    c.fill_rect(x + half - 5, base - 11, x + half, base, stand_dark)
    c.fill_rect(x - half - 1, base - 13, x + half + 1, base - 11, roof)
    c.line(x - half - 1, base - 13, x + half + 1, base - 13, rgb(70, 76, 86))
    # seating tiers: upper and lower banding with seats peeking through
    c.line(x - half + 1, base - 6, x + half - 1, base - 6, stand_dark)
    for sx in range(x - half + 2, x + half - 1, 4):
        c.set(sx, base - 9, rgb(196, 42, 48) if (sx - x) % 3 else rgb(226, 232, 240))
        c.set(
            sx + 1, base - 3, rgb(226, 232, 240) if (sx - x) % 3 else rgb(196, 42, 48)
        )
    # pitch strip in front with halfway line
    c.fill_rect(x - half + 2, base - 1, x + half - 2, base, pitch)
    c.line(x, base - 1, x, base, WHITE)
    # corner floodlight pylons: thick lattice masts with big lamp banks —
    # the silhouette every English ground had before the bowl conversions
    for fx in (x - half - 3, x + half + 3):
        c.line(fx, base - 13, fx, base - 22, INK)
        c.line(fx + 1, base - 13, fx + 1, base - 22, INK)
        c.fill_rect(fx - 2, base - 26, fx + 3, base - 22, rgb(238, 240, 226))
        for lx in range(fx - 1, fx + 3):
            for ly in range(base - 25, base - 22):
                c.set(lx, ly, rgb(255, 244, 196))


def feature_wembley(c, x, base, rng):
    """Wembley: the bowl plus the signature lattice arch spanning overhead."""
    feature_football_stadium(c, x, base, rng)
    arch = rgb(228, 232, 236)
    # parabolic arch: footed at the right end, peaking high over the middle
    x0, x1 = x - 22, x + 24
    apex_y = base - 36
    span = x1 - x0
    for i in range(span + 1):
        t = i / span
        px = x0 + i
        # parabola peaking slightly right of centre, feet at both ends
        lift = 4 * t * (1 - t)
        py = int(base - 12 - (base - 12 - apex_y) * min(1.0, lift * 1.35))
        c.set(px, py, arch)
        c.set(px, py - 1, arch)
        # lattice: vertical ties descending to the roof line
        if i % 5 == 2 and py < base - 16:
            c.line(px, py, px, base - 14, arch)


FEATURES["football_stadium"] = feature_football_stadium
FEATURES["wembley"] = feature_wembley

FEATURES["tv_tower"] = FEATURES["needle"]
FEATURES["spire"] = FEATURES["monument"]
FEATURES["shrine"] = FEATURES["temple"]

# country, capital, foreground environment, representative built forms
CAPITALS = [
    ("Afghanistan", "Kabul", "mountain", ["palace", "fort"]),
    ("Albania", "Tirana", "mountain", ["clocktower", "mosque"]),
    ("Algeria", "Algiers", "sea", ["fort", "minaret"]),
    ("Andorra", "Andorra la Vella", "mountain", ["church", "bridge"]),
    ("Angola", "Luanda", "sea", ["fort", "towers"]),
    ("Antigua and Barbuda", "Saint John's", "island", ["cathedral", "harbor"]),
    ("Argentina", "Buenos Aires", "river", ["obelisk", "towers"]),
    ("Armenia", "Yerevan", "mountain", ["steps", "monument"]),
    ("Australia", "Canberra", "lake", ["parliament", "monument"]),
    ("Austria", "Vienna", "river", ["cathedral", "palace", "wheel"]),
    ("Azerbaijan", "Baku", "sea", ["flame", "tower"]),
    ("Bahamas", "Nassau", "island", ["fort", "lighthouse"]),
    ("Bahrain", "Manama", "sea", ["towers", "mosque"]),
    ("Bangladesh", "Dhaka", "river", ["government", "mosque"]),
    ("Barbados", "Bridgetown", "harbor", ["parliament", "bridge"]),
    ("Belarus", "Minsk", "river", ["monument", "church"]),
    ("Belgium", "Brussels", "urban", ["atomium", "cathedral"]),
    ("Belize", "Belmopan", "forest", ["parliament"]),
    ("Benin", "Porto-Novo", "tropical", ["mosque", "church"]),
    ("Bhutan", "Thimphu", "mountain", ["temple", "fort"]),
    ("Bolivia", "Sucre", "hills", ["cathedral", "church"]),
    ("Bosnia and Herzegovina", "Sarajevo", "mountain", ["mosque", "bridge"]),
    ("Botswana", "Gaborone", "savanna", ["government", "monument"]),
    ("Brazil", "Brasília", "plains", ["brasilia"]),
    ("Brunei", "Bandar Seri Begawan", "river", ["mosque", "palace"]),
    ("Bulgaria", "Sofia", "mountain", ["cathedral", "monument"]),
    ("Burkina Faso", "Ouagadougou", "savanna", ["monument", "mosque"]),
    ("Burundi", "Gitega", "hills", ["palace", "church"]),
    ("Cabo Verde", "Praia", "island", ["fort", "lighthouse"]),
    ("Cambodia", "Phnom Penh", "river", ["temple", "palace"]),
    ("Cameroon", "Yaoundé", "hills", ["monument", "cathedral"]),
    ("Canada", "Ottawa", "river", ["parliament", "clocktower"]),
    ("Central African Republic", "Bangui", "river", ["monument", "cathedral"]),
    ("Chad", "N'Djamena", "river", ["mosque", "monument"]),
    ("Chile", "Santiago", "mountain", ["towers", "palace"]),
    ("China", "Beijing", "urban", ["temple", "gate", "pagoda"]),
    ("Colombia", "Bogotá", "mountain", ["church", "towers"]),
    ("Comoros", "Moroni", "island", ["mosque"]),
    ("Congo", "Brazzaville", "river", ["tower", "monument"]),
    ("Costa Rica", "San José", "mountain", ["church", "theater"]),
    ("Côte d'Ivoire", "Yamoussoukro", "plains", ["basilica"]),
    ("Croatia", "Zagreb", "urban", ["cathedral", "tower"]),
    ("Cuba", "Havana", "sea", ["dome", "fort"]),
    ("Cyprus", "Nicosia", "dry", ["mosque", "cathedral"]),
    ("Czechia", "Prague", "river", ["castle", "clocktower", "bridge"]),
    ("Democratic Republic of the Congo", "Kinshasa", "river", ["monument", "towers"]),
    ("Denmark", "Copenhagen", "harbor", ["palace", "church", "bridge"]),
    ("Djibouti", "Djibouti City", "sea", ["mosque", "lighthouse"]),
    ("Dominica", "Roseau", "island", ["church", "fort"]),
    ("Dominican Republic", "Santo Domingo", "sea", ["cathedral", "lighthouse"]),
    ("Ecuador", "Quito", "mountain", ["cathedral", "church"]),
    ("Egypt", "Cairo", "river", ["pyramid", "minaret", "tower"]),
    ("El Salvador", "San Salvador", "mountain", ["monument", "cathedral"]),
    ("Equatorial Guinea", "Malabo", "island", ["cathedral", "towers"]),
    ("Eritrea", "Asmara", "dry", ["cathedral", "tower"]),
    ("Estonia", "Tallinn", "sea", ["castle", "church"]),
    ("Eswatini", "Mbabane", "hills", ["government", "church"]),
    ("Ethiopia", "Addis Ababa", "mountain", ["cathedral", "monument"]),
    ("Fiji", "Suva", "island", ["parliament", "church"]),
    ("Finland", "Helsinki", "sea", ["cathedral", "church"]),
    ("France", "Paris", "river", ["eiffel", "arch", "dome"]),
    ("Gabon", "Libreville", "sea", ["towers", "church"]),
    ("Gambia", "Banjul", "river", ["arch", "mosque"]),
    ("Georgia", "Tbilisi", "mountain", ["bridge", "church", "fort"]),
    ("Germany", "Berlin", "river", ["gate", "needle", "cathedral"]),
    ("Ghana", "Accra", "sea", ["arch", "lighthouse"]),
    ("Greece", "Athens", "hills", ["acropolis"]),
    ("Grenada", "Saint George's", "island", ["fort", "church"]),
    ("Guatemala", "Guatemala City", "mountain", ["cathedral", "monument"]),
    ("Guinea", "Conakry", "sea", ["mosque", "monument"]),
    ("Guinea-Bissau", "Bissau", "river", ["fort", "church"]),
    ("Guyana", "Georgetown", "sea", ["church", "lighthouse"]),
    ("Haiti", "Port-au-Prince", "hills", ["cathedral", "monument"]),
    ("Honduras", "Tegucigalpa", "mountain", ["cathedral", "church"]),
    ("Hungary", "Budapest", "river", ["parliament", "bridge", "castle"]),
    ("Iceland", "Reykjavik", "sea", ["modern_church"]),
    ("India", "New Delhi", "plains", ["arch", "government", "minaret"]),
    ("Indonesia", "Jakarta", "urban", ["monument", "towers"]),
    ("Iran", "Tehran", "mountain", ["arch", "tower"]),
    ("Iraq", "Baghdad", "river", ["monument", "mosque"]),
    ("Ireland", "Dublin", "river", ["monument", "bridge"]),
    ("Israel", "Jerusalem", "hills", ["dome_rock", "fort"]),
    ("Italy", "Rome", "river", ["colosseum", "dome"]),
    ("Jamaica", "Kingston", "harbor", ["government", "church"]),
    ("Japan", "Tokyo", "urban", ["needle", "pagoda", "towers"]),
    ("Jordan", "Amman", "desert", ["acropolis", "mosque"]),
    ("Kazakhstan", "Astana", "plains", ["orb_tower", "towers"]),
    ("Kenya", "Nairobi", "savanna", ["tower", "towers"]),
    ("Kiribati", "South Tarawa", "island", ["church"]),
    ("Kuwait", "Kuwait City", "sea", ["orb_tower", "towers"]),
    ("Kyrgyzstan", "Bishkek", "mountain", ["monument", "government"]),
    ("Laos", "Vientiane", "river", ["arch", "temple"]),
    ("Latvia", "Riga", "river", ["church", "cathedral"]),
    ("Lebanon", "Beirut", "sea", ["mosque", "towers"]),
    ("Lesotho", "Maseru", "mountain", ["government", "church"]),
    ("Liberia", "Monrovia", "sea", ["monument", "church"]),
    ("Libya", "Tripoli", "sea", ["fort", "arch"]),
    ("Liechtenstein", "Vaduz", "mountain", ["castle"]),
    ("Lithuania", "Vilnius", "river", ["cathedral", "tower"]),
    ("Luxembourg", "Luxembourg", "river", ["fort", "bridge", "palace"]),
    ("Madagascar", "Antananarivo", "hills", ["palace"]),
    ("Malawi", "Lilongwe", "plains", ["government", "monument"]),
    ("Malaysia", "Kuala Lumpur", "urban", ["twintowers", "needle"]),
    ("Maldives", "Malé", "island", ["mosque"]),
    ("Mali", "Bamako", "river", ["monument", "mosque"]),
    ("Malta", "Valletta", "harbor", ["fort", "dome"]),
    ("Marshall Islands", "Majuro", "island", ["church"]),
    ("Mauritania", "Nouakchott", "desert", ["mosque", "monument"]),
    ("Mauritius", "Port Louis", "harbor", ["fort", "mountain"]),
    ("Mexico", "Mexico City", "mountain", ["monument", "cathedral", "towers"]),
    ("Micronesia", "Palikir", "island", ["government"]),
    ("Moldova", "Chisinau", "urban", ["cathedral", "arch"]),
    ("Monaco", "Monaco", "harbor", ["palace", "towers"]),
    ("Mongolia", "Ulaanbaatar", "mountain", ["temple", "monument"]),
    ("Montenegro", "Podgorica", "mountain", ["bridge", "clocktower"]),
    ("Morocco", "Rabat", "river", ["minaret", "fort"]),
    ("Mozambique", "Maputo", "sea", ["fort", "dome"]),
    ("Myanmar", "Naypyidaw", "plains", ["pagoda", "government"]),
    ("Namibia", "Windhoek", "desert", ["church", "fort"]),
    ("Nauru", "Yaren", "island", ["government"]),
    ("Nepal", "Kathmandu", "mountain", ["pagoda", "temple"]),
    ("Netherlands", "Amsterdam", "canal", ["canalhouses", "windmill"]),
    ("New Zealand", "Wellington", "harbor", ["government", "towers"]),
    ("Nicaragua", "Managua", "lake", ["cathedral", "monument"]),
    ("Niger", "Niamey", "river", ["mosque", "monument"]),
    ("Nigeria", "Abuja", "savanna", ["rock", "mosque"]),
    ("North Korea", "Pyongyang", "river", ["monument", "arch", "tower"]),
    ("North Macedonia", "Skopje", "river", ["bridge", "statue", "fort"]),
    ("Norway", "Oslo", "harbor", ["opera", "cityhall"]),
    ("Oman", "Muscat", "sea", ["mosque", "fort"]),
    ("Pakistan", "Islamabad", "mountain", ["faisal"]),
    ("Palau", "Ngerulmud", "island", ["government"]),
    ("Palestine", "Ramallah", "hills", ["monument", "church"]),
    ("Panama", "Panama City", "sea", ["towers", "bridge"]),
    ("Papua New Guinea", "Port Moresby", "harbor", ["government", "hills"]),
    ("Paraguay", "Asunción", "river", ["palace", "church"]),
    ("Peru", "Lima", "desert", ["cathedral", "monument"]),
    ("Philippines", "Manila", "sea", ["fort", "monument"]),
    ("Poland", "Warsaw", "river", ["palace", "monument", "skyscraper"]),
    ("Portugal", "Lisbon", "river", ["tower", "bridge"]),
    ("Qatar", "Doha", "sea", ["towers", "skyscraper"]),
    ("Romania", "Bucharest", "urban", ["palace", "arch"]),
    ("Russia", "Moscow", "river", ["kremlin", "onion"]),
    ("Rwanda", "Kigali", "hills", ["government", "dome"]),
    ("Saint Kitts and Nevis", "Basseterre", "island", ["church", "fort"]),
    ("Saint Lucia", "Castries", "island", ["cathedral", "fort"]),
    ("Saint Vincent and the Grenadines", "Kingstown", "island", ["church", "fort"]),
    ("Samoa", "Apia", "island", ["government", "church"]),
    ("San Marino", "San Marino", "mountain", ["castle"]),
    ("Sao Tome and Principe", "São Tomé", "island", ["cathedral", "fort"]),
    ("Saudi Arabia", "Riyadh", "desert", ["skyscraper", "fort"]),
    ("Senegal", "Dakar", "sea", ["statue", "mosque"]),
    ("Serbia", "Belgrade", "river", ["fort", "basilica"]),
    ("Seychelles", "Victoria", "island", ["clocktower", "church"]),
    ("Sierra Leone", "Freetown", "sea", ["monument", "church"]),
    ("Singapore", "Singapore", "harbor", ["mbs", "towers"]),
    ("Slovakia", "Bratislava", "river", ["castle", "bridge"]),
    ("Slovenia", "Ljubljana", "river", ["castle", "bridge"]),
    ("Solomon Islands", "Honiara", "island", ["church"]),
    ("Somalia", "Mogadishu", "sea", ["lighthouse", "mosque"]),
    ("South Africa", "Pretoria", "hills", ["monument", "palace"]),
    ("South Korea", "Seoul", "mountain", ["palace", "needle", "towers"]),
    ("South Sudan", "Juba", "river", ["monument", "church"]),
    ("Spain", "Madrid", "urban", ["palace", "gate"]),
    ("Sri Lanka", "Sri Jayawardenepura Kotte", "lake", ["parliament", "temple"]),
    ("Sudan", "Khartoum", "river", ["bridge", "mosque", "tower"]),
    ("Suriname", "Paramaribo", "river", ["fort", "church"]),
    ("Sweden", "Stockholm", "harbor", ["cityhall", "bridge", "palace"]),
    ("Switzerland", "Bern", "river", ["clocktower", "bridge"]),
    ("Syria", "Damascus", "desert", ["mosque", "fort"]),
    ("Tajikistan", "Dushanbe", "mountain", ["monument", "palace"]),
    ("Tanzania", "Dodoma", "hills", ["mosque", "government"]),
    ("Thailand", "Bangkok", "river", ["temple", "palace", "pagoda"]),
    ("Timor-Leste", "Dili", "sea", ["statue", "church"]),
    ("Togo", "Lomé", "sea", ["monument", "church"]),
    ("Tonga", "Nukuʻalofa", "island", ["palace", "church"]),
    ("Trinidad and Tobago", "Port of Spain", "harbor", ["towers", "church"]),
    ("Tunisia", "Tunis", "sea", ["mosque", "arch"]),
    ("Turkey", "Ankara", "hills", ["monument", "fort"]),
    ("Turkmenistan", "Ashgabat", "desert", ["monument", "palace"]),
    ("Tuvalu", "Funafuti", "island", ["church"]),
    ("Uganda", "Kampala", "hills", ["mosque", "church"]),
    ("Ukraine", "Kyiv", "river", ["monument", "church", "dome"]),
    ("United Arab Emirates", "Abu Dhabi", "sea", ["mosque", "towers"]),
    ("United Kingdom", "London", "river", ["wheel", "clocktower", "bridge"]),
    ("United States", "Washington, D.C.", "urban", ["obelisk", "dome"]),
    ("Uruguay", "Montevideo", "sea", ["gate", "tower"]),
    ("Uzbekistan", "Tashkent", "plains", ["tv_tower", "mosque"]),
    ("Vanuatu", "Port Vila", "island", ["church", "government"]),
    ("Vatican City", "Vatican City", "urban", ["basilica", "obelisk"]),
    ("Venezuela", "Caracas", "mountain", ["towers", "obelisk"]),
    ("Vietnam", "Hanoi", "lake", ["temple", "tower"]),
    ("Yemen", "Sana'a", "mountain", ["towerhouses", "minaret"]),
    ("Zambia", "Lusaka", "plains", ["monument", "government"]),
    ("Zimbabwe", "Harare", "plains", ["monument", "tower"]),
]

# A few entries intentionally use broad civic forms when a capital has no globally
# recognizable skyline symbol at this tiny resolution.
ALIASES = {
    "harbor": "fort",
    "theater": "dome",
    "mountain": "rock",
    "hills": "rock",
}

CONTINENT_ORDER = [
    "Europe",
    "Asia",
    "Africa",
    "North America",
    "South America",
    "Oceania",
]

CONTINENT_COUNTRIES = {
    "Europe": {
        "Albania",
        "Andorra",
        "Austria",
        "Belarus",
        "Belgium",
        "Bosnia and Herzegovina",
        "Bulgaria",
        "Croatia",
        "Czechia",
        "Denmark",
        "Estonia",
        "Finland",
        "France",
        "Germany",
        "Greece",
        "Hungary",
        "Iceland",
        "Ireland",
        "Italy",
        "Latvia",
        "Liechtenstein",
        "Lithuania",
        "Luxembourg",
        "Malta",
        "Moldova",
        "Monaco",
        "Montenegro",
        "Netherlands",
        "North Macedonia",
        "Norway",
        "Poland",
        "Portugal",
        "Romania",
        "Russia",
        "San Marino",
        "Serbia",
        "Slovakia",
        "Slovenia",
        "Spain",
        "Sweden",
        "Switzerland",
        "Ukraine",
        "United Kingdom",
        "Vatican City",
    },
    "Asia": {
        "Afghanistan",
        "Armenia",
        "Azerbaijan",
        "Bahrain",
        "Bangladesh",
        "Bhutan",
        "Brunei",
        "Cambodia",
        "China",
        "Cyprus",
        "Georgia",
        "India",
        "Indonesia",
        "Iran",
        "Iraq",
        "Israel",
        "Japan",
        "Jordan",
        "Kazakhstan",
        "Kuwait",
        "Kyrgyzstan",
        "Laos",
        "Lebanon",
        "Malaysia",
        "Maldives",
        "Mongolia",
        "Myanmar",
        "Nepal",
        "North Korea",
        "Oman",
        "Pakistan",
        "Palestine",
        "Philippines",
        "Qatar",
        "Saudi Arabia",
        "Singapore",
        "South Korea",
        "Sri Lanka",
        "Syria",
        "Tajikistan",
        "Thailand",
        "Timor-Leste",
        "Turkey",
        "Turkmenistan",
        "United Arab Emirates",
        "Uzbekistan",
        "Vietnam",
        "Yemen",
    },
    "Africa": {
        "Algeria",
        "Angola",
        "Benin",
        "Botswana",
        "Burkina Faso",
        "Burundi",
        "Cabo Verde",
        "Cameroon",
        "Central African Republic",
        "Chad",
        "Comoros",
        "Congo",
        "Democratic Republic of the Congo",
        "Côte d'Ivoire",
        "Djibouti",
        "Egypt",
        "Equatorial Guinea",
        "Eritrea",
        "Eswatini",
        "Ethiopia",
        "Gabon",
        "Gambia",
        "Ghana",
        "Guinea",
        "Guinea-Bissau",
        "Kenya",
        "Lesotho",
        "Liberia",
        "Libya",
        "Madagascar",
        "Malawi",
        "Mali",
        "Mauritania",
        "Mauritius",
        "Morocco",
        "Mozambique",
        "Namibia",
        "Niger",
        "Nigeria",
        "Rwanda",
        "Sao Tome and Principe",
        "Senegal",
        "Seychelles",
        "Sierra Leone",
        "Somalia",
        "South Africa",
        "South Sudan",
        "Sudan",
        "Tanzania",
        "Togo",
        "Tunisia",
        "Uganda",
        "Zambia",
        "Zimbabwe",
    },
    "North America": {
        "Antigua and Barbuda",
        "Bahamas",
        "Barbados",
        "Belize",
        "Canada",
        "Costa Rica",
        "Cuba",
        "Dominica",
        "Dominican Republic",
        "El Salvador",
        "Grenada",
        "Guatemala",
        "Haiti",
        "Honduras",
        "Jamaica",
        "Mexico",
        "Nicaragua",
        "Panama",
        "Saint Kitts and Nevis",
        "Saint Lucia",
        "Saint Vincent and the Grenadines",
        "Trinidad and Tobago",
        "United States",
    },
    "South America": {
        "Argentina",
        "Bolivia",
        "Brazil",
        "Chile",
        "Colombia",
        "Ecuador",
        "Guyana",
        "Paraguay",
        "Peru",
        "Suriname",
        "Uruguay",
        "Venezuela",
    },
    "Oceania": {
        "Australia",
        "Fiji",
        "Kiribati",
        "Marshall Islands",
        "Micronesia",
        "Nauru",
        "New Zealand",
        "Palau",
        "Papua New Guinea",
        "Samoa",
        "Solomon Islands",
        "Tonga",
        "Tuvalu",
        "Vanuatu",
    },
}

COUNTRY_TO_CONTINENT = {
    country: continent
    for continent, countries in CONTINENT_COUNTRIES.items()
    for country in countries
}


def continent_for_country(country):
    return COUNTRY_TO_CONTINENT[country]


def ordered_capitals():
    order = {continent: index for index, continent in enumerate(CONTINENT_ORDER)}
    return sorted(
        CAPITALS,
        key=lambda row: (order[continent_for_country(row[0])], row[0]),
    )


def canonical_feature(name):
    return ALIASES.get(name, name)


# ---------------------------------------------------------------- Ho Chi Minh


def draw_independence_palace(c, x, base):
    """Reunification/Independence Palace: horizontal white modernist slab with
    the signature concrete lattice facade and rooftop pavilion."""
    wall = rgb(238, 234, 222)
    shade = rgb(206, 200, 184)
    lattice = rgb(172, 166, 150)
    width = 44
    x0, x1 = x - width // 2, x + width // 2
    top = base - 16
    c.fill_rect(x0, top, x1, base, wall)
    c.fill_rect(x1 - 3, top, x1, base, shade)
    # horizontal floor lines — the strong horizontal rhythm of the real facade
    for fy in range(top + 3, base - 1, 4):
        c.line(x0, fy, x1, fy, lattice)
    # vertical bamboo-like lattice columns across the front
    for cx in range(x0 + 2, x1 - 2, 4):
        c.line(cx, top + 1, cx, base - 1, shade)
    # recessed dark window strips between the lattice
    for cx in range(x0 + 4, x1 - 3, 4):
        for fy in range(top + 2, base - 2, 4):
            c.fill_rect(cx - 1, fy, cx, fy + 1, GLASS_DARK)
    # central entrance portico
    c.fill_rect(x - 3, base - 6, x + 3, base, shade)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    # rooftop pavilion and flag
    c.fill_rect(x - 6, top - 3, x + 6, top - 1, wall)
    c.line(x, top - 3, x, top - 8, INK)
    c.line(x, top - 8, x + 3, top - 7, rgb(196, 42, 48))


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
    # helipad — cantilevered disc on the right face, about 3/4 up
    hy = top + 9
    c.fill_rect(x + 4, hy, x + 11, hy + 2, rgb(96, 108, 120))
    c.fill_rect(x + 4, hy + 2, x + 11, hy + 2, rgb(64, 74, 86))
    c.set(x + 8, hy - 1, WHITE)
    c.line(x + 7, hy, x + 9, hy, WHITE)
    c.line(x + 5, hy + 3, x + 3, hy + 6, rgb(96, 108, 120))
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


# ---------------------------------------------------------------------------
# Country landmark portraits: Africa — one country per region, five each.
# ---------------------------------------------------------------------------


def paint_dome(c, cx, basey, r, color, dark=None):
    """Solid hemisphere of radius r sitting on row basey (top of a drum)."""
    for dy in range(1, r + 1):
        span = int((r * r - dy * dy) ** 0.5)
        y = basey - dy
        c.line(cx - span, y, cx + span, y, color)
        if dark is not None and span > 1:
            c.line(cx + span - 1, y, cx + span, y, dark)


def paint_onion(c, cx, basey, r, color):
    """Onion dome: bulging belly closing to a point with a finial."""
    rows = [1, r, r + 1, r, max(1, r - 1), max(1, r - 2), 1]
    for i, span in enumerate(rows):
        y = basey - r - 1 + i
        c.line(cx - span, y, cx + span, y, color)
    c.line(cx, basey - r - 1, cx, basey - r - 3, color)
    c.set(cx, basey - r - 4, GOLD)


def paint_minaret(c, x, base, height, color, dark=None):
    """Ottoman pencil minaret: shaft, balcony ring, conical cap."""
    top = base - height
    c.fill_rect(x - 1, top + 4, x + 1, base, color)
    if dark is not None:
        c.line(x + 1, top + 4, x + 1, base, dark)
    for by in (top + height // 3, top + 2 * height // 3):
        c.line(x - 2, by, x + 2, by, color)
    for i in range(4):
        c.line(x - 1, top + 3 - i, x + 1, top + 3 - i, color)
        if i > 0:
            c.fill_rect(x - 1 + i, top + 3 - i, x + 1 - i, top + 3 - i, rgb(0, 0, 0, 0))
            c.set(x - 1 + i, top + 3 - i, color)
    c.line(x, top - 1, x, top + 1, color)


# ---- Egypt (Northern Africa) ----------------------------------------------


def draw_great_pyramid(c, x, base):
    """Great Pyramid of Giza: smooth-sided stepped edges, two-tone faces with
    the lighter lit face on the left and the apex slightly intact."""
    height = 24
    half = 17
    top = base - height
    for i in range(height):
        y = base - i
        span = half - int(i * half / height)
        lit = rgb(233, 196, 128)
        shd = rgb(196, 152, 92)
        c.line(x - span, y, x, y, lit)
        c.line(x + 1, y, x + span, y, shd)
    # stepped casing texture on the shadow face
    for i in range(3, height, 4):
        y = base - i
        span = half - int(i * half / height)
        c.line(x + 2, y, x + span, y, rgb(176, 134, 78))
    # capstone remnant
    c.line(x - 1, top - 1, x + 1, top - 1, rgb(240, 210, 150))


def draw_great_sphinx(c, x, base):
    """Great Sphinx: recumbent lion body with the nemes-headdress head rising
    in front — reads as a long low mass with an upright head block."""
    sand = rgb(224, 188, 120)
    dark = rgb(184, 142, 84)
    # lion body — long low mass stretching right
    c.fill_rect(x - 2, base - 5, x + 16, base, sand)
    c.fill_rect(x + 12, base - 5, x + 16, base, dark)
    # haunch at rear
    c.fill_rect(x + 10, base - 7, x + 16, base - 5, sand)
    c.line(x + 14, base - 7, x + 16, base - 7, dark)
    # front paws reaching forward
    c.fill_rect(x - 9, base - 2, x - 2, base, sand)
    c.line(x - 9, base - 1, x - 2, base - 1, dark)
    # chest and head with nemes headdress
    c.fill_rect(x - 4, base - 9, x - 1, base - 4, sand)
    c.fill_rect(x - 6, base - 13, x, base - 9, sand)
    c.fill_rect(x - 6, base - 13, x - 4, base - 9, dark)
    # headdress flares
    c.line(x - 6, base - 9, x - 7, base - 6, dark)
    c.line(x, base - 9, x + 1, base - 6, dark)
    # face shadow
    c.set(x - 3, base - 11, INK)
    c.set(x - 2, base - 11, INK)


def draw_cairo_tower(c, x, base):
    """Cairo Tower: open-lattice concrete shaft swelling into the lotus-bud
    crown — the lattice texture and flared top are the identity."""
    concrete = rgb(222, 210, 186)
    dark = rgb(178, 164, 140)
    height = 34
    top = base - height
    # lattice shaft — verticals plus X cross-ties, widening slightly downward
    for dx in (-3, -1, 1, 3):
        c.line(x + dx, top + 8, x + dx, base, concrete)
    for yy in range(top + 9, base, 3):
        c.line(x - 3, yy, x + 3, yy, concrete)
        c.line(x - 3, yy, x + 3, yy + 2, dark)
        c.line(x + 3, yy, x - 3, yy + 2, dark)
    # base flare
    c.fill_rect(x - 4, base - 2, x + 4, base, concrete)
    # lotus crown — widening observation bulb
    for i, span in enumerate((2, 4, 5, 5, 4, 3)):
        y = top + 7 - i
        c.line(x - span, y, x + span, y, concrete)
        c.line(x + span - 1, y, x + span, y, dark)
    # glazed band inside the bulb
    c.line(x - 4, top + 4, x + 4, top + 4, GLASS_DARK)
    c.line(x - 4, top + 3, x + 4, top + 3, GLASS)
    # antenna
    c.line(x, top + 1, x, top - 3, INK)


def draw_muhammad_ali_mosque(c, x, base):
    """Mosque of Muhammad Ali (Citadel): cascading Ottoman domes — big central
    dome on a drum, half-domes around it, twin pencil minarets."""
    stone = rgb(214, 198, 168)
    dark = rgb(170, 152, 122)
    lead = rgb(150, 160, 168)
    width = 26
    x0 = x - width // 2
    # main prayer-hall block
    c.fill_rect(x0, base - 10, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 10, x0 + width, base, dark)
    # arched windows
    for ax in range(x0 + 2, x0 + width - 4, 5):
        c.fill_rect(ax, base - 6, ax + 2, base - 2, INK)
        c.set(ax + 1, base - 6, stone)
    # cascade of small domes along the front
    for dx in (-9, -4, 4, 9):
        paint_dome(c, x + dx, base - 10, 2, lead, CONCRETE_DARK)
    # central drum + great dome
    c.fill_rect(x - 5, base - 14, x + 5, base - 10, stone)
    c.fill_rect(x + 3, base - 14, x + 5, base - 10, dark)
    paint_dome(c, x, base - 14, 5, lead, CONCRETE_DARK)
    c.line(x, base - 19, x, base - 21, GOLD)
    # twin pencil minarets
    paint_minaret(c, x - 10, base, 26, stone, dark)
    paint_minaret(c, x + 10, base, 26, stone, dark)


def draw_sultan_hassan(c, x, base):
    """Sultan Hassan Mosque-Madrasa: monumental Mamluk block with the tall
    pointed-arch portal recess and a single octagonal minaret."""
    stone = rgb(206, 180, 138)
    dark = rgb(160, 134, 96)
    width = 24
    x0 = x - width // 2
    # massive sheer walls
    c.fill_rect(x0, base - 16, x0 + width, base, stone)
    c.fill_rect(x0 + width - 4, base - 16, x0 + width, base, dark)
    # crenellated crown
    for cxn in range(x0, x0 + width + 1, 3):
        c.line(cxn, base - 16, cxn, base - 18, stone)
    # towering portal recess — the signature
    c.fill_rect(x - 2, base - 15, x + 2, base, dark)
    c.fill_rect(x - 1, base - 14, x + 1, base, INK)
    # muqarnas hood hint: stepped arch top
    c.line(x - 2, base - 15, x - 1, base - 16, stone)
    c.line(x + 2, base - 15, x + 1, base - 16, stone)
    # small trefoil windows
    for wx in (x0 + 3, x0 + width - 6):
        c.fill_rect(wx, base - 10, wx + 1, base - 7, INK)
    # single ornate minaret at the corner
    mx = x0 + width + 2
    c.fill_rect(mx - 1, base - 22, mx + 1, base - 6, stone)
    c.line(mx + 1, base - 22, mx + 1, base - 6, dark)
    c.line(mx - 2, base - 18, mx + 2, base - 18, stone)
    paint_dome(c, mx, base - 22, 2, stone, dark)
    c.line(mx, base - 24, mx, base - 26, GOLD)


# ---- Ghana (Western Africa) -----------------------------------------------


def draw_independence_arch(c, x, base):
    """Independence Arch (Black Star Gate): wide triumphal arch of cream
    concrete, the black star seated on the entablature."""
    cream = rgb(238, 228, 204)
    dark = rgb(200, 188, 162)
    width = 20
    x0 = x - width // 2
    # piers
    c.fill_rect(x0, base - 12, x0 + 4, base, cream)
    c.fill_rect(x0 + width - 4, base - 12, x0 + width, base, cream)
    c.line(x0 + 4, base - 12, x0 + 4, base, dark)
    c.line(x0 + width - 1, base - 12, x0 + width - 1, base, dark)
    # entablature spanning the void
    c.fill_rect(x0 - 1, base - 15, x0 + width + 1, base - 12, cream)
    c.line(x0 - 1, base - 12, x0 + width + 1, base - 12, dark)
    # arch curve biting into the opening's top corners
    c.set(x0 + 5, base - 11, cream)
    c.set(x0 + width - 5, base - 11, cream)
    # black star on top — the one unmissable detail
    sy = base - 16
    c.set(x, sy, INK)
    c.line(x, sy - 1, x, sy - 3, INK)
    c.line(x - 2, sy - 1, x + 2, sy - 1, INK)
    c.set(x - 1, sy - 2, INK)
    c.set(x + 1, sy - 2, INK)
    c.set(x - 1, sy, INK)
    c.set(x + 1, sy, INK)


def draw_national_theatre_ghana(c, x, base):
    """National Theatre of Ghana: white sail-like concrete shells rising over
    a dark glass base — reads as a ship or open palms."""
    shell = rgb(240, 240, 232)
    dark = rgb(198, 198, 188)
    width = 24
    x0 = x - width // 2
    # dark recessed base band
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, GLASS_DARK)
    c.fill_rect(x0, base - 2, x0 + width, base, CONCRETE)
    # two sweeping shells curving up and inward
    for i in range(10):
        y = base - 5 - i
        c.line(x0 + 1 + i, y, x0 + 3 + i // 2, y, shell)
        c.line(x0 + width - 1 - i, y, x0 + width - 3 - i // 2, y, shell)
    # shell edge shading
    for i in range(6):
        y = base - 5 - i
        c.set(x0 + 3 + i // 2, y, dark)
        c.set(x0 + width - 3 - i // 2, y, dark)
    # low connecting roof between the shells
    c.fill_rect(x - 4, base - 6, x + 4, base - 5, shell)


def draw_osu_castle(c, x, base):
    """Osu Castle: whitewashed fort — crenellated curtain wall, small corner
    bastion and a squat tower, all white against the sky."""
    white = rgb(242, 242, 236)
    grey = rgb(208, 208, 198)
    width = 26
    x0 = x - width // 2
    # curtain wall
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, grey)
    # battlements
    for bx in range(x0, x0 + width + 1, 3):
        c.line(bx, base - 7, bx, base - 9, white)
    # gun slits
    for sx in range(x0 + 2, x0 + width - 2, 5):
        c.set(sx, base - 4, INK)
    # corner bastion — squat round tower at left
    c.fill_rect(x0 - 3, base - 9, x0 + 1, base, white)
    c.fill_rect(x0 - 4, base - 10, x0 + 2, base - 9, grey)
    # taller watch tower behind right end
    c.fill_rect(x0 + width - 8, base - 13, x0 + width - 4, base - 7, white)
    c.fill_rect(x0 + width - 9, base - 14, x0 + width - 3, base - 13, grey)
    c.set(x0 + width - 6, base - 11, INK)


def draw_jamestown_lighthouse(c, x, base):
    """Jamestown Lighthouse: red-and-white banded cylinder on a small gallery
    platform with the lantern room on top."""
    red = rgb(204, 52, 48)
    white = rgb(244, 242, 234)
    # gallery base structure
    c.fill_rect(x - 4, base - 2, x + 4, base, CONCRETE)
    # banded tower — slightly tapering
    bands = [white, red, white, red, white]
    for i, col in enumerate(bands):
        y1 = base - 3 - i * 3
        y0 = y1 - 2
        half = 2 if i % 2 == 0 else 2
        c.fill_rect(x - half, y0, x + half, y1, col)
        c.line(x + half, y0, x + half, y1, shade(col, 0.78))
    # gallery railing + lantern room
    c.line(x - 3, base - 18, x + 3, base - 18, INK)
    c.fill_rect(x - 1, base - 21, x + 1, base - 19, GLASS_DARK)
    c.line(x - 1, base - 22, x + 1, base - 22, INK)
    c.line(x, base - 23, x, base - 24, INK)


def draw_nkrumah_mausoleum(c, x, base):
    """Kwame Nkrumah Mausoleum: the inverted-V marble clad monument — like a
    swooping tent or a tree of hands — on a stepped plinth."""
    marble = rgb(228, 226, 220)
    dark = rgb(186, 184, 176)
    # stepped plinth
    c.fill_rect(x - 8, base - 2, x + 8, base, dark)
    c.fill_rect(x - 6, base - 3, x + 6, base - 2, marble)
    # the great inverted-V: two sweeping slabs meeting at the apex
    for i in range(11):
        y = base - 4 - i
        spread = 6 - i // 2
        c.line(x - spread, y, x - spread + 1, y, marble)
        c.line(x + spread - 1, y, x + spread, y, marble)
        if i % 3 == 0:
            c.set(x + spread, y, dark)
    # apex star hint
    c.set(x, base - 15, INK)
    # dark opening under the vault
    c.fill_rect(x - 1, base - 5, x + 1, base - 3, INK)


# ---- Kenya (Eastern Africa) -----------------------------------------------


def draw_kicc(c, x, base):
    """KICC Nairobi: the cylindrical drum tower capped by a wide saucer disc,
    on a flared cone plinth — Nairobi's unmistakable silhouette."""
    concrete = rgb(186, 172, 148)
    dark = rgb(142, 128, 106)
    glass = rgb(96, 130, 148)
    height = 26
    top = base - height
    # flared cone plinth
    for i in range(5):
        span = 4 + i
        y = base - 4 + i
        c.line(x - span, y, x + span, y, concrete)
    # cylindrical shaft
    c.fill_rect(x - 3, top + 5, x + 3, base - 5, concrete)
    c.fill_rect(x + 1, top + 5, x + 3, base - 5, dark)
    # vertical ribs
    for dx in (-2, 0):
        c.line(x + dx, top + 5, x + dx, base - 5, dark)
    # helipad saucer — the wide disc ring near the top
    c.fill_rect(x - 7, top + 2, x + 7, top + 4, concrete)
    c.line(x - 7, top + 4, x + 7, top + 4, dark)
    c.line(x - 6, top + 1, x + 6, top + 1, dark)
    # glazed lantern band above the disc
    c.fill_rect(x - 2, top - 1, x + 2, top + 1, glass)
    c.line(x, top - 2, x, top - 3, INK)


def draw_times_tower(c, x, base):
    """Times Tower: tall slab office tower with the strong vertical striping
    and setback crown — Nairobi's clocktower-in-the-sky."""
    concrete = rgb(200, 188, 164)
    dark = rgb(154, 142, 120)
    glass = rgb(72, 110, 136)
    height = 30
    top = base - height
    # slab
    c.fill_rect(x - 5, top, x + 5, base, concrete)
    c.fill_rect(x + 3, top, x + 5, base, dark)
    # strong vertical striping
    for dx in (-4, -2, 0, 2):
        c.line(x + dx, top + 1, x + dx, base - 1, glass)
    # podium
    c.fill_rect(x - 8, base - 3, x + 8, base, concrete)
    c.fill_rect(x - 7, base - 2, x + 7, base - 1, glass)
    # crown band + mast
    c.fill_rect(x - 5, top - 1, x + 5, top + 1, dark)
    c.line(x, top - 1, x, top - 4, INK)


def draw_jamia_mosque(c, x, base):
    """Jamia Mosque Nairobi: white prayer hall with the silver central dome
    and twin striped minarets framing a recessed arched front."""
    white = rgb(240, 240, 232)
    dark = rgb(202, 202, 192)
    green = rgb(38, 122, 86)
    width = 22
    x0 = x - width // 2
    c.fill_rect(x0, base - 9, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # triple arched front
    for ax in range(x0 + 2, x0 + width - 4, 6):
        c.fill_rect(ax, base - 5, ax + 2, base, INK)
        c.set(ax + 1, base - 5, white)
    # green banding accent
    c.line(x0, base - 8, x0 + width, base - 8, green)
    # central silver dome
    c.fill_rect(x - 3, base - 11, x + 3, base - 9, white)
    paint_dome(c, x, base - 11, 3, rgb(196, 206, 212), CONCRETE_DARK)
    c.line(x, base - 14, x, base - 15, GOLD)
    # twin striped minarets
    for mx in (x0 - 2, x0 + width + 2):
        c.fill_rect(mx - 1, base - 20, mx + 1, base, white)
        for by in range(base - 17, base - 4, 5):
            c.line(mx - 1, by, mx + 1, by, green)
        c.line(mx - 2, base - 15, mx + 2, base - 15, white)
        paint_dome(c, mx, base - 20, 1, rgb(196, 206, 212))
        c.line(mx, base - 21, mx, base - 23, GOLD)


def draw_uhuru_monument(c, x, base):
    """Uhuru Gardens monument: the independence obelisk on broad ceremonial
    steps, a slim tapering needle."""
    stone = rgb(212, 204, 186)
    dark = rgb(166, 158, 140)
    # wide ceremonial steps
    c.fill_rect(x - 7, base - 1, x + 7, base, dark)
    c.fill_rect(x - 5, base - 2, x + 5, base - 1, stone)
    # tapering obelisk
    height = 20
    for i in range(height):
        y = base - 3 - i
        half = max(0, 2 - i // 8)
        c.line(x - half, y, x + half, y, stone)
        c.set(x + half, y, dark)
    c.line(x, base - 3 - height, x, base - 5 - height, stone)


def draw_parliament_nairobi(c, x, base):
    """Parliament Buildings Nairobi: colonnaded civic block with a central
    clock tower in warm stone."""
    stone = rgb(214, 190, 150)
    dark = rgb(168, 144, 106)
    width = 26
    x0 = x - width // 2
    # main block
    c.fill_rect(x0, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # colonnade rhythm
    for cxn in range(x0 + 2, x0 + width - 2, 4):
        c.line(cxn, base - 6, cxn, base - 1, dark)
    # parapet
    c.line(x0, base - 9, x0 + width, base - 9, stone)
    # central clock tower
    c.fill_rect(x - 2, base - 17, x + 2, base - 8, stone)
    c.line(x + 2, base - 17, x + 2, base - 8, dark)
    c.fill_rect(x - 1, base - 15, x + 1, base - 13, WHITE)
    c.set(x, base - 14, INK)
    # pyramid cap + flag
    for i in range(3):
        c.line(x - 2 + i, base - 18 - i, x + 2 - i, base - 18 - i, rgb(104, 84, 60))
    c.line(x, base - 21, x, base - 24, INK)
    c.line(x, base - 24, x + 2, base - 23, rgb(26, 26, 26))


# ---- DR Congo (Middle Africa) ---------------------------------------------


def draw_echangeur_tower(c, x, base):
    """Tour de l'Échangeur (Limete): four X-braced legs converging into a
    slender core with the stacked observation pods — Kinshasa's icon."""
    concrete = rgb(198, 188, 170)
    dark = rgb(150, 140, 122)
    height = 30
    top = base - height
    # four splayed legs converging
    for i in range(12):
        y = base - i
        spread = 7 - i // 2
        c.set(x - spread, y, concrete)
        c.set(x + spread, y, concrete)
        c.set(x - spread + 1, y, dark)
        c.set(x + spread - 1, y, dark)
    # X bracing between the legs
    for yy in range(base - 11, base, 3):
        c.line(x - (7 - (base - yy) // 2) + 1, yy, x - 3, yy - 2, dark)
        c.line(x + (7 - (base - yy) // 2) - 1, yy, x + 3, yy - 2, dark)
    # core shaft continuing upward
    c.fill_rect(x - 2, top + 6, x + 2, base - 10, concrete)
    c.line(x + 2, top + 6, x + 2, base - 10, dark)
    # stacked observation pods — two bulging drums
    for py, half in ((top + 4, 4), (top + 1, 3)):
        c.fill_rect(x - half, py, x + half, py + 1, concrete)
        c.line(x - half, py + 1, x + half, py + 1, dark)
        c.line(x - half + 1, py, x + half - 1, py, GLASS_DARK)
    # antenna mast
    c.line(x, top, x, top - 3, INK)


def draw_palais_nation(c, x, base):
    """Palais de la Nation: long colonnaded white facade with the central
    pedimented portico — the presidential palace on the Congo river."""
    white = rgb(238, 236, 226)
    dark = rgb(198, 196, 186)
    width = 30
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # colonnade across the whole front
    for cxn in range(x0 + 1, x0 + width - 1, 3):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # central portico with pediment
    c.fill_rect(x - 5, base - 9, x + 5, base - 7, white)
    for i in range(4):
        span = 5 - i
        c.line(x - span, base - 10 - i, x + span, base - 10 - i, white)
    c.line(x + 4, base - 10, x, base - 13, dark)
    # domelet over the portico
    paint_dome(c, x, base - 13, 2, rgb(150, 158, 164), CONCRETE_DARK)


def draw_sainte_anne(c, x, base):
    """Basilique Sainte-Anne du Congo: brick modernist basilica — tall gabled
    nave with slit windows and a slim detached-looking campanile."""
    brick = rgb(168, 96, 72)
    dark = rgb(126, 68, 50)
    width = 16
    x0 = x - width // 2
    # gabled nave
    c.fill_rect(x0, base - 9, x0 + width, base, brick)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    for i in range(5):
        span = width // 2 - 1 - i
        c.line(x - span, base - 10 - i, x + span, base - 10 - i, brick)
    # vertical slit windows — the modernist rhythm
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.line(wx, base - 7, wx, base - 3, INK)
    # rose slit
    c.line(x, base - 12, x, base - 10, INK)
    # slim campanile
    cx0 = x0 + width + 3
    c.fill_rect(cx0 - 1, base - 18, cx0 + 1, base, brick)
    c.line(cx0 + 1, base - 18, cx0 + 1, base, dark)
    c.fill_rect(cx0 - 1, base - 17, cx0 + 1, base - 15, INK)
    c.line(cx0, base - 18, cx0, base - 21, INK)
    c.line(cx0 - 1, base - 20, cx0 + 1, base - 20, INK)


def draw_stade_martyrs(c, x, base):
    """Stade des Martyrs: huge oval concrete bowl — sweeping curved stands
    with the open rim, floodlight pylons at the shoulders."""
    concrete = rgb(196, 190, 176)
    dark = rgb(150, 144, 130)
    # solid stepped ellipse bowl
    spans = [15, 16, 15, 14, 12, 9]
    for i, half in enumerate(spans):
        y = base - i
        c.line(x - half, y, x + half, y, concrete)
        c.line(x + half - 2, y, x + half, y, dark)
    # open dark mouth — the pitch void at the rim
    rim = base - len(spans) + 1
    c.fill_rect(x - 8, rim, x + 8, rim + 1, INK)
    # rim lip
    c.line(x - 15, rim - 1, x + 15, rim - 1, dark)
    # gate arches at the base
    for ax in (x - 10, x - 1, x + 8):
        c.fill_rect(ax, base - 1, ax + 2, base, INK)
    # floodlight pylons
    for px in (x - 13, x + 13):
        c.line(px, base - 5, px, base - 15, CONCRETE_DARK)
        c.fill_rect(px - 1, base - 17, px + 1, base - 15, rgb(224, 228, 232))
        c.line(px - 1, base - 17, px + 1, base - 17, INK)


def draw_kinshasa_temple(c, x, base):
    """Kinshasa DR Congo Temple: brilliant white LDS temple — compact block
    with the single slender spire carrying the angel statue."""
    white = rgb(248, 248, 244)
    dark = rgb(204, 204, 194)
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 2, base - 8, x0 + width, base, dark)
    # recessed vertical window slits
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.line(wx, base - 6, wx, base - 2, rgb(120, 150, 170))
    # parapet band
    c.line(x0, base - 9, x0 + width, base - 9, dark)
    # single slender spire
    sx = x - 2
    c.fill_rect(sx - 1, base - 14, sx + 1, base - 9, white)
    for i in range(5):
        span = max(0, 1 - i // 3)
        c.line(sx - span, base - 15 - i, sx + span, base - 15 - i, white)
    c.line(sx, base - 20, sx, base - 22, white)
    # angel Moroni glint
    c.set(sx, base - 23, GOLD)


# ---- South Africa (Southern Africa) ---------------------------------------


def draw_hillbrow_tower(c, x, base):
    """Hillbrow Tower: Africa's tall concrete telecom tower — gently tapering
    shaft, two stacked equipment discs and the needle mast."""
    concrete = rgb(196, 192, 182)
    dark = rgb(150, 146, 136)
    height = 36
    top = base - height
    # tapering shaft
    for i in range(height - 8):
        y = base - i
        half = 3 - i // 12
        c.line(x - half, y, x + half, y, concrete)
        c.set(x + half, y, dark)
    # lower wide disc
    c.fill_rect(x - 5, top + 6, x + 5, top + 7, concrete)
    c.line(x - 5, top + 7, x + 5, top + 7, dark)
    # upper smaller disc
    c.fill_rect(x - 4, top + 2, x + 4, top + 3, concrete)
    c.line(x - 4, top + 3, x + 4, top + 3, dark)
    # glazed band between discs
    c.fill_rect(x - 2, top + 4, x + 2, top + 5, GLASS_DARK)
    # needle
    c.line(x, top + 1, x, top - 3, INK)


def draw_ponte_city(c, x, base):
    """Ponte City: the hollow-cylinder tower — a full drum of repeating
    windows with the open core hinted by the pale crown band."""
    concrete = rgb(176, 168, 156)
    dark = rgb(134, 126, 114)
    glass = rgb(70, 98, 122)
    height = 28
    top = base - height
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, top, x0 + width, base, concrete)
    c.fill_rect(x0 + width - 3, top, x0 + width, base, dark)
    # dense window grid wrapping the drum
    for wy in range(top + 2, base - 1, 3):
        for wx in range(x0 + 1, x0 + width - 1, 3):
            c.set(wx, wy, glass)
    # crown band — the sign ring that crowns the hollow core
    c.fill_rect(x0, top - 1, x0 + width, top + 1, rgb(224, 226, 230))
    c.line(x0, top - 1, x0 + width, top - 1, INK)
    c.line(x, top - 1, x, top - 3, INK)


def draw_carlton_centre(c, x, base):
    """Carlton Centre: Africa's long-time tallest office slab — broad dark
    gridded shaft with the slight shoulder setbacks near the crown."""
    concrete = rgb(112, 118, 128)
    dark = rgb(82, 88, 98)
    glass = rgb(52, 78, 102)
    height = 32
    top = base - height
    width = 12
    x0 = x - width // 2
    c.fill_rect(x0, top, x0 + width, base, concrete)
    c.fill_rect(x0 + width - 3, top, x0 + width, base, dark)
    # dense grid
    for wy in range(top + 2, base, 3):
        c.line(x0, wy, x0 + width - 1, wy, glass)
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.line(wx, top + 1, wx, base, dark)
    # crown setback + mast
    c.fill_rect(x0 + 1, top - 2, x0 + width - 1, top, dark)
    c.line(x, top - 2, x, top - 5, INK)
    # shopping arcade skirt
    c.fill_rect(x0 - 4, base - 3, x0 + width + 4, base, rgb(150, 156, 164))


def draw_soccer_city(c, x, base):
    """Soccer City (FNB Stadium): the giant calabash — rounded earthen bowl
    with the ring of rectangular cladding panels and open top rim."""
    clay = rgb(196, 120, 72)
    dark = rgb(150, 88, 50)
    ochre = rgb(214, 152, 100)
    # solid rounded calabash profile, bottom-up
    spans = [15, 16, 17, 17, 16, 15, 13, 10]
    for i, half in enumerate(spans):
        y = base - i
        c.line(x - half, y, x + half, y, clay)
        c.line(x + half - 3, y, x + half, y, dark)
    # mottled earth-tone panels — the calabash skin patches
    for px in range(x - 12, x + 12, 5):
        c.set(px, base - 3, ochre)
        c.set(px + 1, base - 5, ochre)
        c.set(px + 2, base - 2, dark)
        c.set(px + 3, base - 6, dark)
    # open dark mouth at the rim — pitch void, then re-cap the near edge
    rim = base - len(spans) + 1
    c.fill_rect(x - 9, rim, x + 9, rim + 2, rgb(0, 0, 0, 0))
    for xx in range(x - 9, x + 10):
        for yy in range(rim, rim + 3):
            i = (yy * W + xx) * 4
            if 0 <= xx < W:
                c.pixels[i : i + 4] = b"\x00\x00\x00\x00"
    c.line(x - 9, rim, x + 9, rim, INK)
    c.line(x - 13, rim - 1, x + 13, rim - 1, dark)
    # near rim edge redrawn
    c.line(x - 10, rim + 3, x + 10, rim + 3, clay)


def draw_mandela_bridge(c, x, base):
    """Nelson Mandela Bridge: two tall blue pylons with a fan of cable stays
    carrying the low deck — Johannesburg's cable-stayed landmark."""
    steel = rgb(84, 120, 172)
    dark = rgb(56, 86, 130)
    deck = rgb(120, 124, 130)
    width = 34
    x0 = x - width // 2
    # deck
    c.fill_rect(x0, base - 3, x0 + width, base - 1, deck)
    c.line(x0, base - 3, x0 + width, base - 3, INK)
    # twin pylons
    for px in (x - 7, x + 7):
        c.line(px - 1, base - 16, px - 1, base - 3, steel)
        c.line(px + 1, base - 16, px + 1, base - 3, steel)
        c.line(px - 1, base - 16, px + 1, base - 16, steel)
        c.line(px + 1, base - 16, px + 1, base - 3, dark)
        # fan of stays to the deck
        for i in range(4):
            c.line(px, base - 15 + i, px - 6 - i * 2, base - 3, steel)
            c.line(px, base - 15 + i, px + 6 + i * 2, base - 3, steel)
    # pylon cross-struts hint
    c.line(x - 7, base - 10, x + 7, base - 10, dark)


# ---------------------------------------------------------------------------
# Country landmark portraits: Asia and Europe.
# ---------------------------------------------------------------------------

# ---- UAE / Dubai (Western Asia) -------------------------------------------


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
    # open void of the frame — guaranteed empty middle
    # (nothing drawn between towers below the bridge)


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


# ---- Kazakhstan / Astana (Central Asia) -----------------------------------


def draw_bayterek(c, x, base):
    """Bayterek Tower: the white branching 'tree of life' opening into a cup
    that cradles the golden egg — Astana's emblem."""
    white = rgb(240, 238, 230)
    dark = rgb(200, 198, 190)
    gold = rgb(232, 190, 80)
    gold_dk = rgb(196, 154, 52)
    height = 24
    top = base - height
    # tapering shaft
    for i in range(height - 8):
        y = base - i
        half = max(1, 2 - i // 8)
        c.line(x - half, y, x + half, y, white)
        c.set(x + half, y, dark)
    # branch ribs splaying open
    for dx in (-3, -2, 2, 3):
        c.line(x + dx // 2, top + 6, x + dx * 2, top + 1, white)
    # cup ring
    c.line(x - 5, top + 2, x + 5, top + 2, white)
    c.line(x - 5, top + 3, x + 5, top + 3, dark)
    # golden egg sphere cradled in the cup
    paint_dome(c, x, top + 1, 4, gold, gold_dk)
    c.line(x - 3, top + 1, x + 3, top + 1, gold)
    c.fill_rect(x - 4, top - 1, x + 4, top + 1, gold)
    c.fill_rect(x + 2, top - 1, x + 4, top + 1, gold_dk)
    # base spread
    c.fill_rect(x - 4, base - 1, x + 4, base, white)


def draw_khan_shatyr(c, x, base):
    """Khan Shatyr: the giant leaning transparent tent — a sweeping cone of
    cable-net fabric pulled to an off-centre mast ring."""
    fabric = rgb(226, 232, 236)
    dark = rgb(180, 188, 196)
    width = 30
    x0 = x - width // 2
    height = 18
    # leaning cone — apex off-centre left
    apex_x = x - 3
    for i in range(height):
        y = base - i
        span = int((width // 2) * (1 - i / height))
        c.line(x - span, y, x + span, y, fabric)
        c.line(x + span - 1, y, x + span, y, dark)
    # cable net lines converging to the offset apex
    for bx in range(x0 + 3, x0 + width, 5):
        c.line(bx, base, apex_x, base - height + 1, dark)
    # apex mast ring poking out
    c.line(apex_x, base - height, apex_x + 2, base - height - 3, CONCRETE_DARK)


def draw_palace_of_peace(c, x, base):
    """Palace of Peace and Reconciliation: the great glass pyramid — crisp
    four-sided pyramid with visible grid facets and the apex lantern."""
    glass = rgb(128, 172, 198)
    dark = rgb(92, 136, 164)
    light = rgb(178, 208, 226)
    height = 18
    half = 15
    for i in range(height):
        y = base - i
        span = half - int(i * half / height)
        c.line(x - span, y, x, y, light)
        c.line(x + 1, y, x + span, y, glass)
        c.line(x + span - 1, y, x + span, y, dark)
    # facet grid lines
    for i in range(3, height, 4):
        y = base - i
        span = half - int(i * half / height)
        c.line(x - span, y, x + span, y, dark)
    # apex lantern + doves hint
    top = base - height
    c.fill_rect(x - 1, top - 2, x + 1, top, rgb(200, 220, 232))
    c.line(x, top - 3, x, top - 4, INK)


def draw_hazrat_sultan(c, x, base):
    """Hazrat Sultan Mosque: vast white mosque — great central dome on a high
    drum, four small corner domes, four slender minarets."""
    white = rgb(244, 242, 236)
    dark = rgb(204, 202, 194)
    gold = rgb(222, 180, 84)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # arched portal
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.set(x, base - 5, white)
    # corner domelets
    for dx in (-8, 8):
        paint_dome(c, x + dx, base - 8, 2, rgb(150, 170, 190), CONCRETE_DARK)
    # high drum + great azure dome
    c.fill_rect(x - 4, base - 12, x + 4, base - 8, white)
    paint_dome(c, x, base - 12, 4, rgb(96, 152, 196), rgb(64, 112, 156))
    c.line(x, base - 16, x, base - 18, gold)
    # four slender minarets — only the front two visible in profile
    for mx in (x0 - 2, x0 + width + 2):
        paint_minaret(c, mx, base, 20, white, dark)


def draw_akorda(c, x, base):
    """Ak Orda Palace: the presidential palace — long white colonnaded block,
    blue-gold central dome over the ceremonial entrance."""
    white = rgb(242, 240, 232)
    dark = rgb(202, 200, 192)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # colonnade
    for cxn in range(x0 + 2, x0 + width - 2, 3):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # central dome block
    c.fill_rect(x - 4, base - 11, x + 4, base - 7, white)
    paint_dome(c, x, base - 11, 4, rgb(92, 148, 192), rgb(60, 110, 156))
    c.line(x, base - 15, x, base - 17, GOLD)
    # flag
    c.line(x + 8, base - 7, x + 8, base - 12, INK)
    c.line(x + 8, base - 12, x + 11, base - 11, rgb(60, 160, 200))


# ---- India / Delhi (Southern Asia) ----------------------------------------


def draw_india_gate(c, x, base):
    """India Gate: the great sandstone triumphal arch — massive tapering
    piers, tall arched void, chhatri canopy resting on top."""
    sand = rgb(216, 172, 116)
    dark = rgb(172, 130, 80)
    width = 18
    x0 = x - width // 2
    height = 20
    top = base - height
    # massive piers with the tall arch void between
    c.fill_rect(x0, top + 5, x0 + 5, base, sand)
    c.fill_rect(x0 + width - 5, top + 5, x0 + width, base, sand)
    c.line(x0 + 4, top + 5, x0 + 4, base, dark)
    c.line(x0 + width - 1, top + 5, x0 + width - 1, base, dark)
    # entablature over the arch
    c.fill_rect(x0 - 1, top + 2, x0 + width + 1, top + 5, sand)
    c.line(x0 - 1, top + 5, x0 + width + 1, top + 5, dark)
    # arch curve biting the corners of the void
    c.set(x0 + 5, top + 6, sand)
    c.set(x0 + 5, top + 7, sand)
    c.set(x0 + width - 5, top + 6, sand)
    c.set(x0 + width - 5, top + 7, sand)
    c.set(x0 + 6, top + 6, sand)
    c.set(x0 + width - 6, top + 6, sand)
    # attic band + cornice
    c.fill_rect(x0 - 1, top, x0 + width + 1, top + 1, dark)
    # chhatri canopy on top — little domed kiosk
    c.fill_rect(x - 2, top - 3, x + 2, top - 1, sand)
    c.line(x - 2, top - 3, x - 2, top - 1, dark)
    paint_dome(c, x, top - 3, 2, sand, dark)


def draw_lotus_temple(c, x, base):
    """Lotus Temple: white marble petals in two ranks — tall inner petals
    cupped by the outer opening leaves."""
    white = rgb(244, 244, 240)
    grey = rgb(206, 208, 206)
    # outer rank of petals — wide, leaning outward
    for dx in (-7, -4, 4, 7):
        lean = -1 if dx < 0 else 1
        h = 8 - abs(dx) // 3
        for i in range(h):
            y = base - i
            c.set(x + dx + lean * i // 4, y, white)
            c.set(x + dx + lean * i // 4 + lean, y, white)
    # inner rank — tall petals converging
    for dx in (-3, 0, 3):
        h = 14 - abs(dx)
        for i in range(h):
            y = base - i
            spread = max(0, 2 - i // 5)
            lx = x + dx - (spread if dx <= 0 else 0)
            rx = x + dx + (spread if dx >= 0 else 0)
            c.line(lx, y, rx, y, white)
    # petal-edge shading
    for i in range(2, 12, 3):
        c.set(x - 2 + i // 5, base - i, grey)
    # pool-step base
    c.fill_rect(x - 10, base - 1, x + 10, base, rgb(150, 190, 210))


def draw_humayuns_tomb(c, x, base):
    """Humayun's Tomb: red sandstone with white marble inlay — grand arched
    pishtaq portal, white bulbous double dome, chhatri kiosks at corners."""
    red = rgb(168, 84, 60)
    dark = rgb(128, 60, 44)
    white = rgb(238, 234, 224)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0, base - 9, x0 + width, base, red)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # grand central pishtaq — tall recessed arch
    c.fill_rect(x - 3, base - 9, x + 3, base, white)
    c.fill_rect(x - 2, base - 8, x + 2, base, INK)
    c.set(x - 2, base - 5, red)
    c.set(x + 2, base - 5, red)
    # smaller flanking arches
    for ax in (x0 + 2, x0 + width - 5):
        c.fill_rect(ax, base - 5, ax + 2, base, INK)
        c.set(ax + 1, base - 5, red)
    # white inlay band
    c.line(x0, base - 9, x0 + width, base - 9, white)
    # bulbous white double dome on drum
    c.fill_rect(x - 3, base - 12, x + 3, base - 9, red)
    paint_onion(c, x, base - 12, 3, white)
    # corner chhatris
    for dx in (-9, 9):
        c.fill_rect(x + dx - 1, base - 11, x + dx + 1, base - 9, red)
        paint_dome(c, x + dx, base - 11, 1, white)


def draw_qutub_minar(c, x, base):
    """Qutub Minar: the tapering fluted sandstone tower — five storeys with
    projecting balconies, alternating angular and rounded flutes."""
    sand = rgb(204, 148, 96)
    dark = rgb(160, 108, 66)
    height = 30
    top = base - height
    # tapering storeys with balcony rings
    storeys = [(0, 8, 3), (8, 15, 2), (15, 21, 2), (21, 26, 1), (26, 29, 1)]
    for y0d, y1d, half in storeys:
        for y in range(base - y1d, base - y0d + 1):
            c.line(x - half, y, x + half, y, sand)
            c.set(x + half, y, dark)
    # balcony rings at the storey joints
    for by in (base - 8, base - 15, base - 21, base - 26):
        c.line(x - 4, by, x + 4, by, dark)
        c.line(x - 4, by - 1, x + 4, by - 1, sand)
    # vertical flute shading on the lowest storey
    for dx in (-2, 0):
        c.line(x + dx, base, x + dx, base - 7, dark)
    # cap balcony + domelet hint
    c.line(x, top, x, top - 1, sand)


def draw_red_fort(c, x, base):
    """Red Fort: the mighty red curtain wall — crenellated ramparts, octagonal
    corner towers with domed chhatris, the Lahore gate in the middle."""
    red = rgb(172, 78, 56)
    dark = rgb(130, 54, 40)
    width = 30
    x0 = x - width // 2
    # curtain wall
    c.fill_rect(x0, base - 7, x0 + width, base, red)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # crenellations
    for bx in range(x0, x0 + width + 1, 3):
        c.line(bx, base - 7, bx, base - 9, red)
    # octagonal corner towers rising proud, chhatri crowns
    for tx in (x0, x0 + width - 4):
        c.fill_rect(tx, base - 12, tx + 4, base, red)
        c.line(tx + 3, base - 12, tx + 3, base, dark)
        # marble chhatri canopy
        c.fill_rect(tx - 1, base - 14, tx + 5, base - 12, rgb(232, 226, 214))
        paint_dome(c, tx + 2, base - 14, 2, rgb(232, 226, 214), CONCRETE_DARK)
    # lahore gate — recessed portal centre
    c.fill_rect(x - 2, base - 6, x + 2, base, dark)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)


# ---- Japan / Tokyo (East Asia) --------------------------------------------


def draw_tokyo_tower(c, x, base):
    """Tokyo Tower: orange-and-white lattice Eiffel derivative — splayed legs,
    cross-braced lattice, two observatory decks."""
    orange = rgb(226, 88, 40)
    white = rgb(240, 240, 232)
    dark = rgb(180, 62, 26)
    height = 32
    top = base - height
    # splayed lattice legs
    for i in range(10):
        y = base - i
        spread = 8 - int(i * 0.6)
        c.set(x - spread, y, orange)
        c.set(x + spread, y, orange)
    # leg cross-bracing
    c.line(x - 7, base - 2, x + 7, base - 8, dark)
    c.line(x + 7, base - 2, x - 7, base - 8, dark)
    # main observatory deck — the wide band
    c.fill_rect(x - 6, base - 12, x + 6, base - 10, orange)
    c.line(x - 6, base - 12, x + 6, base - 12, white)
    # tapering lattice shaft in alternating bands
    band = True
    for i in range(13, height - 4):
        y = base - i
        half = max(1, 4 - (i - 13) // 5)
        col = orange if band else white
        c.line(x - half, y, x + half, y, col)
        band = not band if i % 2 == 0 else band
    # upper deck + antenna
    c.fill_rect(x - 3, base - height + 4, x + 3, base - height + 5, white)
    c.line(x, base - height + 3, x, top - 2, orange)
    c.line(x, top - 2, x, top - 3, INK)


def draw_tokyo_skytree(c, x, base):
    """Tokyo Skytree: the slender lattice needle — tripod base flowing into
    a silvery tapering lattice with two ring observatories."""
    steel = rgb(200, 212, 222)
    dark = rgb(152, 166, 180)
    height = 44
    top = base - height
    # tripod splay at the base
    for i in range(8):
        y = base - i
        spread = 6 - int(i * 0.7)
        c.set(x - spread, y, dark)
        c.set(x + spread, y, dark)
    # lattice shaft — verticals + cross ties, gently tapering
    for i in range(8, height - 10):
        y = base - i
        half = max(1, 2 - (i - 8) // 14)
        c.line(x - half, y, x + half, y, steel)
        if i % 3 == 0:
            c.line(x - half, y, x + half, y - 2, dark)
            c.line(x + half, y, x - half, y - 2, dark)
    # lower observatory ring — the wide band
    c.fill_rect(x - 4, base - height + 8, x + 4, base - height + 10, steel)
    c.line(x - 4, base - height + 10, x + 4, base - height + 10, dark)
    # upper observatory ring
    c.fill_rect(x - 2, base - height + 4, x + 2, base - height + 5, steel)
    c.line(x - 2, base - height + 5, x + 2, base - height + 5, dark)
    # gain antenna mast
    c.line(x, base - height + 3, x, top - 2, dark)


def draw_sensoji_pagoda(c, x, base):
    """Senso-ji five-storey pagoda: vermilion tiers, deep flaring eaves at
    every level, the long spire of rings on top."""
    vermilion = rgb(196, 68, 44)
    dark = rgb(148, 46, 30)
    eaves = rgb(64, 74, 78)
    width = 16
    x0 = x - width // 2
    tier_h = 5
    for tier in range(5):
        y_base = base - tier * tier_h
        inset = tier
        # storey body
        c.fill_rect(x0 + inset, y_base - 2, x0 + width - inset, y_base, vermilion)
        c.line(x0 + width - inset, y_base - 2, x0 + width - inset, y_base, dark)
        # deep flaring eaves overhanging widely
        c.fill_rect(
            x0 + inset - 2, y_base - 3, x0 + width - inset + 2, y_base - 2, eaves
        )
        c.line(x0 + inset - 2, y_base - 3, x0 + inset - 2, y_base - 4, eaves)
        c.line(
            x0 + width - inset + 2,
            y_base - 3,
            x0 + width - inset + 2,
            y_base - 4,
            eaves,
        )
    # spire of stacked rings — the sorin
    sy = base - 5 * tier_h - 3
    for i in range(5):
        c.line(x - 1, sy - i, x + 1, sy - i, GOLD if i % 2 == 0 else dark)
    c.line(x, sy - 5, x, sy - 7, INK)


def draw_cocoon_tower(c, x, base):
    """Mode Gakuen Cocoon Tower: curved cocoon shell wrapped in a diagonal
    white criss-cross web over dark glass."""
    glass = rgb(70, 96, 118)
    web = rgb(224, 228, 232)
    dark = rgb(50, 70, 88)
    height = 30
    top = base - height
    # cocoon body — elliptical profile
    for i in range(height):
        y = base - i
        t = i / height
        half = int(5 * (0.6 + 0.4 * (1 - abs(2 * t - 1))))
        half = max(2, min(5, half))
        c.line(x - half, y, x + half, y, glass)
        c.set(x + half, y, dark)
    # diagonal criss-cross web
    for yy in range(top, base, 4):
        c.line(x - 5, yy, x + 5, yy - 3, web)
        c.line(x + 5, yy, x - 5, yy - 3, web)
    # crown ring
    c.fill_rect(x - 2, top - 1, x + 2, top, dark)


def draw_metropolitan_government(c, x, base):
    """Tokyo Metropolitan Government: twin granite-clad slab towers joined at
    the base, dense gridded facades, twin notched crowns."""
    stone = rgb(160, 162, 168)
    dark = rgb(118, 120, 128)
    glass = rgb(64, 88, 110)
    height = 24
    top = base - height
    # twin towers
    for tx0 in (x - 9, x + 2):
        c.fill_rect(tx0, top, tx0 + 7, base, stone)
        c.line(tx0 + 6, top, tx0 + 6, base, dark)
        # dense grid
        for wy in range(top + 2, base, 3):
            c.line(tx0, wy, tx0 + 6, wy, glass)
        for wx in range(tx0 + 2, tx0 + 6, 2):
            c.line(wx, top + 1, wx, base, dark)
        # notched crown
        c.fill_rect(tx0 + 1, top - 2, tx0 + 5, top, stone)
        c.fill_rect(tx0 + 3, top - 2, tx0 + 5, top, dark)
    # low joining podium with the assembly hall arch
    c.fill_rect(x - 3, base - 3, x + 3, base, stone)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


# ---- Netherlands / Amsterdam (Western Europe) -------------------------------


def draw_rijksmuseum(c, x, base):
    """Rijksmuseum: Cuypers' red-brick gothic-renaissance pile — twin
    stepped-gable towers, the great arched passage tunneling straight
    through the center, ornate dormered roofline."""
    brick = rgb(158, 84, 64)
    dark = rgb(124, 64, 50)
    stone = rgb(206, 190, 160)
    width = 28
    x0 = x - width // 2
    # long brick facade
    c.fill_rect(x0, base - 9, x0 + width, base, brick)
    # the passage — archway straight through the middle
    c.fill_rect(x - 2, base - 6, x + 2, base, rgb(48, 40, 36))
    c.set(x - 1, base - 7, rgb(48, 40, 36))
    c.set(x + 1, base - 7, rgb(48, 40, 36))
    # stone-dressed windows
    for wx in (x0 + 4, x0 + 8, x + 5, x + 9):
        c.fill_rect(wx, base - 7, wx + 1, base - 4, rgb(60, 52, 46))
        c.line(wx, base - 7, wx + 1, base - 7, stone)
    # twin towers with stepped gables + spirelets
    for tx in (x0 + 2, x0 + width - 5):
        c.fill_rect(tx, base - 14, tx + 3, base - 9, brick)
        # stepped gable
        c.set(tx + 1, base - 15, brick)
        c.set(tx, base - 14, stone)
        c.set(tx + 3, base - 14, stone)
        c.fill_poly([(tx - 1, base - 15), (tx + 1, base - 19), (tx + 4, base - 15)], rgb(88, 82, 92))
        c.set(tx + 1, base - 20, GOLD)
    # dormered roofline between the towers
    c.fill_poly([(x0 + 5, base - 9), (x0 + width - 5, base - 9), (x0 + width - 7, base - 12), (x0 + 7, base - 12)], rgb(88, 82, 92))
    for dx in range(x0 + 8, x0 + width - 7, 4):
        c.set(dx, base - 13, rgb(88, 82, 92))


def draw_westerkerk(c, x, base):
    """Westerkerk Westertoren: the tallest church tower in Amsterdam —
    red-brick shaft, the blue imperial crown of Maximilian near the top,
    white stone lanterns beneath it."""
    brick = rgb(168, 96, 70)
    dark = rgb(132, 72, 54)
    blue = rgb(88, 108, 168)
    stone = rgb(226, 222, 208)
    # nave hint at the base
    c.fill_rect(x - 8, base - 6, x - 3, base, brick)
    c.fill_poly([(x - 8, base - 6), (x - 5, base - 10), (x - 3, base - 6)], rgb(96, 92, 100))
    # tower shaft — brick with stone banding
    c.fill_rect(x - 2, base - 28, x + 2, base, brick)
    for wy in range(base - 4, base - 27, -6):
        c.line(x - 2, wy, x + 2, wy, stone)
    c.set(x, base - 10, INK)
    c.set(x, base - 18, INK)
    # stone lantern stages
    c.fill_rect(x - 3, base - 32, x + 3, base - 28, stone)
    c.fill_rect(x - 1, base - 31, x + 1, base - 29, rgb(60, 58, 66))
    c.fill_rect(x - 2, base - 36, x + 2, base - 32, stone)
    # the blue imperial crown — the tower's identity
    c.fill_poly([(x - 3, base - 36), (x - 2, base - 40), (x + 2, base - 40), (x + 3, base - 36)], blue)
    c.set(x - 2, base - 41, blue)
    c.set(x, base - 42, GOLD)
    c.set(x + 2, base - 41, blue)


def draw_royal_palace_amsterdam(c, x, base):
    """Royal Palace of Amsterdam: the Dutch classicist sandstone block on
    Dam Square — giant pilaster order, deep pediment crowded with
    sculpture, the small domed tower of the Atlas statue behind."""
    stone = rgb(212, 198, 168)
    dark = rgb(172, 158, 130)
    width = 28
    x0 = x - width // 2
    # rusticated base arcading
    c.fill_rect(x0, base - 3, x0 + width, base, stone)
    for ax in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(ax, base - 2, ax + 1, base, rgb(66, 60, 54))
    # pilaster upper order
    c.fill_rect(x0 + 1, base - 9, x0 + width - 1, base - 3, stone)
    for wx in range(x0 + 3, x0 + width - 2, 3):
        c.line(wx, base - 8, wx, base - 4, dark)
    # deep central pediment
    c.fill_rect(x0, base - 11, x0 + width, base - 9, stone)
    c.fill_poly([(x - 6, base - 11), (x, base - 15), (x + 6, base - 11)], stone)
    # sculptural crowd in the pediment
    c.set(x - 2, base - 12, dark)
    c.set(x + 1, base - 12, dark)
    c.set(x - 1, base - 13, dark)
    # the little domed cupola — Atlas carrying the globe
    c.fill_rect(x - 2, base - 17, x + 2, base - 15, stone)
    c.fill_ellipse(x, base - 17, 2, 2, rgb(110, 116, 124))
    c.line(x, base - 19, x, base - 21, GOLD)


def draw_magere_brug(c, x, base):
    """Magere Brug: the skinny white wooden drawbridge over the Amstel —
    two red-painted counterweight frames lifting the central leaf, arched
    railings, lamps lining the deck."""
    white = rgb(236, 234, 226)
    dark = rgb(150, 148, 140)
    red = rgb(178, 64, 52)
    # low deck across the water
    c.line(x - 15, base - 2, x + 15, base - 2, white)
    # arched railing dips
    for rx in range(x - 15, x + 16, 2):
        lift = 1 if abs(rx - x) % 8 < 4 else 0
        c.set(rx, base - 3 - lift, white)
    # the two draw frames — angled white beams with red accent beams
    for fx in (x - 5, x + 5):
        c.line(fx, base - 2, fx - (2 if fx < x else -2), base - 10, white)
        c.line(fx + (1 if fx < x else -1), base - 2, fx - (1 if fx < x else -1), base - 10, white)
        c.line(fx - (2 if fx < x else -2), base - 10, fx - (1 if fx < x else -1), base - 10, white)
        # counterweight box
        c.fill_rect(fx - (3 if fx < x else -1), base - 12, fx, base - 10, red)
    # lamps along the deck
    for lx in (x - 12, x - 2, x + 8, x + 13):
        c.line(lx, base - 2, lx, base - 5, dark)
        c.set(lx, base - 6, GOLD)


def draw_johan_cruyff_arena(c, x, base):
    """Johan Cruyff Arena: the flattened UFO bowl — smooth white ring
    facade, the retractable roof's circular center panel visible as a
    lens cap, red Ajax accent band."""
    white = rgb(228, 230, 232)
    dark = rgb(184, 188, 194)
    red = rgb(196, 46, 46)
    width = 32
    x0 = x - width // 2
    # rounded shell
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base, white)
    c.fill_ellipse(x, base - 4, width // 2, 3, white)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # the ajax red band wrapping the shell
    c.line(x0 + 3, base - 5, x0 + width - 3, base - 5, red)
    # roof lens — the retractable center panel ring
    c.fill_ellipse(x, base - 6, 10, 2, dark)
    c.fill_ellipse(x, base - 6, 8, 2, rgb(88, 94, 104))
    # corner pylons
    for px in (x0, x0 + width):
        c.line(px, base, px, base - 6, white)


# ---- Spain / Madrid (Southern Europe) ---------------------------------------


def draw_royal_palace_madrid(c, x, base):
    """Royal Palace of Madrid: the colossal white baroque block — rusticated
    stone basement, giant order pilasters above, balustraded roofline
    crowded with statues of the kings."""
    stone = rgb(226, 220, 206)
    dark = rgb(186, 180, 166)
    width = 32
    x0 = x - width // 2
    # rusticated basement — deeply banded
    c.fill_rect(x0, base - 3, x0 + width, base, stone)
    c.line(x0, base - 1, x0 + width, base - 1, dark)
    c.line(x0, base - 3, x0 + width, base - 3, dark)
    # piano nobile with giant pilasters
    c.fill_rect(x0 + 1, base - 9, x0 + width - 1, base - 3, stone)
    for wx in range(x0 + 3, x0 + width - 2, 4):
        c.line(wx, base - 8, wx, base - 4, dark)
    # entablature + statue balustrade
    c.fill_rect(x0, base - 11, x0 + width, base - 9, stone)
    c.line(x0, base - 11, x0 + width, base - 11, dark)
    for sx in range(x0 + 1, x0 + width, 3):
        c.set(sx, base - 12, stone)  # the kings on the skyline
    # central pediment accent
    c.fill_poly([(x - 4, base - 11), (x, base - 14), (x + 4, base - 11)], stone)


def draw_prado(c, x, base):
    """Museo del Prado: Villanueva's neoclassical temple — long low
    brick-ended wings flanking the columned central portico with its
    sculptural pediment."""
    brick = rgb(178, 110, 84)
    stone = rgb(222, 214, 196)
    dark = rgb(150, 142, 126)
    width = 30
    x0 = x - width // 2
    # brick end wings — low and long
    c.fill_rect(x0, base - 5, x + 8 - 1, base, brick)
    c.fill_rect(x + 8, base - 5, x0 + width, base, brick)
    for wx in (x0 + 3, x0 + width - 5):
        c.fill_rect(wx, base - 4, wx + 2, base - 1, rgb(90, 74, 62))
    # stone central portico — six columns under the pediment
    c.fill_rect(x - 7, base - 7, x + 8, base, stone)
    for cx in range(x - 5, x + 7, 2):
        c.line(cx, base - 6, cx, base, rgb(120, 112, 96))
    # pediment
    c.fill_poly([(x - 8, base - 7), (x, base - 12), (x + 9, base - 7)], stone)
    c.line(x - 8, base - 7, x, base - 12, dark)
    c.line(x + 9, base - 7, x, base - 12, dark)


def draw_bernabeu(c, x, base):
    """Santiago Bernabeu: the renovated steel whale — seamless curving
    metallic shell wrapping the bowl, rounded corners catching light."""
    steel = rgb(190, 198, 206)
    dark = rgb(150, 158, 168)
    light = rgb(220, 226, 232)
    width = 30
    x0 = x - width // 2
    # the continuous shell — rounded silhouette, smooth bands
    c.fill_rect(x0 + 2, base - 10, x0 + width - 2, base, steel)
    c.fill_poly([(x0, base - 3), (x0 + 2, base - 5), (x0 + 2, base), (x0, base)], steel)
    c.fill_poly([(x0 + width, base - 3), (x0 + width - 2, base - 5), (x0 + width - 2, base), (x0 + width, base)], steel)
    # curved shoulders
    c.fill_poly([(x0 + 2, base - 10), (x0 + 5, base - 12), (x0 + width - 5, base - 12), (x0 + width - 2, base - 10)], steel)
    # light-catching horizontal louvers
    for wy in range(base - 10, base - 1, 3):
        c.line(x0 + 3, wy, x0 + width - 3, wy, light if (wy // 3) % 2 else dark)
    # the curved crown rim
    c.line(x0 + 5, base - 12, x0 + width - 5, base - 12, light)


def draw_almudena(c, x, base):
    """Almudena Cathedral: the neoclassical-baroque facade — twin square
    bell towers flanking the columned portico, grey dome over the
    crossing, white limestone throughout."""
    stone = rgb(228, 224, 212)
    dark = rgb(188, 184, 172)
    slate = rgb(110, 116, 124)
    # nave facade
    c.fill_rect(x - 8, base - 11, x + 8, base, stone)
    # twin towers
    for tx in (x - 9, x + 5):
        c.fill_rect(tx, base - 16, tx + 4, base, stone)
        c.line(tx, base - 16, tx, base, dark)
        # open belfry
        c.fill_rect(tx + 1, base - 14, tx + 3, base - 11, rgb(70, 72, 80))
        # small spirelet
        c.fill_poly([(tx - 1, base - 16), (tx + 2, base - 20), (tx + 5, base - 16)], slate)
        c.set(tx + 2, base - 21, GOLD)
    # columned portico
    for cx in range(x - 5, x + 6, 2):
        c.line(cx, base - 8, cx, base, dark)
    c.fill_poly([(x - 6, base - 8), (x, base - 12), (x + 6, base - 8)], stone)
    # crossing dome behind
    c.fill_ellipse(x, base - 13, 4, 3, slate)
    c.line(x, base - 16, x, base - 18, GOLD)


def draw_puerta_de_alcala(c, x, base):
    """Puerta de Alcala: the granite triumphal gate — five openings: three
    round arches in the center flanked by two square-headed portals,
    sculptured attic over the middle."""
    stone = rgb(206, 196, 178)
    dark = rgb(166, 156, 138)
    width = 24
    x0 = x - width // 2
    # mass
    c.fill_rect(x0, base - 10, x0 + width, base, stone)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    # three round arches — center tallest
    c.fill_rect(x - 1, base - 6, x + 1, base, rgb(58, 54, 50))
    c.set(x, base - 7, rgb(58, 54, 50))
    for ax in (x - 7, x + 7):
        c.fill_rect(ax - 1, base - 5, ax + 1, base, rgb(58, 54, 50))
        c.set(ax, base - 6, rgb(58, 54, 50))
    # outer square portals
    for ax in (x0 + 2, x0 + width - 3):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(58, 54, 50))
    # attic with the central pediment crown
    c.fill_rect(x0 - 1, base - 12, x0 + width + 1, base - 10, stone)
    c.fill_poly([(x - 3, base - 12), (x, base - 15), (x + 3, base - 12)], stone)
    c.line(x0 - 1, base - 12, x0 + width + 1, base - 12, dark)
    # statuary hints on the attic
    c.set(x - 5, base - 13, stone)
    c.set(x + 5, base - 13, stone)


# ---- Germany / Berlin (Western Europe) -------------------------------------


def draw_brandenburg_gate(c, x, base):
    """Brandenburg Gate: the neoclassical sandstone propylon — six Doric
    columns between massive end pavilions, deep entablature, and the
    Quadriga chariot silhouetted on top."""
    stone = rgb(216, 202, 170)
    dark = rgb(176, 162, 132)
    width = 26
    x0 = x - width // 2
    # column screen — six pillars with gaps
    c.fill_rect(x0, base - 10, x0 + width, base, stone)
    for gx in range(x0 + 3, x0 + width - 2, 4):
        c.fill_rect(gx, base - 9, gx + 1, base, rgb(60, 56, 50))
    # end pavilions solid
    c.fill_rect(x0, base - 10, x0 + 2, base, stone)
    c.fill_rect(x0 + width - 2, base - 10, x0 + width, base, stone)
    # entablature — the deep horizontal band
    c.fill_rect(x0 - 1, base - 13, x0 + width + 1, base - 10, stone)
    c.line(x0 - 1, base - 11, x0 + width + 1, base - 11, dark)
    c.line(x0 - 1, base - 13, x0 + width + 1, base - 13, dark)
    # quadriga — chariot with four horses lumped into a forward-straining
    # silhouette on the center of the parapet
    c.fill_rect(x - 2, base - 15, x + 2, base - 14, rgb(96, 118, 88))
    c.line(x + 2, base - 15, x + 4, base - 16, rgb(96, 118, 88))
    c.set(x - 2, base - 16, rgb(96, 118, 88))
    c.set(x + 4, base - 15, rgb(96, 118, 88))


def draw_reichstag(c, x, base):
    """Reichstag: the heavy stone parliament block — rusticated facade,
    corner towers, DEM DEUTSCHEN VOLKE frieze band, crowned by Foster's
    glass dome with its mirrored cone."""
    stone = rgb(198, 184, 158)
    dark = rgb(158, 144, 120)
    glass = rgb(158, 190, 208)
    width = 30
    x0 = x - width // 2
    # main block
    c.fill_rect(x0, base - 9, x0 + width, base, stone)
    for wx in range(x0 + 3, x0 + width - 2, 4):
        c.line(wx, base - 7, wx, base - 3, dark)
    # corner towers
    for tx in (x0, x0 + width - 4):
        c.fill_rect(tx, base - 12, tx + 4, base, stone)
        c.fill_rect(tx, base - 13, tx + 4, base - 12, dark)
    # central portico + frieze band
    c.fill_rect(x - 5, base - 11, x + 5, base, stone)
    c.fill_poly([(x - 5, base - 11), (x, base - 14), (x + 5, base - 11)], dark)
    # the glass dome — the luminous modern cupola
    c.fill_ellipse(x, base - 13, 5, 3, glass)
    c.line(x, base - 16, x, base - 18, rgb(200, 214, 222))


def draw_berlin_tv_tower(c, x, base):
    """Berliner Fernsehturm: the tallest needle in Germany — slim concrete
    shaft, the great mirror sphere two-thirds up, red-white antenna
    continuing skyward."""
    concrete = rgb(196, 194, 188)
    dark = rgb(156, 154, 148)
    sphere = rgb(170, 196, 210)
    height = 46
    top = base - height
    # flared base
    c.fill_poly([(x - 3, base), (x - 1, base - 6), (x + 1, base - 6), (x + 3, base)], concrete)
    # slim shaft
    c.fill_rect(x - 1, base - 22, x + 1, base - 6, concrete)
    c.line(x - 1, base - 22, x - 1, base - 6, dark)
    # the sphere — the mirrored ball, with its equator band
    c.fill_circle(x, base - 26, 4, sphere)
    c.line(x - 3, base - 26, x + 3, base - 26, dark)
    c.line(x - 2, base - 28, x + 2, base - 28, rgb(210, 224, 232))
    # antenna mast continuing to the tip, red-white painted
    y = base - 30
    red = True
    while y > top:
        col = rgb(200, 70, 60) if red else rgb(236, 236, 232)
        c.line(x, y, x, y - 1, col)
        red = not red
        y -= 2
    c.set(x, top - 1, INK)


def draw_berliner_dom(c, x, base):
    """Berliner Dom: the protestant cathedral — massive verdigris central
    dome with its lantern, flanking corner cupolas, ornate baroque facade
    with the columned portico."""
    stone = rgb(208, 196, 172)
    dark = rgb(168, 156, 134)
    copper = rgb(96, 148, 128)
    cdark = rgb(70, 118, 100)
    # facade block
    c.fill_rect(x - 10, base - 10, x + 10, base, stone)
    # arched windows
    for wx in (x - 6, x, x + 6):
        c.line(wx, base - 3, wx - 1, base - 7, INK)
        c.line(wx, base - 3, wx + 1, base - 7, INK)
    # corner cupolas
    for tx in (x - 9, x + 6):
        c.fill_rect(tx, base - 13, tx + 3, base - 10, stone)
        c.fill_ellipse(tx + 1, base - 13, 2, 2, copper)
    # the great central dome on its drum
    c.fill_rect(x - 4, base - 14, x + 4, base - 10, stone)
    c.fill_ellipse(x, base - 14, 5, 5, copper)
    c.line(x - 3, base - 16, x + 3, base - 16, cdark)
    # lantern + cross
    c.fill_rect(x - 1, base - 21, x + 1, base - 19, stone)
    c.line(x, base - 21, x, base - 24, GOLD)
    c.line(x - 1, base - 23, x + 1, base - 23, GOLD)


def draw_kaiser_wilhelm_church(c, x, base):
    """Kaiser Wilhelm Memorial Church: the broken crown — the bombed spire
    stump with its jagged silhouette, beside the modern blue-glass
    honeycomb tower of the new church."""
    stone = rgb(172, 158, 136)
    dark = rgb(134, 122, 102)
    blue = rgb(90, 132, 176)
    bd = rgb(64, 102, 144)
    # ruined spire stump — hollow jagged top
    tx = x - 6
    c.fill_rect(tx - 3, base - 18, tx + 3, base, stone)
    # jagged broken crownline
    c.set(tx - 3, base - 19, stone)
    c.set(tx - 1, base - 19, stone)
    c.set(tx + 2, base - 19, stone)
    c.set(tx - 2, base - 20, stone)
    c.set(tx + 1, base - 20, stone)
    # empty window sockets
    c.fill_rect(tx - 1, base - 12, tx + 1, base - 8, rgb(48, 44, 40))
    c.line(tx - 3, base - 18, tx + 3, base - 18, dark)
    c.line(tx - 2, base - 4, tx + 2, base - 4, dark)
    # modern hexagonal tower beside — blue honeycomb concrete glass
    nx = x + 7
    c.fill_rect(nx - 3, base - 22, nx + 3, base, blue)
    # honeycomb grid
    for wy in range(base - 2, base - 21, -3):
        c.line(nx - 3, wy, nx + 3, wy, bd)
    for wx in (nx - 1, nx + 1):
        c.line(wx, base, wx, base - 22, bd)
    c.line(nx - 3, base - 22, nx + 3, base - 22, bd)
    c.line(nx, base - 22, nx, base - 25, INK)


# ---- France / Paris (Western Europe) --------------------------------------


def draw_eiffel_tower(c, x, base):
    """Eiffel Tower: the iron lattice A — four splayed feet joining into the
    curving shaft, two intermediate decks, needle summit."""
    iron = rgb(96, 78, 66)
    dark = rgb(66, 52, 44)
    height = 36
    top = base - height
    # splayed feet arching inward
    for i in range(9):
        y = base - i
        spread = 10 - i
        c.set(x - spread, y, iron)
        c.set(x - spread + 1, y, iron)
        c.set(x + spread, y, iron)
        c.set(x + spread - 1, y, iron)
    # first deck
    c.fill_rect(x - 5, base - 10, x + 5, base - 9, iron)
    c.line(x - 5, base - 9, x + 5, base - 9, dark)
    # mid shaft — converging lattice
    for i in range(11, 22):
        y = base - i
        spread = max(1, 4 - (i - 11) // 4)
        c.line(x - spread, y, x + spread, y, iron)
        if i % 2 == 0:
            c.set(x - spread + 1, y, dark)
            c.set(x + spread - 1, y, dark)
    # second deck
    c.fill_rect(x - 3, base - 23, x + 3, base - 22, iron)
    # summit needle
    for i in range(24, height):
        y = base - i
        half = max(0, 1 - (i - 24) // 6)
        c.line(x - half, y, x + half, y, iron)
    c.line(x, top, x, top - 3, dark)
    # arch between the feet — the negative space signature: nothing drawn


def draw_arc_de_triomphe(c, x, base):
    """Arc de Triomphe: broad triumphal arch — heavy attic over one grand
    archway, sculpted pylons twice as wide as the opening."""
    stone = rgb(228, 218, 198)
    dark = rgb(186, 174, 152)
    width = 24
    x0 = x - width // 2
    height = 15
    top = base - height
    # pylons
    c.fill_rect(x0, top + 4, x0 + 8, base, stone)
    c.fill_rect(x0 + width - 8, top + 4, x0 + width, base, stone)
    c.line(x0 + 7, top + 4, x0 + 7, base, dark)
    c.line(x0 + width - 1, top + 4, x0 + width - 1, base, dark)
    # arch void carved between
    # (open space — corners keyed by the curve)
    c.set(x0 + 8, top + 5, stone)
    c.set(x0 + width - 8, top + 5, stone)
    c.set(x0 + 8, top + 6, stone)
    c.set(x0 + width - 8, top + 6, stone)
    # heavy attic
    c.fill_rect(x0 - 1, top, x0 + width + 1, top + 4, stone)
    c.line(x0 - 1, top, x0 + width + 1, top, dark)
    c.line(x0 - 1, top + 4, x0 + width + 1, top + 4, dark)
    # sculpted relief bands on the pylons
    for py in (top + 7, base - 4):
        c.line(x0 + 1, py, x0 + 6, py, dark)
        c.line(x0 + width - 7, py, x0 + width - 2, py, dark)
    # inner arch shading lip
    c.line(x0 + 8, top + 7, x0 + 8, base, dark)
    c.line(x0 + width - 8, top + 7, x0 + width - 8, base, stone)


def draw_sacre_coeur(c, x, base):
    """Sacré-Cœur: white travertine basilica — cascade of domes rising to the
    great dome, flanked by lesser domes and the campanile behind."""
    white = rgb(246, 244, 238)
    dark = rgb(208, 206, 198)
    width = 22
    x0 = x - width // 2
    # triple-arched portico base
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 6, x0 + width, base, dark)
    for ax in range(x0 + 2, x0 + width - 3, 5):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax + 1, base - 4, white)
    # cascade of lesser domes
    for dx in (-8, -4, 4, 8):
        paint_dome(c, x + dx, base - 6, 2, white, dark)
    # great central dome on tall drum
    c.fill_rect(x - 3, base - 11, x + 3, base - 6, white)
    paint_onion(c, x, base - 11, 4, white)
    # equestrian statue shadow under the porch
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    # campanile rising behind at right
    bx = x0 + width + 2
    c.fill_rect(bx - 1, base - 18, bx + 1, base - 4, white)
    c.line(bx + 1, base - 18, bx + 1, base - 4, dark)
    paint_dome(c, bx, base - 18, 2, white, dark)
    c.line(bx, base - 20, bx, base - 22, INK)


def draw_notre_dame_paris(c, x, base):
    """Notre-Dame de Paris: twin square towers over the triple-portal west
    front, rose window between, the new spire rising behind."""
    stone = rgb(214, 200, 174)
    dark = rgb(168, 152, 126)
    width = 24
    x0 = x - width // 2
    # west front mass
    c.fill_rect(x0, base - 10, x0 + width, base, stone)
    c.fill_rect(x0 + width - 4, base - 10, x0 + width, base, dark)
    # twin square towers rising above — the identity
    for tx in (x0 + 1, x0 + width - 9):
        c.fill_rect(tx, base - 20, tx + 8, base - 10, stone)
        c.line(tx + 7, base - 20, tx + 7, base - 10, dark)
        # double belfry arches
        c.fill_rect(tx + 1, base - 18, tx + 3, base - 13, INK)
        c.fill_rect(tx + 4, base - 18, tx + 6, base - 13, INK)
        c.line(tx + 2, base - 18, tx + 2, base - 13, stone)
        c.line(tx + 5, base - 18, tx + 5, base - 13, stone)
        # flat crown
        c.line(tx - 1, base - 20, tx + 8, base - 20, dark)
    # rose window in the west front
    c.fill_circle(x, base - 14, 2, INK)
    c.set(x - 1, base - 14, rgb(150, 90, 110))
    c.set(x + 1, base - 14, rgb(110, 120, 160))
    # triple portals
    for px in range(x0 + 3, x0 + width - 4, 6):
        c.fill_rect(px, base - 4, px + 2, base, INK)
        c.set(px + 1, base - 4, stone)
    # spire behind the crossing
    c.line(x, base - 20, x, base - 26, dark)
    c.line(x, base - 26, x, base - 27, INK)


def draw_grande_arche(c, x, base):
    """Grande Arche de la Défense: a perfect hollow cube — the open square
    void framed by the white marble-clad frame."""
    marble = rgb(232, 230, 226)
    dark = rgb(190, 188, 182)
    size = 18
    x0 = x - size // 2
    top = base - size
    thick = 4
    # legs
    c.fill_rect(x0, top, x0 + thick, base, marble)
    c.fill_rect(x0 + size - thick, top, x0 + size, base, marble)
    # roof slab completing the cube
    c.fill_rect(x0, top, x0 + size, top + thick, marble)
    # shading — right edges + underside of the roof
    c.line(x0 + thick - 1, top, x0 + thick - 1, base, dark)
    c.line(x0 + size - 1, top, x0 + size - 1, base, dark)
    c.line(x0, top + thick - 1, x0 + size, top + thick - 1, dark)
    c.line(x0, top, x0 + size, top, dark)
    # glass membrane hint inside the void's top corner
    c.line(
        x0 + thick + 1,
        top + thick,
        x0 + size - thick - 1,
        top + thick,
        rgb(160, 180, 200),
    )


# ---- Italy / Rome (Southern Europe) ---------------------------------------


def draw_colosseum(c, x, base):
    """Colosseum: the great ruin — three tiers of open arches in travertine,
    the broken upper ring ending in the jagged section."""
    stone = rgb(216, 190, 150)
    dark = rgb(170, 144, 106)
    width = 30
    x0 = x - width // 2
    tier_h = 5
    intact_right = x0 + int(width * 0.66)
    for tier in range(3):
        y1 = base - tier * tier_h
        y0 = y1 - tier_h + 1
        # intact portion rises full height; ruined portion shrinks per tier
        right = (
            x0 + width if tier == 0 else (intact_right if tier == 1 else intact_right)
        )
        if tier == 2:
            right = x0 + int(width * 0.5)
        if tier == 1:
            right = x0 + int(width * 0.75)
        c.fill_rect(x0, y0, right, y1, stone)
        c.line(right, y0, right, y1, dark)
        # punched arches — open voids with dark inner tops
        for ax in range(x0 + 1, right - 2, 5):
            for yy in range(y0 + 1, y1 + 1):
                for xx in (ax + 1, ax + 2):
                    if 0 <= xx < W:
                        i = (yy * W + xx) * 4
                        c.pixels[i : i + 4] = b"\x00\x00\x00\x00"
            c.set(ax + 1, y0 + 1, INK)
            c.set(ax + 2, y0 + 1, INK)
        # cornice line
        c.line(x0, y0, right, y0, dark)
    # jagged broken edge — crumbling profile where the ring collapses
    broken_x = x0 + int(width * 0.5)
    for i, bx in enumerate(range(broken_x, x0 + width, 2)):
        h = max(0, 10 - i * 2)
        if h:
            c.line(bx, base, bx, base - h, stone)
            c.set(bx, base - h, dark)
    # shadow face
    c.line(x0 + width - 1, base - 3, x0 + width - 1, base, dark)


def draw_st_peters(c, x, base):
    """St Peter's Basilica: Michelangelo's great dome on the double drum,
    the wide facade attic and the two lesser domes flanking it."""
    stone = rgb(226, 214, 190)
    dark = rgb(180, 166, 142)
    width = 30
    x0 = x - width // 2
    # wide facade with attic
    c.fill_rect(x0, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    c.fill_rect(x0 - 1, base - 10, x0 + width + 1, base - 8, stone)
    c.line(x0 - 1, base - 10, x0 + width + 1, base - 10, dark)
    # giant order columns
    for cxn in range(x0 + 2, x0 + width - 2, 4):
        c.line(cxn, base - 8, cxn, base - 1, dark)
    # lesser domes
    for dx in (-10, 10):
        paint_dome(c, x + dx, base - 10, 3, rgb(120, 158, 148), rgb(88, 122, 114))
    # double drum + the great ribbed dome
    c.fill_rect(x - 4, base - 15, x + 4, base - 10, stone)
    c.fill_rect(x - 3, base - 17, x + 3, base - 15, stone)
    c.line(x + 4, base - 15, x + 4, base - 10, dark)
    paint_dome(c, x, base - 17, 5, rgb(120, 158, 148), rgb(88, 122, 114))
    # ribs on the dome
    for dx in (-3, 0, 3):
        c.line(x + dx, base - 18, x + dx - 1, base - 21, rgb(88, 122, 114))
    # lantern
    c.fill_rect(x - 1, base - 23, x + 1, base - 22, stone)
    c.line(x, base - 24, x, base - 26, GOLD)


def draw_pantheon_rome(c, x, base):
    """Pantheon: the columned pedimented porch in front of the great
    cylindrical rotunda with its stepped shallow dome."""
    stone = rgb(210, 192, 164)
    dark = rgb(164, 146, 118)
    width = 22
    x0 = x - width // 2
    # rotunda drum behind — plain cylinder with shallow dome
    c.fill_rect(x0 + 2, base - 12, x0 + width - 2, base - 4, stone)
    c.line(x0 + width - 2, base - 12, x0 + width - 2, base - 4, dark)
    # stepped shallow dome
    for i, span in enumerate((7, 6, 5, 3, 1)):
        y = base - 13 - i
        c.line(x - span, y, x + span, y, rgb(172, 152, 120))
    # oculus ring hint at crown
    c.set(x, base - 17, dark)
    # columned porch in front
    c.fill_rect(x - 6, base - 6, x + 6, base, stone)
    for cxn in range(x - 5, x + 6, 2):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # pediment
    for i in range(4):
        span = 6 - i
        c.line(x - span, base - 7 - i, x + span, base - 7 - i, stone)
    c.line(x - 6, base - 7, x + 6, base - 7, dark)


def draw_castel_santangelo(c, x, base):
    """Castel Sant'Angelo: the massive cylindrical mausoleum — round drum of
    weathered brick, crenellated crown, bronze angel on the top."""
    brick = rgb(158, 106, 78)
    dark = rgb(120, 76, 54)
    width = 20
    x0 = x - width // 2
    # great drum
    c.fill_rect(x0, base - 10, x0 + width, base, brick)
    c.fill_rect(x0 + width - 4, base - 10, x0 + width, base, dark)
    # crenellated crown
    for bx in range(x0, x0 + width + 1, 3):
        c.line(bx, base - 10, bx, base - 12, brick)
    # square keep rising behind/above centre
    c.fill_rect(x - 4, base - 15, x + 4, base - 10, brick)
    c.line(x + 4, base - 15, x + 4, base - 10, dark)
    c.line(x - 4, base - 15, x + 4, base - 15, dark)
    # bronze angel statue — small winged figure
    ay = base - 16
    c.line(x, ay, x, ay - 3, rgb(96, 110, 96))
    c.line(x - 1, ay - 2, x - 2, ay - 4, rgb(96, 110, 96))
    c.line(x + 1, ay - 2, x + 2, ay - 4, rgb(96, 110, 96))
    # slit windows on the drum
    for wx in range(x0 + 2, x0 + width - 2, 5):
        c.set(wx, base - 5, INK)


def draw_vittoriano(c, x, base):
    """Vittoriano (Altare della Patria): dazzling white marble — long
    colonnaded upper tier, wide stair base, twin quadriga wings."""
    white = rgb(246, 244, 240)
    dark = rgb(204, 202, 196)
    width = 34
    x0 = x - width // 2
    # broad stair base stepping out
    c.fill_rect(x0 - 2, base - 2, x0 + width + 2, base, white)
    c.fill_rect(x0, base - 4, x0 + width, base - 2, white)
    c.line(x0 - 2, base - 2, x0 + width + 2, base - 2, dark)
    # upper colonnade tier
    c.fill_rect(x0 + 2, base - 10, x0 + width - 2, base - 4, white)
    for cxn in range(x0 + 3, x0 + width - 3, 3):
        c.line(cxn, base - 9, cxn, base - 5, dark)
    # entablature + attic
    c.fill_rect(x0 + 1, base - 12, x0 + width - 1, base - 10, white)
    c.line(x0 + 1, base - 12, x0 + width - 1, base - 12, dark)
    # central equestrian plinth hint
    c.fill_rect(x - 2, base - 14, x + 2, base - 12, white)
    # quadriga wings at both ends — small chariot silhouettes
    for qx in (x0 + 1, x0 + width - 3):
        c.line(qx, base - 13, qx + 2, base - 13, dark)
        c.set(qx + 1, base - 14, dark)
        c.set(qx, base - 12, INK)
        c.set(qx + 2, base - 12, INK)


# ---- Russia / Moscow (Eastern Europe) -------------------------------------


def draw_st_basils(c, x, base):
    """St Basil's Cathedral: the bouquet of nine candy-coloured onion domes —
    striped, zigzagged and swirled, red brick towers beneath."""
    brick = rgb(176, 72, 52)
    dark = rgb(134, 50, 38)
    width = 20
    x0 = x - width // 2
    # clustered red towers of different heights
    towers = [(x0 + 1, 8), (x0 + 5, 12), (x0 + 9, 16), (x0 + 13, 11), (x0 + 17, 8)]
    for tx, th in towers:
        c.fill_rect(tx, base - th, tx + 3, base, brick)
        c.line(tx + 3, base - th, tx + 3, base, dark)
        # white arch hints
        c.fill_rect(tx + 1, base - 4, tx + 2, base - 1, rgb(240, 232, 218))
    # onion domes in different colourways — the signature
    domes = [
        (x0 + 2, 8, rgb(60, 148, 84)),
        (x0 + 6, 12, rgb(226, 176, 54)),
        (x0 + 10, 16, rgb(64, 132, 200)),
        (x0 + 14, 11, rgb(60, 148, 84)),
        (x0 + 18, 8, rgb(226, 176, 54)),
    ]
    for dx, th, col in domes:
        paint_onion(c, dx, base - th, 2, col)
    # central tall tent roof behind the domes
    for i in range(6):
        span = 2 - i // 3
        c.line(x - span, base - 18 - i, x + span, base - 18 - i, rgb(150, 172, 96))


def draw_spasskaya_tower(c, x, base):
    """Spasskaya Tower: red-brick Kremlin clock tower — white stone trim,
    great clock face, tiered white belfry and ruby star on the spire."""
    brick = rgb(172, 62, 46)
    dark = rgb(130, 42, 32)
    white = rgb(238, 232, 220)
    width = 8
    x0 = x - width // 2
    height = 22
    top = base - height
    # main brick shaft with white trim edges
    c.fill_rect(x0, top + 8, x0 + width, base, brick)
    c.line(x0, top + 8, x0, base, white)
    c.line(x0 + width, top + 8, x0 + width, base, dark)
    # clock face — big white disc
    c.fill_rect(x0 + 2, top + 11, x0 + width - 2, top + 14, white)
    c.set(x0 + width // 2, top + 12, INK)
    # tiered white belfry tiers stepping in
    c.fill_rect(x0 + 1, top + 5, x0 + width - 1, top + 7, brick)
    c.fill_rect(x0 + 2, top + 2, x0 + width - 2, top + 4, white)
    c.fill_rect(x0 + 3, top, x0 + width - 3, top + 1, brick)
    # green spire + ruby star
    for i in range(4):
        span = max(0, 2 - i)
        y = top - 1 - i
        c.line(x - span, y, x + span, y, rgb(88, 128, 88))
    c.set(x, top - 5, rgb(226, 40, 40))


def draw_moscow_state_university(c, x, base):
    """MSU Main Building: Stalinist wedding-cake — wide stepped wings flowing
    into the central tower, tiered crown, gold spire with star."""
    stone = rgb(212, 190, 156)
    dark = rgb(164, 142, 110)
    width = 32
    x0 = x - width // 2
    # stepped wings — outer low, inner higher
    c.fill_rect(x0, base - 7, x0 + width, base, stone)
    c.fill_rect(x0 + width - 4, base - 7, x0 + width, base, dark)
    c.fill_rect(x0 + 6, base - 13, x0 + width - 6, base - 7, stone)
    c.fill_rect(x0 + width - 10, base - 13, x0 + width - 6, base - 7, dark)
    # window rhythm
    for wy in range(base - 5, base, 3):
        for wx in range(x0 + 2, x0 + width - 2, 4):
            c.set(wx, wy, GLASS_DARK)
    # central tower tiering up
    c.fill_rect(x - 5, base - 20, x + 5, base - 13, stone)
    c.line(x + 5, base - 20, x + 5, base - 13, dark)
    c.fill_rect(x - 3, base - 26, x + 3, base - 20, stone)
    c.line(x + 3, base - 26, x + 3, base - 20, dark)
    # colonnade notch on the tower
    for wx in range(x - 3, x + 4, 2):
        c.line(wx, base - 18, wx, base - 15, dark)
    # gold spire + star
    c.line(x, base - 26, x, base - 34, rgb(212, 178, 96))
    c.set(x, base - 35, GOLD)


def draw_ostankino(c, x, base):
    """Ostankino Tower: the concrete needle — long tapering shaft swelling
    into the stacked observation rings near the top."""
    concrete = rgb(192, 186, 176)
    dark = rgb(146, 140, 130)
    height = 38
    top = base - height
    # long tapering shaft
    for i in range(height - 9):
        y = base - i
        half = max(1, 3 - i // 10)
        c.line(x - half, y, x + half, y, concrete)
        c.set(x + half, y, dark)
    # observation bulge — three stacked rings
    for ry, half in ((top + 5, 4), (top + 3, 5), (top + 1, 4)):
        c.fill_rect(x - half, ry, x + half, ry + 1, concrete)
        c.line(x - half, ry + 1, x + half, ry + 1, dark)
    c.fill_rect(x - 3, top + 2, x + 3, top + 4, GLASS_DARK)
    # needle mast
    c.line(x, top, x, top - 4, INK)


def draw_christ_savior(c, x, base):
    """Cathedral of Christ the Savior: vast white cube, the colossal gilded
    central dome, four smaller gilt domes at the corners."""
    white = rgb(240, 238, 232)
    dark = rgb(202, 200, 192)
    gold = rgb(230, 186, 70)
    gold_dk = rgb(192, 148, 46)
    width = 22
    x0 = x - width // 2
    # massive white cube body
    c.fill_rect(x0, base - 10, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 10, x0 + width, base, dark)
    # arched windows and the great portal
    for ax in range(x0 + 2, x0 + width - 4, 5):
        c.fill_rect(ax, base - 6, ax + 2, base - 2, INK)
        c.set(ax + 1, base - 6, white)
    # four small gilt corner domes
    for dx in (-8, -4, 4, 8):
        if abs(dx) > 5:
            paint_dome(c, x + dx, base - 10, 2, gold, gold_dk)
    # drum + colossal central golden dome
    c.fill_rect(x - 4, base - 14, x + 4, base - 10, white)
    paint_dome(c, x, base - 14, 5, gold, gold_dk)
    # gilded crown + cross
    c.line(x, base - 19, x, base - 22, GOLD)
    c.line(x - 1, base - 21, x + 1, base - 21, GOLD)


# ---- United Kingdom / London (Northern Europe) ----------------------------


def draw_big_ben(c, x, base):
    """Elizabeth Tower (Big Ben): the Gothic Revival clock tower — slender
    sandy shaft, the great white clock dial with gold surround, belfry
    openings above it, and the steep dark spire crowned by a finial."""
    stone = rgb(204, 186, 148)
    dark = rgb(166, 148, 112)
    slate = rgb(88, 92, 100)
    height = 42
    top = base - height
    # shaft — gothic panel tracery reads as paired verticals
    c.fill_rect(x - 3, top + 14, x + 3, base, stone)
    c.line(x - 3, top + 14, x - 3, base, dark)
    c.line(x + 3, top + 14, x + 3, base, dark)
    c.line(x - 1, top + 16, x - 1, base - 2, dark)
    c.line(x + 1, top + 16, x + 1, base - 2, dark)
    for wy in range(base - 6, top + 16, -6):
        c.set(x - 1, wy, INK)
        c.set(x + 1, wy, INK)
    # clock stage — the white dial with its gold rim, the tower's whole point
    c.fill_rect(x - 4, top + 8, x + 4, top + 13, dark)
    c.fill_circle(x, top + 10, 3, GOLD)
    c.fill_circle(x, top + 10, 2, rgb(240, 240, 234))
    c.set(x, top + 10, INK)  # hands
    c.line(x, top + 10, x, top + 8, INK)
    # belfry — paired openings above the dial
    c.fill_rect(x - 3, top + 4, x + 3, top + 7, stone)
    c.line(x - 1, top + 5, x - 1, top + 6, INK)
    c.line(x + 1, top + 5, x + 1, top + 6, INK)
    c.line(x - 4, top + 7, x + 4, top + 7, dark)
    # steep spire with corner pinnacles
    c.fill_poly([(x - 4, top + 4), (x, top - 4), (x + 4, top + 4)], slate)
    c.set(x, top - 5, GOLD)
    for px in (x - 4, x + 4):
        c.line(px, top + 4, px, top + 1, slate)


def draw_tower_bridge(c, x, base):
    """Tower Bridge: twin Gothic stone towers joined by the high-level
    walkways, light-blue steel suspension chains swooping down to the
    bascule deck at the water."""
    stone = rgb(206, 194, 166)
    dark = rgb(168, 156, 130)
    blue = rgb(114, 158, 196)
    # deck across the water
    c.fill_rect(x - 20, base - 2, x + 20, base, rgb(70, 76, 86))
    for tx in (x - 11, x + 11):
        # gothic tower — paired pilaster strips and pointed caps
        c.fill_rect(tx - 3, base - 22, tx + 3, base - 2, stone)
        c.line(tx - 3, base - 22, tx - 3, base - 2, dark)
        c.line(tx + 3, base - 22, tx + 3, base - 2, dark)
        c.line(tx, base - 20, tx, base - 4, dark)
        # pointed cap with small pinnacles
        c.fill_poly([(tx - 4, base - 22), (tx, base - 28), (tx + 4, base - 22)], rgb(96, 100, 108))
        for px in (tx - 3, tx + 3):
            c.line(px, base - 22, px, base - 25, stone)
        # tower window slits
        c.set(tx, base - 17, INK)
        c.set(tx, base - 12, INK)
    # high-level walkways linking the towers
    c.line(x - 8, base - 17, x + 8, base - 17, stone)
    c.line(x - 8, base - 16, x + 8, base - 16, blue)
    # suspension chains swooping from tower tops to the outer deck
    for sgn in (-1, 1):
        for i in range(9):
            cx = x + sgn * (11 + i)
            cy = base - 19 + i * i // 8
            c.set(cx, cy, blue)
        # inner dip toward mid-span
        for i in range(1, 8):
            cx = x + sgn * (11 - i)
            cy = base - 19 + i // 2
            c.set(cx, cy, blue)


def draw_wembley(c, x, base):
    """Wembley Stadium: the colossal white lattice arch soaring over the
    bowl — the arch is the entire identity, springing from the ground on
    one side, cresting high above the roof, landing beyond the far edge."""
    white = rgb(232, 234, 236)
    dark = rgb(186, 190, 196)
    # low drum bowl with horizontal banding
    c.fill_rect(x - 13, base - 6, x + 13, base, white)
    c.line(x - 13, base - 4, x + 13, base - 4, dark)
    c.line(x - 13, base - 2, x + 13, base - 2, dark)
    c.fill_rect(x - 11, base - 7, x + 11, base - 6, rgb(140, 146, 156))
    # the signature arch — a steep parabola cresting well above the bowl
    for i in range(25):
        t = i / 24.0
        ax = int(round(x - 14 + t * 30))
        ay = int(round(base - (2 + 26 * (1 - (2 * t - 1) ** 2))))
        c.set(ax, ay, white)
        c.set(ax + 1, ay, white)
        if i % 3 == 0:
            c.set(ax, ay + 1, dark)


def draw_westminster_abbey(c, x, base):
    """Westminster Abbey: twin western towers of honey stone flanking the
    great west window, crenellated parapets, the gothic nave roofline
    stepping down behind."""
    stone = rgb(212, 192, 150)
    dark = rgb(172, 152, 112)
    # nave body
    c.fill_rect(x - 11, base - 10, x + 11, base, stone)
    c.fill_poly([(x - 11, base - 10), (x, base - 15), (x + 11, base - 10)], dark)
    # twin western towers, crenellated
    for tx in (x - 9, x + 6):
        c.fill_rect(tx, base - 18, tx + 3, base, stone)
        c.line(tx, base - 18, tx, base, dark)
        # crenellation
        for bx in range(tx, tx + 4):
            if bx % 2 == 0:
                c.set(bx, base - 19, stone)
        c.set(tx + 1, base - 10, INK)
    # great west window between the towers
    c.fill_rect(x - 2, base - 16, x + 2, base - 8, rgb(72, 78, 92))
    c.line(x, base - 16, x, base - 8, stone)
    c.line(x - 2, base - 12, x + 2, base - 12, stone)
    # pointed west door
    c.line(x, base, x, base - 4, INK)
    c.set(x - 1, base - 4, INK)
    c.set(x + 1, base - 4, INK)
    # flying buttress hints along the nave
    for bx in (x - 11, x + 10):
        c.line(bx, base - 6, bx + (2 if bx < x else -2), base - 9, dark)


def draw_emirates_stadium(c, x, base):
    """Emirates Stadium: the modern elliptical bowl — sweeping cantilevered
    roof ring, translucent cladding bands, Arsenal-red panel accents at
    the entrances."""
    white = rgb(226, 228, 230)
    glass = rgb(148, 172, 188)
    red = rgb(168, 52, 46)
    dark = rgb(184, 188, 194)
    # elliptical drum
    c.fill_rect(x - 14, base - 8, x + 14, base, white)
    # cladding bands
    c.fill_rect(x - 14, base - 6, x + 14, base - 5, glass)
    c.line(x - 14, base - 3, x + 14, base - 3, dark)
    # sweeping cantilevered roof — the curved lip rising mid-span
    c.fill_rect(x - 15, base - 9, x + 15, base - 8, white)
    c.line(x - 15, base - 9, x + 15, base - 9, dark)
    for sx in (-14, -7, 0, 7, 14):
        c.set(x + sx, base - 10, white)
    c.set(x - 13, base - 10, white)
    c.set(x + 13, base - 10, white)
    # red panel accents flanking the glazed entrances
    c.fill_rect(x - 3, base - 4, x + 3, base, glass)
    c.fill_rect(x - 6, base - 4, x - 4, base, red)
    c.fill_rect(x + 4, base - 4, x + 6, base, red)


# ---------------------------------------------------------------------------
# Country landmark portraits: the Americas and Oceania.
# ---------------------------------------------------------------------------

# ---- Mexico / Mexico City (Central America) -------------------------------


def draw_angel_independencia(c, x, base):
    """Ángel de la Independencia: tall stone column on a stepped base, the
    golden winged victory statue catching light at the summit."""
    stone = rgb(216, 204, 180)
    dark = rgb(170, 158, 134)
    gold = rgb(232, 190, 84)
    # stepped circular base
    c.fill_rect(x - 6, base - 1, x + 6, base, dark)
    c.fill_rect(x - 5, base - 3, x + 5, base - 1, stone)
    c.fill_rect(x - 4, base - 5, x + 4, base - 3, stone)
    c.line(x - 5, base - 3, x + 5, base - 3, dark)
    # column shaft
    c.fill_rect(x - 2, base - 20, x + 2, base - 5, stone)
    c.line(x + 2, base - 20, x + 2, base - 5, dark)
    # capital + small platform
    c.fill_rect(x - 3, base - 21, x + 3, base - 20, stone)
    # winged victory — tiny gold figure with spread wings
    sy = base - 22
    c.line(x, sy, x, sy - 3, gold)
    c.line(x - 2, sy - 4, x + 2, sy - 4, gold)
    c.line(x - 1, sy - 3, x - 3, sy - 5, gold)
    c.line(x + 1, sy - 3, x + 3, sy - 5, gold)
    c.set(x, sy - 4, gold)


def draw_torre_latinoamericana(c, x, base):
    """Torre Latinoamericana: the slender 50s skyscraper — pale shaft with
    strong vertical lines tapering through setbacks to a lattice mast."""
    concrete = rgb(210, 206, 194)
    dark = rgb(164, 160, 148)
    glass = rgb(84, 116, 142)
    height = 34
    top = base - height
    # main shaft with setbacks
    c.fill_rect(x - 4, top + 10, x + 4, base, concrete)
    c.line(x + 4, top + 10, x + 4, base, dark)
    c.fill_rect(x - 3, top + 4, x + 3, top + 10, concrete)
    c.fill_rect(x - 2, top, x + 2, top + 4, concrete)
    c.line(x + 3, top + 4, x + 3, top + 10, dark)
    # strong vertical striping
    for dx in (-2, 0, 2):
        c.line(x + dx, top + 10, x + dx, base, glass)
    c.line(x - 1, top + 4, x - 1, top + 9, glass)
    c.line(x + 1, top + 4, x + 1, top + 9, glass)
    # lattice antenna mast
    c.line(x, top, x, top - 5, INK)
    c.line(x - 1, top - 2, x + 1, top - 2, INK)
    # wide podium
    c.fill_rect(x - 7, base - 2, x + 7, base, concrete)
    c.fill_rect(x - 6, base - 1, x + 6, base, glass)


def draw_bellas_artes(c, x, base):
    """Palacio de Bellas Artes: white Carrara marble — long art-nouveau mass,
    the great orange-yellow tiled dome and lesser domes behind."""
    white = rgb(240, 238, 230)
    dark = rgb(202, 200, 190)
    tile = rgb(222, 168, 64)
    tile_dk = rgb(186, 134, 40)
    width = 28
    x0 = x - width // 2
    # long marble palace block
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # arched entry rhythm + sculpture band
    for ax in range(x0 + 2, x0 + width - 3, 5):
        c.fill_rect(ax, base - 5, ax + 2, base, INK)
        c.set(ax + 1, base - 5, white)
    c.line(x0, base - 8, x0 + width, base - 8, dark)
    # corner cupolas
    for dx in (-11, 11):
        paint_dome(c, x + dx, base - 8, 2, tile, tile_dk)
    # the great tiled dome on drum — orange-yellow scales
    c.fill_rect(x - 4, base - 12, x + 4, base - 8, white)
    paint_dome(c, x, base - 12, 4, tile, tile_dk)
    # scale pattern
    for dx in (-2, 1):
        c.line(x + dx, base - 13, x + dx, base - 15, tile_dk)
    # lantern
    c.fill_rect(x - 1, base - 17, x + 1, base - 16, white)
    paint_dome(c, x, base - 17, 1, tile)
    c.line(x, base - 18, x, base - 19, GOLD)


def draw_basilica_guadalupe(c, x, base):
    """Basílica de Guadalupe: the sweeping hyperbolic tent-roof — a great
    green copper cone curved like a sheltering mantle over the round nave."""
    copper = rgb(96, 150, 118)
    dark = rgb(66, 112, 86)
    width = 26
    x0 = x - width // 2
    height = 12
    # round nave base
    c.fill_rect(x0 + 3, base - 3, x0 + width - 3, base, rgb(214, 208, 194))
    # sweeping curved tent roof — wider at base, curving to the crown
    # cone rows bottom-up with accelerating spread
    spans = [2, 3, 4, 6, 8, 9, 11, 12, 13, 13, 12, 12]
    for i, half in enumerate(spans):
        y = base - height + i
        c.line(x - half, y, x + half, y, copper)
        c.line(x + half - 2, y, x + half, y, dark)
    # crown cross rising off the apex
    c.line(x, base - height, x, base - height - 3, GOLD)
    c.line(x - 1, base - height - 2, x + 1, base - height - 2, GOLD)


def draw_museo_soumaya(c, x, base):
    """Museo Soumaya: the shimmering hourglass — asymmetric twisting silvery
    mass sheathed in hexagonal aluminium scales."""
    silver = rgb(198, 206, 214)
    dark = rgb(156, 166, 176)
    light = rgb(228, 234, 240)
    height = 20
    # hourglass profile — narrow waist, flaring top wider than base
    profiles = [5, 4, 4, 3, 3, 2, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 6, 7, 7, 7]
    for i in range(height):
        y = base - i
        half = profiles[i]
        lean = i // 7  # the asymmetric twist
        c.line(x - half + lean, y, x + half + lean, y, silver)
        c.line(x + half + lean - 2, y, x + half + lean, y, dark)
        if i % 3 == 0:
            c.set(x - half + lean, y, light)
    # hexagonal scale texture — dotted offset grid
    for yy in range(base - height + 2, base, 3):
        for xx in range(x - 4, x + 8, 3):
            c.set(xx + (yy % 2), yy, dark)
    # crown rim
    c.line(x - 5 + height // 7, base - height, x + 7 + height // 7, base - height, dark)


# ---- Cuba / Havana (Caribbean) --------------------------------------------


def draw_capitolio_havana(c, x, base):
    """El Capitolio: Havana's white capitol — long colonnaded facade, high
    central drum and the great stone dome, statue-topped."""
    white = rgb(238, 234, 224)
    dark = rgb(196, 192, 182)
    width = 28
    x0 = x - width // 2
    # long facade with colonnade
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    for cxn in range(x0 + 2, x0 + width - 2, 3):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # central pediment
    for i in range(3):
        span = 5 - i
        c.line(x - span, base - 8 - i, x + span, base - 8 - i, white)
    # high drum + great ribbed dome
    c.fill_rect(x - 3, base - 13, x + 3, base - 8, white)
    c.line(x + 3, base - 13, x + 3, base - 8, dark)
    paint_dome(c, x, base - 13, 4, rgb(214, 208, 194), rgb(168, 160, 146))
    # dome ribs
    for dx in (-2, 0, 2):
        c.line(x + dx, base - 14, x + dx - 1, base - 16, rgb(168, 160, 146))
    # lantern + statue of the republic
    c.fill_rect(x - 1, base - 18, x + 1, base - 17, white)
    c.line(x, base - 19, x, base - 21, GOLD)


def draw_morro_castle(c, x, base):
    """El Morro: the harbour fortress — sloped ochre walls with battlements
    and the tall striped lighthouse tower rising behind them."""
    ochre = rgb(198, 158, 104)
    dark = rgb(152, 116, 72)
    width = 24
    x0 = x - width // 2
    # sloped fortress walls — battered profile
    c.fill_rect(x0, base - 5, x0 + width, base, ochre)
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base - 5, ochre)
    c.fill_rect(x0 + width - 4, base - 5, x0 + width, base, dark)
    # battlements
    for bx in range(x0 + 2, x0 + width - 2, 4):
        c.line(bx, base - 7, bx, base - 9, ochre)
    # gun ports
    for gx in range(x0 + 2, x0 + width - 2, 5):
        c.set(gx, base - 3, INK)
    # lighthouse tower rising behind — banded, with lantern
    lx = x + 3
    c.fill_rect(lx - 2, base - 18, lx + 2, base - 7, rgb(232, 224, 208))
    c.line(lx + 2, base - 18, lx + 2, base - 7, dark)
    for by in range(base - 15, base - 8, 4):
        c.line(lx - 2, by, lx + 2, by, dark)
    # lantern room + cap
    c.fill_rect(lx - 1, base - 21, lx + 1, base - 19, GLASS_DARK)
    paint_dome(c, lx, base - 21, 1, rgb(120, 60, 48))
    c.line(lx, base - 22, lx, base - 23, INK)


def draw_jose_marti_memorial(c, x, base):
    """José Martí Memorial: the five-pointed star tower of Revolution Square —
    tapering marble star-plan shaft, lookout bulge near the summit."""
    marble = rgb(226, 222, 212)
    dark = rgb(180, 176, 166)
    height = 26
    top = base - height
    # flared base block
    c.fill_rect(x - 4, base - 3, x + 4, base, marble)
    c.line(x - 4, base - 3, x + 4, base - 3, dark)
    # tapering star shaft — wider low, with edge notch lines
    for i in range(height - 8):
        y = base - 3 - i
        half = max(1, 3 - i // 6)
        c.line(x - half, y, x + half, y, marble)
        c.set(x + half, y, dark)
        if i % 5 == 0:
            c.set(x, y, dark)
    # lookout bulge near the summit
    c.fill_rect(x - 3, top + 3, x + 3, top + 5, marble)
    c.line(x - 3, top + 5, x + 3, top + 5, dark)
    c.fill_rect(x - 2, top + 4, x + 2, top + 4, GLASS_DARK)
    # pointed crown
    for i in range(3):
        span = 1 - i // 2
        c.line(x - span, top + 2 - i, x + span, top + 2 - i, marble)
    c.line(x, top, x, top - 1, marble)


def draw_gran_teatro(c, x, base):
    """Gran Teatro de La Habana: ornate white wedding-cake facade — corner
    turrets crowned with angel statue groups, arched galleries."""
    white = rgb(240, 236, 228)
    dark = rgb(198, 194, 186)
    width = 20
    x0 = x - width // 2
    # main facade with two arched gallery tiers
    c.fill_rect(x0, base - 10, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 10, x0 + width, base, dark)
    for ax in range(x0 + 2, x0 + width - 3, 5):
        # ground tier arches
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        # upper tier arches
        c.fill_rect(ax, base - 8, ax + 2, base - 6, INK)
        c.set(ax + 1, base - 4, white)
        c.set(ax + 1, base - 8, white)
    # corner turrets rising proud with statue crowns — the signature
    for tx in (x0, x0 + width - 3):
        c.fill_rect(tx, base - 14, tx + 3, base - 10, white)
        c.line(tx + 2, base - 14, tx + 2, base - 10, dark)
        # angel group silhouette — tiny winged figure cluster
        ay = base - 15
        c.set(tx + 1, ay, dark)
        c.line(tx, ay - 1, tx + 2, ay - 1, dark)
        c.set(tx, ay - 2, dark)
        c.set(tx + 2, ay - 2, dark)
    # central parapet sculpture hint
    c.line(x - 1, base - 10, x + 1, base - 12, dark)


def draw_hotel_nacional(c, x, base):
    """Hotel Nacional de Cuba: twin-towered 1930s palatial hotel — long low
    wings stepping up to the twin Spanish-revival towers."""
    cream = rgb(232, 216, 186)
    dark = rgb(188, 172, 142)
    roof = rgb(148, 90, 60)
    width = 30
    x0 = x - width // 2
    # long wings
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.fill_rect(x0 + width - 3, base - 5, x0 + width, base, dark)
    c.line(x0, base - 6, x0 + width, base - 6, roof)
    # window rhythm
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.set(wx, base - 2, GLASS_DARK)
        c.set(wx, base - 4, GLASS_DARK)
    # twin towers with tiled hip caps — the identity
    for tx in (x - 7, x + 4):
        c.fill_rect(tx, base - 12, tx + 3, base, cream)
        c.line(tx + 3, base - 12, tx + 3, base, dark)
        # windows up the tower
        for wy in range(base - 10, base - 1, 3):
            c.set(tx + 1, wy, GLASS_DARK)
        # tiled pyramidal hip cap
        for i in range(3):
            c.line(tx - 1 + i, base - 13 - i, tx + 4 - i, base - 13 - i, roof)
        c.line(tx + 1, base - 16, tx + 1, base - 17, INK)
    # arched central entrance
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


# ---- Brazil / Rio de Janeiro (South America) ------------------------------


def draw_christ_redeemer(c, x, base):
    """Christ the Redeemer: the outstretched-arm statue on its pedestal —
    a small but unmistakable T-shape in pale soapstone."""
    stone = rgb(232, 232, 228)
    dark = rgb(196, 198, 196)
    # pedestal — tapering chapel base
    c.fill_rect(x - 2, base - 4, x + 2, base, stone)
    c.fill_rect(x - 1, base - 6, x + 1, base - 4, stone)
    c.line(x + 2, base - 4, x + 2, base, dark)
    # the figure — vertical robe body
    c.fill_rect(x - 1, base - 12, x + 1, base - 6, stone)
    c.line(x + 1, base - 12, x + 1, base - 6, dark)
    # outstretched arms — the long horizontal crossbar
    c.line(x - 6, base - 11, x + 6, base - 11, stone)
    c.line(x - 6, base - 10, x - 5, base - 10, stone)
    c.line(x + 5, base - 10, x + 6, base - 10, stone)
    # head
    c.set(x, base - 13, stone)
    # robe flow lines
    c.line(x - 1, base - 9, x - 2, base - 7, dark)
    c.line(x + 1, base - 9, x + 2, base - 7, dark)


def draw_sugarloaf(c, x, base):
    """Sugarloaf Mountain: the smooth granite dome rising sheer from the
    sea — rounded monolith with the cable-car line tracing down."""
    granite = rgb(148, 138, 126)
    dark = rgb(110, 100, 90)
    veg = rgb(72, 118, 78)
    height = 16
    # rounded monolith profile
    spans = [(0, 9), (3, 9), (6, 8), (9, 7), (11, 5), (13, 4), (15, 2)]
    for yd, half in spans:
        y = base - yd
        c.line(x - half, y, x + half, y, granite)
        c.line(x + half - 2, y, x + half, y, dark)
    # vegetation fringe at the base
    c.line(x - 8, base, x + 8, base, veg)
    # cable-car line ascending to the summit
    c.line(x + 10, base + 0, x - 1, base - height, INK)
    c.set(x + 5, base - 7, rgb(200, 50, 40))


def draw_rio_cathedral(c, x, base):
    """Rio de Janeiro Cathedral: the great concrete cone — modernist tapering
    cylinder with four soaring vertical stained-glass strips."""
    concrete = rgb(188, 184, 174)
    dark = rgb(146, 142, 132)
    height = 18
    # conical profile — wide at base narrowing upward
    for i in range(height):
        y = base - i
        half = 8 - int(i * 5 / height)
        c.line(x - half, y, x + half, y, concrete)
        c.line(x + half - 1, y, x + half, y, dark)
    # four vertical stained-glass strips running full height
    for dx in (-4, -1, 2, 5):
        for i in range(2, height - 2):
            y = base - i
            half = 8 - int(i * 5 / height)
            if abs(dx) < half:
                c.set(x + dx, y, rgb(64, 132, 152))
    # flat crown ring
    c.line(x - 2, base - height, x + 2, base - height, dark)


def draw_maracana(c, x, base):
    """Maracanã: the immense oval ring — low sweeping white bowl with the
    roof ring cantilevering over the open dark mouth."""
    white = rgb(232, 232, 226)
    dark = rgb(190, 190, 182)
    # solid shallow bowl — stepped ellipse
    spans = [17, 17, 16, 15, 13]
    for i, half in enumerate(spans):
        y = base - i
        c.line(x - half, y, x + half, y, white)
        c.line(x + half - 2, y, x + half, y, dark)
    # open dark mouth — the pitch void
    rim = base - len(spans) + 1
    c.fill_rect(x - 9, rim, x + 9, rim + 1, INK)
    c.fill_rect(x - 9, rim + 2, x + 9, rim + 2, white)
    # floating roof ring hovering above the rim — the signature canopy
    c.line(x - 16, rim - 2, x + 16, rim - 2, white)
    c.line(x - 16, rim - 1, x + 16, rim - 1, dark)
    # entry gates
    for rx in (x - 13, x - 1, x + 11):
        c.fill_rect(rx, base - 1, rx + 1, base, INK)


def draw_museum_of_tomorrow(c, x, base):
    """Museum of Tomorrow: the impossibly long cantilevered white spine with
    the spiky solar-fin roof — Calatrava's skeletal ship-like museum."""
    white = rgb(240, 240, 236)
    dark = rgb(198, 198, 192)
    width = 34
    x0 = x - width // 2
    # long low body — one sweeping horizontal gallery
    c.fill_rect(x0, base - 3, x0 + width, base - 1, white)
    c.line(x0, base - 3, x0 + width, base - 3, dark)
    # continuous glazing band
    c.line(x0 + 1, base - 1, x0 + width - 1, base - 1, GLASS_DARK)
    # the spiky skeletal roof fins — a rhythm of leaning spikes
    for fx in range(x0 + 2, x0 + width - 1, 3):
        h = 4 + (fx % 2)
        c.line(fx, base - 4, fx + 1, base - 4 - h, white)
    # cantilever beak jutting left over the pier
    c.fill_rect(x0 - 4, base - 3, x0, base - 2, white)
    c.line(x0 - 4, base - 4, x0 - 4, base - 5, white)


# ---- Australia / Sydney (Australia & New Zealand) -------------------------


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


# ---- Papua New Guinea / Port Moresby (Melanesia) --------------------------


def draw_png_parliament(c, x, base):
    """PNG Parliament House: the great haus tambaran — steeply pitched
    highland longhouse roof sweeping low, carved facade panel beneath."""
    timber = rgb(150, 104, 66)
    dark = rgb(112, 74, 44)
    ochre = rgb(196, 148, 92)
    width = 26
    height = 12
    # steep sweeping roof — tall apex, eaves almost to the ground
    for i in range(height):
        y = base - height + i + 3
        span = int((width // 2) * (i + 2) / (height + 2))
        c.line(x - span, y, x + span, y, timber)
        c.line(x + span - 2, y, x + span, y, dark)
    # roof ridge cap and finial horns
    c.line(x, base - height + 2, x, base - height - 1, dark)
    c.line(x - 1, base - height, x - 3, base - height + 2, ochre)
    c.line(x + 1, base - height, x + 3, base - height + 2, ochre)
    # carved facade panel — zigzag pattern in ochre under the gable
    c.fill_rect(x - 4, base - 6, x + 4, base, ochre)
    for i in range(6):
        c.set(x - 3 + i, base - 5 + (i % 2), dark)
    # dark entry slit
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_national_museum_png(c, x, base):
    """PNG National Museum: low pavilion complex — white walls under wide
    hipped roofs with exposed timber gable screens."""
    white = rgb(232, 228, 218)
    dark = rgb(150, 104, 66)
    roof = rgb(120, 84, 52)
    width = 26
    x0 = x - width // 2
    # white wall band
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, white)
    # wide hipped roof — low pyramid slices
    for i in range(4):
        span = width // 2 - i * 3
        y = base - 5 - i
        c.line(x - span, y, x + span, y, roof)
    # exposed timber gable screen at centre
    c.fill_rect(x - 2, base - 8, x + 2, base - 5, dark)
    for dx in (-1, 0, 1):
        c.line(x + dx, base - 8, x + dx, base - 5, rgb(200, 160, 110))
    # entry + window slots
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in (x0 + 4, x0 + width - 5):
        c.set(wx, base - 2, GLASS_DARK)


def draw_port_moresby_tower(c, x, base):
    """Steamships/Brian Bell Plaza tower: Port Moresby's modest high-rise —
    concrete slab with tropical screen blockwork and rooftop plant."""
    concrete = rgb(200, 194, 182)
    dark = rgb(154, 148, 136)
    height = 18
    top = base - height
    c.fill_rect(x - 5, top, x + 5, base, concrete)
    c.fill_rect(x + 3, top, x + 5, base, dark)
    # breeze-block screen texture
    for wy in range(top + 2, base, 3):
        for wx in range(x - 3, x + 3, 3):
            c.set(wx, wy, dark)
    # rooftop plant room + mast
    c.fill_rect(x - 2, top - 2, x + 2, top, dark)
    c.line(x, top - 2, x, top - 4, INK)
    # ground awning
    c.line(x - 6, base - 3, x + 6, base - 3, concrete)


def draw_elo_beach_pec(c, x, base):
    """Port Moresby aquatic centre / sports complex: sweeping white tensile
    canopy roof on thin masts over the low pavilion."""
    white = rgb(238, 240, 242)
    dark = rgb(170, 176, 184)
    width = 24
    x0 = x - width // 2
    # low pavilion base
    c.fill_rect(x0 + 2, base - 2, x0 + width - 2, base, rgb(210, 204, 194))
    c.fill_rect(x0 + 4, base - 3, x0 + width - 4, base - 2, GLASS_DARK)
    # thin masts
    for mx in (x0 + 4, x - 1, x0 + width - 4):
        c.line(mx, base - 3, mx, base - 10, dark)
    # sweeping tensile canopy — scalloped catenary curves between masts
    pts = [(x0 + 4, 10), (x - 1, 10), (x0 + width - 4, 10)]
    for i in range(len(pts) - 1):
        x1, h1 = pts[i]
        x2, h2 = pts[i + 1]
        for xx in range(x1, x2):
            t = (xx - x1) / max(1, x2 - x1)
            sag = int(2.5 * 4 * t * (1 - t))
            y = base - 10 + sag - abs(2 * t - 1).__int__()
            y = base - 10 + int(3 * 4 * t * (1 - t)) // 2
            c.line(xx, y, xx, y + 1, white)
    # canopy edge cable
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, white)


def draw_koki_stilt_village(c, x, base):
    """Koki/Hanuabada stilt village: timber houses on thin piles over the
    water — gabled huts in a row, legs of uneven length."""
    timber = rgb(152, 108, 70)
    dark = rgb(112, 76, 46)
    rust = rgb(168, 96, 64)
    width = 30
    x0 = x - width // 2
    # row of three gabled huts
    for hx in (x0 + 1, x0 + 11, x0 + 21):
        c.fill_rect(hx, base - 6, hx + 7, base - 3, timber)
        c.line(hx + 6, base - 6, hx + 6, base - 3, dark)
        # gable roof — rusted tin
        for i in range(3):
            span = 4 - i
            y = base - 7 - i
            c.line(hx + 3 - span + 1, y, hx + 3 + span, y, rust)
        # doorway
        c.fill_rect(hx + 3, base - 5, hx + 4, base - 3, INK)
        # stilts — uneven thin legs reaching the waterline
        for sx in (hx + 1, hx + 5):
            c.line(sx, base - 3, sx, base, dark)


# ---- Palau / Ngerulmud (Micronesia) ---------------------------------------


def draw_palau_capitol(c, x, base):
    """Capitol of Palau: the white neoclassical complex — central domed
    block with columned portico, flanked by two open-breezeway wings."""
    white = rgb(244, 244, 240)
    dark = rgb(204, 204, 198)
    width = 30
    x0 = x - width // 2
    # wings — low colonnaded ranges
    c.fill_rect(x0, base - 5, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 5, x0 + width, base, dark)
    for cxn in range(x0 + 2, x0 + width - 2, 4):
        c.line(cxn, base - 4, cxn, base - 1, dark)
    # central block rising with portico
    c.fill_rect(x - 5, base - 9, x + 5, base - 5, white)
    c.line(x + 5, base - 9, x + 5, base - 5, dark)
    # pediment
    for i in range(3):
        span = 5 - i
        c.line(x - span, base - 10 - i, x + span, base - 10 - i, white)
    # the dome — pale green copper
    c.fill_rect(x - 3, base - 13, x + 3, base - 10, white)
    paint_dome(c, x, base - 13, 3, rgb(132, 172, 158), rgb(96, 134, 122))
    # lantern
    c.line(x, base - 16, x, base - 18, INK)


def draw_palau_bai(c, x, base):
    """Traditional Palauan bai: the great meeting house — steep gabled roof
    with overhanging ends, painted storyboard gable panels."""
    timber = rgb(150, 102, 62)
    dark = rgb(112, 72, 42)
    panel = rgb(200, 150, 92)
    width = 18
    x0 = x - width // 2
    # steep roof — tall isosceles with flared eave ends
    height = 11
    for i in range(height):
        y = base - height + i + 2
        span = int(width // 2 * (i + 1) / height)
        c.line(x - span, y, x + span, y, timber)
        c.line(x + span - 1, y, x + span, y, dark)
    # flared eave tips lifting up — the palau curve
    c.line(x0 - 1, base - 1, x0 - 2, base - 3, dark)
    c.line(x0 + width + 1, base - 1, x0 + width + 2, base - 3, dark)
    # ridge finials
    c.line(x, base - height + 1, x, base - height - 1, dark)
    # painted gable panel — the storyboard triangle
    for i in range(4):
        span = 3 - i
        y = base - 4 - i
        c.line(x - span, y, x + span, y, panel)
    c.set(x, base - 5, rgb(150, 60, 40))
    # open dark interior under the roof
    c.fill_rect(x - 5, base - 2, x + 5, base, INK)


def draw_kb_bridge(c, x, base):
    """Koror–Babeldaob (Japan–Palau Friendship) Bridge: slender concrete
    box-girder on tall paired piers, gentle haunched profile over the channel."""
    concrete = rgb(208, 204, 196)
    dark = rgb(162, 158, 150)
    width = 30
    x0 = x - width // 2
    # deck — slight arching haunch mid-span
    for xx in range(x0, x0 + width + 1):
        t = (xx - x) / (width / 2)
        lift = int(2 * (1 - t * t))
        c.line(xx, base - 6 - lift, xx, base - 5 - lift, concrete)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # tall paired piers — the deep channel spans
    for px in (x - 6, x + 6):
        c.fill_rect(px - 1, base - 4, px + 1, base, concrete)
        c.line(px + 1, base - 4, px + 1, base, dark)
    # railing posts rhythm
    for rx in range(x0, x0 + width + 1, 4):
        t = (rx - x) / (width / 2)
        lift = int(2 * (1 - t * t))
        c.set(rx, base - 7 - lift, dark)


def draw_belau_museum(c, x, base):
    """Belau National Museum: low island vernacular hall — white walls, wide
    hip roof with deep eaves, small bai-inspired gable entry."""
    white = rgb(238, 236, 228)
    roof = rgb(122, 88, 54)
    dark = rgb(150, 108, 70)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, white)
    # wide hip roof with deep eaves
    for i in range(4):
        span = width // 2 + 1 - i * 2
        y = base - 5 - i
        c.line(x - span, y, x + span, y, roof)
    # bai-style gable entry at centre
    c.fill_rect(x - 2, base - 4, x + 2, base, dark)
    for i in range(3):
        span = 2 - i
        y = base - 5 - i
        c.line(x - span, y, x + span, y, rgb(200, 150, 92))
    # windows
    for wx in (x0 + 4, x0 + width - 5):
        c.set(wx, base - 2, GLASS_DARK)


def draw_japanese_memorial(c, x, base):
    """Japanese WWII Memorial, Palau: simple white stone cenotaph — tapering
    obelisk on stepped base with the dark memorial plaque face."""
    white = rgb(232, 230, 224)
    dark = rgb(186, 184, 178)
    # stepped base
    c.fill_rect(x - 5, base - 1, x + 5, base, dark)
    c.fill_rect(x - 4, base - 2, x + 4, base - 1, white)
    c.fill_rect(x - 3, base - 3, x + 3, base - 2, white)
    # tapering obelisk
    height = 12
    for i in range(height):
        y = base - 4 - i
        half = max(0, 2 - i // 5)
        c.line(x - half, y, x + half, y, white)
        c.set(x + half, y, dark)
    # dark plaque face
    c.fill_rect(x - 1, base - 8, x + 1, base - 5, INK)
    c.line(x - 1, base - 8, x + 1, base - 8, white)


# ---- Samoa / Apia (Polynesia) ---------------------------------------------


def draw_immaculate_conception(c, x, base):
    """Immaculate Conception Cathedral, Apia: gleaming white samoan-gothic
    cathedral — twin towers, blue trim accents, tall central spire."""
    white = rgb(246, 246, 244)
    dark = rgb(204, 204, 198)
    blue = rgb(96, 140, 190)
    width = 22
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, white)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    # gable with blue trim — samoan accent
    for i in range(4):
        span = 5 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, white)
    c.line(x - 5, base - 9, x + 5, base - 9, blue)
    # rose window
    c.fill_circle(x, base - 10, 1, blue)
    # twin towers with small spires
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 14, tx + 5, base, white)
        c.line(tx + 4, base - 14, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 12, tx + 3, base - 9, INK)
        # small spire
        for i in range(4):
            span = max(0, 1 - i // 2)
            y = base - 15 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, white)
    # tall central spire — the tallest element
    c.fill_rect(x - 1, base - 13, x + 1, base - 9, white)
    for i in range(6):
        span = max(0, 1 - i // 3)
        y = base - 14 - i
        c.line(x - span, y, x + span, y, white)
    c.line(x, base - 20, x, base - 22, INK)


def draw_samoa_parliament_fale(c, x, base):
    """Samoa Parliament House: the great circular fale — ring of white
    columns under the wide conical thatch-style dome roof."""
    white = rgb(238, 236, 230)
    roof = rgb(150, 108, 66)
    dark = rgb(112, 76, 44)
    width = 24
    x0 = x - width // 2
    # ring of columns — open colonnade
    for cxn in range(x0, x0 + width + 1, 3):
        c.line(cxn, base - 3, cxn, base, white)
    # wide conical dome roof — the fale crown
    for i in range(8):
        y = base - 4 - i
        span = width // 2 - int(i * width / 18)
        c.line(x - span, y, x + span, y, roof)
        c.line(x + span - 2, y, x + span, y, dark)
    # crown finial
    c.line(x, base - 12, x, base - 14, dark)
    c.set(x, base - 15, GOLD)


def draw_robert_louis_stevenson(c, x, base):
    """Vailima (Robert Louis Stevenson Museum): the colonial plantation
    villa — deep verandas on two levels, red hip roof, white railings."""
    white = rgb(240, 238, 232)
    dark = rgb(196, 194, 188)
    roof = rgb(172, 72, 52)
    width = 22
    x0 = x - width // 2
    # two-storey villa mass
    c.fill_rect(x0, base - 9, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # deep veranda railings on both levels — horizontal banding
    c.line(x0 + 1, base - 3, x0 + width - 1, base - 3, dark)
    c.line(x0 + 1, base - 7, x0 + width - 1, base - 7, dark)
    # veranda posts
    for vx in range(x0 + 2, x0 + width - 1, 4):
        c.line(vx, base - 3, vx, base, dark)
        c.line(vx, base - 7, vx, base - 4, dark)
    # red hip roof — wide and shallow
    for i in range(4):
        span = width // 2 + 1 - i * 3
        y = base - 10 - i
        c.line(x - span, y, x + span, y, roof)
    c.line(x - 1, base - 13, x + 1, base - 13, roof)


def draw_apia_clocktower(c, x, base):
    """Apia Clock Tower (WWI memorial): white concrete cenotaph clocktower
    on the waterfront — square shaft, clock face, pyramidal cap."""
    white = rgb(238, 236, 230)
    dark = rgb(196, 194, 188)
    # stepped base
    c.fill_rect(x - 4, base - 1, x + 4, base, dark)
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, white)
    # square shaft
    c.fill_rect(x - 2, base - 12, x + 2, base - 2, white)
    c.line(x + 2, base - 12, x + 2, base - 2, dark)
    # clock face near the top
    c.fill_rect(x - 1, base - 11, x + 1, base - 9, rgb(240, 240, 210))
    c.set(x, base - 10, INK)
    # pyramidal cap
    for i in range(3):
        span = 2 - i
        y = base - 13 - i
        c.line(x - span, y, x + span, y, white)
    c.line(x, base - 16, x, base - 17, INK)


def draw_bahai_samoa(c, x, base):
    """Bahá'í House of Worship, Tiapapata: white nine-sided temple — clean
    walls with tall narrow openings, crowned by the white ribbed dome."""
    white = rgb(246, 246, 242)
    dark = rgb(204, 204, 198)
    width = 18
    x0 = x - width // 2
    # nine-sided massing — stepped facade angles
    c.fill_rect(x0 + 2, base - 9, x0 + width - 2, base, white)
    c.fill_rect(x0 + width - 4, base - 9, x0 + width - 2, base, dark)
    c.fill_rect(x0, base - 7, x0 + 2, base, white)
    c.fill_rect(x0 + width - 2, base - 7, x0 + width, base, white)
    # tall narrow openings — nine ribs of glass
    for wx in range(x0 + 3, x0 + width - 2, 3):
        c.line(wx, base - 7, wx, base - 2, rgb(150, 180, 200))
    # ribbed white dome — the crown
    paint_dome(c, x, base - 9, 5, white, dark)
    for dx in (-3, -1, 1, 3):
        c.line(x + dx, base - 10, x + dx - 1, base - 13, dark)
    # lantern finial
    c.fill_rect(x - 1, base - 15, x + 1, base - 14, white)
    c.line(x, base - 16, x, base - 17, GOLD)


def draw_reunion_tower(c, x, base):
    """Reunion Tower, Dallas: the slender concrete stem crowned by the great
    geodesic ball — 'the Ball' — its lattice of light nodes reading as a
    dotted sphere wider than the shaft."""
    concrete = rgb(196, 188, 172)
    dark = rgb(150, 142, 128)
    ball = rgb(224, 216, 196)
    ball_dk = rgb(176, 166, 146)
    height = 34
    top = base - height
    # flared four-leg base — the shaft sits on splayed feet
    for i in range(5):
        y = base - i
        spread = 5 - i
        c.set(x - spread, y, concrete)
        c.set(x + spread, y, concrete)
    c.line(x - 4, base, x - 1, base - 5, dark)
    c.line(x + 4, base, x + 1, base - 5, dark)
    # solid stem — three pixels wide with rib shading
    c.fill_rect(x - 1, top + 8, x + 1, base - 4, concrete)
    c.line(x + 1, top + 8, x + 1, base - 4, dark)
    # the Ball — geodesic sphere, wider than everything below
    br = 6  # radius
    cy = top + 7  # sphere bottom meets the stem
    for dy in range(1, 2 * br):
        span2 = br * br - (dy - br) * (dy - br)
        if span2 <= 0:
            continue
        span = int(span2**0.5)
        y = cy - dy
        c.line(x - span, y, x + span, y, ball)
        if span > 1:
            c.line(x + span - 1, y, x + span, y, ball_dk)
    # geodesic lattice — dotted light nodes in offset rows
    for dy in range(2, 2 * br - 1, 2):
        span2 = br * br - (dy - br) * (dy - br)
        if span2 <= 0:
            continue
        span = int(span2**0.5) - 1
        y = cy - dy
        for lx in range(x - span, x + span + 1, 3):
            c.set(lx + (dy % 2), y, ball_dk)
    # equator ring accent
    c.line(x - br + 1, cy - br, x + br - 1, cy - br, ball_dk)
    # beacon mast
    c.line(x, cy - 2 * br, x, cy - 2 * br - 2, INK)
    c.set(x, cy - 2 * br - 3, rgb(226, 96, 96))


# Bespoke per-city landmark sprites: hand-authored portraits of specific real
# buildings with hand-tuned x positions, taking precedence over the generic
# archetype layer. value: [(slug, draw_fn, x), ...] left-to-right paint order.
# ---------------------------------------------------------------------------
# Country landmark portraits: North America — Northern & Central America.
# ---------------------------------------------------------------------------

# ---- United States / New York City (Northern America) ---------------------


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


# ---- Thailand / Bangkok (South-eastern Asia) --------------------------------


def draw_grand_palace_bangkok(c, x, base):
    """Grand Palace Bangkok: the Temple of the Emerald Buddha complex —
    gilt chedi spire beside the multi-tiered bot with orange-green tiled
    cascading roofs and golden chofa finials."""
    gold = rgb(220, 176, 70)
    gd = rgb(180, 138, 48)
    tile = rgb(200, 110, 52)
    td = rgb(160, 84, 40)
    white = rgb(234, 228, 214)
    # white perimeter base
    c.fill_rect(x - 13, base - 2, x + 13, base, white)
    # the bot — cascading triple roofs, orange tiles
    c.fill_rect(x - 9, base - 7, x - 1, base - 2, white)
    for wx in range(x - 8, x - 1, 2):
        c.line(wx, base - 6, wx, base - 3, rgb(170, 160, 140))
    cx = x - 5
    c.fill_poly([(cx - 7, base - 7), (cx - 2, base - 11), (cx + 2, base - 11), (cx + 7, base - 7)], tile)
    c.fill_poly([(cx - 5, base - 10), (cx - 1, base - 14), (cx + 1, base - 14), (cx + 5, base - 10)], tile)
    c.fill_poly([(cx - 3, base - 13), (cx, base - 17), (cx + 3, base - 13)], tile)
    # chofa — the sky-tassel finials lifting off every ridge end
    c.line(cx, base - 17, cx, base - 20, gold)
    c.set(cx - 7, base - 8, gold)
    c.set(cx + 7, base - 8, gold)
    # gilt chedi beside — the gleaming bell spire
    gx = x + 8
    c.fill_rect(gx - 3, base - 5, gx + 3, base - 2, gold)
    c.fill_ellipse(gx, base - 5, 3, 3, gold)
    c.fill_poly([(gx - 2, base - 8), (gx, base - 17), (gx + 2, base - 8)], gold)
    c.line(gx, base - 17, gx, base - 20, gd)
    c.set(gx, base - 21, gold)
    c.line(gx - 2, base - 8, gx + 2, base - 8, gd)


def draw_wat_arun(c, x, base):
    """Wat Arun: the Temple of Dawn — the great Khmer-style prang, a
    porcelain-encrusted corncob tower with steep steps, ringed by four
    smaller prangs."""
    porcelain = rgb(214, 200, 172)
    dark = rgb(172, 158, 132)
    accent = rgb(120, 140, 120)
    height = 38
    top = base - height
    # central prang — stepped corncob tapering hard
    widths = [7, 7, 6, 6, 5, 5, 4, 4, 3, 3, 2, 2, 2, 1, 1]
    y = base
    for i, half in enumerate(widths):
        for dy in range(2):
            yy = base - i * 2 - dy
            c.line(x - half, yy, x + half, yy, porcelain)
            c.set(x - half, yy, dark)
            c.set(x + half, yy, dark)
    # porcelain mosaic bands — the floral encrustation
    for i in range(3, 28, 4):
        yy = base - i
        half = widths[min(len(widths) - 1, i // 2)]
        c.line(x - half, yy, x + half, yy, accent)
    # steep stair hint up the front
    c.line(x, base, x, base - 10, dark)
    # the seven-spired crown finial
    c.line(x, base - 28, x, top, dark)
    c.line(x - 1, base - 30, x + 1, base - 30, GOLD)
    # corner prangs — smaller echoes
    for sx in (x - 11, x + 11):
        c.fill_poly([(sx - 3, base), (sx, base - 14), (sx + 3, base)], porcelain)
        c.line(sx, base - 14, sx, base - 17, dark)
        c.line(sx - 3, base - 6, sx + 3, base - 6, accent)


def draw_wat_pho(c, x, base):
    """Wat Pho: the Reclining Buddha temple — the long low bot hall with
    layered red-orange roofs, ringed by the four great striped chedis of
    the kings."""
    tile = rgb(198, 96, 48)
    td = rgb(158, 74, 36)
    gold = rgb(216, 172, 66)
    white = rgb(230, 224, 210)
    green = rgb(96, 140, 96)
    # long hall — the reclining buddha housing, horizontally emphasized
    c.fill_rect(x - 12, base - 6, x + 12, base, white)
    for wx in range(x - 10, x + 11, 3):
        c.line(wx, base - 5, wx, base - 1, rgb(168, 158, 140))
    # layered roof — three overlapping lengths
    c.fill_poly([(x - 13, base - 6), (x - 6, base - 10), (x + 6, base - 10), (x + 13, base - 6)], tile)
    c.fill_poly([(x - 9, base - 9), (x - 3, base - 13), (x + 3, base - 13), (x + 9, base - 9)], tile)
    c.line(x - 3, base - 13, x + 3, base - 13, td)
    c.line(x, base - 13, x, base - 15, gold)
    # the four royal chedis behind — striped colored spires
    for i, cx in enumerate((x - 9, x - 3, x + 3, x + 9)):
        col = [green, white, gold, tile][i]
        c.fill_poly([(cx - 1, base - 10), (cx, base - 18), (cx + 1, base - 10)], col)
        c.line(cx - 1, base - 13, cx + 1, base - 13, td)
        c.line(cx - 1, base - 15, cx + 1, base - 15, td)


def draw_wat_saket(c, x, base):
    """Wat Saket Golden Mount: the white-and-gold chedi crowning the
    artificial hill — the circular golden stupa on the stepped mount,
    wrapped by the spiral stair."""
    white = rgb(234, 230, 220)
    gold = rgb(218, 176, 72)
    gd = rgb(178, 138, 48)
    green = rgb(88, 128, 80)
    stone = rgb(196, 190, 176)
    # the mount — stepped green-clad cone
    c.fill_poly([(x - 12, base), (x - 5, base - 12), (x + 5, base - 12), (x + 12, base)], green)
    c.fill_poly([(x - 8, base), (x - 3, base - 9), (x + 3, base - 9), (x + 8, base)], stone)
    for gy in range(base - 3, base - 11, -3):
        span = 8 - (base - gy)
        c.line(x - span, gy, x + span, gy, rgb(76, 112, 70))
    # white circular base of the chedi
    c.fill_rect(x - 4, base - 15, x + 4, base - 12, white)
    c.line(x - 4, base - 13, x + 4, base - 13, gd)
    # the golden chedi — bell and spire
    c.fill_ellipse(x, base - 15, 3, 3, gold)
    c.fill_poly([(x - 2, base - 18), (x, base - 24), (x + 2, base - 18)], gold)
    c.line(x, base - 24, x, base - 26, gd)
    c.set(x, base - 27, gold)


def draw_rajamangala(c, x, base):
    """Rajamangala National Stadium: the sweeping crescent grandstand —
    two great cantilevered side roofs curving like wings, open endzones."""
    white = rgb(224, 226, 228)
    dark = rgb(180, 184, 190)
    steel = rgb(150, 154, 160)
    # bowl — open at the ends
    c.fill_rect(x - 10, base - 4, x + 10, base, white)
    c.fill_rect(x - 8, base - 5, x + 8, base - 4, rgb(110, 116, 126))
    # wing roofs — shallow arcs over each long side
    c.fill_poly([(x - 13, base - 6), (x - 4, base - 10), (x - 1, base - 8), (x - 4, base - 6)], white)
    c.fill_poly([(x + 13, base - 6), (x + 4, base - 10), (x + 1, base - 8), (x + 4, base - 6)], white)
    c.line(x - 13, base - 6, x - 4, base - 10, dark)
    c.line(x + 13, base - 6, x + 4, base - 10, dark)
    # end pylons
    for px in (x - 15, x + 15):
        c.line(px, base, px, base - 8, steel)
        c.set(px, base - 9, rgb(226, 96, 96))


# ---- Türkiye / Istanbul (Western Asia) --------------------------------------


def draw_hagia_sophia(c, x, base):
    """Hagia Sophia: the Byzantine apex — the colossal shallow central dome
    on its arched drum ringed by forty windows, cascades of half-domes and
    buttresses falling away to either side, Ottoman minarets at the
    corners."""
    stone = rgb(206, 178, 148)
    dark = rgb(166, 140, 112)
    lead = rgb(118, 122, 128)
    ld = rgb(90, 94, 100)
    # massive stepped body
    c.fill_rect(x - 12, base - 8, x + 12, base, stone)
    c.fill_rect(x - 9, base - 12, x + 9, base - 8, stone)
    # buttress piers
    for bx in (x - 11, x + 9):
        c.fill_rect(bx, base - 10, bx + 2, base, dark)
    # half-domes cascading east and west
    c.fill_ellipse(x - 8, base - 12, 4, 3, lead)
    c.fill_ellipse(x + 8, base - 12, 4, 3, lead)
    # the great central dome — shallow, ringed by the cornice
    c.fill_rect(x - 5, base - 15, x + 5, base - 12, stone)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - 14, wx, base - 13, INK)
    c.fill_ellipse(x, base - 15, 6, 4, lead)
    c.line(x - 4, base - 16, x + 4, base - 16, ld)
    # finial
    c.line(x, base - 19, x, base - 21, GOLD)
    # four Ottoman minarets — pencil slim, balconied
    for tx in (x - 15, x - 13, x + 13, x + 15):
        if tx in (x - 13, x + 15):
            continue  # asymmetric — two pairs flank at different offsets
        c.line(tx, base, tx, base - 20, stone)
        c.line(tx - 1, base - 12, tx + 1, base - 12, dark)
        c.line(tx - 1, base - 16, tx + 1, base - 16, dark)
        c.fill_poly([(tx - 1, base - 20), (tx, base - 24), (tx + 1, base - 20)], ld)
        c.set(tx, base - 25, GOLD)


def draw_blue_mosque(c, x, base):
    """Blue Mosque (Sultan Ahmed): the cascade — domes stacking in perfect
    pyramidal order up to the great central dome, six slender minarets,
    the only mosque in Türkiye so endowed."""
    stone = rgb(212, 200, 176)
    dark = rgb(172, 160, 138)
    lead = rgb(112, 118, 126)
    ld = rgb(86, 92, 100)
    # prayer hall mass
    c.fill_rect(x - 11, base - 8, x + 11, base, stone)
    for wx in (x - 7, x - 3, x + 1, x + 5):
        c.line(wx, base - 2, wx, base - 5, INK)
    # cascade of semi-domes — the pyramidal composition
    c.fill_ellipse(x - 8, base - 8, 4, 3, lead)
    c.fill_ellipse(x + 8, base - 8, 4, 3, lead)
    c.fill_rect(x - 8, base - 11, x + 8, base - 8, stone)
    c.fill_ellipse(x - 5, base - 11, 3, 3, lead)
    c.fill_ellipse(x + 5, base - 11, 3, 3, lead)
    # the great dome
    c.fill_rect(x - 4, base - 14, x + 4, base - 11, stone)
    c.fill_ellipse(x, base - 14, 5, 4, lead)
    c.line(x - 4, base - 15, x + 4, base - 15, ld)
    c.line(x, base - 18, x, base - 20, GOLD)
    # six minarets — the defining count
    for tx in (x - 15, x - 13, x + 13, x + 15):
        c.line(tx, base, tx, base - 18, stone)
        c.line(tx - 1, base - 13, tx + 1, base - 13, dark)
        c.fill_poly([(tx - 1, base - 18), (tx, base - 22), (tx + 1, base - 18)], ld)
    for tx in (x - 12, x + 12):
        c.line(tx, base - 8, tx, base - 15, stone)
        c.fill_poly([(tx - 1, base - 15), (tx, base - 18), (tx + 1, base - 15)], ld)


def draw_galata_tower(c, x, base):
    """Galata Tower: the medieval Genoese stone cylinder — thick tapering
    shaft, corbelled gallery ring near the top, tall conical witch-hat
    cap."""
    stone = rgb(198, 180, 152)
    dark = rgb(158, 142, 116)
    cone = rgb(96, 88, 82)
    height = 40
    top = base - height
    # tapering cylindrical shaft
    for i in range(28):
        y = base - i
        half = 4 - i // 10
        c.line(x - half, y, x + half, y, stone)
        if i % 5 == 0:
            c.set(x - half, y, dark)
    # small windows up the shaft
    for wy in (base - 6, base - 13, base - 20):
        c.fill_rect(x - 1, wy, x + 1, wy + 1, INK)
    # corbelled gallery — the flared ring
    c.fill_rect(x - 5, base - 31, x + 5, base - 28, stone)
    c.line(x - 5, base - 28, x + 5, base - 28, dark)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - 30, wx, base - 29, INK)
    # the witch-hat cone
    c.fill_poly([(x - 5, base - 31), (x, top), (x + 5, base - 31)], cone)
    c.line(x - 5, base - 31, x, top, rgb(76, 70, 66))
    c.line(x, top, x, top - 2, dark)


def draw_topkapi(c, x, base):
    """Topkapi Palace — the Tower of Justice rising over the imperial
    kitchens: the tall chimneys row and the distinctive tower with its
    wide-eaved cap, the palace's silhouette anchor."""
    stone = rgb(210, 198, 172)
    dark = rgb(170, 158, 134)
    lead = rgb(108, 114, 122)
    # kitchen row — the famous line of tall chimneys
    c.fill_rect(x - 12, base - 6, x + 4, base, stone)
    for cx in range(x - 11, x + 3, 3):
        c.fill_rect(cx, base - 11, cx + 1, base - 6, stone)
        c.set(cx, base - 12, stone)
    # small lead domes between chimneys
    for dx in range(x - 9, x + 4, 4):
        c.fill_ellipse(dx, base - 6, 2, 1, lead)
    # Tower of Justice — slender, taller than everything, wide-eaved cap
    tx = x + 9
    c.fill_rect(tx - 2, base - 20, tx + 2, base, stone)
    c.fill_rect(tx - 1, base - 13, tx + 1, base - 11, INK)
    # the cap — broad eaves then the pointed roof
    c.fill_rect(tx - 4, base - 23, tx + 4, base - 20, stone)
    c.line(tx - 4, base - 20, tx + 4, base - 20, dark)
    c.fill_poly([(tx - 4, base - 23), (tx, base - 29), (tx + 4, base - 23)], lead)
    c.line(tx, base - 29, tx, base - 31, GOLD)


def draw_maidens_tower(c, x, base):
    """Maiden's Tower (Kiz Kulesi): the tiny islet tower in the Bosphorus —
    white lighthouse-like tower with a gallery and conical cap, on the
    low fortified platform ring."""
    white = rgb(232, 230, 224)
    dark = rgb(186, 184, 178)
    stone = rgb(150, 148, 142)
    # islet platform ring
    c.fill_ellipse(x, base - 1, 10, 2, stone)
    c.fill_rect(x - 9, base - 3, x + 9, base - 1, stone)
    c.fill_poly([(x - 9, base - 3), (x - 5, base - 5), (x + 5, base - 5), (x + 9, base - 3)], stone)
    # the white tower
    c.fill_rect(x - 2, base - 15, x + 2, base - 5, white)
    c.line(x - 2, base - 15, x - 2, base - 5, dark)
    c.line(x + 2, base - 15, x + 2, base - 5, dark)
    c.set(x, base - 8, INK)
    c.set(x, base - 11, INK)
    # gallery + conical cap
    c.fill_rect(x - 3, base - 17, x + 3, base - 15, white)
    c.line(x - 3, base - 15, x + 3, base - 15, dark)
    c.fill_poly([(x - 3, base - 17), (x, base - 22), (x + 3, base - 17)], rgb(110, 104, 98))
    c.line(x, base - 22, x, base - 24, dark)


# ---- South Korea / Seoul (East Asia) ---------------------------------------


def draw_n_seoul_tower(c, x, base):
    """N Seoul Tower (Namsan Tower): slender white lattice needle on the
    mountain — the circular observation pod near the top with its red
    ring, antenna spike."""
    white = rgb(232, 232, 228)
    dark = rgb(180, 180, 176)
    red = rgb(196, 62, 52)
    height = 44
    top = base - height
    # tapering concrete shaft with lattice hint
    for i in range(26):
        y = base - i
        half = max(1, 3 - i // 9)
        c.line(x - half, y, x + half, y, white)
        if i % 4 == 0:
            c.set(x - half, y, dark)
    # observation pod — wide disc with the red band
    c.fill_rect(x - 5, base - 29, x + 5, base - 27, white)
    c.line(x - 5, base - 28, x + 5, base - 28, red)
    c.line(x - 5, base - 29, x + 5, base - 29, dark)
    c.fill_rect(x - 3, base - 31, x + 3, base - 29, white)
    # upper shaft + antenna
    c.fill_rect(x - 1, base - 36, x + 1, base - 31, white)
    c.line(x, base - 36, x, top, dark)
    c.set(x, top - 1, red)


def draw_gyeongbokgung(c, x, base):
    """Gyeongbokgung Geunjeongjeon: the Joseon throne hall — deep curved
    charcoal tile roof with upturned corners over red pillars, raised on
    the two-tier stone terrace."""
    tile = rgb(84, 92, 100)
    dark = rgb(62, 68, 76)
    red = rgb(158, 64, 46)
    stone = rgb(198, 194, 182)
    # two-tier stone terrace
    c.fill_rect(x - 13, base - 1, x + 13, base, stone)
    c.fill_rect(x - 11, base - 2, x + 11, base - 1, stone)
    c.line(x - 13, base - 1, x + 13, base - 1, rgb(180, 176, 164))
    # red colonnade — deep vermilion posts
    c.fill_rect(x - 9, base - 8, x + 9, base - 2, red)
    for wx in range(x - 8, x + 9, 2):
        c.line(wx, base - 7, wx, base - 3, rgb(112, 44, 32))
    # the great hip-and-gable roof — double eaves
    c.fill_rect(x - 11, base - 10, x + 11, base - 8, tile)
    c.fill_poly([(x - 10, base - 10), (x - 5, base - 15), (x + 5, base - 15), (x + 10, base - 10)], tile)
    c.line(x - 5, base - 15, x + 5, base - 15, dark)
    # upturned eave corners — the gentle Korean lift
    c.set(x - 11, base - 11, tile)
    c.set(x + 11, base - 11, tile)
    c.set(x - 12, base - 12, tile)
    c.set(x + 12, base - 12, tile)
    # ridge-end ornaments
    c.set(x - 5, base - 16, dark)
    c.set(x + 5, base - 16, dark)


def draw_changdeokgung(c, x, base):
    """Changdeokgung Injeongjeon: sister throne hall — distinguished by the
    blue-green glazed tile trim along the ridges and the narrower, taller
    hall proportions of the UNESCO palace."""
    tile = rgb(92, 100, 106)
    dark = rgb(68, 76, 82)
    red = rgb(148, 58, 44)
    teal = rgb(80, 130, 128)
    stone = rgb(200, 196, 184)
    # tall narrow terrace
    c.fill_rect(x - 10, base - 1, x + 10, base, stone)
    # double-height hall — the taller proportion
    c.fill_rect(x - 7, base - 10, x + 7, base - 1, red)
    for wx in range(x - 6, x + 7, 2):
        c.line(wx, base - 9, wx, base - 2, rgb(104, 40, 30))
    # dark tiled roof with blue-green glazed ridge trim
    c.fill_rect(x - 9, base - 12, x + 9, base - 10, tile)
    c.fill_poly([(x - 8, base - 12), (x - 4, base - 17), (x + 4, base - 17), (x + 8, base - 12)], tile)
    # the teal trim along ridge and hips — Changdeokgung's distinction
    c.line(x - 4, base - 17, x + 4, base - 17, teal)
    c.line(x - 8, base - 12, x - 4, base - 17, teal)
    c.line(x + 8, base - 12, x + 4, base - 17, teal)
    c.line(x - 9, base - 12, x + 9, base - 12, dark)
    c.set(x - 9, base - 13, tile)
    c.set(x + 9, base - 13, tile)


def draw_namdaemun(c, x, base):
    """Namdaemun (Sungnyemun): the great south gate — massive stone arch
    base pierced by the arched passage, carrying the two-tier wooden
    gatehouse with deep curved roofs."""
    stone = rgb(190, 184, 170)
    dark = rgb(152, 146, 132)
    tile = rgb(82, 90, 98)
    td = rgb(60, 66, 74)
    timber = rgb(148, 74, 50)
    # stone arch bastion
    c.fill_rect(x - 10, base - 7, x + 10, base, stone)
    c.line(x - 10, base - 4, x + 10, base - 4, dark)
    c.line(x - 10, base - 1, x + 10, base - 1, dark)
    # central arched passage — the negative space
    c.fill_rect(x - 2, base - 5, x + 2, base, rgb(44, 42, 40))
    c.fill_poly([(x - 2, base - 5), (x, base - 6), (x + 2, base - 5)], rgb(44, 42, 40))
    # two-tier gatehouse
    c.fill_rect(x - 8, base - 12, x + 8, base - 7, timber)
    for wx in range(x - 7, x + 8, 2):
        c.line(wx, base - 11, wx, base - 8, rgb(104, 48, 34))
    # lower eave
    c.fill_rect(x - 10, base - 14, x + 10, base - 12, tile)
    c.set(x - 11, base - 15, tile)
    c.set(x + 11, base - 15, tile)
    # upper tier
    c.fill_rect(x - 6, base - 17, x + 6, base - 14, timber)
    # crown roof — deep curve, lifted ends
    c.fill_poly([(x - 8, base - 17), (x - 3, base - 22), (x + 3, base - 22), (x + 8, base - 17)], tile)
    c.line(x - 3, base - 22, x + 3, base - 22, td)
    c.set(x - 8, base - 18, tile)
    c.set(x + 8, base - 18, tile)


def draw_seoul_world_cup_stadium(c, x, base):
    """Seoul World Cup Stadium: the giant rectangular kite — sweeping
    curved roof shell like a traditional Korean kite stretched over the
    bowl, held by perimeter masts."""
    white = rgb(226, 228, 230)
    dark = rgb(182, 186, 192)
    steel = rgb(148, 152, 158)
    # bowl
    c.fill_rect(x - 14, base - 5, x + 14, base, white)
    c.line(x - 14, base - 3, x + 14, base - 3, dark)
    c.fill_rect(x - 12, base - 6, x + 12, base - 5, rgb(110, 116, 126))
    # the kite roof — broad shallow canopy with upturned corners
    c.fill_poly([(x - 15, base - 7), (x - 8, base - 11), (x + 8, base - 11), (x + 15, base - 7)], white)
    c.line(x - 15, base - 7, x - 8, base - 11, dark)
    c.line(x + 15, base - 7, x + 8, base - 11, dark)
    c.line(x - 8, base - 11, x + 8, base - 11, dark)
    # corner lifts — the kite tips
    c.set(x - 16, base - 8, white)
    c.set(x + 16, base - 8, white)
    c.set(x - 17, base - 9, white)
    c.set(x + 17, base - 9, white)
    # perimeter masts
    for mx in (x - 12, x + 12):
        c.line(mx, base - 5, mx, base - 12, steel)


# ---- Singapore / Singapore (South-eastern Asia) ----------------------------


def draw_marina_bay_sands(c, x, base):
    """Marina Bay Sands: three sloping hotel towers carrying the SkyPark —
    the ship-in-the-sky bridging all three rooftops with its upturned
    prow."""
    glass = rgb(178, 198, 210)
    dark = rgb(138, 158, 170)
    sky = rgb(214, 224, 230)
    height = 34
    # three towers, gently curved profiles leaning inward slightly
    for ti, tx in enumerate((x - 9, x, x + 9)):
        for i in range(height - 8):
            y = base - i
            half = 3 - (1 if i > height - 16 else 0)
            c.line(tx - half, y, tx + half, y, glass)
            if i % 3 == 0:
                c.set(tx - half, y, dark)
    # floor banding
    for wy in range(base - 2, base - height + 8, -5):
        for tx in (x - 9, x, x + 9):
            c.line(tx - 3, wy, tx + 3, wy, dark)
    # the skypark boat — long hull bridging all three towers, prow tipped up
    topy = base - height + 6
    c.fill_rect(x - 14, topy, x + 13, topy + 2, sky)
    # upturned prow on the right
    c.fill_poly([(x + 13, topy), (x + 16, topy - 3), (x + 13, topy + 2)], sky)
    c.line(x - 14, topy, x + 13, topy, dark)
    # rooftop greenery hint
    for gx in range(x - 10, x + 10, 5):
        c.set(gx, topy - 1, rgb(96, 150, 88))


def draw_merlion(c, x, base):
    """Merlion: the lion-headed fish — spouting water into the bay, seated
    on its wave-scalloped tail base."""
    body = rgb(226, 224, 214)
    dark = rgb(186, 184, 174)
    water = rgb(120, 168, 208)
    # scalloped wave base
    c.fill_ellipse(x, base - 1, 7, 2, rgb(150, 190, 220))
    # fish body — upright tapering torso with scale hatching
    c.fill_rect(x - 2, base - 9, x + 2, base - 2, body)
    c.fill_poly([(x - 3, base - 2), (x + 3, base - 2), (x + 2, base - 5), (x - 2, base - 5)], body)
    for sy in range(base - 8, base - 3):
        c.set(x - 1, sy, dark)
        c.set(x + 1, sy, dark)
    # lion head — squared muzzle and mane
    c.fill_rect(x - 2, base - 13, x + 2, base - 9, body)
    c.set(x - 2, base - 12, dark)
    c.set(x + 2, base - 12, dark)
    c.set(x - 3, base - 11, dark)
    c.fill_rect(x - 1, base - 11, x + 2, base - 10, dark)  # muzzle
    # water spout — arcing jet from the mouth
    c.line(x + 2, base - 10, x + 6, base - 9, water)
    c.line(x + 6, base - 9, x + 7, base - 6, water)
    c.set(x + 7, base - 4, water)
    c.set(x + 5, base - 4, water)


def draw_sultan_mosque(c, x, base):
    """Sultan Mosque: the golden onion dome over the ochre prayer hall,
    minaret pairs at the corners — Kampong Glam's crown."""
    wall = rgb(216, 190, 140)
    dark = rgb(178, 152, 106)
    gold = rgb(212, 172, 74)
    gd = rgb(172, 134, 50)
    # prayer hall
    c.fill_rect(x - 10, base - 8, x + 10, base, wall)
    # arched windows row
    for wx in (x - 6, x - 2, x + 2, x + 6):
        c.line(wx, base - 2, wx, base - 5, INK)
        c.set(wx, base - 6, INK)
    # parapet band
    c.line(x - 10, base - 8, x + 10, base - 8, dark)
    # the great golden onion
    c.fill_rect(x - 4, base - 10, x + 4, base - 8, dark)
    c.fill_ellipse(x, base - 11, 5, 4, gold)
    c.fill_poly([(x - 2, base - 15), (x, base - 18), (x + 2, base - 15)], gold)
    c.line(x, base - 18, x, base - 20, gd)
    c.set(x, base - 21, GOLD)
    # small flanking domes
    for dx in (x - 7, x + 7):
        c.fill_ellipse(dx, base - 9, 2, 2, gold)
    # corner minarets
    for tx in (x - 12, x + 12):
        c.line(tx, base, tx, base - 14, wall)
        c.line(tx - 1, base - 9, tx + 1, base - 9, dark)
        c.fill_poly([(tx - 1, base - 14), (tx, base - 17), (tx + 1, base - 14)], gold)


def draw_thian_hock_keng(c, x, base):
    """Thian Hock Keng: Hokkien temple — swallow-tail ridge with dragon
    ornaments, heavily decorated curved tile roofs, red columns, granite
    entrance steps."""
    tile = rgb(96, 110, 96)
    dark = rgb(70, 84, 72)
    red = rgb(160, 58, 42)
    gold = rgb(210, 168, 70)
    wall = rgb(196, 170, 130)
    # main hall — red colonnade
    c.fill_rect(x - 10, base - 6, x + 10, base, red)
    for wx in range(x - 8, x + 9, 3):
        c.line(wx, base - 5, wx, base - 1, rgb(110, 40, 30))
    # entrance portico steps
    c.fill_rect(x - 3, base, x + 3, base + 1, wall)
    # sweeping main roof — deep curved profile
    c.fill_poly([(x - 12, base - 6), (x - 5, base - 12), (x + 5, base - 12), (x + 12, base - 6)], tile)
    # ridge with raised swallow-tail ends
    c.line(x - 5, base - 12, x + 5, base - 12, dark)
    c.line(x - 5, base - 12, x - 7, base - 15, gold)
    c.line(x + 5, base - 12, x + 7, base - 15, gold)
    # dragon ornaments on the ridge
    c.set(x - 2, base - 13, gold)
    c.set(x + 2, base - 13, gold)
    c.set(x, base - 13, red)
    # upturned eave corners
    c.line(x - 12, base - 6, x - 13, base - 8, tile)
    c.line(x + 12, base - 6, x + 13, base - 8, tile)


def draw_singapore_national_stadium(c, x, base):
    """Singapore National Stadium: the great dome bowl — the world's largest
    free-spanning retractable dome shell, curved lattice ribs over the
    bowl rim."""
    white = rgb(224, 226, 228)
    dark = rgb(180, 184, 190)
    steel = rgb(150, 154, 160)
    # low bowl
    c.fill_rect(x - 13, base - 4, x + 13, base, white)
    c.line(x - 13, base - 2, x + 13, base - 2, dark)
    # dome shell — shallow cap rising over the bowl
    c.fill_ellipse(x, base - 4, 13, 5, white)
    c.fill_ellipse(x, base - 4, 11, 4, rgb(70, 74, 82))
    # lattice ribs arching over the dome
    for rx in (-9, -5, 0, 5, 9):
        peak = base - 9 - (2 if rx == 0 else 0)
        c.line(x + rx, base - 4, x + rx // 2, peak, steel)
    c.line(x - 13, base - 4, x + 13, base - 4, dark)


# ---- China / Shanghai (East Asia) ------------------------------------------


def draw_oriental_pearl(c, x, base):
    """Oriental Pearl Tower: the twin magenta spheres threaded on a concrete
    needle — big lower sphere on slanted tripod legs, smaller upper sphere,
    antenna spike."""
    magenta = rgb(196, 112, 150)
    dark = rgb(158, 84, 116)
    concrete = rgb(196, 192, 186)
    height = 44
    top = base - height
    # three slanted tripod legs
    c.line(x - 6, base, x - 1, base - 10, concrete)
    c.line(x + 6, base, x + 1, base - 10, concrete)
    c.line(x, base, x, base - 10, concrete)
    # lower big sphere — the pearl
    c.fill_circle(x, base - 13, 5, magenta)
    c.line(x - 3, base - 16, x + 3, base - 16, dark)
    c.line(x - 4, base - 13, x + 4, base - 13, dark)
    # slim shaft
    c.fill_rect(x - 1, base - 27, x + 1, base - 18, concrete)
    # upper small sphere
    c.fill_circle(x, base - 30, 3, magenta)
    c.line(x - 2, base - 30, x + 2, base - 30, dark)
    # capsule + antenna
    c.fill_rect(x - 1, base - 36, x + 1, base - 33, concrete)
    c.line(x, base - 36, x, top, dark)
    c.set(x, top - 1, rgb(226, 96, 96))


def draw_shanghai_tower(c, x, base):
    """Shanghai Tower: the twisting glass dragon — tapering megatall whose
    silhouette spirals as it rises, rounded asymmetric shoulders."""
    glass = rgb(148, 182, 204)
    dark = rgb(108, 142, 164)
    light = rgb(196, 218, 230)
    height = 48
    top = base - height
    # twisting taper — each floor slab rotated slightly, rendered as a
    # shifting asymmetric bulge
    for i in range(height - 4):
        y = base - i
        half = max(3, 7 - i // 7)
        lean = (i // 6) % 2 if i < height // 2 else -((i // 6) % 2)
        c.line(x - half + lean, y, x + half + lean, y, glass)
        c.set(x - half + lean, y, dark)
        c.set(x + half + lean, y, light)
    # spiral mullion banding
    for wy in range(base - 4, top + 6, -5):
        half = max(3, 7 - (base - wy) // 7)
        lean = ((base - wy) // 6) % 2 if (base - wy) < height // 2 else -(((base - wy) // 6) % 2)
        c.line(x - half + lean, wy, x + half + lean, wy, dark)
    # crown notch
    c.fill_rect(x - 2, top + 1, x + 1, top + 3, glass)
    c.line(x, top, x, top - 2, dark)


def draw_yu_garden(c, x, base):
    """Yu Garden pavilion: the Jiangnan scholar cluster — white plaster
    walls, deep grey tile roofs with dramatic swallow-tail corners swept
    high, a two-tier pavilion over water."""
    wall = rgb(232, 228, 218)
    tile = rgb(86, 90, 96)
    dark = rgb(64, 68, 74)
    red = rgb(148, 70, 50)
    # lower wing — white wall with dark lattice windows
    c.fill_rect(x - 12, base - 5, x - 2, base, wall)
    c.fill_rect(x - 9, base - 4, x - 5, base - 1, dark)
    # wing roof with swept corners
    c.fill_poly([(x - 13, base - 5), (x - 7, base - 9), (x - 1, base - 5)], tile)
    c.set(x - 14, base - 7, tile)
    c.set(x, base - 7, tile)
    # main two-tier pavilion
    c.fill_rect(x - 1, base - 6, x + 9, base, wall)
    for wx in (x + 2, x + 6):
        c.line(wx, base - 5, wx, base - 1, red)
    # lower eave swept wide
    c.fill_rect(x - 2, base - 8, x + 10, base - 6, tile)
    c.set(x - 3, base - 9, tile)
    c.set(x + 11, base - 9, tile)
    # upper chamber
    c.fill_rect(x + 1, base - 12, x + 7, base - 8, wall)
    c.line(x + 3, base - 11, x + 3, base - 9, dark)
    c.line(x + 5, base - 11, x + 5, base - 9, dark)
    # crown roof — high-swallowed corners, the signature flourish
    c.fill_poly([(x, base - 12), (x + 4, base - 16), (x + 8, base - 12)], tile)
    c.line(x - 1, base - 13, x - 2, base - 15, tile)
    c.line(x + 9, base - 13, x + 10, base - 15, tile)
    c.set(x + 4, base - 17, GOLD)


def draw_jingan_temple(c, x, base):
    """Jing'an Temple: the golden Tang-style halls — stacked hip roofs in
    gilt tile over dark timber, the tall central hall rising above the
    courtyard wings."""
    gold = rgb(214, 166, 62)
    dark = rgb(172, 128, 40)
    timber = rgb(110, 66, 44)
    red = rgb(150, 60, 42)
    # courtyard wings
    for wing in (x - 12, x + 6):
        c.fill_rect(wing, base - 5, wing + 6, base, timber)
        c.fill_poly([(wing - 1, base - 5), (wing + 3, base - 9), (wing + 7, base - 5)], gold)
    # central tall hall — three stacked roofs
    c.fill_rect(x - 5, base - 8, x + 5, base, red)
    for wx in range(x - 3, x + 4, 2):
        c.line(wx, base - 7, wx, base - 1, timber)
    # lowest eave
    c.fill_rect(x - 7, base - 10, x + 7, base - 8, gold)
    c.set(x - 8, base - 11, gold)
    c.set(x + 8, base - 11, gold)
    # middle chamber + eave
    c.fill_rect(x - 4, base - 13, x + 4, base - 10, timber)
    c.fill_rect(x - 6, base - 15, x + 6, base - 13, gold)
    c.set(x - 7, base - 16, gold)
    c.set(x + 7, base - 16, gold)
    # crown hall + hip roof
    c.fill_rect(x - 3, base - 18, x + 3, base - 15, red)
    c.fill_poly([(x - 5, base - 18), (x, base - 23), (x + 5, base - 18)], gold)
    c.line(x - 5, base - 18, x, base - 23, dark)
    c.line(x + 5, base - 18, x, base - 23, dark)
    c.set(x, base - 24, GOLD)


def draw_shanghai_stadium(c, x, base):
    """Shanghai Stadium: the saddle-roofed oval — white cantilevered ring
    roof slung from four tall masts, open bowl beneath."""
    white = rgb(228, 230, 232)
    dark = rgb(184, 188, 194)
    # bowl
    c.fill_rect(x - 13, base - 5, x + 13, base, white)
    c.line(x - 13, base - 3, x + 13, base - 3, dark)
    c.fill_rect(x - 11, base - 6, x + 11, base - 5, rgb(120, 126, 136))
    # saddle roof — dips at the sides, peaks over the stands
    for i in range(27):
        t = i / 26.0
        rx = x - 13 + i
        ry = int(round(base - 7 - 2 * ((2 * t - 1) ** 2)))
        c.set(rx, ry, white)
        c.set(rx, ry - 1, white)
    # four slim masts with cable stays
    for mx in (x - 11, x + 11):
        c.line(mx, base - 5, mx - (2 if mx < x else -2), base - 14, dark)
        c.line(mx - (2 if mx < x else -2), base - 14, mx - (5 if mx < x else -5), base - 8, dark)


# ---- China / Beijing (East Asia) -------------------------------------------


def draw_temple_of_heaven(c, x, base):
    """Temple of Heaven: the circular Hall of Prayer — three tiers of deep
    blue glazed umbrella roofs stacking to the gold finial, on the white
    marble terrace."""
    blue = rgb(64, 92, 158)
    dark = rgb(44, 66, 118)
    red = rgb(168, 64, 44)
    white = rgb(222, 218, 206)
    # triple marble terrace
    c.fill_rect(x - 12, base - 1, x + 12, base, white)
    c.fill_rect(x - 10, base - 3, x + 10, base - 1, white)
    c.fill_rect(x - 8, base - 4, x + 8, base - 3, white)
    # round hall — red columned drum, widest at the base eaves
    c.fill_rect(x - 6, base - 9, x + 6, base - 4, red)
    for wx in (x - 4, x - 1, x + 2):
        c.line(wx, base - 8, wx, base - 5, dark)
    # three umbrella roof tiers — blue cones stepping in and up
    c.fill_poly([(x - 10, base - 9), (x, base - 14), (x + 10, base - 9)], blue)
    c.line(x - 10, base - 9, x + 10, base - 9, dark)
    c.fill_poly([(x - 8, base - 13), (x, base - 18), (x + 8, base - 13)], blue)
    c.line(x - 8, base - 13, x + 8, base - 13, dark)
    c.fill_poly([(x - 5, base - 17), (x, base - 22), (x + 5, base - 17)], blue)
    c.line(x - 5, base - 17, x + 5, base - 17, dark)
    # gold finial
    c.line(x, base - 22, x, base - 25, GOLD)
    c.set(x, base - 26, GOLD)


def draw_forbidden_city_palace(c, x, base):
    """Hall of Supreme Harmony: the double-eaved vermilion hall — sweeping
    yellow glazed hip roofs with upturned eave corners, red colonnade,
    raised on the triple white marble balustrade."""
    yellow = rgb(216, 164, 64)
    dark = rgb(176, 128, 44)
    red = rgb(172, 62, 42)
    white = rgb(224, 220, 208)
    # marble terrace with balustrade lines
    c.fill_rect(x - 13, base - 1, x + 13, base, white)
    c.fill_rect(x - 11, base - 3, x + 11, base - 1, white)
    c.line(x - 11, base - 2, x + 11, base - 2, rgb(200, 196, 184))
    # red colonnade wall
    c.fill_rect(x - 9, base - 9, x + 9, base - 3, red)
    for wx in range(x - 7, x + 8, 3):
        c.line(wx, base - 8, wx, base - 4, rgb(120, 42, 30))
    # lower eave — wide, sweeping past the columns
    c.fill_rect(x - 12, base - 11, x + 12, base - 9, yellow)
    c.line(x - 13, base - 11, x - 11, base - 12, yellow)
    c.line(x + 13, base - 11, x + 11, base - 12, yellow)
    # upper hip roof with the main ridge
    c.fill_poly([(x - 10, base - 12), (x - 6, base - 17), (x + 6, base - 17), (x + 10, base - 12)], yellow)
    c.line(x - 6, base - 17, x + 6, base - 17, dark)
    # upturned eave corners — the swallow-tail lift
    c.set(x - 11, base - 13, yellow)
    c.set(x + 11, base - 13, yellow)
    c.set(x - 12, base - 14, yellow)
    c.set(x + 12, base - 14, yellow)
    # ridge ornaments
    c.set(x - 6, base - 18, dark)
    c.set(x + 6, base - 18, dark)


def draw_tiananmen_gate(c, x, base):
    """Tiananmen Gate: the rostrum of the Forbidden City — massive red
    bastion pierced by five arched gateways, the double-eaved yellow
    gatehouse above, central portrait panel."""
    red = rgb(158, 54, 40)
    dark = rgb(120, 40, 30)
    yellow = rgb(216, 164, 64)
    yd = rgb(176, 128, 44)
    # bastion wall with batter
    c.fill_poly([(x - 14, base), (x - 12, base - 10), (x + 12, base - 10), (x + 14, base)], red)
    # five arched gateways — center tallest
    for i, gx in enumerate((x - 8, x - 4, x, x + 4, x + 8)):
        h = 5 if gx == x else 3
        c.fill_rect(gx - 1, base - h, gx + 1, base, rgb(52, 40, 36))
    # parapet
    c.line(x - 12, base - 10, x + 12, base - 10, dark)
    # portrait panel
    c.fill_rect(x - 1, base - 9, x + 1, base - 7, rgb(230, 226, 216))
    # gatehouse — colonnade and double eaves
    c.fill_rect(x - 10, base - 15, x + 10, base - 11, red)
    for wx in range(x - 9, x + 10, 2):
        c.line(wx, base - 14, wx, base - 11, dark)
    c.fill_rect(x - 11, base - 17, x + 11, base - 15, yellow)
    c.fill_poly([(x - 9, base - 17), (x - 5, base - 21), (x + 5, base - 21), (x + 9, base - 17)], yellow)
    c.line(x - 5, base - 21, x + 5, base - 21, yd)
    c.set(x - 10, base - 18, yellow)
    c.set(x + 10, base - 18, yellow)


def draw_birds_nest(c, x, base):
    """Beijing National Stadium: the Bird's Nest — a bowl woven from random-
    looking crisscrossing steel twigs, the lattice IS the architecture."""
    steel = rgb(172, 174, 178)
    dark = rgb(120, 122, 128)
    # bowl silhouette first — low wide ellipse ring
    c.fill_ellipse(x, base - 4, 15, 4, rgb(96, 100, 106))
    c.fill_ellipse(x, base - 5, 12, 3, rgb(52, 56, 62))
    # the twig weave — crisscrossing diagonal strokes at varied angles
    import random as _r
    rng = _r.Random(61208427)  # fixed weave, deterministic
    for i in range(46):
        x0 = x - 15 + rng.randrange(30)
        y0 = base - 8 + rng.randrange(7)
        dx = rng.choice((-4, -3, 3, 4, 5, -5))
        dy = rng.choice((-2, -1, 1, 2))
        col = steel if i % 3 else dark
        c.line(x0, y0, x0 + dx, y0 + dy, col)
    # rim twigs cresting above the ellipse
    for i in range(14):
        x0 = x - 13 + rng.randrange(26)
        y0 = base - 8 - rng.randrange(3)
        c.line(x0, y0, x0 + rng.choice((-3, 3)), y0 - 1, steel)


def draw_cctv_headquarters(c, x, base):
    """CCTV Headquarters: the loop — two leaning towers joined top and
    bottom into a continuous overhanging Z-fold, the 'big pants' silhouette
    in gridded glass."""
    glass = rgb(150, 172, 188)
    dark = rgb(108, 130, 148)
    # leaning south tower — slopes inward as it rises
    for i in range(28):
        y = base - i
        sx = x - 10 + i // 5
        c.fill_rect(sx, y, sx + 5, y, glass if i % 4 else dark)
    # leaning north tower — mirror lean
    for i in range(24):
        y = base - i
        sx = x + 4 - i // 5
        c.fill_rect(sx, y, sx + 5, y, glass if i % 4 else dark)
    # the overhang — horizontal bridge wing joining the tops, cantilevered
    topy = base - 28
    c.fill_rect(x - 6, topy, x + 9, topy + 4, glass)
    c.line(x - 6, topy, x + 9, topy, dark)
    c.line(x - 6, topy + 4, x + 9, topy + 4, dark)
    # hanging return leg closing the loop
    c.fill_rect(x + 4, topy + 5, x + 9, base - 14, glass)
    # grid texture
    for wy in range(base - 2, topy - 1, -5):
        c.line(x - 9, wy, x + 9, wy, dark)


# ---- Canada / Toronto (Northern America) ----------------------------------


def draw_cn_tower(c, x, base):
    """CN Tower: tapering concrete shaft swelling into the multi-level
    observation pod — the SpaceNeedle-on-steroids profile with mast."""
    concrete = rgb(202, 198, 188)
    dark = rgb(156, 152, 142)
    height = 40
    top = base - height
    # tapering hex shaft — deliberately slim so the pod dominates
    for i in range(height - 9):
        y = base - i
        half = max(0, 2 - i // 14)
        c.line(x - half, y, x + half, y, concrete)
        c.set(x + half, y, dark)
    # main observation pod — wide multi-level bulge, the signature feature
    c.fill_rect(x - 8, top + 5, x + 8, top + 9, concrete)
    c.line(x - 8, top + 9, x + 8, top + 9, dark)
    c.line(x - 8, top + 5, x + 8, top + 5, dark)
    # glass band wrapping the pod
    c.fill_rect(x - 7, top + 6, x + 7, top + 7, GLASS_DARK)
    # skypod — smaller upper bulge
    c.fill_rect(x - 5, top + 1, x + 5, top + 3, concrete)
    c.line(x - 5, top + 3, x + 5, top + 3, dark)
    c.line(x - 4, top + 2, x + 4, top + 2, GLASS_DARK)
    # flared base — the concrete skirt at ground level
    c.fill_rect(x - 3, base - 1, x + 3, base, concrete)
    c.line(x + 3, base - 1, x + 3, base, dark)
    # mast
    c.line(x, top, x, top - 3, INK)


def draw_rogers_centre(c, x, base):
    """Rogers Centre (SkyDome): the great retractable-roof stadium — massive
    white dome shell with the curved roof track lines and dark mouth."""
    white = rgb(226, 228, 230)
    dark = rgb(182, 186, 192)
    width = 32
    x0 = x - width // 2
    # low bowl base
    c.fill_rect(x0 + 2, base - 2, x0 + width - 2, base, white)
    # sweeping dome shell — shallow arcs rising mid-span
    spans = [(3, 14), (5, 12), (7, 9), (8, 5)]
    for yd, half in spans:
        y = base - yd
        c.line(x - half, y, x + half, y, white)
        c.line(x + half - 2, y, x + half, y, dark)
    # retractable roof panel seams — curved track lines
    for dx in (-6, 0, 6):
        c.line(x + dx, base - 3, x + dx // 2, base - 8, dark)
    # hotel windows strip on the shell
    for wx in range(x - 9, x + 9, 4):
        c.set(wx, base - 3, GLASS_DARK)


def draw_casa_loma(c, x, base):
    """Casa Loma: Toronto's castle — crenellated stone mass with the tall
    Norman tower and the shorter Scottish tower, red roofs behind."""
    stone = rgb(188, 168, 140)
    dark = rgb(146, 126, 100)
    roof = rgb(148, 84, 58)
    width = 26
    x0 = x - width // 2
    # main crenellated range
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    for bx in range(x0 + 4, x0 + width - 3, 3):
        c.line(bx, base - 8, bx, base - 10, stone)
    # tall square norman tower at left
    c.fill_rect(x0, base - 18, x0 + 5, base, stone)
    c.line(x0 + 4, base - 18, x0 + 4, base, dark)
    for bx in range(x0, x0 + 6, 2):
        c.line(bx, base - 18, bx, base - 20, stone)
    # slit windows up the tower
    for wy in range(base - 15, base - 2, 4):
        c.set(x0 + 2, wy, INK)
    # round scottish tower with conical red cap at right
    rx = x0 + width - 6
    c.fill_rect(rx, base - 14, rx + 5, base, stone)
    c.line(rx + 4, base - 14, rx + 4, base, dark)
    for i in range(4):
        span = 3 - i
        y = base - 15 - i
        c.line(rx + 2 - span, y, rx + 2 + span, y, roof)


def draw_toronto_city_hall(c, x, base):
    """Toronto City Hall: two curved towers embracing the clam-shell council
    chamber — the east tower taller, both arcs bowing inward."""
    concrete = rgb(196, 200, 204)
    dark = rgb(150, 156, 162)
    glass = rgb(70, 96, 118)
    # curved towers — bowing slightly inward as they rise
    for tx, height, lean in ((x - 8, 22, 1), (x + 8, 18, -1)):
        top = base - height
        for i in range(height):
            y = base - i
            curve = int(lean * i / 8)
            c.fill_rect(tx + curve - 2, y, tx + curve + 2, y, concrete)
            c.line(tx + curve + 2, y, tx + curve + 2, y, dark)
        # window bands
        for wy in range(top + 2, base, 4):
            c.line(
                tx - 1 + int(lean * (base - wy) / 8),
                wy,
                tx + 1 + int(lean * (base - wy) / 8),
                wy,
                glass,
            )
    # council chamber — the low domed clam between the towers
    c.fill_rect(x - 3, base - 5, x + 3, base, concrete)
    paint_dome(c, x, base - 5, 3, rgb(150, 120, 90), rgb(116, 90, 66))
    # shared podium
    c.fill_rect(x - 11, base - 2, x + 11, base, concrete)


def draw_royal_ontario_museum(c, x, base):
    """Royal Ontario Museum: the historic stone facade with the jagged
    crystalline shards of the Michael Lee-Chin Crystal bursting out."""
    stone = rgb(204, 190, 164)
    dark = rgb(158, 144, 120)
    crystal = rgb(206, 218, 226)
    cryst_dk = rgb(160, 176, 190)
    width = 22
    x0 = x - width // 2
    # historic block
    c.fill_rect(x0, base - 8, x0 + width - 8, base, stone)
    c.fill_rect(x0 + width - 11, base - 8, x0 + width - 8, base, dark)
    # arched windows + entry
    for ax in range(x0 + 2, x0 + width - 11, 5):
        c.fill_rect(ax, base - 5, ax + 2, base - 1, INK)
    # the crystal — jagged interlocking shards slashing out of the block
    for i in range(12):
        y = base - 1 - i
        sx = x + 2 + int(i * 0.8)
        c.line(sx - 4, y, sx + 2, y, crystal)
        if i % 2 == 0:
            c.line(sx + 2, y, sx + 3, y, cryst_dk)
    # shard fracture lines
    for i in range(3, 11, 3):
        y = base - 1 - i
        c.line(x + 1 + int(i * 0.8), y, x + 5 + int(i * 0.8), y, cryst_dk)
    # crystal tip facets
    c.line(x + 8, base - 11, x + 12, base - 13, crystal)
    c.line(x + 12, base - 13, x + 13, base - 11, cryst_dk)


# ---- Guatemala / Guatemala City (Central America) -------------------------


def draw_palacio_nacional_gt(c, x, base):
    """Palacio Nacional de la Cultura: the green-tinted concrete palace —
    long arcaded facade, corner pavilions, the central tower pediment."""
    green = rgb(140, 158, 138)
    dark = rgb(104, 122, 102)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, green)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # arcade rhythm — two tiers of arches
    for ax in range(x0 + 2, x0 + width - 3, 4):
        c.fill_rect(ax, base - 4, ax + 1, base, INK)
        c.set(ax, base - 6, dark)
    # corner pavilions stepping up
    for px in (x0, x0 + width - 3):
        c.fill_rect(px, base - 9, px + 3, base - 7, green)
        c.line(px + 2, base - 9, px + 2, base - 7, dark)
    # central pediment tower
    c.fill_rect(x - 3, base - 11, x + 3, base - 7, green)
    for i in range(3):
        span = 3 - i
        y = base - 12 - i
        c.line(x - span, y, x + span, y, dark)


def draw_catedral_guatemala(c, x, base):
    """Catedral Metropolitana de Guatemala: massive earthquake-proof baroque —
    heavy twin towers, deep niches, blue-domed rear cupolas."""
    stone = rgb(210, 196, 168)
    dark = rgb(164, 150, 124)
    width = 22
    x0 = x - width // 2
    # nave mass
    c.fill_rect(x0 + 4, base - 9, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 9, x0 + width - 4, base, dark)
    # deep central niche + pediment
    c.fill_rect(x - 2, base - 7, x + 2, base, dark)
    c.fill_rect(x - 1, base - 6, x + 1, base, INK)
    for i in range(3):
        span = 4 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, stone)
    # heavy twin towers — squat, thick, quake-resistant
    for tx in (x0, x0 + width - 6):
        c.fill_rect(tx, base - 15, tx + 6, base, stone)
        c.line(tx + 5, base - 15, tx + 5, base, dark)
        c.fill_rect(tx + 1, base - 13, tx + 4, base - 10, INK)
        # belfry cap with small cupola
        c.fill_rect(tx + 1, base - 17, tx + 4, base - 15, stone)
        paint_dome(c, tx + 2, base - 17, 2, rgb(96, 148, 190), rgb(66, 110, 152))


def draw_torre_reformador(c, x, base):
    """Torre del Reformador: Guatemala's little Eiffel — green steel lattice
    pylon with splayed legs, belted mid-deck and a beacon top."""
    steel = rgb(86, 132, 102)
    dark = rgb(58, 96, 72)
    height = 22
    top = base - height
    # splayed lattice legs converging
    for i in range(8):
        y = base - i
        spread = 6 - int(i * 0.7)
        c.set(x - spread, y, steel)
        c.set(x + spread, y, steel)
    # leg cross-bracing
    c.line(x - 5, base - 1, x + 5, base - 6, dark)
    c.line(x + 5, base - 1, x - 5, base - 6, dark)
    # mid belt deck
    c.fill_rect(x - 4, base - 9, x + 4, base - 8, steel)
    c.line(x - 4, base - 8, x + 4, base - 8, dark)
    # tapering lattice shaft
    for i in range(10, height - 3):
        y = base - i
        half = max(1, 3 - (i - 10) // 4)
        c.line(x - half, y, x + half, y, steel)
        if i % 2 == 0:
            c.line(x - half, y, x + half, y - 1, dark)
    # crown + beacon
    c.fill_rect(x - 2, base - height + 3, x + 2, base - height + 4, steel)
    c.line(x, top, x, top - 2, INK)
    c.set(x, top - 3, rgb(226, 96, 96))


def draw_mapa_en_relieve(c, x, base):
    """Mapa en Relieve: the giant relief map's viewing structure — tall open
    steel-frame pylons linked by a narrow viewing walkway."""
    steel = rgb(120, 128, 136)
    dark = rgb(88, 96, 104)
    width = 26
    x0 = x - width // 2
    # two open frame towers
    for tx in (x0 + 2, x0 + width - 5):
        c.fill_rect(tx, base - 14, tx + 1, base, steel)
        c.fill_rect(tx + 2, base - 14, tx + 3, base, steel)
        # zigzag cross ties
        for wy in range(base - 12, base, 4):
            c.line(tx, wy, tx + 3, wy + 2, dark)
            c.line(tx + 3, wy, tx, wy + 2, dark)
    # viewing walkway linking the towers
    c.fill_rect(x0, base - 8, x0 + width, base - 7, steel)
    c.line(x0, base - 8, x0 + width, base - 8, dark)
    # railing
    for rx in range(x0, x0 + width + 1, 3):
        c.set(rx, base - 9, dark)


def draw_teatro_nacional_gt(c, x, base):
    """Teatro Nacional Miguel Ángel Asturias: the blue concrete fortress of
    culture — angular modernist mass with the folded prow roofline."""
    blue = rgb(96, 128, 164)
    dark = rgb(68, 96, 130)
    width = 24
    x0 = x - width // 2
    # angular mass — stepped prow form rising to the right
    c.fill_rect(x0, base - 5, x0 + width, base, blue)
    c.fill_rect(x0 + 6, base - 9, x0 + width - 2, base - 5, blue)
    c.fill_rect(x0 + width - 6, base - 9, x0 + width - 2, base - 5, dark)
    # folded prow crown — the slanted cut
    c.line(x0 + 4, base - 9, x0 + 14, base - 12, blue)
    c.line(x0 + 14, base - 12, x0 + width - 2, base - 9, blue)
    c.line(x0 + 14, base - 12, x0 + width - 2, base - 9, dark)
    # slit windows in vertical rhythm
    for wx in range(x0 + 2, x0 + width - 4, 5):
        c.line(wx, base - 4, wx, base - 1, INK)
    # entry recess
    c.fill_rect(x - 2, base - 3, x + 2, base, INK)


# ---- Belize / Belmopan (Central America) ----------------------------------


def draw_belize_assembly(c, x, base):
    """National Assembly of Belize: the Maya-inspired concrete complex —
    broad stepped pyramid mass flanked by low office wings."""
    concrete = rgb(208, 198, 178)
    dark = rgb(162, 152, 134)
    width = 28
    x0 = x - width // 2
    # low flanking wings
    c.fill_rect(x0, base - 4, x0 + 9, base, concrete)
    c.fill_rect(x0 + width - 9, base - 4, x0 + width, base, concrete)
    c.fill_rect(x0 + width - 4, base - 4, x0 + width, base, dark)
    # central stepped pyramid mass — the maya echo
    tiers = [(0, 8), (4, 6), (7, 4), (9, 3)]
    for yd, half in tiers:
        y = base - yd
        c.line(x - half, y, x + half, y, concrete)
        c.line(x + half - 1, y, x + half, y, dark)
    # recessed vertical slit in the pyramid face
    c.line(x, base - 2, x, base - 8, INK)
    # wing window rhythm
    for wx in range(x0 + 2, x0 + 8, 3):
        c.set(wx, base - 2, GLASS_DARK)
    for wx in range(x0 + width - 7, x0 + width - 2, 3):
        c.set(wx, base - 2, GLASS_DARK)


def draw_independence_plaza_bz(c, x, base):
    """Belmopan Independence Plaza: the open circular plaza pavilion — slim
    columns carrying a wide flat canopy ring over the monument."""
    concrete = rgb(216, 210, 196)
    dark = rgb(168, 162, 148)
    width = 18
    x0 = x - width // 2
    # central monument stele
    c.fill_rect(x - 1, base - 8, x + 1, base, concrete)
    c.line(x + 1, base - 8, x + 1, base, dark)
    c.set(x, base - 9, GOLD)
    # ring of slim columns
    for cxn in range(x0, x0 + width + 1, 4):
        c.line(cxn, base - 6, cxn, base, concrete)
    # wide flat canopy
    c.fill_rect(x0 - 1, base - 7, x0 + width + 1, base - 6, concrete)
    c.line(x0 - 1, base - 7, x0 + width + 1, base - 7, dark)


def draw_st_pauls_belmopan(c, x, base):
    """St Paul's Anglican Cathedral, Belmopan: simple white tropical gothic —
    steeply pitched roof, small bellcote with cross at the gable end."""
    white = rgb(240, 238, 232)
    dark = rgb(198, 196, 190)
    roof = rgb(150, 88, 58)
    width = 14
    x0 = x - width // 2
    # nave with steep pitch
    c.fill_rect(x0, base - 5, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 5, x0 + width, base, dark)
    for i in range(5):
        span = width // 2 - i
        y = base - 6 - i
        c.line(x - span, y, x + span, y, roof)
    # lancet windows
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.line(wx, base - 4, wx, base - 2, INK)
    # bellcote at the gable end
    c.fill_rect(x - 1, base - 12, x + 1, base - 10, white)
    c.fill_rect(x, base - 12, x, base - 11, INK)
    c.line(x, base - 13, x, base - 15, INK)
    c.line(x - 1, base - 14, x + 1, base - 14, INK)


def draw_civic_center_bz(c, x, base):
    """Belmopan Civic Center: wide-span white arena — shallow arched roof
    shell over the glassed drum, apron plaza in front."""
    white = rgb(234, 234, 228)
    dark = rgb(190, 190, 182)
    width = 24
    x0 = x - width // 2
    # drum base with glazing band
    c.fill_rect(x0 + 2, base - 3, x0 + width - 2, base, white)
    c.line(x0 + 3, base - 1, x0 + width - 3, base - 1, GLASS_DARK)
    # shallow arched roof shell
    spans = [(4, 11), (5, 9), (6, 6), (7, 3)]
    for yd, half in spans:
        y = base - yd
        c.line(x - half, y, x + half, y, white)
        c.line(x + half - 1, y, x + half, y, dark)
    # shell seam lines
    for dx in (-5, 0, 5):
        c.line(x + dx, base - 4, x + dx // 2, base - 7, dark)


def draw_guanacaste_park(c, x, base):
    """Guanacaste Park, Belmopan: the spreading guanacaste tree — broad
    layered canopy on the thick trunk, a green monument of shade."""
    trunk = rgb(122, 88, 58)
    leaf = rgb(66, 128, 74)
    leaf_dk = rgb(44, 96, 54)
    # thick trunk flaring at the base
    c.fill_rect(x - 1, base - 4, x + 1, base, trunk)
    c.line(x - 2, base - 1, x + 2, base, trunk)
    # broad layered canopy — the wide umbrella
    rows = [(5, 10), (7, 12), (9, 11), (11, 8), (12, 5)]
    for yd, half in rows:
        y = base - yd
        c.line(x - half, y, x + half, y, leaf)
        c.line(x - half, y, x - half + 3, y, leaf_dk)
        c.line(x + half - 2, y, x + half, y, leaf_dk)
    # canopy texture dabs
    for dx in (-7, -2, 4, 8):
        c.set(x + dx, base - 8, leaf_dk)
    c.set(x - 4, base - 6, leaf_dk)
    c.set(x + 3, base - 10, leaf_dk)


# ---- El Salvador / San Salvador (Central America) -------------------------


def draw_divino_salvador(c, x, base):
    """Monumento al Divino Salvador del Mundo: Christ standing atop the globe
    on the tall tapering pedestal — El Salvador's national emblem."""
    concrete = rgb(214, 208, 196)
    dark = rgb(168, 162, 150)
    # tall four-sided tapering pedestal
    height = 16
    for i in range(height):
        y = base - i
        half = max(1, 3 - i // 5)
        c.line(x - half, y, x + half, y, concrete)
        c.set(x + half, y, dark)
    # cap platform
    c.fill_rect(x - 3, base - height - 1, x + 3, base - height, concrete)
    # the globe — small sphere on the platform
    paint_dome(c, x, base - height - 1, 3, rgb(96, 140, 178), rgb(66, 104, 140))
    # christ figure — white robed, arms outstretched
    sy = base - height - 5
    c.line(x, sy, x, sy - 4, WHITE)
    c.line(x - 2, sy - 3, x + 2, sy - 3, WHITE)
    c.set(x, sy - 5, WHITE)
    # pedestal niche shadow
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, dark)


def draw_catedral_san_salvador(c, x, base):
    """Catedral Metropolitana de San Salvador: the colorful festooned facade —
    pale yellow with white trim, twin towers and the tiled central dome."""
    yellow = rgb(226, 204, 152)
    dark = rgb(182, 160, 110)
    white = rgb(244, 242, 236)
    width = 24
    x0 = x - width // 2
    # facade mass
    c.fill_rect(x0 + 3, base - 9, x0 + width - 3, base, yellow)
    c.fill_rect(x0 + width - 6, base - 9, x0 + width - 3, base, dark)
    # white-trimmed arched portal rows
    for ax in range(x0 + 5, x0 + width - 6, 5):
        c.fill_rect(ax, base - 5, ax + 2, base, INK)
        c.set(ax, base - 5, white)
        c.set(ax + 2, base - 5, white)
    # central pediment + tiled dome behind
    for i in range(3):
        span = 4 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)
    paint_dome(c, x, base - 12, 3, rgb(104, 158, 192), rgb(72, 120, 156))
    c.line(x, base - 15, x, base - 16, GOLD)
    # twin towers with cupolas
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 14, tx + 5, base, yellow)
        c.line(tx + 4, base - 14, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 12, tx + 3, base - 9, INK)
        paint_dome(c, tx + 2, base - 14, 2, white, dark)


def draw_palacio_nacional_sv(c, x, base):
    """Palacio Nacional de El Salvador: neoclassical white marble — long
    columned facade with the grand central portico and pediment."""
    white = rgb(238, 236, 228)
    dark = rgb(196, 194, 186)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # column rhythm — tall white columns with dark gaps
    for cxn in range(x0 + 2, x0 + width - 2, 3):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # central portico stepping forward with pediment
    c.fill_rect(x - 5, base - 9, x + 5, base - 7, white)
    for i in range(3):
        span = 5 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)
    c.line(x - 5, base - 9, x + 5, base - 9, dark)
    # low dome behind
    paint_dome(c, x, base - 12, 2, rgb(168, 176, 182), CONCRETE_DARK)


def draw_teatro_nacional_sv(c, x, base):
    """Teatro Nacional de San Salvador: grey neoclassical temple of art —
    six-column ionic portico, arched side wings, sculpted attic."""
    grey = rgb(196, 192, 184)
    dark = rgb(152, 148, 140)
    width = 22
    x0 = x - width // 2
    # wings
    c.fill_rect(x0, base - 5, x0 + 6, base, grey)
    c.fill_rect(x0 + width - 6, base - 5, x0 + width, base, grey)
    c.fill_rect(x0 + width - 2, base - 5, x0 + width, base, dark)
    # wing arches
    for ax in (x0 + 2, x0 + width - 4):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
    # grand portico — tall columns
    c.fill_rect(x - 6, base - 8, x + 6, base, grey)
    for cxn in range(x - 4, x + 5, 2):
        c.line(cxn, base - 6, cxn, base - 1, dark)
    # entablature + triangular pediment
    c.line(x - 6, base - 8, x + 6, base - 8, dark)
    for i in range(4):
        span = 6 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, grey)
    # sculpted attic figures hint
    c.set(x - 2, base - 10, dark)
    c.set(x + 2, base - 10, dark)


def draw_iglesia_rosario(c, x, base):
    """Iglesia El Rosario: the brutalist concrete rainbow — windowless arched
    hangar of raw concrete with the hidden spectrum hinted at the slit."""
    concrete = rgb(148, 140, 130)
    dark = rgb(110, 102, 94)
    width = 20
    x0 = x - width // 2
    # parabolic arched shell — the windowless hangar profile
    spans = [(2, 10), (4, 9), (6, 8), (8, 6), (9, 4), (10, 2)]
    for yd, half in spans:
        y = base - yd
        c.line(x - half, y, x + half, y, concrete)
        c.line(x + half - 2, y, x + half, y, dark)
    # rough concrete texture — weathered patches
    for px in range(x0 + 2, x0 + width - 2, 5):
        c.set(px, base - 3, dark)
        c.set(px + 2, base - 6, dark)
    # rainbow slit at the base — the hidden colored glass escaping
    c.line(x0 + 1, base, x0 + width - 1, base, INK)
    c.set(x - 6, base, rgb(200, 60, 50))
    c.set(x - 3, base, rgb(220, 160, 50))
    c.set(x, base, rgb(70, 150, 90))
    c.set(x + 3, base, rgb(70, 120, 190))
    c.set(x + 6, base, rgb(150, 80, 170))
    # small cross at the crown
    c.line(x, base - 11, x, base - 13, INK)
    c.line(x - 1, base - 12, x + 1, base - 12, INK)


# ---- Honduras / Tegucigalpa (Central America) -----------------------------


def draw_basilica_suyapa(c, x, base):
    """Basílica de Suyapa: Honduras' pilgrimage basilica — red-roofed white
    nave with the pair of ornate towers framing the tiny dark virgin's shrine."""
    white = rgb(240, 238, 232)
    dark = rgb(198, 196, 190)
    red = rgb(172, 72, 52)
    width = 22
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, white)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    # red gable roof
    for i in range(4):
        span = 6 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, red)
    # ornate twin towers — white with red caps
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 15, tx + 5, base, white)
        c.line(tx + 4, base - 15, tx + 4, base, dark)
        # arched belfry openings
        c.fill_rect(tx + 1, base - 13, tx + 3, base - 10, INK)
        c.line(tx + 2, base - 13, tx + 2, base - 10, white)
        # red pyramid cap
        for i in range(4):
            span = max(0, 2 - i)
            y = base - 16 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, red)
        c.line(tx + 2, base - 20, tx + 2, base - 21, GOLD)
    # the tiny shrine niche — home of the virgin
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x, base - 4, GOLD)


def draw_catedral_tegucigalpa(c, x, base):
    """Catedral de San Miguel Arcángel: ochre colonial baroque — heavy ornate
    facade with the single tall tower and gilded retablo hint."""
    ochre = rgb(216, 186, 134)
    dark = rgb(170, 140, 94)
    width = 20
    x0 = x - width // 2
    # facade mass — heavy colonial proportions
    c.fill_rect(x0 + 3, base - 10, x0 + width, base, ochre)
    c.fill_rect(x0 + width - 3, base - 10, x0 + width, base, dark)
    # ornate portal tiers — stacked columns + scrolls hint
    c.fill_rect(x - 2, base - 8, x + 2, base, dark)
    c.fill_rect(x - 1, base - 7, x + 1, base, INK)
    c.line(x - 3, base - 5, x + 3, base - 5, dark)
    # gable with scrolls
    for i in range(3):
        span = 4 - i
        y = base - 11 - i
        c.line(x - span, y, x + span, y, ochre)
    c.set(x - 4, base - 11, dark)
    c.set(x + 4, base - 11, dark)
    # single tall bell tower at the left corner
    tx = x0
    c.fill_rect(tx, base - 17, tx + 4, base, ochre)
    c.line(tx + 3, base - 17, tx + 3, base, dark)
    c.fill_rect(tx + 1, base - 15, tx + 2, base - 11, INK)
    # white cap + cross
    c.fill_rect(tx, base - 19, tx + 4, base - 17, rgb(240, 236, 226))
    c.line(tx + 2, base - 20, tx + 2, base - 22, GOLD)


def draw_palacio_legislativo_hn(c, x, base):
    """Palacio Legislativo de Honduras: modernist concrete civic block —
    horizontal louvred bands, raised pilotis, the curved chamber shell."""
    concrete = rgb(198, 194, 184)
    dark = rgb(152, 148, 138)
    width = 24
    x0 = x - width // 2
    # main louvred slab raised on pilotis
    c.fill_rect(x0 + 2, base - 9, x0 + width - 2, base - 2, concrete)
    c.fill_rect(x0 + width - 5, base - 9, x0 + width - 2, base - 2, dark)
    # horizontal louvre bands
    for wy in range(base - 8, base - 3, 2):
        c.line(x0 + 3, wy, x0 + width - 3, wy, dark)
    # pilotis — the raised ground floor
    for px in range(x0 + 3, x0 + width - 3, 4):
        c.line(px, base - 2, px, base, concrete)
    # curved assembly chamber shell at one end
    paint_dome(c, x0 + width - 6, base - 9, 3, concrete, dark)


def draw_cristo_picacho(c, x, base):
    """Cristo de El Picacho: the white Christ statue on its hilltop pedestal
    overlooking Tegucigalpa — outstretched arms in the corcovado manner."""
    white = rgb(238, 238, 234)
    dark = rgb(198, 198, 192)
    stone = rgb(170, 158, 140)
    # squared stone pedestal with arch niches
    c.fill_rect(x - 3, base - 5, x + 3, base, stone)
    c.line(x + 3, base - 5, x + 3, base, rgb(132, 120, 104))
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, INK)
    c.line(x - 3, base - 5, x + 3, base - 5, dark)
    # white christ — vertical body, horizontal outstretched arms
    c.fill_rect(x - 1, base - 10, x + 1, base - 5, white)
    c.line(x + 1, base - 10, x + 1, base - 5, dark)
    c.line(x - 4, base - 9, x + 4, base - 9, white)
    c.line(x - 4, base - 8, x - 3, base - 8, white)
    c.line(x + 3, base - 8, x + 4, base - 8, white)
    # head
    c.set(x, base - 11, white)


def draw_teatro_bonilla(c, x, base):
    """Teatro Nacional Manuel Bonilla: compact neoclassical playhouse —
    columned portico, arched entries, pale pink-and-white facade."""
    pink = rgb(226, 196, 186)
    dark = rgb(184, 154, 144)
    white = rgb(244, 240, 234)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, pink)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # triple arched entries
    for ax in range(x0 + 2, x0 + width - 3, 5):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax, base - 4, white)
        c.set(ax + 2, base - 4, white)
    # upper columned loggia
    for cxn in range(x0 + 2, x0 + width - 2, 4):
        c.line(cxn, base - 7, cxn, base - 5, white)
    # entablature + parapet statues hint
    c.line(x0, base - 8, x0 + width, base - 8, white)
    c.set(x - 3, base - 9, dark)
    c.set(x + 3, base - 9, dark)


# ---- Nicaragua / Managua (Central America) --------------------------------


def draw_vieja_catedral_ni(c, x, base):
    """Antigua Catedral de Managua: the quake-hollowed shell — ornate twin-towered
    facade standing empty, dark gaping unglazed openings, no roof behind."""
    stone = rgb(214, 196, 162)
    dark = rgb(168, 150, 118)
    width = 22
    x0 = x - width // 2
    # facade wall only — visibly hollow
    c.fill_rect(x0 + 4, base - 10, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 10, x0 + width - 4, base, dark)
    # gaping dark unglazed arches — the ruin's hollow stare
    for ax in range(x0 + 6, x0 + width - 7, 5):
        c.fill_rect(ax, base - 6, ax + 2, base, INK)
        c.fill_rect(ax, base - 9, ax + 2, base - 7, INK)
    # jagged broken skyline behind the facade — collapsed roofline
    for bx in range(x0 + 5, x0 + width - 5, 3):
        c.set(bx, base - 11, stone)
    c.set(x - 2, base - 12, stone)
    c.set(x + 3, base - 11, stone)
    # twin towers — still standing, cupolas intact
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 16, tx + 5, base, stone)
        c.line(tx + 4, base - 16, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 14, tx + 3, base - 11, INK)
        paint_dome(c, tx + 2, base - 16, 2, rgb(150, 172, 188), CONCRETE_DARK)
        c.line(tx + 2, base - 18, tx + 2, base - 19, GOLD)


def draw_nueva_catedral_ni(c, x, base):
    """Catedral Metropolitana de Managua: brutalist concrete — the flat slab
    roof carrying a field of small dome cupolas like eggs in a carton."""
    concrete = rgb(196, 190, 178)
    dark = rgb(152, 146, 134)
    width = 24
    x0 = x - width // 2
    # great rectangular volume
    c.fill_rect(x0, base - 10, x0 + width, base, concrete)
    c.fill_rect(x0 + width - 4, base - 10, x0 + width, base, dark)
    # tall slit openings in the walls
    for wx in range(x0 + 2, x0 + width - 3, 4):
        c.line(wx, base - 8, wx, base - 3, INK)
    # the egg-carton roof — rows of small cupola domes
    for cxn in range(x0 + 2, x0 + width - 1, 4):
        paint_dome(c, cxn, base - 10, 2, rgb(172, 168, 158), dark)
    # second rank behind
    for cxn in range(x0 + 4, x0 + width - 2, 6):
        paint_dome(c, cxn, base - 12, 1, rgb(172, 168, 158), dark)
    # corner bell tower — plain modern slab
    bx = x0 - 2
    c.fill_rect(bx - 1, base - 16, bx + 1, base, concrete)
    c.fill_rect(bx - 1, base - 15, bx + 1, base - 12, INK)


def draw_palacio_cultura_ni(c, x, base):
    """Palacio de la Cultura, Managua: the surviving neoclassical palace —
    long white colonnaded facade with the central pediment, pre-quake soul."""
    white = rgb(240, 236, 226)
    dark = rgb(198, 194, 184)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # long colonnade
    for cxn in range(x0 + 2, x0 + width - 2, 3):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # central pediment
    c.fill_rect(x - 4, base - 9, x + 4, base - 7, white)
    for i in range(3):
        span = 4 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)
    # low tiled roof edge
    c.line(x0, base - 8, x0 + width, base - 8, rgb(172, 96, 62))


def draw_teatro_ruben_dario(c, x, base):
    """Teatro Nacional Rubén Darío: white modernist riverfront theatre —
    sweeping curved lobby glass, tall fly tower rising sheer behind."""
    white = rgb(236, 238, 240)
    dark = rgb(192, 194, 198)
    width = 24
    x0 = x - width // 2
    # curved glass lobby band
    c.fill_rect(x0, base - 4, x0 + width - 6, base, white)
    c.line(x0 + 1, base - 2, x0 + width - 7, base - 2, GLASS_DARK)
    # canopy swooping over the entry
    c.line(x0 - 1, base - 5, x0 + 10, base - 6, white)
    c.line(x0 - 1, base - 5, x0 - 1, base - 4, dark)
    # sheer fly tower — the tall blank stage house
    c.fill_rect(x0 + width - 8, base - 15, x0 + width, base, white)
    c.fill_rect(x0 + width - 2, base - 15, x0 + width, base, dark)
    c.line(x0 + width - 8, base - 15, x0 + width, base - 15, dark)
    # stair-stepped side mass
    c.fill_rect(x0 + width - 10, base - 9, x0 + width - 8, base - 4, white)


def draw_monumento_dario(c, x, base):
    """Monumento a Rubén Darío: the white marble poet — winged figure group
    on a tall fluted column drum over the cascade basin."""
    white = rgb(242, 240, 236)
    dark = rgb(202, 200, 194)
    # stepped cascade basin
    c.fill_rect(x - 6, base - 1, x + 6, base, rgb(150, 190, 214))
    c.fill_rect(x - 5, base - 2, x + 5, base - 1, white)
    # tall drum pedestal
    c.fill_rect(x - 2, base - 8, x + 2, base - 2, white)
    c.line(x + 2, base - 8, x + 2, base - 2, dark)
    # fluting
    c.line(x - 1, base - 7, x - 1, base - 3, dark)
    # cap
    c.fill_rect(x - 3, base - 9, x + 3, base - 8, white)
    # winged figure — spread wings in silhouette
    sy = base - 10
    c.line(x, sy, x, sy - 3, white)
    c.line(x - 1, sy - 2, x - 3, sy - 4, white)
    c.line(x + 1, sy - 2, x + 3, sy - 4, white)
    c.set(x - 3, sy - 5, white)
    c.set(x + 3, sy - 5, white)


# ---- Costa Rica / San José (Central America) ------------------------------


def draw_teatro_nacional_cr(c, x, base):
    """Teatro Nacional de Costa Rica: sandstone belle-époque jewel — arched
    loggia facade, twin allegorical statue niches, mansard crest."""
    stone = rgb(214, 192, 156)
    dark = rgb(168, 146, 112)
    width = 22
    x0 = x - width // 2
    c.fill_rect(x0, base - 9, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # arched loggia — three tall entry arches
    for ax in range(x0 + 2, x0 + width - 4, 5):
        c.fill_rect(ax, base - 5, ax + 2, base, INK)
        c.set(ax + 1, base - 5, stone)
    # upper statue niches
    for nx in (x0 + 3, x0 + width - 5):
        c.fill_rect(nx, base - 8, nx + 1, base - 6, INK)
        c.set(nx, base - 7, dark)
    # mansard crest with finials
    c.line(x0, base - 9, x0 + width, base - 9, rgb(240, 234, 220))
    for i in range(2):
        span = width // 2 - 1 - i * 2
        y = base - 10 - i
        c.line(x - span, y, x + span, y, rgb(120, 96, 70))
    for fx in range(x0 + 2, x0 + width, 6):
        c.set(fx, base - 10, dark)


def draw_catedral_san_jose_cr(c, x, base):
    """Catedral Metropolitana de San José: gothic-baroque hybrid — tall twin
    towers with open belfries, crenellated nave parapet, blue domes behind."""
    stone = rgb(224, 212, 190)
    dark = rgb(178, 166, 144)
    width = 22
    x0 = x - width // 2
    # nave with crenellated parapet
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    for bx in range(x0 + 4, x0 + width - 3, 3):
        c.line(bx, base - 8, bx, base - 10, stone)
    # central pediment + blue dome behind
    paint_dome(c, x, base - 10, 3, rgb(110, 158, 196), rgb(78, 120, 158))
    c.line(x, base - 13, x, base - 14, GOLD)
    # tall twin towers with open belfry arches
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 16, tx + 5, base, stone)
        c.line(tx + 4, base - 16, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 14, tx + 3, base - 11, INK)
        c.line(tx + 2, base - 14, tx + 2, base - 11, stone)
        # small cap dome
        paint_dome(c, tx + 2, base - 16, 2, stone, dark)
        c.line(tx + 2, base - 18, tx + 2, base - 19, INK)


def draw_museo_nacional_cr(c, x, base):
    """Museo Nacional de Costa Rica: the Bellavista fortress — ochre crenellated
    barracks walls with corner bastions and the central entry arch."""
    ochre = rgb(206, 166, 106)
    dark = rgb(162, 124, 72)
    width = 26
    x0 = x - width // 2
    # fortress walls
    c.fill_rect(x0, base - 6, x0 + width, base, ochre)
    c.fill_rect(x0 + width - 3, base - 6, x0 + width, base, dark)
    # crenellations
    for bx in range(x0, x0 + width + 1, 3):
        c.line(bx, base - 6, bx, base - 8, ochre)
    # corner bastions — squat towers slightly higher
    for tx in (x0, x0 + width - 4):
        c.fill_rect(tx, base - 9, tx + 4, base, ochre)
        c.line(tx + 3, base - 9, tx + 3, base, dark)
        c.line(tx, base - 9, tx + 4, base - 9, dark)
    # rifle slits
    for sx in range(x0 + 2, x0 + width - 2, 5):
        c.set(sx, base - 4, INK)
    # central entry arch
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)


def draw_edificio_metalico(c, x, base):
    """Edificio Metálico: the prefabricated iron schoolhouse shipped from
    Belgium — corrugated metal facade, tall narrow windows, pedimented gable."""
    metal = rgb(196, 204, 208)
    dark = rgb(152, 162, 168)
    rust = rgb(180, 120, 80)
    width = 18
    x0 = x - width // 2
    # corrugated metal facade — fine horizontal sheet lines over pale iron
    c.fill_rect(x0, base - 8, x0 + width, base, metal)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    for wy in range(base - 7, base, 2):
        c.line(x0, wy, x0 + width - 3, wy, dark)
    # tall narrow windows breaking the corrugation
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 2, rgb(58, 74, 92))
    # pedimented gable
    for i in range(3):
        span = width // 2 - i * 2
        y = base - 9 - i
        c.line(x - span, y, x + span, y, metal)
    # rusted ridge crest — the iron betraying its age
    c.line(x0, base - 9, x0 + width, base - 9, rust)


def draw_estadio_nacional_cr(c, x, base):
    """Estadio Nacional de Costa Rica: the contemporary lattice bowl — white
    exoskeleton of diagonal braces wrapping the dark oval ring."""
    white = rgb(232, 234, 236)
    dark = rgb(120, 128, 136)
    glass = rgb(60, 84, 106)
    width = 30
    x0 = x - width // 2
    # oval bowl mass — dark band
    spans = [(0, 15), (2, 14), (4, 12), (5, 9)]
    for yd, half in spans:
        y = base - yd
        c.line(x - half, y, x + half, y, rgb(176, 180, 186))
        c.line(x + half - 2, y, x + half, y, dark)
    # dark window band
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, glass)
    # white exoskeleton lattice — diagonal braces crossing the skin
    for bx in range(x0, x0 + width, 4):
        c.line(bx, base - 1, bx + 4, base - 6, white)
        c.line(bx + 4, base - 1, bx, base - 6, white)
    # rim line
    c.line(x0, base - 5, x0 + width, base - 5, white)


# ---- Panama / Panama City (Central America) -------------------------------


def draw_biomuseo(c, x, base):
    """Biomuseo: Gehry's riot of folded canopies — overlapping angular roof
    panels in red, orange, green and blue tumbling over the low hall."""
    red = rgb(204, 68, 52)
    orange = rgb(226, 138, 56)
    green = rgb(96, 158, 84)
    blue = rgb(76, 138, 190)
    width = 26
    x0 = x - width // 2
    # low glass hall beneath
    c.fill_rect(x0 + 3, base - 2, x0 + width - 3, base, rgb(210, 214, 218))
    c.line(x0 + 4, base - 1, x0 + width - 4, base - 1, GLASS_DARK)
    # tumbling folded canopy panels — overlapping tilts in bright colors
    panels = [
        (x0 + 1, base - 3, 8, 4, red),
        (x0 + 6, base - 4, 9, 5, orange),
        (x0 + 12, base - 3, 8, 4, green),
        (x0 + 17, base - 5, 8, 5, blue),
        (x0 + 8, base - 6, 7, 4, red),
        (x0 + 14, base - 7, 6, 3, orange),
    ]
    for px, py, w, tilt, col in panels:
        for i in range(w):
            y = py - int(i * tilt / w)
            c.line(px + i, y, px + i, y + 1, col)


def draw_ff_tower(c, x, base):
    """F&F Tower: Panama's corkscrew — the glass tower twisting floor by
    floor, golden-green glazing spiralling to the crown."""
    glass = rgb(138, 172, 148)
    dark = rgb(100, 134, 112)
    light = rgb(186, 210, 192)
    height = 30
    top = base - height
    width = 9
    x0 = x - width // 2
    # body with rotating floor plates — corners drift side to side
    for i in range(height):
        y = base - i
        shift = (
            int(2.5 * ((i % 12) / 12) - 1)
            if (i // 6) % 2 == 0
            else -int(2.5 * ((i % 12) / 12) - 1)
        )
        c.fill_rect(x0 + shift, y, x0 + width + shift, y, glass)
        c.line(x0 + width + shift - 2, y, x0 + width + shift, y, dark)
    # spiral glazing highlight
    for i in range(4, height, 4):
        y = base - i
        c.set(x - 2 + (i // 4) % 4, y, light)
    # crown frame + antenna
    c.fill_rect(x - 2, top - 1, x + 2, top, dark)
    c.line(x, top - 1, x, top - 4, INK)


def draw_catedral_panama(c, x, base):
    """Catedral Basílica Santa María la Antigua: casco viejo cathedral —
    white plastered facade between twin stone towers with red tiled pyramid caps."""
    white = rgb(238, 234, 224)
    dark = rgb(196, 192, 182)
    stone = rgb(186, 172, 150)
    width = 20
    x0 = x - width // 2
    # white facade with central pediment
    c.fill_rect(x0 + 4, base - 9, x0 + width - 4, base, white)
    c.fill_rect(x0 + width - 7, base - 9, x0 + width - 4, base, dark)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    for i in range(3):
        span = 3 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)
    # twin stone towers — bare masonry with red tile pyramid caps
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 15, tx + 5, base, stone)
        c.line(tx + 4, base - 15, tx + 4, base, rgb(148, 134, 114))
        c.fill_rect(tx + 1, base - 13, tx + 3, base - 10, INK)
        for i in range(4):
            span = max(0, 2 - i)
            y = base - 16 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, rgb(172, 72, 52))
        c.line(tx + 2, base - 20, tx + 2, base - 21, GOLD)


def draw_panama_viejo(c, x, base):
    """Torre de Panamá Viejo: the ruined stone belltower of the first city —
    weathered grey masonry, empty arched belfry, grass-crowned broken parapet."""
    stone = rgb(172, 164, 150)
    dark = rgb(130, 122, 110)
    width = 7
    x0 = x - width // 2
    height = 20
    top = base - height
    # weathered shaft with corner stones
    c.fill_rect(x0, top, x0 + width, base, stone)
    c.fill_rect(x0 + width - 2, top, x0 + width, base, dark)
    # masonry banding — rough coursing
    for wy in range(top + 3, base, 4):
        c.line(x0, wy, x0 + width, wy, dark)
    # empty arched belfry — dark openings on two levels
    c.fill_rect(x0 + 2, top + 3, x0 + width - 3, top + 7, INK)
    c.line(x0 + width // 2, top + 3, x0 + width // 2, top + 7, stone)
    c.fill_rect(x0 + 2, top + 10, x0 + width - 3, top + 13, INK)
    # broken grass-crowned parapet — ruin tufts
    c.set(x0 + 1, top - 1, rgb(96, 140, 76))
    c.set(x0 + 4, top - 1, rgb(96, 140, 76))
    c.set(x0 + 2, top - 2, rgb(96, 140, 76))


def draw_canal_admin(c, x, base):
    """Panama Canal Administration Building: the white colonnaded hilltop
    landmark — long rotunda-fronted block with the red tiled dome."""
    white = rgb(240, 238, 232)
    dark = rgb(198, 196, 190)
    width = 26
    x0 = x - width // 2
    # long stepped wings climbing the hill
    c.fill_rect(x0, base - 4, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 4, x0 + width, base, dark)
    c.fill_rect(x0 + 3, base - 6, x0 + width - 3, base - 4, white)
    # columned frontispiece
    for cxn in range(x - 4, x + 5, 2):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # central block + red tiled dome — the landmark feature
    c.fill_rect(x - 4, base - 9, x + 4, base - 6, white)
    paint_dome(c, x, base - 9, 4, rgb(188, 96, 64), rgb(150, 70, 46))
    c.line(x, base - 13, x, base - 14, INK)
    # window rhythm
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.set(wx, base - 2, GLASS_DARK)


# ---------------------------------------------------------------------------
# Country landmark portraits: North America — the Caribbean.
# ---------------------------------------------------------------------------

# ---- Jamaica / Kingston ---------------------------------------------------


def draw_devon_house(c, x, base):
    """Devon House: the great jamaican great house — white two-storey colonial
    mansion, deep shuttered verandas on both levels, hipped roof."""
    white = rgb(240, 238, 232)
    dark = rgb(198, 196, 190)
    roof = rgb(138, 98, 66)
    green = rgb(86, 128, 84)
    width = 22
    x0 = x - width // 2
    # two-storey mass
    c.fill_rect(x0, base - 9, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # deep full-width verandas on both storeys — shadowed recess behind posts
    c.fill_rect(x0 + 1, base - 3, x0 + width - 1, base, dark)
    c.fill_rect(x0 + 1, base - 6, x0 + width - 1, base - 4, dark)
    # veranda posts in white — the colonnaded double gallery
    for vx in range(x0 + 1, x0 + width, 4):
        c.line(vx, base - 3, vx, base, white)
        c.line(vx, base - 6, vx, base - 4, white)
    # green louvred jalousies only in the upper wall — sparse accents
    for vx in range(x0 + 3, x0 + width - 1, 6):
        c.line(vx, base - 8, vx, base - 7, green)
    # hipped roof
    for i in range(4):
        span = width // 2 + 1 - i * 3
        y = base - 10 - i
        c.line(x - span, y, x + span, y, roof)
    # central gablet
    c.line(x - 1, base - 13, x + 1, base - 13, white)


def draw_holy_trinity_jm(c, x, base):
    """Holy Trinity Cathedral, Kingston: romanesque red-brick cathedral —
    twin towers with copper-green domes, round-arched entry trio."""
    brick = rgb(164, 92, 66)
    dark = rgb(126, 66, 46)
    width = 22
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, brick)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    # round arched entry trio
    for ax in range(x0 + 5, x0 + width - 6, 5):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax + 1, base - 4, brick)
    # rose window
    c.fill_circle(x, base - 7, 1, INK)
    # twin towers with green copper domes
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 14, tx + 5, base, brick)
        c.line(tx + 4, base - 14, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 12, tx + 3, base - 9, INK)
        paint_dome(c, tx + 2, base - 14, 2, rgb(102, 152, 128), rgb(72, 114, 96))
        c.line(tx + 2, base - 16, tx + 2, base - 17, GOLD)


def draw_ward_theatre(c, x, base):
    """Ward Theatre: Kingston's classical playhouse — pale blue-and-white
    facade with the columned portico and arched entrance loggia."""
    blue = rgb(168, 196, 216)
    white = rgb(244, 244, 240)
    dark = rgb(132, 158, 178)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, blue)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # columned portico centre
    for cxn in range(x - 4, x + 5, 2):
        c.line(cxn, base - 6, cxn, base - 1, white)
    # triple arches
    for ax in range(x0 + 2, x0 + width - 4, 6):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax + 1, base - 4, white)
    # entablature + pediment
    c.line(x0, base - 8, x0 + width, base - 8, white)
    for i in range(3):
        span = 5 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, white)


def draw_heroes_monument_jm(c, x, base):
    """National Heroes Park cenotaph: the pale stone mass — stacked horizontal
    slabs rising to the sculpted soldier figures, eternal flame bowl in front."""
    stone = rgb(210, 204, 190)
    dark = rgb(164, 158, 144)
    # stacked horizontal slabs — the monument's layered mass
    c.fill_rect(x - 6, base - 2, x + 6, base, stone)
    c.fill_rect(x - 5, base - 4, x + 5, base - 2, stone)
    c.fill_rect(x - 4, base - 6, x + 4, base - 4, stone)
    c.line(x - 6, base - 2, x + 6, base - 2, dark)
    c.line(x - 5, base - 4, x + 5, base - 4, dark)
    # figure silhouettes atop — two soldiers flanking the wreath
    c.line(x - 2, base - 6, x - 2, base - 9, stone)
    c.line(x + 2, base - 6, x + 2, base - 9, stone)
    c.set(x - 2, base - 10, stone)
    c.set(x + 2, base - 10, stone)
    c.line(x - 1, base - 7, x + 1, base - 7, dark)
    # eternal flame bowl in front
    c.fill_rect(x - 1, base, x + 1, base, dark)
    c.set(x, base - 1, rgb(240, 150, 50))


def draw_bob_marley_museum(c, x, base):
    """Bob Marley Museum: the timber colonial house on Hope Road — white
    gingerbread veranda, green shutters, painted with rasta color accents."""
    white = rgb(240, 238, 230)
    dark = rgb(196, 194, 186)
    green = rgb(86, 128, 84)
    roof = rgb(148, 90, 58)
    width = 18
    x0 = x - width // 2
    # timber house
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # green shuttered windows in pairs
    for wx in range(x0 + 2, x0 + width - 2, 5):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, green)
        c.fill_rect(wx, base - 3, wx + 1, base - 1, green)
    # gingerbread veranda trim
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    # pitched roof
    for i in range(4):
        span = width // 2 - i * 2
        y = base - 9 - i
        c.line(x - span, y, x + span, y, roof)
    # rasta accent — painted gate stripes at the entrance
    c.set(x - 1, base, rgb(210, 52, 44))
    c.set(x, base, rgb(240, 200, 60))
    c.set(x + 1, base, rgb(70, 150, 90))


# ---- Haiti / Port-au-Prince -----------------------------------------------


def draw_marche_en_fer(c, x, base):
    """Marché en Fer: the iron market — deep red prefabricated iron halls,
    arched bays repeating, central clock pediment between the two naves."""
    red = rgb(168, 68, 52)
    dark = rgb(128, 46, 36)
    width = 28
    x0 = x - width // 2
    # twin iron halls — long arched sheds
    c.fill_rect(x0, base - 7, x0 + width, base, red)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # repeating arched bays — the iron lattice work
    for ax in range(x0 + 1, x0 + width - 3, 4):
        c.fill_rect(ax, base - 5, ax + 2, base, INK)
        c.set(ax, base - 5, dark)
        c.set(ax + 2, base - 5, dark)
    # curved iron rooflines — two barrel vaults
    for cx0 in (x0 + 6, x0 + width - 15):
        for i, span in enumerate((5, 4, 2)):
            y = base - 8 - i
            c.line(cx0 + 1 - span + 5, y, cx0 + 5 + span, y, dark)
    # central clock pediment joining the halls
    c.fill_rect(x - 2, base - 10, x + 2, base - 7, red)
    c.fill_rect(x - 1, base - 9, x + 1, base - 8, WHITE)
    c.set(x, base - 9, INK)
    # green shutters accent at entries
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(96, 150, 90))


def draw_cathedrale_pap(c, x, base):
    """Cathédrale Notre-Dame de Port-au-Prince: the pink-and-white cathedral
    as she stood — twin square towers, rose window, central pediment."""
    pink = rgb(226, 190, 182)
    white = rgb(244, 240, 234)
    dark = rgb(184, 150, 142)
    width = 22
    x0 = x - width // 2
    # facade mass
    c.fill_rect(x0 + 4, base - 9, x0 + width - 4, base, pink)
    c.fill_rect(x0 + width - 7, base - 9, x0 + width - 4, base, dark)
    # rose window + white trim portal
    c.fill_circle(x, base - 11, 1, INK)
    c.set(x, base - 11, rgb(160, 110, 130))
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.line(x - 2, base - 4, x - 2, base, white)
    # central pediment
    for i in range(3):
        span = 4 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)
    # twin square towers with small spires
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 15, tx + 5, base, pink)
        c.line(tx + 4, base - 15, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 13, tx + 3, base - 10, INK)
        # slim pyramid spire
        for i in range(4):
            span = max(0, 1 - i // 2)
            y = base - 16 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, white)
        c.line(tx + 2, base - 20, tx + 2, base - 21, INK)


def draw_palais_national_ht(c, x, base):
    """Palais National: Haiti's white palace as it stood — long colonnaded
    facade with the pair of low domes and central portico."""
    white = rgb(244, 242, 238)
    dark = rgb(204, 202, 196)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # colonnade
    for cxn in range(x0 + 2, x0 + width - 2, 3):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # twin low domes — the palace's pair
    for dx in (-8, 8):
        c.fill_rect(x + dx - 2, base - 9, x + dx + 2, base - 7, white)
        paint_dome(c, x + dx, base - 9, 2, white, dark)
    # central portico + pediment
    c.fill_rect(x - 4, base - 9, x + 4, base - 7, white)
    for i in range(3):
        span = 4 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)
    c.line(x, base - 12, x, base - 13, INK)


def draw_mupanah(c, x, base):
    """MUPANAH (Musée du Panthéon National): the concrete pyramid-roofed
    pantheon — angular faceted concrete crown rising over the sunken hall."""
    concrete = rgb(188, 182, 172)
    dark = rgb(146, 140, 130)
    width = 18
    x0 = x - width // 2
    # sunken hall — low dark band
    c.fill_rect(x0, base - 2, x0 + width, base, rgb(160, 156, 148))
    c.line(x0 + 2, base - 1, x0 + width - 2, base - 1, INK)
    # faceted concrete pyramid crown — angular fan of peaks
    peaks = [(x - 6, 5), (x - 2, 9), (x + 2, 7), (x + 6, 4)]
    for px, h in peaks:
        for i in range(h):
            y = base - 3 - i
            span = max(1, 3 - i // 3)
            c.line(px - span, y, px + span, y, concrete)
            c.set(px + span, y, dark)
    # flag mast from the tallest peak
    c.line(x - 2, base - 12, x - 2, base - 15, INK)
    c.line(x - 2, base - 15, x, base - 14, rgb(60, 80, 160))


def draw_monument_vertieres(c, x, base):
    """Monument aux Vertières: the independence memorial — tall tapering
    obelisk with the dark bronze figure group at its foot."""
    stone = rgb(208, 202, 190)
    dark = rgb(162, 156, 144)
    bronze = rgb(96, 84, 70)
    # stepped base
    c.fill_rect(x - 5, base - 1, x + 5, base, dark)
    c.fill_rect(x - 4, base - 2, x + 4, base - 1, stone)
    # tapering obelisk shaft
    height = 14
    for i in range(height):
        y = base - 3 - i
        half = max(0, 2 - i // 6)
        c.line(x - half, y, x + half, y, stone)
        c.set(x + half, y, dark)
    # bronze figures at the foot — soldiers in silhouette
    c.line(x - 3, base - 2, x - 3, base - 5, bronze)
    c.set(x - 3, base - 6, bronze)
    c.line(x + 3, base - 2, x + 3, base - 4, bronze)
    c.set(x + 3, base - 5, bronze)


# ---- Dominican Republic / Santo Domingo -----------------------------------


def draw_alcazar_colon(c, x, base):
    """Alcázar de Colón: the viceregal palace — honey-stone gothic-isabelline
    facade, double loggia of arches stacked in two tiers."""
    stone = rgb(212, 184, 138)
    dark = rgb(166, 138, 96)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0, base - 9, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # double loggia — two tiers of arches, the signature face
    for ax in range(x0 + 2, x0 + width - 3, 4):
        # lower tier
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax + 1, base - 4, stone)
        # upper tier
        c.fill_rect(ax, base - 8, ax + 2, base - 6, INK)
        c.set(ax + 1, base - 8, stone)
    # crenellated parapet
    for bx in range(x0, x0 + width + 1, 3):
        c.line(bx, base - 9, bx, base - 11, stone)


def draw_catedral_primada(c, x, base):
    """Catedral Primada de América: the first cathedral — massive limestone
    gothic bulk, twin flat-topped towers, deeply recessed portal."""
    stone = rgb(216, 196, 158)
    dark = rgb(170, 150, 114)
    width = 22
    x0 = x - width // 2
    # massive nave block
    c.fill_rect(x0 + 4, base - 10, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 10, x0 + width - 4, base, dark)
    # deeply recessed gothic portal — nested arches
    c.fill_rect(x - 2, base - 6, x + 2, base, dark)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.line(x - 2, base - 6, x + 2, base - 6, stone)
    # lancet windows
    for wx in range(x0 + 6, x0 + width - 6, 6):
        c.line(wx, base - 8, wx, base - 5, INK)
    # twin flat-topped towers — plain massive belfries
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 16, tx + 5, base, stone)
        c.line(tx + 4, base - 16, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 14, tx + 3, base - 11, INK)
        # flat cap — no spires, fortress-plain
        c.line(tx - 1, base - 16, tx + 5, base - 16, dark)


def draw_faro_colon(c, x, base):
    """Faro a Colón: the colossal cross-shaped lighthouse — massive concrete
    cross-plan monument with the horizontal beam slit windows."""
    concrete = rgb(186, 178, 166)
    dark = rgb(142, 134, 122)
    width = 30
    x0 = x - width // 2
    # long horizontal arm — the crossbeam mass
    c.fill_rect(x0, base - 6, x0 + width, base, concrete)
    c.fill_rect(x0 + width - 3, base - 6, x0 + width, base, dark)
    # vertical arm stepping higher — the upright of the cross
    c.fill_rect(x - 5, base - 12, x + 5, base - 6, concrete)
    c.line(x + 5, base - 12, x + 5, base - 6, dark)
    # slit window rows along the horizontal beam
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.set(wx, base - 3, INK)
        c.set(wx, base - 5, INK)
    # slit windows up the vertical arm
    for wy in range(base - 11, base - 7, 2):
        c.set(x, wy, INK)
    # crenellated crown edges
    for bx in range(x0, x0 + width + 1, 4):
        c.line(bx, base - 6, bx, base - 8, concrete)


def draw_fortaleza_ozama(c, x, base):
    """Fortaleza Ozama: the oldest fort in the Americas — medieval stone
    keep, the Tower of Homage with its tiny turret crown, river walls."""
    stone = rgb(196, 178, 146)
    dark = rgb(152, 134, 104)
    width = 22
    x0 = x - width // 2
    # curtain walls
    c.fill_rect(x0 + 5, base - 5, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 5, x0 + width, base, dark)
    for bx in range(x0 + 5, x0 + width + 1, 3):
        c.line(bx, base - 5, bx, base - 7, stone)
    # tower of homage — tall medieval keep
    tx = x0
    c.fill_rect(tx, base - 15, tx + 6, base, stone)
    c.line(tx + 5, base - 15, tx + 5, base, dark)
    for bx in range(tx, tx + 7, 2):
        c.line(bx, base - 15, bx, base - 17, stone)
    # tiny turret crown — the watchtower cap
    c.fill_rect(tx + 2, base - 20, tx + 4, base - 17, stone)
    c.line(tx + 4, base - 20, tx + 4, base - 17, dark)
    c.line(tx + 3, base - 20, tx + 3, base - 21, INK)
    # slit windows up the keep
    for wy in range(base - 12, base - 2, 4):
        c.set(tx + 2, wy, INK)
        c.set(tx + 4, wy, INK)


def draw_panteon_nacional_do(c, x, base):
    """Panteón Nacional: the jesuit church turned national mausoleum —
    white-and-ochre baroque facade, curved gable scrolls, small dome."""
    white = rgb(238, 232, 220)
    ochre = rgb(206, 168, 116)
    dark = rgb(164, 130, 86)
    width = 18
    x0 = x - width // 2
    # baroque facade — white with ochre pilasters
    c.fill_rect(x0, base - 10, x0 + width, base, white)
    for px in range(x0 + 2, x0 + width, 5):
        c.line(px, base - 9, px, base, ochre)
    c.fill_rect(x0 + width - 2, base - 10, x0 + width, base, dark)
    # central portal + balcony
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.fill_rect(x - 1, base - 8, x + 1, base - 6, INK)
    c.line(x - 2, base - 5, x + 2, base - 5, ochre)
    # curved baroque gable with scrolls
    for i in range(4):
        span = max(1, 5 - i * 2)
        y = base - 11 - i
        c.line(x - span, y, x + span, y, white)
    c.set(x - 5, base - 11, ochre)
    c.set(x + 5, base - 11, ochre)
    # small dome behind
    paint_dome(c, x + 5, base - 10, 2, ochre, dark)
    c.line(x, base - 15, x, base - 16, GOLD)


# ---- Bahamas / Nassau -----------------------------------------------------


def draw_queens_staircase(c, x, base):
    """Queen's Staircase: the 66 steps carved through solid limestone —
    steep stone channel walls with the cascade stair descending between."""
    stone = rgb(214, 204, 184)
    dark = rgb(168, 158, 138)
    green = rgb(86, 132, 80)
    width = 16
    x0 = x - width // 2
    # sheer carved channel walls flanking the stair
    c.fill_rect(x0, base - 14, x0 + 3, base, stone)
    c.fill_rect(x0 + width - 3, base - 14, x0 + width, base, stone)
    c.line(x0 + 3, base - 14, x0 + 3, base, dark)
    c.line(x0 + width - 3, base - 14, x0 + width - 3, base, dark)
    # ferns and greenery spilling over the walls — the grotto feel
    for gx in range(x0, x0 + 3):
        c.set(gx, base - 15, green)
    for gx in range(x0 + width - 3, x0 + width):
        c.set(gx, base - 15, green)
    c.set(x0 + 3, base - 10, green)
    c.set(x0 + width - 4, base - 8, green)
    # the descending staircase — visible treads down the channel
    for i in range(6):
        y = base - i * 2
        c.fill_rect(x0 + 4, y, x0 + width - 4, y, stone)
        c.line(x0 + 4, y, x0 + width - 4, y, dark)


def draw_fort_fincastle(c, x, base):
    """Fort Fincastle: the paddle-wheeler-shaped fort — limestone walls cut
    like a ship's bow riding the hilltop, small guns on the deck."""
    stone = rgb(212, 202, 182)
    dark = rgb(166, 156, 136)
    width = 20
    x0 = x - width // 2
    # ship-shaped profile — prow cutting left
    c.fill_rect(x0 + 3, base - 6, x0 + width, base, stone)
    for i in range(4):
        c.line(x0 + 3 - i, base - 5 + i // 2, x0 + 3, base - 5 + i // 2, stone)
    c.fill_rect(x0 + width - 3, base - 6, x0 + width, base, dark)
    # deck line + parapet
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    for bx in range(x0 + 2, x0 + width, 4):
        c.line(bx, base - 6, bx, base - 8, stone)
    # cannon silhouettes on the deck
    for gx in range(x0 + 5, x0 + width - 3, 6):
        c.line(gx, base - 5, gx + 2, base - 6, INK)
    # small wooden water tank tower behind — the odd landmark partner
    tx = x0 + width - 6
    c.fill_rect(tx, base - 12, tx + 3, base - 8, rgb(150, 110, 72))
    c.line(tx + 1, base - 12, tx + 1, base - 13, INK)


def draw_parliament_nassau(c, x, base):
    """Parliament Square, Nassau: the pastel pink colonial government houses —
    white-columned porticos, green shutters, central pediment."""
    pink = rgb(232, 186, 178)
    white = rgb(246, 244, 238)
    dark = rgb(192, 150, 142)
    green = rgb(96, 140, 92)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, pink)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # green shuttered windows in rhythm
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 3, green)
        c.fill_rect(wx, base - 2, wx + 1, base, green)
    # central white portico + pediment
    c.fill_rect(x - 4, base - 8, x + 4, base, white)
    for cxn in range(x - 3, x + 4, 2):
        c.line(cxn, base - 6, cxn, base - 1, dark)
    for i in range(3):
        span = 4 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, white)


def draw_government_house_bs(c, x, base):
    """Government House, Nassau: the pink colonial governor's mansion —
    columned portico, shuttered sash windows, conch-pink under palms."""
    pink = rgb(236, 180, 170)
    white = rgb(246, 244, 238)
    dark = rgb(196, 144, 134)
    width = 20
    x0 = x - width // 2
    # two-storey mansion
    c.fill_rect(x0, base - 9, x0 + width, base, pink)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # sash windows — white framed
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 8, wx + 1, base - 6, white)
        c.fill_rect(wx, base - 4, wx + 1, base - 2, white)
    # columned central portico with curved front steps
    c.fill_rect(x - 3, base - 10, x + 3, base - 9, white)
    for cxn in range(x - 2, x + 3, 2):
        c.line(cxn, base - 7, cxn, base - 1, white)
    c.fill_rect(x - 2, base, x + 2, base, white)
    # hip roof
    for i in range(3):
        span = width // 2 - i * 2
        y = base - 10 - i
        c.line(x - span, y, x + span, y, rgb(148, 96, 62))


def draw_atlantis_towers(c, x, base):
    """Atlantis Royal Towers: the rose-pink resort towers joined by the
    high bridge suite arch — Paradise Island's fantasy silhouette."""
    pink = rgb(224, 164, 152)
    dark = rgb(184, 128, 116)
    glass = rgb(120, 150, 170)
    height = 18
    # twin towers — separated by a clear gap so the bridge arch reads
    for tx in (x - 8, x + 4):
        top = base - height
        c.fill_rect(tx, top, tx + 4, base, pink)
        c.line(tx + 3, top, tx + 3, base, dark)
        # balcony rhythm
        for wy in range(top + 2, base, 3):
            c.line(tx, wy, tx + 3, wy, dark)
    # the bridge suite — high span joining the towers, arch beneath
    c.fill_rect(x - 6, base - height + 3, x + 6, base - height + 5, pink)
    c.line(x - 6, base - height + 5, x + 6, base - height + 5, dark)
    # glazed band in the bridge
    c.line(x - 5, base - height + 4, x + 5, base - height + 4, glass)


# ---- Trinidad & Tobago / Port of Spain ------------------------------------


def draw_red_house_tt(c, x, base):
    """The Red House: Trinidad's parliament — long renaissance revival facade
    in deep red with white stone dressings and central pediment."""
    red = rgb(172, 60, 50)
    dark = rgb(132, 40, 34)
    white = rgb(240, 236, 228)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, red)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # white dressed windows in strict rhythm
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, white)
        c.fill_rect(wx, base - 3, wx + 1, base - 1, white)
        c.set(wx + 1, base - 6, dark)
    # white quoins + cornice
    c.line(x0, base - 8, x0, base, white)
    c.line(x0, base - 9, x0 + width, base - 9, white)
    # central pediment
    for i in range(3):
        span = 4 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)


def draw_queens_royal_college(c, x, base):
    """Queen's Royal College: the german renaissance 'Magnificent Seven' gem —
    red brick with white stone bands, tall central clock tower, steep roofs."""
    brick = rgb(168, 84, 62)
    white = rgb(240, 236, 226)
    dark = rgb(128, 60, 44)
    slate = rgb(96, 106, 116)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, brick)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # white banding stripes — the stone dressing layers
    c.line(x0, base - 4, x0 + width, base - 4, white)
    c.line(x0, base - 6, x0 + width, base - 6, white)
    # arched windows
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.line(wx, base - 3, wx, base - 1, INK)
    # steep slate roof
    for i in range(3):
        span = width // 2 + 1 - i * 3
        y = base - 8 - i
        c.line(x - span, y, x + span, y, slate)
    # tall central clock tower with steep spire
    c.fill_rect(x - 2, base - 15, x + 2, base - 7, brick)
    c.line(x + 2, base - 15, x + 2, base - 7, dark)
    c.fill_rect(x - 1, base - 13, x + 1, base - 11, WHITE)
    c.set(x, base - 12, INK)
    for i in range(4):
        span = max(0, 1 - i // 2)
        y = base - 16 - i
        c.line(x - span, y, x + span, y, slate)
    c.line(x, base - 20, x, base - 21, INK)


def draw_napa_tt(c, x, base):
    """National Academy for the Performing Arts: the modern cultural vessel —
    sweeping curved aluminium shell rising like a wave or a sail."""
    metal = rgb(204, 212, 218)
    dark = rgb(158, 168, 176)
    glass = rgb(70, 100, 124)
    width = 22
    x0 = x - width // 2
    # glass base band
    c.fill_rect(x0 + 2, base - 2, x0 + width - 2, base, glass)
    c.fill_rect(x0, base - 1, x0 + width, base, metal)
    # sweeping shell — low at left, rising wave crest at right
    for i in range(11):
        y = base - 3 - i
        rise = int(i * i * 0.12)
        left = x0 + 1 + i // 2 - rise // 3
        right = x0 + width - 1 - i // 3 + rise
        right = min(right, x0 + width + 1)
        c.line(left, y, right, y, metal)
        c.set(right, y, dark)
    # shell seam lines
    for dx in (-6, 0, 6):
        c.line(x + dx, base - 3, x + dx + 3, base - 9, dark)


def draw_cathedral_conception_tt(c, x, base):
    """Cathedral of the Immaculate Conception: Port of Spain's romanesque
    cathedral — grey stone twin towers, round arched portals, iron-spire."""
    stone = rgb(186, 182, 174)
    dark = rgb(144, 140, 132)
    width = 20
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    # round arched portal trio
    for ax in range(x0 + 5, x0 + width - 6, 5):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax + 1, base - 4, stone)
    # rose window
    c.fill_circle(x, base - 7, 1, INK)
    # twin grey towers with spire caps
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 14, tx + 5, base, stone)
        c.line(tx + 4, base - 14, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 12, tx + 3, base - 9, INK)
        for i in range(3):
            span = max(0, 1 - i // 2)
            y = base - 15 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, dark)
        c.line(tx + 2, base - 18, tx + 2, base - 19, INK)


def draw_magnificent_seven(c, x, base):
    """Whitehall, Magnificent Seven: the white moorish-venetian fantasy —
    corner tower with green pyramid roof, arched veranda tiers."""
    white = rgb(244, 242, 238)
    dark = rgb(204, 202, 196)
    green = rgb(110, 152, 108)
    width = 20
    x0 = x - width // 2
    # main block with arched veranda tiers
    c.fill_rect(x0 + 4, base - 9, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # two tiers of arches
    for ax in range(x0 + 6, x0 + width - 3, 4):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.fill_rect(ax, base - 8, ax + 2, base - 6, INK)
        c.set(ax + 1, base - 4, white)
        c.set(ax + 1, base - 8, white)
    # corner tower with green pyramid cap — the moorish accent
    tx = x0
    c.fill_rect(tx, base - 13, tx + 5, base, white)
    c.line(tx + 4, base - 13, tx + 4, base, dark)
    c.fill_rect(tx + 1, base - 11, tx + 3, base - 8, INK)
    for i in range(4):
        span = max(0, 2 - i)
        y = base - 14 - i
        c.line(tx + 2 - span, y, tx + 2 + span, y, green)
    c.line(tx + 2, base - 18, tx + 2, base - 19, GOLD)


# ---- Barbados / Bridgetown ------------------------------------------------


def draw_parliament_barbados(c, x, base):
    """Parliament Buildings, Bridgetown: coral limestone gothic — twin towers
    with open belfries, crenellated ranges, the east wing clock."""
    coral = rgb(214, 196, 168)
    dark = rgb(168, 150, 124)
    width = 24
    x0 = x - width // 2
    # crenellated range
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base, coral)
    c.fill_rect(x0 + width - 7, base - 7, x0 + width - 4, base, dark)
    for bx in range(x0 + 4, x0 + width - 3, 3):
        c.line(bx, base - 7, bx, base - 9, coral)
    # lancet windows
    for wx in range(x0 + 6, x0 + width - 5, 5):
        c.line(wx, base - 5, wx, base - 2, INK)
    # twin gothic towers
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 15, tx + 5, base, coral)
        c.line(tx + 4, base - 15, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 13, tx + 3, base - 10, INK)
        c.line(tx + 2, base - 13, tx + 2, base - 10, coral)
        # crenellated crown — flat, no spire
        for bx in range(tx, tx + 6, 2):
            c.line(bx, base - 15, bx, base - 17, coral)


def draw_st_michaels_bb(c, x, base):
    """St. Michael's Cathedral: coral-stone georgian gothic — square crenellated
    tower with corner pinnacles, pointed windows along the nave."""
    coral = rgb(210, 192, 164)
    dark = rgb(164, 146, 118)
    width = 20
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 5, base - 8, x0 + width, base, coral)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # pointed lancet rhythm
    for wx in range(x0 + 7, x0 + width - 2, 4):
        c.line(wx, base - 6, wx, base - 2, INK)
        c.set(wx, base - 7, INK)
    # square west tower with pinnacles
    tx = x0
    c.fill_rect(tx, base - 16, tx + 6, base, coral)
    c.line(tx + 5, base - 16, tx + 5, base, dark)
    c.fill_rect(tx + 2, base - 14, tx + 4, base - 10, INK)
    # crenellations + corner pinnacles
    for bx in range(tx, tx + 7, 2):
        c.line(bx, base - 16, bx, base - 18, coral)
    for px in (tx, tx + 5):
        c.line(px, base - 18, px, base - 21, coral)


def draw_independence_arch_bb(c, x, base):
    """Independence Arch, Bridgetown: the coral-limestone arch marking 1966 —
    twin columns carrying the national colors, wide central span."""
    coral = rgb(216, 198, 170)
    dark = rgb(170, 152, 126)
    width = 20
    x0 = x - width // 2
    # twin column piers
    c.fill_rect(x0, base - 11, x0 + 4, base, coral)
    c.fill_rect(x0 + width - 4, base - 11, x0 + width, base, coral)
    c.line(x0 + 3, base - 11, x0 + 3, base, dark)
    c.line(x0 + width - 1, base - 11, x0 + width - 1, base, dark)
    # arch span between
    c.fill_rect(x0, base - 13, x0 + width, base - 11, coral)
    c.line(x0, base - 13, x0 + width, base - 13, dark)
    # arch curve biting the span corners
    c.set(x0 + 4, base - 10, coral)
    c.set(x0 + width - 4, base - 10, coral)
    c.set(x0 + 5, base - 10, coral)
    c.set(x0 + width - 5, base - 10, coral)
    # trident emblem at the crown — the barbados mark
    c.line(x, base - 13, x, base - 15, INK)
    c.line(x - 1, base - 14, x - 1, base - 15, INK)
    c.line(x + 1, base - 14, x + 1, base - 15, INK)


def draw_chamberlain_bridge_bb(c, x, base):
    """Chamberlain Bridge: the swing bridge over the careenage — low steel
    span with lattice railings, small operator cabin at the pivot."""
    steel = rgb(110, 118, 126)
    dark = rgb(78, 86, 94)
    width = 28
    x0 = x - width // 2
    # low deck
    c.fill_rect(x0, base - 2, x0 + width, base, steel)
    c.line(x0, base - 2, x0 + width, base - 2, dark)
    # lattice railing truss
    for rx in range(x0, x0 + width, 3):
        c.line(rx, base - 3, rx + 2, base - 4, dark)
        c.line(rx + 2, base - 3, rx, base - 4, dark)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    # pivot pier + operator cabin mid-span
    c.fill_rect(x - 1, base, x + 1, base, dark)
    c.fill_rect(x - 2, base - 7, x + 2, base - 5, rgb(226, 214, 192))
    c.fill_rect(x - 1, base - 6, x + 1, base - 5, GLASS_DARK)
    c.line(x - 2, base - 7, x + 2, base - 7, rgb(148, 88, 56))


def draw_garrison_clocktower_bb(c, x, base):
    """Garrison Savannah clock tower: coral-stone georgian barracks tower —
    square shaft, clock face, white belfry and green copper cupola."""
    coral = rgb(212, 194, 166)
    dark = rgb(166, 148, 122)
    white = rgb(242, 240, 234)
    green = rgb(110, 152, 120)
    # stepped stone base
    c.fill_rect(x - 4, base - 1, x + 4, base, coral)
    c.line(x - 4, base - 1, x + 4, base - 1, dark)
    # square shaft
    c.fill_rect(x - 2, base - 12, x + 2, base - 1, coral)
    c.line(x + 2, base - 12, x + 2, base - 1, dark)
    # slit windows
    c.line(x, base - 4, x, base - 2, INK)
    c.line(x, base - 8, x, base - 6, INK)
    # clock face
    c.fill_rect(x - 1, base - 11, x + 1, base - 9, WHITE)
    c.set(x, base - 10, INK)
    # white belfry
    c.fill_rect(x - 2, base - 15, x + 2, base - 12, white)
    c.fill_rect(x - 1, base - 14, x + 1, base - 12, INK)
    # green copper cupola
    paint_dome(c, x, base - 15, 2, green, rgb(80, 118, 90))
    c.line(x, base - 17, x, base - 18, GOLD)


# ---- Antigua & Barbuda / Saint John's --------------------------------------


def draw_st_johns_cathedral_ag(c, x, base):
    """St. John's Cathedral: the white baroque twin towers on the hill —
    dark stone faces with white plaster trim, twin pyramid caps."""
    white = rgb(242, 240, 234)
    dark = rgb(120, 112, 102)
    stone = rgb(150, 142, 130)
    width = 22
    x0 = x - width // 2
    # white nave mass
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, white)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, rgb(204, 202, 196))
    # central gable
    for i in range(3):
        span = 4 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, white)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    # twin towers — dark stone lower stages, white belfries
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 9, tx + 5, base, stone)
        c.line(tx + 4, base - 9, tx + 4, base, dark)
        # white belfry stage with dark arched openings
        c.fill_rect(tx, base - 14, tx + 5, base - 9, white)
        c.fill_rect(tx + 1, base - 13, tx + 3, base - 10, INK)
        c.line(tx + 2, base - 13, tx + 2, base - 10, white)
        # pyramid cap
        for i in range(3):
            span = max(0, 1 - i // 2)
            y = base - 15 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, rgb(96, 106, 116))
        c.line(tx + 2, base - 18, tx + 2, base - 19, INK)


def draw_museum_antigua(c, x, base):
    """Museum of Antigua and Barbuda: the old courthouse — white colonial
    block with columned portico, pediment, external stone stair."""
    white = rgb(238, 236, 230)
    dark = rgb(198, 196, 190)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # ground floor arches
    for ax in range(x0 + 2, x0 + width - 2, 5):
        c.fill_rect(ax, base - 3, ax + 2, base, INK)
        c.set(ax + 1, base - 3, white)
    # upper windows
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.line(wx, base - 6, wx, base - 4, INK)
    # central pediment
    for i in range(3):
        span = width // 2 - i * 2
        y = base - 9 - i
        c.line(x - span, y, x + span, y, white)
    # clock hint in gable
    c.set(x, base - 10, INK)


def draw_government_house_ag(c, x, base):
    """Government House, Antigua: the white georgian mansion in its gardens —
    two-storey sash windows, central portico, hipped roof."""
    white = rgb(240, 238, 232)
    dark = rgb(200, 198, 192)
    roof = rgb(140, 98, 68)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # sash windows two tiers
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.line(wx, base - 7, wx, base - 5, INK)
        c.line(wx, base - 3, wx, base - 1, INK)
    # central portico with columns
    c.fill_rect(x - 3, base - 9, x + 3, base - 8, white)
    for cxn in range(x - 2, x + 3, 2):
        c.line(cxn, base - 6, cxn, base, dark)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    # hipped roof
    for i in range(3):
        span = width // 2 + 1 - i * 3
        y = base - 9 - i
        c.line(x - span, y, x + span, y, roof)


def draw_fort_james_ag(c, x, base):
    """Fort James: the harbour-mouth fort — low stone rampart ring with
    cannon embrasures guarding the turquoise channel."""
    stone = rgb(196, 182, 156)
    dark = rgb(152, 138, 114)
    width = 24
    x0 = x - width // 2
    # low rampart — squat thick walls
    c.fill_rect(x0, base - 4, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 4, x0 + width, base, dark)
    # crenellated gun line
    for bx in range(x0, x0 + width + 1, 3):
        c.line(bx, base - 4, bx, base - 6, stone)
    # cannon silhouettes peering over the parapet
    for gx in range(x0 + 2, x0 + width - 2, 6):
        c.line(gx, base - 4, gx + 2, base - 5, INK)
    # small powder magazine — arched stone hut inside
    c.fill_rect(x - 2, base - 7, x + 2, base - 4, stone)
    paint_dome(c, x, base - 7, 2, dark, dark)


def draw_cathedral_holy_family_ag(c, x, base):
    """Cathedral of the Holy Family: the modern octagonal catholic cathedral —
    angular fan-folded concrete crown rising over the glassed drum."""
    concrete = rgb(212, 206, 196)
    dark = rgb(166, 160, 150)
    width = 18
    x0 = x - width // 2
    # drum base with window band
    c.fill_rect(x0, base - 4, x0 + width, base, concrete)
    c.line(x0 + 1, base - 2, x0 + width - 1, base - 2, GLASS_DARK)
    # fan-folded angular crown — radiating concrete fins
    for fx in range(x0 + 1, x0 + width, 3):
        rise = abs(fx - x) // 2
        c.line(
            fx,
            base - 5 - (width // 2 - abs(fx - x)) // 3,
            fx,
            base - 4 - rise,
            concrete,
        )
    for i in range(5):
        span = width // 2 - i
        y = base - 5 - i
        c.line(x - span, y, x + span, y, concrete)
        c.set(x - span, y, dark)
    # lantern spire
    c.line(x, base - 10, x, base - 12, INK)


# ---- Dominica / Roseau -----------------------------------------------------


def draw_roseau_cathedral(c, x, base):
    """Roseau Cathedral: the grey volcanic-stone gothic cathedral — pointed
    spire on the square west tower, buttressed nave walls."""
    stone = rgb(166, 160, 152)
    dark = rgb(126, 120, 112)
    width = 20
    x0 = x - width // 2
    # buttressed nave
    c.fill_rect(x0 + 5, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # buttress fins along the wall
    for bx in range(x0 + 6, x0 + width - 2, 4):
        c.line(bx, base - 6, bx, base, dark)
    # lancet windows between buttresses
    for wx in range(x0 + 7, x0 + width - 3, 4):
        c.line(wx, base - 5, wx, base - 2, INK)
    # west tower + pointed spire
    tx = x0
    c.fill_rect(tx, base - 13, tx + 5, base, stone)
    c.line(tx + 4, base - 13, tx + 4, base, dark)
    c.fill_rect(tx + 1, base - 11, tx + 3, base - 8, INK)
    # spire
    for i in range(6):
        span = max(0, 2 - i // 3)
        y = base - 14 - i
        c.line(tx + 2 - span, y, tx + 2 + span, y, rgb(96, 106, 116))
    c.line(tx + 2, base - 20, tx + 2, base - 21, INK)


def draw_dominica_museum(c, x, base):
    """Dominica Museum: the yellow wooden colonial market house — shutters,
    veranda posts, steep shingle roof over the old quayside."""
    yellow = rgb(228, 192, 96)
    dark = rgb(184, 148, 66)
    green = rgb(86, 128, 84)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, yellow)
    c.fill_rect(x0 + width - 2, base - 7, x0 + width, base, dark)
    # green shuttered windows
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 3, green)
        c.fill_rect(wx, base - 2, wx + 1, base, green)
    # veranda posts + rail line
    for vx in range(x0, x0 + width + 1, 5):
        c.line(vx, base - 4, vx, base, dark)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    # steep shingle roof
    for i in range(4):
        span = width // 2 + 1 - i * 2
        y = base - 8 - i
        c.line(x - span, y, x + span, y, rgb(120, 88, 56))


def draw_fort_young_dm(c, x, base):
    """Fort Young: the waterfront fort turned hotel — massive stone walls
    rising straight from the sea, arched gateway cut at the waterline."""
    stone = rgb(186, 174, 152)
    dark = rgb(142, 130, 110)
    width = 22
    x0 = x - width // 2
    # massive waterfront walls
    c.fill_rect(x0, base - 7, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # sea-worn base course — darker wet stone at the waterline
    c.line(x0, base, x0 + width, base, dark)
    c.line(x0, base - 1, x0 + width, base - 1, rgb(120, 138, 148))
    # arched sea gateway
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.set(x, base - 4, stone)
    # crenellated parapet + small look-out tower
    for bx in range(x0, x0 + width + 1, 4):
        c.line(bx, base - 7, bx, base - 9, stone)
    c.fill_rect(x0 + width - 6, base - 11, x0 + width - 2, base - 7, stone)
    c.line(x0 + width - 2, base - 11, x0 + width - 2, base - 7, dark)


def draw_bayfront_roseau(c, x, base):
    """Roseau bayfront bandstand: the white victorian gazebo on the seafront —
    slim columns, lattice balustrade, bell-curved metal roof."""
    white = rgb(242, 240, 236)
    dark = rgb(202, 200, 194)
    green = rgb(92, 138, 100)
    width = 12
    x0 = x - width // 2
    # lattice balustrade base
    c.fill_rect(x0 + 1, base - 1, x0 + width - 1, base, white)
    for rx in range(x0 + 1, x0 + width, 2):
        c.set(rx, base, dark)
    # slim columns
    for cxn in range(x0 + 1, x0 + width, 4):
        c.line(cxn, base - 5, cxn, base - 1, white)
    # bell-curved metal roof — flaring eaves
    for i, span in enumerate((6, 5, 4, 3, 1)):
        y = base - 6 - i
        c.line(x - span, y, x + span, y, green)
        c.set(x + span, y, rgb(66, 104, 76))
    # finial
    c.line(x, base - 11, x, base - 12, INK)
    c.set(x, base - 13, GOLD)


def draw_morne_bruce_cross(c, x, base):
    """Morne Bruce viewpoint cross: the white cross on the hilltop garrison
    terrace above Roseau — simple symbol over the whole bay."""
    white = rgb(240, 240, 236)
    stone = rgb(172, 164, 152)
    dark = rgb(132, 124, 112)
    # terrace base with low stone parapet
    c.fill_rect(x - 5, base - 1, x + 5, base, stone)
    c.fill_rect(x - 4, base - 2, x + 4, base - 1, stone)
    c.line(x - 5, base - 1, x + 5, base - 1, dark)
    # tall white cross
    c.line(x, base - 2, x, base - 10, white)
    c.line(x - 2, base - 8, x + 2, base - 8, white)
    c.set(x + 1, base - 3, dark)


# ---- Grenada / Saint George's ----------------------------------------------


def draw_fort_george_gd(c, x, base):
    """Fort George: the promontory fortress over the careenage — ochre ramparts
    with arrowhead bastion corners, commanding the inner harbour."""
    ochre = rgb(206, 168, 108)
    dark = rgb(162, 126, 72)
    width = 24
    x0 = x - width // 2
    # main rampart
    c.fill_rect(x0 + 2, base - 6, x0 + width - 2, base, ochre)
    c.fill_rect(x0 + width - 4, base - 6, x0 + width - 2, base, dark)
    # arrowhead bastions at the corners — angled projections
    for bx, sign in ((x0, -1), (x0 + width - 2, 1)):
        for i in range(4):
            y = base - 2 - i
            c.set(bx + sign * i // 2, y, ochre)
            c.set(bx + sign * (i // 2 + 1), y, ochre)
        c.line(bx, base - 6, bx, base, ochre)
    # crenellation line
    for mx in range(x0 + 3, x0 + width - 3, 4):
        c.line(mx, base - 6, mx, base - 8, ochre)
    # gun slits
    for sx in range(x0 + 4, x0 + width - 4, 5):
        c.set(sx, base - 3, INK)


def draw_cathedral_grenada(c, x, base):
    """Cathedral of the Immaculate Conception: the pink sandstone gothic tower
    rising over the harbour — tall square belfry with pointed crown."""
    pink = rgb(216, 168, 152)
    dark = rgb(172, 128, 112)
    width = 18
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 5, base - 8, x0 + width, base, pink)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    for wx in range(x0 + 7, x0 + width - 2, 4):
        c.line(wx, base - 6, wx, base - 2, INK)
        c.set(wx, base - 7, INK)
    # tall square tower — the harbour landmark
    tx = x0
    height = 18
    top = base - height
    c.fill_rect(tx, top, tx + 5, base, pink)
    c.line(tx + 4, top, tx + 4, base, dark)
    # belfry lancets
    c.fill_rect(tx + 1, top + 2, tx + 3, top + 6, INK)
    c.line(tx + 2, top + 2, tx + 2, top + 6, pink)
    # crenellated crown + corner pinnacles
    for bx in range(tx, tx + 6, 2):
        c.line(bx, top, bx, top - 2, pink)
    for px in (tx, tx + 4):
        c.line(px, top - 2, px, top - 4, dark)


def draw_market_square_gd(c, x, base):
    """St. George's market square: the colorful open market halls — bright
    painted gabled sheds in a row, red yellow green like the spice isle."""
    colors = [rgb(200, 72, 56), rgb(228, 182, 72), rgb(96, 150, 92)]
    dark = rgb(120, 100, 80)
    width = 24
    x0 = x - width // 2
    # row of painted gabled sheds
    for si, col in enumerate(colors):
        sx = x0 + si * 8
        c.fill_rect(sx, base - 5, sx + 6, base, col)
        # gabled roof
        for i in range(3):
            span = 3 - i
            y = base - 6 - i
            c.line(sx + 3 - span, y, sx + 3 + span, y, dark)
        # open front — dark market mouth
        c.fill_rect(sx + 1, base - 3, sx + 5, base, rgb(60, 50, 42))
        # produce color dabs inside
        c.set(sx + 2, base, rgb(240, 190, 60))
        c.set(sx + 4, base, rgb(190, 80, 60))


def draw_national_museum_gd(c, x, base):
    """Grenada National Museum: the old french barracks — long two-storey
    stone-and-timber range, external wooden gallery, shingle roof."""
    stone = rgb(186, 172, 148)
    timber = rgb(140, 104, 66)
    width = 22
    x0 = x - width // 2
    # stone ground floor + timber upper
    c.fill_rect(x0, base - 4, x0 + width, base, stone)
    c.fill_rect(x0, base - 8, x0 + width, base - 4, timber)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, rgb(100, 74, 46))
    # external wooden gallery — posts + rail
    for px in range(x0 + 1, x0 + width, 4):
        c.line(px, base - 7, px, base - 5, rgb(100, 74, 46))
    c.line(x0, base - 5, x0 + width, base - 5, rgb(100, 74, 46))
    # windows rhythm in the timber tier
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 6, INK)
    # stone arches below
    for ax in range(x0 + 2, x0 + width - 2, 5):
        c.fill_rect(ax, base - 3, ax + 2, base, INK)
        c.set(ax + 1, base - 3, stone)
    # shingle roof
    for i in range(3):
        span = width // 2 + 1 - i * 3
        y = base - 9 - i
        c.line(x - span, y, x + span, y, rgb(118, 86, 54))


def draw_sendall_tunnel_gd(c, x, base):
    """Sendall Tunnel: the 19th-century pedestrian tunnel boring through the
    old town ridge — dark arched mouth in the stone retaining face."""
    stone = rgb(176, 164, 144)
    dark = rgb(132, 120, 102)
    width = 18
    x0 = x - width // 2
    # stone retaining face
    c.fill_rect(x0, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # masonry coursing
    for wy in range(base - 6, base, 3):
        c.line(x0, wy, x0 + width, wy, dark)
    # the dark tunnel mouth — central arch
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.line(x - 3, base - 5, x + 3, base - 5, INK)
    # dressed arch ring in lighter stone
    white = rgb(216, 208, 194)
    c.set(x - 3, base - 4, white)
    c.set(x + 3, base - 4, white)
    c.line(x - 3, base - 5, x + 3, base - 6, white)
    # parapet + railing above
    c.line(x0, base - 8, x0 + width, base - 8, dark)
    for rx in range(x0, x0 + width + 1, 3):
        c.set(rx, base - 9, dark)


# ---- Saint Kitts & Nevis / Basseterre --------------------------------------


def draw_berkeley_memorial(c, x, base):
    """Berkeley Memorial: the green-painted circus clock tower — ornate
    victorian drinking fountain kiosk with clock faces on all sides."""
    green = rgb(96, 138, 100)
    dark = rgb(66, 102, 72)
    # stepped plinth
    c.fill_rect(x - 4, base - 1, x + 4, base, rgb(200, 194, 184))
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, green)
    # ornate column shaft
    c.fill_rect(x - 1, base - 8, x + 1, base - 2, green)
    c.line(x + 1, base - 8, x + 1, base - 2, dark)
    # clock cube — white faces on all sides
    c.fill_rect(x - 2, base - 12, x + 2, base - 9, green)
    c.fill_rect(x - 1, base - 11, x + 1, base - 9, WHITE)
    c.set(x, base - 10, INK)
    # domed kiosk cap + finial
    paint_dome(c, x, base - 12, 2, green, dark)
    c.line(x, base - 14, x, base - 16, dark)
    c.set(x, base - 17, GOLD)
    # corner water-fountain busts at the plinth
    c.set(x - 3, base - 2, dark)
    c.set(x + 3, base - 2, dark)


def draw_independence_square_kn(c, x, base):
    """Independence Square, Basseterre: the georgian square's centrepiece —
    white fountain basin ringed by painted colonial facades."""
    white = rgb(240, 238, 232)
    dark = rgb(200, 198, 192)
    blue = rgb(140, 190, 214)
    # fountain basin — octagonal white rim with water inside
    c.fill_rect(x - 6, base - 2, x + 6, base, white)
    c.fill_rect(x - 5, base - 1, x + 5, base, blue)
    c.line(x - 6, base - 2, x + 6, base - 2, dark)
    # central fountain column + spray tiers
    c.line(x, base - 2, x, base - 6, white)
    c.fill_rect(x - 2, base - 5, x + 2, base - 4, white)
    c.line(x, base - 6, x, base - 8, white)
    # water jets — white dabs
    c.set(x - 1, base - 7, rgb(210, 232, 244))
    c.set(x + 1, base - 6, rgb(210, 232, 244))
    c.set(x, base - 9, rgb(210, 232, 244))
    # georgian facade hints flanking — painted slivers of the square
    c.fill_rect(x - 9, base - 5, x - 7, base, rgb(226, 196, 186))
    c.fill_rect(x + 7, base - 5, x + 9, base, rgb(186, 206, 218))
    c.set(x - 8, base - 3, INK)
    c.set(x + 8, base - 3, INK)


def draw_st_georges_basseterre(c, x, base):
    """St. George's Anglican Church, Basseterre: the grey stone gothic parish
    church — crenellated square tower, large pointed east window."""
    stone = rgb(178, 172, 162)
    dark = rgb(136, 130, 120)
    width = 20
    x0 = x - width // 2
    # nave with big pointed windows
    c.fill_rect(x0 + 5, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    for wx in range(x0 + 7, x0 + width - 2, 4):
        c.line(wx, base - 6, wx, base - 2, INK)
        c.set(wx, base - 7, INK)
    # crenellated square tower
    tx = x0
    c.fill_rect(tx, base - 14, tx + 5, base, stone)
    c.line(tx + 4, base - 14, tx + 4, base, dark)
    c.fill_rect(tx + 1, base - 12, tx + 3, base - 9, INK)
    for bx in range(tx, tx + 6, 2):
        c.line(bx, base - 14, bx, base - 16, stone)
    # corner pinnacles
    for px in (tx, tx + 4):
        c.line(px, base - 16, px, base - 18, dark)


def draw_immaculate_conception_kn(c, x, base):
    """Immaculate Conception Cathedral, Basseterre: the twin-towered stone
    catholic cathedral — ornate grey towers with white spired crowns."""
    stone = rgb(168, 160, 150)
    dark = rgb(128, 120, 110)
    width = 22
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    # central rose window + pointed gable
    c.fill_circle(x, base - 10, 1, INK)
    for i in range(3):
        span = 4 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, stone)
    # twin towers with spires
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 15, tx + 5, base, stone)
        c.line(tx + 4, base - 15, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 13, tx + 3, base - 10, INK)
        # white pyramid spire
        for i in range(5):
            span = max(0, 1 - i // 3)
            y = base - 16 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, rgb(232, 230, 224))
        c.line(tx + 2, base - 21, tx + 2, base - 22, INK)


def draw_treasury_basseterre(c, x, base):
    """National Museum (Old Treasury), Basseterre: the volcanic-stone treasury
    building — massive arched porte-cochère entry, white-trimmed upper tier."""
    stone = rgb(158, 148, 136)
    dark = rgb(118, 108, 96)
    white = rgb(240, 238, 232)
    width = 18
    x0 = x - width // 2
    # massive stone mass
    c.fill_rect(x0, base - 9, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # the great arched porte-cochère — entry arch through the ground floor
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 3, base - 6, x + 3, base - 6, white)
    # white-trimmed upper windows
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 8, wx + 1, base - 6, white)
        c.set(wx, base - 7, INK)
    # parapet + small pediment
    c.line(x0, base - 9, x0 + width, base - 9, white)
    for i in range(2):
        span = 3 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)


# ---- Saint Lucia / Castries ------------------------------------------------


def draw_castries_cathedral(c, x, base):
    """Cathedral Basilica of the Immaculate Conception: Castries' great stone
    cathedral — massive square tower, dark volcanic stone, gabled nave."""
    stone = rgb(162, 154, 144)
    dark = rgb(122, 114, 104)
    width = 24
    x0 = x - width // 2
    # long nave with gable
    c.fill_rect(x0 + 6, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    for i in range(3):
        span = 5 - i
        y = base - 9 - i
        c.line(
            x0 + width - span - 4,
            y,
            x0 + width - 4 + span - span * 2 + span * 2 - 8,
            y,
            stone,
        )
    # tall pointed windows — interior mural glow hints
    for wx in range(x0 + 8, x0 + width - 2, 5):
        c.line(wx, base - 6, wx, base - 2, INK)
        c.set(wx, base - 7, INK)
    # massive square west tower
    tx = x0
    c.fill_rect(tx, base - 15, tx + 6, base, stone)
    c.line(tx + 5, base - 15, tx + 5, base, dark)
    # belfry with twin lancets
    c.fill_rect(tx + 1, base - 13, tx + 4, base - 9, INK)
    c.line(tx + 2, base - 13, tx + 2, base - 9, stone)
    # battlement crown + small spirelets
    for bx in range(tx, tx + 7, 2):
        c.line(bx, base - 15, bx, base - 17, stone)


def draw_derek_walcott_square(c, x, base):
    """Derek Walcott Square: the white memorial fountain under the great
    samaan tree — cast-iron bandstand with sweeping curved roof."""
    white = rgb(242, 240, 236)
    green = rgb(84, 130, 88)
    dark = rgb(60, 98, 64)
    iron = rgb(148, 158, 150)
    # the samaan tree — huge canopy mass behind
    rows = [(10, 9), (12, 11), (14, 10), (15, 7)]
    for yd, half in rows:
        y = base - yd
        c.line(x - half + 2, y, x + half + 2, y, green)
        c.line(x + half - 2, y, x + half + 2, y, dark)
    c.line(x + 4, base - 6, x + 4, base, rgb(122, 88, 58))
    # white bandstand in front — columns + curved iron roof
    c.fill_rect(x - 5, base - 1, x + 1, base, white)
    for cxn in range(x - 5, x + 2, 3):
        c.line(cxn, base - 4, cxn, base - 1, white)
    for i, span in enumerate((3, 2, 1)):
        y = base - 5 - i
        c.line(x - 2 - span, y, x - 2 + span, y, iron)
    c.set(x - 2, base - 8, dark)


def draw_castries_market(c, x, base):
    """Castries Market: the orange-roofed iron market hall — long ridged
    metal roof on open cast-iron columns, produce colors spilling out."""
    orange = rgb(196, 112, 52)
    dark = rgb(152, 82, 34)
    iron = rgb(120, 126, 132)
    width = 26
    x0 = x - width // 2
    # open column line
    for cxn in range(x0 + 1, x0 + width, 4):
        c.line(cxn, base - 4, cxn, base, iron)
    # produce hints — color dabs under the open hall
    for px, col in (
        (2, rgb(240, 190, 60)),
        (7, rgb(190, 80, 60)),
        (12, rgb(90, 150, 80)),
        (17, rgb(230, 140, 50)),
        (22, rgb(240, 190, 60)),
    ):
        c.set(x0 + px, base, col)
    # long ridged metal roof — sawtooth ridge lines
    c.fill_rect(x0, base - 6, x0 + width, base - 4, orange)
    c.fill_rect(x0 + width - 3, base - 6, x0 + width, base - 4, dark)
    for rx in range(x0, x0 + width + 1, 4):
        c.line(rx, base - 6, rx + 2, base - 8, orange)
        c.line(rx + 2, base - 8, rx + 4, base - 6, dark)


def draw_government_house_lc(c, x, base):
    """Government House, Saint Lucia: the victorian gingerbread mansion on the
    morne — white fretwork verandas, steep roofs, louvered jalousies."""
    white = rgb(244, 242, 238)
    dark = rgb(204, 202, 196)
    roof = rgb(96, 140, 96)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # fretwork veranda — lattice shadow lines
    c.line(x0 + 1, base - 3, x0 + width - 1, base - 3, dark)
    for vx in range(x0 + 1, x0 + width - 1, 2):
        c.set(vx, base - 2, dark)
    for vx in range(x0 + 1, x0 + width, 4):
        c.line(vx, base - 4, vx, base, white)
    # jalousie windows upper
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 5, rgb(120, 150, 128))
    # steep green roof + ornate gable
    for i in range(4):
        span = width // 2 + 1 - i * 2
        y = base - 9 - i
        c.line(x - span, y, x + span, y, roof)
    # fretwork gable ornament
    c.line(x - 1, base - 11, x + 1, base - 11, white)


def draw_morne_fortune_lc(c, x, base):
    """Morne Fortuné battery: the hilltop military terrace — arched stone
    powder magazine, cannon row on the grass rampart above Castries."""
    stone = rgb(184, 174, 156)
    dark = rgb(142, 132, 114)
    green = rgb(96, 140, 84)
    width = 22
    x0 = x - width // 2
    # grass rampart bank
    c.fill_rect(x0, base - 2, x0 + width, base, green)
    c.line(x0, base - 2, x0 + width, base - 2, rgb(70, 110, 60))
    # arched powder magazine — the stone vault
    c.fill_rect(x - 4, base - 7, x + 2, base - 2, stone)
    c.line(x + 2, base - 7, x + 2, base - 2, dark)
    paint_dome(c, x - 1, base - 7, 2, stone, dark)
    # arched door
    c.fill_rect(x - 2, base - 5, x, base - 2, INK)
    # cannon row on the rampart
    for gx in range(x0 + 2, x0 + width - 2, 6):
        c.line(gx, base - 2, gx + 2, base - 3, INK)
        c.set(gx, base - 1, INK)


# ---- Saint Vincent & the Grenadines / Kingstown ----------------------------


def draw_st_georges_kingstown(c, x, base):
    """St. George's Cathedral, Kingstown: the georgian gothic cathedral —
    pale stone, slender crenellated tower with tall octagonal spire."""
    stone = rgb(206, 198, 184)
    dark = rgb(160, 152, 138)
    width = 20
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 5, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    for wx in range(x0 + 7, x0 + width - 2, 4):
        c.line(wx, base - 6, wx, base - 2, INK)
        c.set(wx, base - 7, INK)
    # tower + tall octagonal spire — the kingstown skyline mark
    tx = x0
    c.fill_rect(tx, base - 13, tx + 5, base, stone)
    c.line(tx + 4, base - 13, tx + 4, base, dark)
    c.fill_rect(tx + 1, base - 11, tx + 3, base - 8, INK)
    for bx in range(tx, tx + 6, 2):
        c.line(bx, base - 13, bx, base - 15, stone)
    # spire
    for i in range(7):
        span = max(0, 1 - i // 4)
        y = base - 16 - i
        c.line(tx + 2 - span, y, tx + 2 + span, y, rgb(106, 116, 126))
    c.line(tx + 2, base - 23, tx + 2, base - 24, INK)


def draw_cathedral_assumption_vc(c, x, base):
    """Cathedral of the Assumption, Kingstown: the dark volcanic-stone
    romanesque-moorish hybrid — twin crenellated towers, striped arch voussoirs."""
    stone = rgb(108, 104, 100)
    dark = rgb(78, 74, 70)
    white = rgb(226, 222, 214)
    width = 22
    x0 = x - width // 2
    # dark nave mass
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    # striped moorish arch portal — alternating light voussoirs
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 2, base - 5, white)
    c.set(x - 1, base - 6, stone)
    c.set(x, base - 5, white)
    c.set(x + 1, base - 6, stone)
    c.set(x + 2, base - 5, white)
    # central gable
    for i in range(3):
        span = 3 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, stone)
    # twin crenellated towers — fortress-dark
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 14, tx + 5, base, stone)
        c.line(tx + 4, base - 14, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 12, tx + 3, base - 9, INK)
        for bx in range(tx, tx + 6, 2):
            c.line(bx, base - 14, bx, base - 16, white)


def draw_kingstown_market_vc(c, x, base):
    """Kingstown Market building: the arched colonial market house — ground
    floor arcade open to the street, upper jalousied timber tier."""
    stone = rgb(188, 176, 156)
    timber = rgb(150, 110, 70)
    width = 20
    x0 = x - width // 2
    # stone arcade ground floor — open arches
    c.fill_rect(x0, base - 4, x0 + width, base, stone)
    for ax in range(x0 + 1, x0 + width - 2, 4):
        c.fill_rect(ax, base - 3, ax + 2, base, INK)
        c.set(ax + 1, base - 3, stone)
    # produce color hints in the arcades
    c.set(x0 + 2, base, rgb(240, 190, 60))
    c.set(x0 + 9, base, rgb(190, 80, 60))
    c.set(x0 + 14, base, rgb(90, 150, 80))
    # timber upper tier with jalousies
    c.fill_rect(x0, base - 8, x0 + width, base - 4, timber)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base - 4, rgb(110, 80, 48))
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 5, INK)
    # gabled roof
    for i in range(3):
        span = width // 2 + 1 - i * 3
        y = base - 9 - i
        c.line(x - span, y, x + span, y, rgb(118, 86, 54))


def draw_methodist_kingstown(c, x, base):
    """Kingstown Methodist Church: the red brick georgian chapel — white
    quoined corners, round-arched windows, small white belfry."""
    brick = rgb(164, 88, 64)
    white = rgb(242, 240, 234)
    dark = rgb(126, 62, 44)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 9, x0 + width, base, brick)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # white quoined corners — alternating blocks
    for wy in range(base - 8, base, 2):
        c.set(x0, wy, white)
        c.set(x0 + width - 1, wy, white)
    # round arched windows with white trim
    for wx in range(x0 + 2, x0 + width - 2, 5):
        c.fill_rect(wx, base - 7, wx + 2, base - 3, INK)
        c.set(wx + 1, base - 7, white)
        c.fill_rect(wx, base - 2, wx + 2, base - 1, INK)
    # gable + small white belfry
    for i in range(3):
        span = width // 2 - i * 2
        y = base - 10 - i
        c.line(x - span, y, x + span, y, brick)
    c.fill_rect(x - 1, base - 14, x + 1, base - 12, white)
    c.fill_rect(x, base - 13, x, base - 12, INK)
    c.line(x, base - 15, x, base - 16, INK)


def draw_botanic_gatehouse_vc(c, x, base):
    """Botanic Gardens gatehouse: the white stone entry lodge to the oldest
    botanical gardens in the western hemisphere — arch + flanking wall."""
    white = rgb(238, 236, 230)
    dark = rgb(198, 196, 190)
    green = rgb(88, 132, 84)
    width = 18
    x0 = x - width // 2
    # flanking walls with greenery spilling over
    c.fill_rect(x0, base - 5, x0 + 5, base, white)
    c.fill_rect(x0 + width - 5, base - 5, x0 + width, base, white)
    c.line(x0, base - 5, x0 + 5, base - 5, dark)
    c.line(x0 + width - 5, base - 5, x0 + width, base - 5, dark)
    for gx in range(x0, x0 + 5, 2):
        c.set(gx, base - 6, green)
    for gx in range(x0 + width - 5, x0 + width, 2):
        c.set(gx, base - 6, green)
    # central entry arch lodge
    c.fill_rect(x0 + 5, base - 7, x0 + width - 5, base, white)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.set(x, base - 5, white)
    # pediment cap
    for i in range(2):
        span = 4 - i * 2
        y = base - 8 - i
        c.line(x - span, y, x + span, y, white)
    # tropical foliage hints behind the walls
    c.set(x0 - 1, base - 7, green)
    c.set(x0 + width, base - 8, rgb(70, 116, 66))
    c.set(x0 + width + 1, base - 6, green)



# ---- Argentina / Buenos Aires (South America) --------------------------------


def draw_obelisco(c, x, base):
    """Obelisco de Buenos Aires: the plain white concrete needle on Avenida
    9 de Julio — a tall tapering shaft on a slight base, tiny window slots
    near the top, flat pyramidal cap."""
    stone = rgb(232, 230, 222)
    dark = rgb(190, 187, 176)
    height = 38
    top = base - height
    # slight two-step base
    c.fill_rect(x - 3, base - 1, x + 3, base, dark)
    c.fill_rect(x - 2, base - 3, x + 2, base - 2, stone)
    # tapering shaft: three pixels wide at the bottom narrowing to two
    for i in range(4, height - 3):
        y = base - i
        half = 2 if i < 18 else 1
        c.line(x - half, y, x + half, y, stone)
        c.set(x - half, y, dark)
    # the few small window slots high on the shaft
    for wy in range(base - 24, base - 29, -3):
        c.set(x, wy, INK)
    # pyramidal cap
    c.fill_poly([(x - 1, top + 3), (x, top), (x + 1, top + 3)], stone)
    c.set(x, top, dark)


def draw_casa_rosada(c, x, base):
    """Casa Rosada: the pink government palace — wide symmetrical facade,
    the tall central arched loggia, white window trim, balustraded roofline
    with mansard corner pavilions."""
    pink = rgb(226, 150, 152)
    dark = rgb(188, 110, 114)
    cream = rgb(240, 230, 214)
    # main block, nine bays each side of the center
    c.fill_rect(x - 14, base - 9, x + 14, base, pink)
    c.line(x - 14, base - 9, x + 14, base - 9, dark)
    c.line(x - 14, base, x + 14, base, dark)
    # mansard corner pavilions with their slate caps
    for px_ in (x - 13, x + 11):
        c.fill_rect(px_, base - 11, px_ + 3, base - 10, pink)
        c.fill_poly(
            [(px_ - 1, base - 11), (px_ + 1, base - 14), (px_ + 4, base - 11)],
            rgb(104, 108, 120),
        )
    # central tower-like section rising over the entrance
    c.fill_rect(x - 3, base - 12, x + 3, base - 9, pink)
    c.fill_poly(
        [(x - 4, base - 12), (x, base - 15), (x + 4, base - 12)],
        rgb(104, 108, 120),
    )
    # the tall central arch — the loggia the whole facade is built around
    c.fill_rect(x - 1, base - 5, x + 1, base, rgb(96, 52, 56))
    c.set(x - 1, base - 6, rgb(96, 52, 56))
    c.set(x + 1, base - 6, rgb(96, 52, 56))
    c.set(x, base - 7, rgb(96, 52, 56))
    # white-trimmed window rows, two floors, skipping the arch
    for wy in (base - 4, base - 7):
        for wx in range(x - 12, x + 13, 3):
            if abs(wx - x) < 2 and wy > base - 6:
                continue
            c.fill_rect(wx, wy - 1, wx + 1, wy, cream)
    # roofline balustrade studs
    for wx in range(x - 13, x + 14, 2):
        c.set(wx, base - 10, cream)


def draw_teatro_colon(c, x, base):
    """Teatro Colon: the Beaux-Arts opera house — rusticated stone base,
    tall columned portico with arched windows, the great hipped roof mass
    and crown of the stage house above."""
    stone = rgb(222, 208, 178)
    dark = rgb(178, 162, 132)
    slate = rgb(120, 112, 100)
    # rusticated ground floor
    c.fill_rect(x - 13, base - 3, x + 13, base, dark)
    for wx in range(x - 12, x + 13, 3):
        c.set(wx, base - 2, rgb(96, 84, 66))
    # piano nobile: tall arched windows between pilasters
    c.fill_rect(x - 13, base - 9, x + 13, base - 4, stone)
    for wx in range(x - 11, x + 12, 4):
        c.fill_rect(wx, base - 8, wx + 1, base - 5, rgb(72, 64, 54))
        c.set(wx, base - 8, rgb(150, 170, 190))
    # entablature band
    c.line(x - 13, base - 10, x + 13, base - 10, dark)
    # the great hipped roof mass of the auditorium + taller stage house
    c.fill_poly(
        [(x - 12, base - 10), (x - 9, base - 13),
         (x + 9, base - 13), (x + 12, base - 10)],
        slate,
    )
    c.fill_rect(x + 4, base - 16, x + 11, base - 13, rgb(100, 94, 84))
    c.line(x + 4, base - 16, x + 11, base - 16, slate)
    # central pediment crown over the portico
    c.fill_poly([(x - 4, base - 10), (x, base - 13), (x + 4, base - 10)], stone)
    c.set(x, base - 11, dark)


def draw_la_bombonera(c, x, base):
    """La Bombonera: Boca Juniors' steep concrete bowl — the towering flat
    grandstand wall stacked with box rows on one side, the lower curved
    stands falling away on the other, all in blue and yellow."""
    blue = rgb(36, 58, 132)
    yellow = rgb(244, 196, 48)
    concrete = rgb(168, 168, 160)
    # the famous vertical stand: a sheer wall of stacked boxes
    c.fill_rect(x - 12, base - 18, x - 4, base, blue)
    for wy in range(base - 16, base - 1, -4):
        c.line(x - 12, wy, x - 4, wy, yellow)
    c.line(x - 12, base - 18, x - 4, base - 18, yellow)
    # floodlight pylon on the rim
    c.line(x - 8, base - 18, x - 8, base - 23, concrete)
    c.fill_rect(x - 10, base - 24, x - 6, base - 23, rgb(240, 240, 236)
    )
    # lower curved stands stepping down to the right
    for i in range(4):
        step_x = x - 2 + i * 4
        step_h = 13 - i * 3
        shade_i = blue if i % 2 == 0 else rgb(48, 74, 156)
        c.fill_rect(step_x, base - step_h, step_x + 3, base, shade_i)
        c.line(step_x, base - step_h, step_x + 3, base - step_h, yellow)


def draw_puente_mujer(c, x, base):
    """Puente de la Mujer: Calatrava's white harp — a single inclined steel
    mast with cables fanning down to the pivoting pedestrian deck."""
    white = rgb(238, 240, 242)
    steel = rgb(160, 166, 174)
    water = rgb(72, 120, 160)
    # water under the span
    c.line(x - 13, base, x + 13, base, water)
    # the inclined mast: a solid two-pixel white needle leaning right,
    # clearly heavier than the cables so the harp reads
    for i in range(24):
        t = i / 23
        mx = x - 6 + round(t * 8)
        my = base - i
        c.set(mx, my, white)
        c.set(mx + 1, my, white)
    mast_top_x = x + 2
    mast_top_y = base - 23
    # deck: a low horizontal pedestrian span on small piers
    c.line(x - 12, base - 2, x + 10, base - 2, steel)
    c.set(x - 8, base - 1, steel)
    c.set(x + 6, base - 1, steel)
    # sparse cables fanning from the mast tip to the deck — air between
    # them is what makes the harp read as cables, not a sail
    for deck_x in range(x - 10, x + 9, 5):
        c.line(mast_top_x, mast_top_y, deck_x, base - 3, steel)
    # mast base hinge
    c.set(x - 6, base, steel)
    c.set(x - 5, base - 1, steel)


# ---- Saudi Arabia / Riyadh (Western Asia) ------------------------------------


def draw_kingdom_centre_riyadh(c, x, base):
    """Kingdom Centre: the megatall bottle-opener — a tapering blue glass
    shaft whose upper third splits into two curved wings around a tall
    inverted-arch void, closed by the skybridge crown."""
    glass = rgb(104, 154, 188)
    dark = rgb(62, 104, 140)
    light = rgb(166, 205, 224)
    # solid tapering lower shaft
    for i in range(28):
        y = base - i
        half = max(4, 7 - i // 7)
        c.line(x - half, y, x + half, y, glass)
        c.set(x - half, y, dark)
        c.set(x + half, y, dark)
        if i % 6 == 2:
            c.line(x - half + 1, y, x + half - 1, y, light)
    # the split crown: wings curve apart around the great catenary opening,
    # narrow at its lower point and widening as it rises
    for i in range(28, 42):
        y = base - i
        outer = max(3, 6 - (i - 28) // 5)
        inner = min(4, max(0, (i - 29) // 3))
        for sgn in (-1, 1):
            xa = x + sgn * outer
            xb = x + sgn * (inner + 1)
            if sgn < 0:
                c.line(xa, y, xb, y, glass)
                c.set(xa, y, dark)
                c.set(xb, y, light)
            else:
                c.line(xb, y, xa, y, glass)
                c.set(xa, y, dark)
                c.set(xb, y, light)
    # skybridge and crown cap locking the wings together
    c.line(x - 3, base - 38, x + 3, base - 38, rgb(210, 226, 236))
    c.fill_rect(x - 4, base - 44, x + 4, base - 42, glass)
    c.line(x - 4, base - 44, x + 4, base - 44, dark)
    c.fill_rect(x - 2, base - 47, x + 2, base - 45, glass)
    c.line(x, base - 47, x, base - 49, dark)


def draw_masmak_fortress(c, x, base):
    """Masmak Fortress: Riyadh's clay-and-mudbrick stronghold — squat
    tapered corner towers, heavy crenellated ochre walls, and the small
    dark palmwood gate at the center."""
    adobe = rgb(194, 146, 88)
    dark = rgb(148, 104, 58)
    light = rgb(220, 174, 112)
    gate = rgb(68, 48, 34)
    # corner towers first, slightly tapered and taller than the curtain wall
    for tx in (x - 12, x + 12):
        c.fill_rect(tx - 2, base - 14, tx + 2, base, adobe)
        c.fill_rect(tx - 1, base - 16, tx + 1, base - 15, adobe)
        c.line(tx - 2, base - 14, tx - 2, base, dark)
        c.set(tx + 2, base - 6, dark)
        c.set(tx, base - 11, INK)
    # broad curtain wall
    c.fill_rect(x - 11, base - 11, x + 11, base, adobe)
    c.line(x - 11, base - 11, x + 11, base - 11, light)
    c.line(x + 11, base - 11, x + 11, base, dark)
    # crenellated parapet, uneven like the mudbrick original
    for cx in range(x - 10, x + 11, 3):
        c.fill_rect(cx, base - 13, cx + 1, base - 12, adobe)
    # tiny high windows and vertical plaster seams
    for wx in (x - 7, x - 4, x + 4, x + 7):
        c.set(wx, base - 8, INK)
    c.line(x - 8, base - 5, x - 8, base - 2, dark)
    c.line(x + 8, base - 5, x + 8, base - 2, dark)
    # recessed central gate with a shallow pointed head
    c.fill_rect(x - 2, base - 5, x + 2, base, gate)
    c.set(x - 1, base - 6, gate)
    c.set(x + 1, base - 6, gate)
    c.set(x, base - 7, gate)
    c.line(x, base - 5, x, base, light)
    for sy in (base - 4, base - 2):
        c.set(x - 1, sy, GOLD)
        c.set(x + 1, sy, GOLD)


def draw_al_rajhi_mosque(c, x, base):
    """Al Rajhi Grand Mosque: a monumental sandstone prayer hall crowned by
    the broad central dome, with a deep iwan portal and twin pencil
    minarets framing the composition."""
    stone = rgb(218, 190, 146)
    dark = rgb(174, 146, 104)
    dome = rgb(94, 142, 146)
    dd = rgb(66, 108, 114)
    # broad hall and arcaded side wings
    c.fill_rect(x - 13, base - 7, x + 13, base, stone)
    c.line(x - 13, base - 7, x + 13, base - 7, dark)
    for wx in (x - 10, x - 7, x + 7, x + 10):
        c.fill_rect(wx - 1, base - 4, wx, base, INK)
        c.set(wx - 1, base - 5, stone)
    # central iwan rising from the facade
    c.fill_rect(x - 4, base - 12, x + 4, base, stone)
    c.line(x - 4, base - 12, x + 4, base - 12, dark)
    c.fill_rect(x - 2, base - 8, x + 2, base, rgb(54, 58, 62))
    c.set(x - 1, base - 9, rgb(54, 58, 62))
    c.set(x + 1, base - 9, rgb(54, 58, 62))
    # drum and broad central dome
    c.fill_rect(x - 4, base - 14, x + 4, base - 12, stone)
    paint_dome(c, x, base - 14, 5, dome, dd)
    c.line(x, base - 20, x, base - 22, GOLD)
    # twin slim minarets with balconies and sharp caps
    for tx in (x - 15, x + 15):
        c.fill_rect(tx - 1, base - 21, tx + 1, base, stone)
        c.line(tx + 1, base - 21, tx + 1, base, dark)
        c.line(tx - 2, base - 12, tx + 2, base - 12, dark)
        c.line(tx - 2, base - 17, tx + 2, base - 17, dark)
        c.fill_poly([(tx - 1, base - 21), (tx, base - 26), (tx + 1, base - 21)], dd)
        c.set(tx, base - 27, GOLD)


def draw_king_fahd_stadium(c, x, base):
    """King Fahd International Stadium: the desert-tent bowl — a round
    concrete ring beneath the white scalloped membrane roof pulled up by a
    crown of cable masts."""
    concrete = rgb(172, 168, 154)
    dark = rgb(126, 122, 112)
    membrane = rgb(238, 238, 230)
    cable = rgb(104, 108, 112)
    # circular lower bowl
    c.fill_rect(x - 14, base - 5, x + 14, base, concrete)
    c.fill_rect(x - 12, base - 7, x + 12, base - 5, rgb(92, 98, 106))
    c.line(x - 14, base - 3, x + 14, base - 3, dark)
    c.line(x - 14, base, x + 14, base, dark)
    # scalloped membrane rim — repeated tent peaks around the bowl
    for px in range(x - 13, x + 14, 4):
        c.fill_poly(
            [(px - 1, base - 8), (px + 1, base - 11), (px + 3, base - 8)],
            membrane,
        )
    c.line(x - 14, base - 8, x + 14, base - 8, membrane)
    # radial ribs in the fabric
    for px in range(x - 12, x + 13, 4):
        c.line(px, base - 8, px + 1, base - 10, dark)
    # perimeter masts and the cable net that makes the roof read as a tent
    for mx in (x - 13, x - 7, x + 7, x + 13):
        topy = base - 16 if abs(mx - x) > 10 else base - 14
        c.line(mx, base - 5, mx, topy, cable)
        c.line(mx, topy, x + (mx - x) // 2, base - 9, cable)


def draw_al_faisaliah_tower(c, x, base):
    """Al Faisaliah Tower: Riyadh's glass pyramid — a sharply tapering
    faceted shaft carrying the great golden globe just beneath its pointed
    apex."""
    glass = rgb(112, 164, 196)
    dark = rgb(66, 110, 142)
    light = rgb(178, 216, 232)
    gold = rgb(232, 178, 54)
    gd = rgb(184, 132, 34)
    # tapering triangular shaft with bright center spine
    for i in range(36):
        y = base - i
        half = max(1, 7 - i // 5)
        c.line(x - half, y, x + half, y, glass)
        c.set(x - half, y, dark)
        c.set(x + half, y, dark)
        c.set(x, y, light)
        if i % 6 == 0:
            c.line(x - half + 1, y, x + half - 1, y, dark)
    # diagonal facet lines converging toward the apex
    for sy in range(base - 4, base - 31, -6):
        half = max(1, 7 - (base - sy) // 5)
        c.line(x - half + 1, sy, x, sy - 4, dark)
        c.line(x + half - 1, sy, x, sy - 4, dark)
    # the signature golden ball set high in the frame
    c.fill_circle(x, base - 30, 3, gold)
    c.line(x + 1, base - 32, x + 2, base - 28, gd)
    c.set(x - 1, base - 32, rgb(250, 216, 110))
    # needle apex rising out of the globe
    c.line(x, base - 33, x, base - 42, dark)
    c.set(x, base - 43, GOLD)



# ---- Brazil / Sao Paulo (South America) ---------------------------------------


def draw_sao_paulo_cathedral(c, x, base):
    """Sao Paulo Cathedral: neo-gothic twin spires flanking the facade —
    and the signature large green copper dome rising behind the crossing,
    which no other gothic cathedral wears."""
    stone = rgb(206, 196, 172)
    dark = rgb(166, 156, 134)
    copper = rgb(88, 148, 122)
    copper_dark = rgb(64, 116, 96)
    # nave mass
    c.fill_rect(x - 9, base - 7, x + 9, base, stone)
    c.line(x - 9, base - 7, x + 9, base - 7, dark)
    # twin spired towers
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 16, tx + 3, base, stone)
        c.line(tx, base - 16, tx, base, dark)
        c.line(tx + 3, base - 16, tx + 3, base, dark)
        c.fill_rect(tx, base - 12, tx + 1, base - 10, INK)
        c.fill_poly(
            [(tx - 1, base - 16), (tx + 1, base - 23), (tx + 4, base - 16)],
            stone,
        )
        c.line(tx + 1, base - 23, tx + 1, base - 25, dark)
    # great arched portal and rose window between the towers
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.fill_circle(x, base - 8, 2, INK)
    c.set(x, base - 8, rgb(150, 170, 196))
    # the green copper dome on its drum — the signature
    c.fill_rect(x - 3, base - 13, x + 3, base - 8, stone)
    c.fill_circle(x, base - 15, 4, copper)
    c.fill_rect(x - 4, base - 14, x + 4, base - 13, copper_dark)
    c.line(x, base - 19, x, base - 21, copper_dark)
    c.set(x, base - 22, GOLD)


def draw_obelisk_sao_paulo(c, x, base):
    """Obelisk of Sao Paulo in Ibirapuera: the tallest plain obelisk in
    Brazil — a severe tapering travertine shaft with a small stepped
    pedestal and an austere flat cap."""
    stone = rgb(216, 204, 184)
    dark = rgb(176, 162, 140)
    height = 34
    top = base - height
    # stepped pedestal
    c.fill_rect(x - 3, base - 1, x + 3, base, dark)
    c.fill_rect(x - 2, base - 3, x + 2, base - 2, stone)
    # tall plain shaft, barely tapering — the monument is austere
    for i in range(4, height - 2):
        y = base - i
        half = 2 if i < 22 else 1
        c.line(x - half, y, x + half, y, stone)
        c.set(x - half, y, dark)
        c.set(x + half, y, dark)
    # flat cap with the slightest pyramidion
    c.fill_poly([(x - 1, top + 2), (x, top), (x + 1, top + 2)], stone)


def draw_morumbi(c, x, base):
    """Estadio do Morumbi: the great concrete oval — sweeping roof ring
    floating over continuous tier bands, red-painted end caps, tall
    floodlight masts at the corners."""
    concrete = rgb(196, 192, 182)
    dark = rgb(150, 146, 136)
    red = rgb(196, 50, 44)
    # continuous tier bands
    c.fill_rect(x - 15, base - 8, x + 15, base, concrete)
    c.line(x - 15, base - 3, x + 15, base - 3, dark)
    c.line(x - 15, base - 5, x + 15, base - 5, dark)
    # the sweeping oval roof ring cantilevering over the tiers
    c.fill_poly(
        [(x - 16, base - 12), (x - 13, base - 8), (x + 13, base - 8),
         (x + 16, base - 12), (x + 14, base - 13), (x - 14, base - 13)],
        rgb(226, 224, 216),
    )
    c.line(x - 14, base - 13, x + 14, base - 13, dark)
    # red end caps — Sao Paulo FC colours
    c.fill_rect(x - 16, base - 8, x - 14, base, red)
    c.fill_rect(x + 14, base - 8, x + 16, base, red)
    # corner floodlight masts
    for fx in (x - 18, x + 18):
        c.line(fx, base, fx, base - 17, dark)
        c.fill_rect(fx - 1, base - 19, fx + 1, base - 17, rgb(240, 240, 236))


def draw_masp(c, x, base):
    """MASP: Lina Bo Bardi's icon — a glass-and-concrete body suspended in
    mid-air inside a monumental red portal frame, the entire ground floor
    left open as the famous clear span over the avenue."""
    red = rgb(202, 48, 44)
    red_dark = rgb(156, 34, 34)
    glass = rgb(168, 196, 210)
    concrete = rgb(196, 196, 190)
    # the four red legs: two massive transverse beams on two rows of pillars
    for px_ in (x - 11, x + 9):
        c.fill_rect(px_, base - 12, px_ + 2, base, red)
    # suspended body floating clear of the ground — the void is the point
    body_top = base - 17
    # upper and lower red longitudinal beams clamping the body
    c.fill_rect(x - 13, body_top, x + 13, body_top + 1, red)
    c.fill_rect(x - 13, base - 13, x + 13, base - 12, red_dark)
    # glass body between the beams with its concrete side panels
    c.fill_rect(x - 12, base - 15, x + 12, base - 14, glass)
    c.fill_rect(x - 13, base - 15, x - 12, base - 13, concrete)
    c.fill_rect(x + 12, base - 15, x + 13, base - 13, concrete)
    # glazing bar rhythm
    for wx in range(x - 10, x + 11, 3):
        c.set(wx, base - 15, rgb(220, 232, 238))


def draw_mosteiro_sao_bento(c, x, base):
    """Mosteiro de Sao Bento: the mannerist abbey church — twin squat
    ornate towers with rounded cupolas flanking a tall central gable,
    cream plaster over stone trim."""
    cream = rgb(228, 216, 190)
    dark = rgb(184, 170, 144)
    slate = rgb(120, 108, 96)
    # main facade block
    c.fill_rect(x - 10, base - 10, x + 10, base, cream)
    c.line(x - 10, base, x + 10, base, dark)
    # twin towers with arched belfry openings and cupola caps
    for tx in (x - 9, x + 6):
        c.fill_rect(tx, base - 14, tx + 3, base, cream)
        c.line(tx, base - 14, tx, base, dark)
        c.fill_rect(tx, base - 13, tx + 1, base - 11, INK)
        c.fill_circle(tx + 1, base - 16, 2, slate)
        c.set(tx + 1, base - 18, dark)
    # tall central gable with its curved mannerist silhouette
    c.fill_poly(
        [(x - 4, base - 10), (x - 3, base - 13), (x, base - 15),
         (x + 3, base - 13), (x + 4, base - 10)],
        cream,
    )
    c.line(x, base - 15, x, base - 17, dark)
    c.set(x, base - 18, GOLD)
    # great round-arched portal and the choir window above
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.set(x, base - 4, INK)
    c.fill_circle(x, base - 8, 1, INK)
    c.set(x, base - 8, rgb(150, 170, 196))


BESPOKE_LANDMARKS = {
    "sao-paulo": [
        ("sao-paulo-cathedral", draw_sao_paulo_cathedral, 20),
        ("obelisk-of-sao-paulo", draw_obelisk_sao_paulo, 56),
        ("estadio-do-morumbi", draw_morumbi, 94),
        ("sao-paulo-museum-of-art", draw_masp, 130),
        ("mosteiro-de-sao-bento", draw_mosteiro_sao_bento, 162),
    ],
    "amsterdam": [
        ("rijksmuseum", draw_rijksmuseum, 20),
        ("westerkerk", draw_westerkerk, 56),
        ("royal-palace-of-amsterdam", draw_royal_palace_amsterdam, 94),
        ("magere-brug", draw_magere_brug, 130),
        ("johan-cruyff-arena", draw_johan_cruyff_arena, 162),
    ],
    "riyadh": [
        ("kingdom-centre-tower", draw_kingdom_centre_riyadh, 20),
        ("masmak-fortress", draw_masmak_fortress, 56),
        ("al-rajhi-grand-mosque", draw_al_rajhi_mosque, 94),
        ("king-fahd-stadium", draw_king_fahd_stadium, 130),
        ("al-faisaliah-tower", draw_al_faisaliah_tower, 162),
    ],
    "madrid": [
        ("royal-palace-of-madrid", draw_royal_palace_madrid, 20),
        ("museo-del-prado", draw_prado, 56),
        ("santiago-bernabeu-stadium", draw_bernabeu, 94),
        ("almudena-cathedral", draw_almudena, 130),
        ("puerta-de-alcala", draw_puerta_de_alcala, 162),
    ],
    "buenos-aires": [
        ("obelisco-de-buenos-aires", draw_obelisco, 20),
        ("casa-rosada", draw_casa_rosada, 56),
        ("teatro-colon", draw_teatro_colon, 94),
        ("la-bombonera", draw_la_bombonera, 130),
        ("puente-de-la-mujer", draw_puente_mujer, 162),
    ],
    "bangkok": [
        ("grand-palace-bangkok", draw_grand_palace_bangkok, 20),
        ("wat-arun", draw_wat_arun, 56),
        ("wat-pho", draw_wat_pho, 94),
        ("wat-saket-golden-mount", draw_wat_saket, 130),
        ("rajamangala-stadium", draw_rajamangala, 162),
    ],
    "istanbul": [
        ("hagia-sophia", draw_hagia_sophia, 20),
        ("blue-mosque", draw_blue_mosque, 56),
        ("galata-tower", draw_galata_tower, 94),
        ("topkapi-palace", draw_topkapi, 130),
        ("maiden-s-tower", draw_maidens_tower, 162),
    ],
    "seoul": [
        ("n-seoul-tower", draw_n_seoul_tower, 20),
        ("gyeongbokgung", draw_gyeongbokgung, 56),
        ("changdeokgung", draw_changdeokgung, 94),
        ("namdaemun", draw_namdaemun, 130),
        ("seoul-world-cup-stadium", draw_seoul_world_cup_stadium, 162),
    ],
    "singapore": [
        ("marina-bay-sands", draw_marina_bay_sands, 20),
        ("merlion", draw_merlion, 56),
        ("sultan-mosque-singapore", draw_sultan_mosque, 94),
        ("thian-hock-keng", draw_thian_hock_keng, 130),
        ("singapore-national-stadium", draw_singapore_national_stadium, 162),
    ],
    "shanghai": [
        ("oriental-pearl-tower", draw_oriental_pearl, 20),
        ("shanghai-tower", draw_shanghai_tower, 56),
        ("yu-garden-temple", draw_yu_garden, 94),
        ("jing-an-temple", draw_jingan_temple, 130),
        ("shanghai-stadium", draw_shanghai_stadium, 162),
    ],
    "berlin": [
        ("brandenburg-gate", draw_brandenburg_gate, 20),
        ("reichstag", draw_reichstag, 56),
        ("berlin-television-tower", draw_berlin_tv_tower, 94),
        ("berliner-dom", draw_berliner_dom, 130),
        ("kaiser-wilhelm-memorial-church", draw_kaiser_wilhelm_church, 162),
    ],
    "beijing": [
        ("temple-of-heaven", draw_temple_of_heaven, 20),
        ("forbidden-city-palace", draw_forbidden_city_palace, 56),
        ("tiananmen-gate", draw_tiananmen_gate, 94),
        ("beijing-national-stadium", draw_birds_nest, 130),
        ("cctv-headquarters", draw_cctv_headquarters, 162),
    ],
    "new-york-city": [
        ("statue-of-liberty", draw_statue_of_liberty, 18),
        ("empire-state-building", draw_empire_state, 55),
        ("chrysler-building", draw_chrysler_building, 95),
        ("brooklyn-bridge", draw_brooklyn_bridge, 128),
        ("one-world-trade-center", draw_one_world_trade, 164),
    ],
    "toronto": [
        ("cn-tower", draw_cn_tower, 20),
        ("rogers-centre", draw_rogers_centre, 56),
        ("casa-loma", draw_casa_loma, 92),
        ("toronto-city-hall", draw_toronto_city_hall, 128),
        ("royal-ontario-museum", draw_royal_ontario_museum, 160),
    ],
    "guatemala-city": [
        ("palacio-nacional-de-la-cultura", draw_palacio_nacional_gt, 20),
        ("catedral-metropolitana-de-guatemala", draw_catedral_guatemala, 56),
        ("torre-del-reformador", draw_torre_reformador, 92),
        ("mapa-en-relieve", draw_mapa_en_relieve, 128),
        ("teatro-nacional-miguel-angel-asturias", draw_teatro_nacional_gt, 160),
    ],
    "belmopan": [
        ("national-assembly-of-belize", draw_belize_assembly, 20),
        ("independence-plaza", draw_independence_plaza_bz, 56),
        ("st-paul-s-anglican-cathedral-belmopan", draw_st_pauls_belmopan, 92),
        ("belmopan-civic-center", draw_civic_center_bz, 128),
        ("guanacaste-park-monument-tree", draw_guanacaste_park, 160),
    ],
    "san-salvador": [
        ("monumento-al-divino-salvador-del-mundo", draw_divino_salvador, 20),
        ("catedral-metropolitana-de-san-salvador", draw_catedral_san_salvador, 56),
        ("palacio-nacional-de-el-salvador", draw_palacio_nacional_sv, 92),
        ("teatro-nacional-de-san-salvador", draw_teatro_nacional_sv, 128),
        ("iglesia-el-rosario", draw_iglesia_rosario, 160),
    ],
    "tegucigalpa": [
        ("basilica-de-suyapa", draw_basilica_suyapa, 20),
        ("catedral-de-san-miguel-arcangel", draw_catedral_tegucigalpa, 56),
        ("palacio-legislativo-de-honduras", draw_palacio_legislativo_hn, 92),
        ("cristo-de-el-picacho", draw_cristo_picacho, 128),
        ("teatro-nacional-manuel-bonilla", draw_teatro_bonilla, 160),
    ],
    "managua": [
        ("antigua-catedral-de-managua", draw_vieja_catedral_ni, 20),
        ("catedral-metropolitana-de-managua", draw_nueva_catedral_ni, 56),
        ("palacio-de-la-cultura-managua", draw_palacio_cultura_ni, 92),
        ("teatro-nacional-ruben-dario", draw_teatro_ruben_dario, 128),
        ("monumento-a-ruben-dario", draw_monumento_dario, 160),
    ],
    "san-jose": [
        ("teatro-nacional-de-costa-rica", draw_teatro_nacional_cr, 20),
        ("catedral-metropolitana-de-san-jose", draw_catedral_san_jose_cr, 56),
        ("museo-nacional-de-costa-rica", draw_museo_nacional_cr, 92),
        ("edificio-metalico", draw_edificio_metalico, 128),
        ("estadio-nacional-de-costa-rica", draw_estadio_nacional_cr, 160),
    ],
    "panama-city": [
        ("biomuseo", draw_biomuseo, 20),
        ("f-f-tower", draw_ff_tower, 56),
        ("catedral-basilica-santa-maria-la-antigua", draw_catedral_panama, 92),
        ("torre-de-panama-viejo", draw_panama_viejo, 128),
        ("panama-canal-administration-building", draw_canal_admin, 160),
    ],
    "kingston": [
        ("devon-house", draw_devon_house, 20),
        ("holy-trinity-cathedral-kingston", draw_holy_trinity_jm, 56),
        ("ward-theatre", draw_ward_theatre, 92),
        ("national-heroes-park-monument", draw_heroes_monument_jm, 128),
        ("bob-marley-museum", draw_bob_marley_museum, 160),
    ],
    "port-au-prince": [
        ("marche-en-fer", draw_marche_en_fer, 20),
        ("cathedrale-notre-dame-de-port-au-prince", draw_cathedrale_pap, 56),
        ("palais-national", draw_palais_national_ht, 92),
        ("mupanah", draw_mupanah, 128),
        ("monument-aux-vertieres", draw_monument_vertieres, 160),
    ],
    "santo-domingo": [
        ("alcazar-de-colon", draw_alcazar_colon, 20),
        ("catedral-primada-de-america", draw_catedral_primada, 56),
        ("faro-a-colon", draw_faro_colon, 92),
        ("fortaleza-ozama", draw_fortaleza_ozama, 128),
        ("panteon-nacional-de-la-republica-dominicana", draw_panteon_nacional_do, 160),
    ],
    "nassau": [
        ("queen-s-staircase", draw_queens_staircase, 20),
        ("fort-fincastle", draw_fort_fincastle, 56),
        ("parliament-square-nassau", draw_parliament_nassau, 92),
        ("government-house-nassau", draw_government_house_bs, 128),
        ("atlantis-royal-towers", draw_atlantis_towers, 160),
    ],
    "port-of-spain": [
        ("red-house-trinidad", draw_red_house_tt, 20),
        ("queen-s-royal-college", draw_queens_royal_college, 56),
        ("national-academy-for-the-performing-arts-trinidad", draw_napa_tt, 92),
        (
            "cathedral-of-the-immaculate-conception-port-of-spain",
            draw_cathedral_conception_tt,
            128,
        ),
        ("whitehall", draw_magnificent_seven, 160),
    ],
    "bridgetown": [
        ("parliament-buildings-barbados", draw_parliament_barbados, 20),
        ("st-michael-s-cathedral-barbados", draw_st_michaels_bb, 56),
        ("independence-arch-bridgetown", draw_independence_arch_bb, 92),
        ("chamberlain-bridge", draw_chamberlain_bridge_bb, 128),
        ("garrison-savannah-clock-tower", draw_garrison_clocktower_bb, 160),
    ],
    "saint-john-s": [
        ("st-john-s-cathedral-antigua", draw_st_johns_cathedral_ag, 20),
        ("museum-of-antigua-and-barbuda", draw_museum_antigua, 56),
        ("government-house-antigua", draw_government_house_ag, 92),
        ("fort-james-antigua", draw_fort_james_ag, 128),
        ("cathedral-of-the-holy-family", draw_cathedral_holy_family_ag, 160),
    ],
    "roseau": [
        ("roseau-cathedral", draw_roseau_cathedral, 20),
        ("dominica-museum", draw_dominica_museum, 56),
        ("fort-young", draw_fort_young_dm, 92),
        ("roseau-bayfront-bandstand", draw_bayfront_roseau, 128),
        ("morne-bruce-cross", draw_morne_bruce_cross, 160),
    ],
    "saint-george-s": [
        ("fort-george-grenada", draw_fort_george_gd, 20),
        ("cathedral-of-the-immaculate-conception-grenada", draw_cathedral_grenada, 56),
        ("st-george-s-market-square", draw_market_square_gd, 92),
        ("grenada-national-museum", draw_national_museum_gd, 128),
        ("sendall-tunnel", draw_sendall_tunnel_gd, 160),
    ],
    "basseterre": [
        ("berkeley-memorial", draw_berkeley_memorial, 20),
        ("independence-square-basseterre", draw_independence_square_kn, 56),
        ("st-george-s-anglican-church-basseterre", draw_st_georges_basseterre, 92),
        (
            "immaculate-conception-cathedral-basseterre",
            draw_immaculate_conception_kn,
            128,
        ),
        ("national-museum-basseterre", draw_treasury_basseterre, 160),
    ],
    "castries": [
        (
            "cathedral-basilica-of-the-immaculate-conception-castries",
            draw_castries_cathedral,
            20,
        ),
        ("derek-walcott-square", draw_derek_walcott_square, 56),
        ("castries-market", draw_castries_market, 92),
        ("government-house-saint-lucia", draw_government_house_lc, 128),
        ("morne-fortune-battery", draw_morne_fortune_lc, 160),
    ],
    "kingstown": [
        ("st-george-s-cathedral-kingstown", draw_st_georges_kingstown, 20),
        ("cathedral-of-the-assumption-kingstown", draw_cathedral_assumption_vc, 56),
        ("kingstown-market-building", draw_kingstown_market_vc, 92),
        ("kingstown-methodist-church", draw_methodist_kingstown, 128),
        ("botanic-gardens-gatehouse-kingstown", draw_botanic_gatehouse_vc, 160),
    ],
    "dallas": [
        ("reunion-tower", draw_reunion_tower, 90),
    ],
    "cairo": [
        ("great-pyramid-of-giza", draw_great_pyramid, 24),
        ("great-sphinx-of-giza", draw_great_sphinx, 52),
        ("sultan-hassan-mosque", draw_sultan_hassan, 95),
        ("mosque-of-muhammad-ali", draw_muhammad_ali_mosque, 130),
        ("cairo-tower", draw_cairo_tower, 162),
    ],
    "accra": [
        ("independence-arch", draw_independence_arch, 22),
        ("national-theatre-of-ghana", draw_national_theatre_ghana, 58),
        ("osu-castle", draw_osu_castle, 92),
        ("jamestown-lighthouse", draw_jamestown_lighthouse, 124),
        ("kwame-nkrumah-mausoleum", draw_nkrumah_mausoleum, 158),
    ],
    "nairobi": [
        ("times-tower", draw_times_tower, 24),
        ("jamia-mosque", draw_jamia_mosque, 62),
        ("parliament-buildings", draw_parliament_nairobi, 100),
        ("uhuru-gardens-monument", draw_uhuru_monument, 136),
        ("kenyatta-international-convention-centre", draw_kicc, 164),
    ],
    "kinshasa": [
        ("palais-de-la-nation", draw_palais_nation, 24),
        ("basilique-sainte-anne-du-congo", draw_sainte_anne, 60),
        ("stade-des-martyrs", draw_stade_martyrs, 100),
        ("kinshasa-democratic-republic-of-the-congo-temple", draw_kinshasa_temple, 134),
        ("tour-de-l-echangeur", draw_echangeur_tower, 166),
    ],
    "johannesburg": [
        ("nelson-mandela-bridge", draw_mandela_bridge, 24),
        ("soccer-city", draw_soccer_city, 60),
        ("ponte-city", draw_ponte_city, 96),
        ("carlton-centre", draw_carlton_centre, 128),
        ("hillbrow-tower", draw_hillbrow_tower, 162),
    ],
    "mexico-city": [
        ("torre-latinoamericana", draw_torre_latinoamericana, 22),
        ("palacio-de-bellas-artes", draw_bellas_artes, 58),
        ("basilica-of-our-lady-of-guadalupe", draw_basilica_guadalupe, 95),
        ("angel-de-la-independencia", draw_angel_independencia, 130),
        ("museo-soumaya", draw_museo_soumaya, 162),
    ],
    "havana": [
        ("el-capitolio", draw_capitolio_havana, 22),
        ("morro-castle-havana", draw_morro_castle, 58),
        ("gran-teatro-de-la-habana", draw_gran_teatro, 95),
        ("hotel-nacional-de-cuba", draw_hotel_nacional, 130),
        ("jose-marti-memorial", draw_jose_marti_memorial, 162),
    ],
    "rio-de-janeiro": [
        ("christ-the-redeemer", draw_christ_redeemer, 22),
        ("sugarloaf-mountain", draw_sugarloaf, 58),
        ("rio-de-janeiro-cathedral", draw_rio_cathedral, 95),
        ("maracana-stadium", draw_maracana, 130),
        ("museum-of-tomorrow", draw_museum_of_tomorrow, 162),
    ],
    "sydney": [
        ("sydney-opera-house", draw_sydney_opera_house, 22),
        ("sydney-harbour-bridge", draw_sydney_harbour_bridge, 58),
        ("sydney-tower", draw_sydney_tower, 95),
        ("st-mary-s-cathedral-sydney", draw_st_marys_sydney, 130),
        ("sydney-town-hall", draw_sydney_town_hall, 162),
    ],
    "port-moresby": [
        ("national-parliament-house-papua-new-guinea", draw_png_parliament, 22),
        (
            "national-museum-and-art-gallery-papua-new-guinea",
            draw_national_museum_png,
            58,
        ),
        ("brian-bell-plaza", draw_port_moresby_tower, 95),
        ("bisini-parade-sports-complex", draw_elo_beach_pec, 130),
        ("koki-fish-market", draw_koki_stilt_village, 162),
    ],
    "ngerulmud": [
        ("capitol-of-palau", draw_palau_capitol, 22),
        ("bai-ra-rengarairrai", draw_palau_bai, 58),
        ("koror-babeldaob-bridge", draw_kb_bridge, 95),
        ("belau-national-museum", draw_belau_museum, 130),
        ("japanese-memorial-palau", draw_japanese_memorial, 162),
    ],
    "apia": [
        ("immaculate-conception-cathedral-apia", draw_immaculate_conception, 22),
        ("samoa-parliament-house", draw_samoa_parliament_fale, 58),
        ("vailima-robert-louis-stevenson-museum", draw_robert_louis_stevenson, 95),
        ("apia-clock-tower", draw_apia_clocktower, 130),
        ("bahai-house-of-worship-samoa", draw_bahai_samoa, 162),
    ],
    "paris": [
        ("eiffel-tower", draw_eiffel_tower, 22),
        ("arc-de-triomphe", draw_arc_de_triomphe, 58),
        ("sacre-coeur-basilica", draw_sacre_coeur, 95),
        ("notre-dame-de-paris", draw_notre_dame_paris, 130),
        ("grande-arche", draw_grande_arche, 162),
    ],
    "rome": [
        ("colosseum", draw_colosseum, 22),
        ("st-peter-s-basilica", draw_st_peters, 58),
        ("pantheon-rome", draw_pantheon_rome, 95),
        ("castel-sant-angelo", draw_castel_santangelo, 130),
        ("altare-della-patria", draw_vittoriano, 162),
    ],
    "moscow": [
        ("saint-basil-s-cathedral", draw_st_basils, 22),
        ("spasskaya-tower", draw_spasskaya_tower, 58),
        ("moscow-state-university-main-building", draw_moscow_state_university, 95),
        ("ostankino-tower", draw_ostankino, 130),
        ("cathedral-of-christ-the-savior", draw_christ_savior, 162),
    ],
    "london": [
        ("big-ben", draw_big_ben, 22),
        ("tower-bridge", draw_tower_bridge, 58),
        ("wembley-stadium", draw_wembley, 95),
        ("westminster-abbey", draw_westminster_abbey, 130),
        ("emirates-stadium", draw_emirates_stadium, 162),
    ],
    "ho-chi-minh-city": [
        ("notre-dame-cathedral-basilica", draw_notre_dame_saigon, 20),
        ("independence-palace", draw_independence_palace, 54),
        ("ben-thanh-market", draw_ben_thanh_market, 95),
        ("bitexco-financial-tower", draw_bitexco_tower, 138),
        ("landmark-81", draw_landmark81, 166),
    ],
}


def load_bespoke_modules():
    """Load per-city portrait modules from scripts/generate.

    Each module is named for its city id and exposes LANDMARKS as
    (landmark slug, draw function, x position) triples. Loading them here
    keeps new city work out of this shared file.
    """
    import importlib.util

    module_dir = Path(__file__).resolve().parent / "generate"
    if not module_dir.exists():
        return
    for path in sorted(module_dir.glob("*.py")):
        if path.name == "__init__.py":
            continue
        module_name = f"awesome_cities_generate_{path.stem.replace('-', '_')}"
        spec = importlib.util.spec_from_file_location(module_name, path)
        if spec is None or spec.loader is None:
            continue
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        landmarks = getattr(module, "LANDMARKS", None)
        if landmarks:
            city_id = getattr(module, "CITY_ID", path.stem.replace("_", "-"))
            BESPOKE_LANDMARKS[city_id] = list(landmarks)


load_bespoke_modules()


_FEATURE_SPANS = {}


def feature_span(feature):
    """Horizontal extent of an archetype relative to its draw center, measured
    once from real pixels — the overlap-avoidance oracle. Deterministic: the
    measurement rng is fixed, and archetype geometry does not vary with rng."""
    if feature not in _FEATURE_SPANS:
        probe = Canvas()
        rng = random.Random(f"measure:{feature}")
        FEATURES[feature](probe, W // 2, BASE_Y, rng)
        xs = [
            x
            for y in range(60)
            for x in range(W)
            if probe.pixels[(y * W + x) * 4 + 3] > 0
        ]
        center = W // 2
        _FEATURE_SPANS[feature] = (
            (min(xs) - center, max(xs) - center) if xs else (-5, 5)
        )
    return _FEATURE_SPANS[feature]


def positions_for(count, features=None):
    """Width-aware slot layout. Wide monuments — stadiums, bridges, palaces,
    up to 49px across — get the separation their pixels need instead of the
    fixed 36px slots that let neighbors bleed into each other. The strip is
    packed at a minimum gap, then the slack is spread evenly into the gaps so
    the composition fills the frame edge-to-edge. When the caller passes only
    a count (no measured features) the historic even spread applies."""
    if features:
        spans = [feature_span(f) for f in features]
        n = len(features)
        margin = 2
        for gap in (4, 3, 2, 1, 0):
            total = spans[0][1] - spans[0][0]
            for i in range(1, n):
                total += spans[i][1] - spans[i][0] + gap
            avail = W - 2 * margin
            if total <= avail:
                extra = avail - total
                stretch = extra / (n - 1) if n > 1 else 0
                centers = [margin - spans[0][0]]
                for i in range(1, n):
                    centers.append(
                        centers[-1] + spans[i - 1][1] - spans[i][0] + gap + stretch
                    )
                return [max(1, min(W - 2, round(x))) for x in centers]
        # even zero-gap packing overflows (five very wide monuments): accept
        # the packed strip, cropped at the frame edges
        centers = [margin - spans[0][0]]
        for i in range(1, n):
            centers.append(centers[-1] + spans[i - 1][1] - spans[i][0])
        return [max(1, min(W - 2, round(x))) for x in centers]
    if count == 1:
        return [90]
    if count == 2:
        return [58, 122]
    if count == 3:
        return [36, 90, 144]
    if count == 4:
        return [28, 70, 112, 154]
    return [20, 56, 92, 128, 160][:count]


def render_capital(
    country, capital, env, feature_names, region="", code="", city_id=""
):
    rng = random.Random(f"{country}:{capital}")
    c = Canvas()
    features = []
    if city_id not in BESPOKE_LANDMARKS:
        for name in feature_names:
            canonical = canonical_feature(name)
            if canonical not in features:
                features.append(canonical)
    positions = positions_for(len(features), features) if features else []
    draw_backdrop(c, env, rng)
    draw_skyline(c, env, feature_names, rng, landmark_xs=positions or None)
    draw_foreground(c, env, rng)

    if city_id in BESPOKE_LANDMARKS:
        for _slug, draw, x in BESPOKE_LANDMARKS[city_id]:
            draw(c, x, BASE_Y)
    else:
        for feature, x in zip(features, positions, strict=False):
            FEATURES[feature](c, x, BASE_Y, rng)

    draw_sprites(c, code, region, env, rng)

    return c


def validate_capitals():
    errors = []
    if len(CAPITALS) != 195:
        errors.append(f"expected 195 capitals, found {len(CAPITALS)}")
    countries = [row[0] for row in CAPITALS]
    capitals = [row[1] for row in CAPITALS]
    if len(countries) != len(set(countries)):
        errors.append("duplicate countries in CAPITALS")
    if len(capitals) != len(set(capitals)):
        errors.append("duplicate capitals in CAPITALS")
    expected_countries = set(countries)
    mapped_countries = set(COUNTRY_TO_CONTINENT)
    if expected_countries != mapped_countries:
        missing = sorted(expected_countries - mapped_countries)
        unexpected = sorted(mapped_countries - expected_countries)
        errors.append(
            f"continent mapping mismatch missing={missing} unexpected={unexpected}"
        )
    for country, capital, _env, feature_names in CAPITALS:
        for feature in feature_names:
            canonical = canonical_feature(feature)
            if canonical not in FEATURES:
                errors.append(f"{country}/{capital}: unknown feature {feature}")
    valid_ids = {row["id"] for row in load_cities()}
    for city_id in BESPOKE_LANDMARKS:
        if city_id not in valid_ids:
            errors.append(f"BESPOKE_LANDMARKS key missing from cities.csv: {city_id}")
    for city_id, features in CITY_LANDMARKS.items():
        if city_id not in valid_ids:
            errors.append(f"CITY_LANDMARKS key missing from cities.csv: {city_id}")
        for feature in features:
            if canonical_feature(feature) not in FEATURES:
                errors.append(f"CITY_LANDMARKS {city_id}: unknown feature {feature}")
    if errors:
        raise SystemExit("\n".join(errors))


DATA_DIR = (ROOT / ".." / ".." / "data" / "csv").resolve()


# Street-life sprites: vehicles and street furniture chosen per country with a
# regional fallback, so a scene reads as Bangkok (tuktuk), London (double-decker
# and phone box), Tokyo (vending machine) or New York (yellow taxi, hydrant).
COUNTRY_VEHICLES = {
    "GB": ["doubledecker", "taxi", "car"],
    "US": ["taxi", "car", "motorcycle", "pickup"],
    "CA": ["car", "pickup"],
    "MX": ["bus", "pickup", "taxi"],
    "TH": ["tuktuk", "motorcycle", "scooter"],
    "KH": ["tuktuk", "scooter"],
    "LA": ["tuktuk", "scooter"],
    "VN": ["scooter", "motorcycle", "bicycle"],
    "ID": ["scooter", "motorcycle", "tuktuk"],
    "MY": ["scooter", "car"],
    "PH": ["jeepney", "scooter"],
    "IN": ["rickshaw", "motorcycle", "scooter", "bus"],
    "PK": ["rickshaw", "bus"],
    "BD": ["rickshaw", "bus"],
    "LK": ["tuktuk", "bus"],
    "NP": ["rickshaw", "bus"],
    "JP": ["taxi", "bicycle", "car"],
    "KR": ["taxi", "bus", "car"],
    "CN": ["bus", "bicycle", "scooter"],
    "NL": ["bicycle", "tram", "car"],
    "DK": ["bicycle", "car"],
    "BE": ["tram", "bicycle"],
    "IT": ["scooter", "motorcycle", "car"],
    "GR": ["scooter", "car"],
    "ES": ["scooter", "car", "bus"],
    "PT": ["scooter", "tram"],
    "DE": ["tram", "car", "bus"],
    "AT": ["tram", "car"],
    "CH": ["tram", "car"],
    "PL": ["tram", "car", "bus"],
    "CZ": ["tram", "car"],
    "HU": ["tram", "bus"],
    "HR": ["tram", "car"],
    "RS": ["tram", "bus"],
    "FR": ["car", "scooter", "bus"],
    "AU": ["car", "pickup", "bus"],
    "NZ": ["car", "bus"],
    "AE": ["car", "pickup"],
    "SA": ["pickup", "car"],
    "QA": ["car", "pickup"],
    "EG": ["bus", "tuktuk", "car"],
    "MA": ["car", "bus", "scooter"],
    "BR": ["bus", "car", "motorcycle", "scooter"],
    "AR": ["bus", "car"],
}

REGION_VEHICLES = {
    "Western Europe": ["car", "tram", "bus"],
    "Northern Europe": ["car", "bicycle", "bus"],
    "Southern Europe": ["scooter", "car", "bus"],
    "Eastern Europe": ["tram", "bus", "car"],
    "Western Asia": ["car", "pickup"],
    "Central Asia": ["bus", "car"],
    "Southern Asia": ["rickshaw", "bus", "scooter"],
    "East Asia": ["bus", "bicycle", "taxi"],
    "Southeast Asia": ["scooter", "motorcycle", "tuktuk", "bus"],
    "Northern Africa": ["bus", "car", "pickup"],
    "Western Africa": ["bus", "pickup"],
    "Eastern Africa": ["bus", "pickup"],
    "Middle Africa": ["bus", "pickup"],
    "Southern Africa": ["bus", "car"],
    "Caribbean": ["bus", "car"],
    "Central America": ["bus", "pickup"],
    "South America": ["bus", "car"],
    "Northern America": ["taxi", "car", "pickup"],
    "Australia and New Zealand": ["car", "pickup", "bus"],
    "Melanesia": ["car", "pickup"],
    "Micronesia": ["car"],
    "Polynesia": ["car"],
}

COUNTRY_STREET = {
    "GB": ["phonebox", "postbox_red", "streetlamp", "bench"],
    "IE": ["postbox_red", "streetlamp"],
    "US": ["hydrant", "postbox_blue", "trafficlight", "flagpole", "bin"],
    "CA": ["postbox_red", "trafficlight"],
    "JP": ["vendingmachine", "trafficlight", "streetlamp", "bin"],
    "KR": ["vendingmachine", "trafficlight"],
    "CN": ["lantern", "trafficlight"],
    "HK": ["trafficlight", "streetlamp"],
    "TW": ["lantern", "trafficlight"],
    "DE": ["postbox_yellow", "trafficlight"],
    "FR": ["streetlamp", "trafficlight", "bench", "fountain"],
    "IT": ["streetlamp", "postbox_red"],
    "ES": ["postbox_yellow", "streetlamp"],
    "AU": ["postbox_red", "streetlamp"],
    "NZ": ["postbox_red", "streetlamp"],
}

REGION_STREET = {
    "Western Europe": [
        "postbox_yellow",
        "trafficlight",
        "streetlamp",
        "bench",
        "fountain",
    ],
    "Northern Europe": ["streetlamp", "trafficlight", "bench", "bin"],
    "Southern Europe": ["streetlamp", "postbox_yellow", "fountain", "bench"],
    "Eastern Europe": ["streetlamp", "trafficlight"],
    "Western Asia": ["streetlamp", "trafficlight", "flagpole"],
    "Central Asia": ["streetlamp"],
    "Southern Asia": ["streetlamp", "trafficlight"],
    "East Asia": ["lantern", "trafficlight", "bin"],
    "Southeast Asia": ["streetlamp", "trafficlight", "signpost"],
    "Northern Africa": ["streetlamp"],
    "Western Africa": ["streetlamp"],
    "Eastern Africa": ["streetlamp"],
    "Middle Africa": ["streetlamp"],
    "Southern Africa": ["trafficlight", "streetlamp"],
    "Caribbean": ["streetlamp"],
    "Central America": ["streetlamp", "trafficlight"],
    "South America": ["trafficlight", "streetlamp"],
    "Northern America": ["hydrant", "trafficlight", "streetlamp", "bin", "signpost"],
    "Australia and New Zealand": ["postbox_red", "streetlamp", "bench", "bin"],
    "Melanesia": ["streetlamp"],
    "Micronesia": ["streetlamp"],
    "Polynesia": ["streetlamp"],
}


def vehicles_for(code, region):
    """Canonical vehicle sprite names for a city, mapped to files that exist
    under sprites/props/vehicles — the app animates these across the Dock bar
    rather than baking them into the static scene."""
    vehicles = COUNTRY_VEHICLES.get(code) or REGION_VEHICLES.get(region) or ["car"]
    alias = {"rickshaw": "tuktuk"}
    out = []
    for name in vehicles:
        canonical = alias.get(name, name)
        if canonical not in out:
            out.append(canonical)
    return out


def draw_sprites(c, code, region, env, rng):
    """Street furniture in front of the landmark layer. Vehicles deliberately
    do not appear in the static scenes: they belong to the live overlay in
    the app's bottom bar, where they can travel across the skyline."""
    base = BASE_Y
    streets = COUNTRY_STREET.get(code) or REGION_STREET.get(region) or ["streetlamp"]
    if rng.random() < 0.75:
        street = rng.choice(streets)
        x = rng.choice([19, 26, 154, 161])
        if street in STREET_DRAW:
            STREET_DRAW[street](c, x, base)


# Hand-authored landmark picks for famous non-capital cities. Wikipedia
# geosearch near a city center is noisy and rarely reaches the icons people
# actually know (Osaka Castle, the Sydney Opera House, the Golden Gate), so —
# exactly like the CAPITALS table — these are curated, keyed by cities.csv id.
CITY_LANDMARKS = {
    # oceania
    "sydney": ["opera", "arch_bridge"],
    "melbourne": ["skyscraper"],
    "auckland": ["needle", "towers"],
    # north america
    "new-york-city": ["statue", "skyscraper"],
    "chicago": ["skyscraper", "twintowers"],
    "philadelphia": ["cityhall"],
    "toronto": ["needle", "skyscraper"],
    "montreal": ["stadium", "towers"],
    # latin america
    "rio-de-janeiro": ["redeemer", "rock"],
    "sao-paulo": ["skyscraper", "towers"],
    # europe
    "barcelona": ["basilica", "towers"],
    "milan": ["cathedral", "castle"],
    "hamburg": ["opera", "bridge"],
    "munich": ["cityhall", "church"],
    "saint-petersburg": ["onion", "palace"],
    # asia
    "istanbul": ["mosque", "minaret"],
    "osaka": ["castle", "towers"],
    "kyoto": ["pagoda", "temple"],
    "nagoya": ["castle"],
    "yokohama": ["wheel", "towers"],
    "shanghai": ["orb_tower", "skyscraper"],
    "shenzhen": ["skyscraper", "towers"],
    "guangzhou": ["needle", "towers"],
    "agra": ["mosque", "minaret"],
    "mumbai": ["gate", "skyscraper"],
    "kolkata": ["dome", "monument"],
    "chennai": ["temple"],
    "jaipur": ["palace", "fort"],
    # africa
    "cape-town": ["rock", "stadium"],
    "johannesburg": ["skyscraper", "towers"],
    "casablanca": ["mosque", "minaret"],
    "alexandria": ["lighthouse", "fort"],
    "giza": ["pyramid", "obelisk"],
}

# Real-world landmark titles from packages/data/csv/landmarks.csv (Wikipedia
# geosearch around each city center) are classified into visual archetypes so
# non-capital scenes show the city's actual cathedral, stadium, or bridge
# rather than a generic regional silhouette. Rules are ordered: specific world
# landmarks first, then civic/religious classes, with catch-alls last.
LANDMARK_RULES = [
    ("aqueduct", "aqueduct"),
    ("acueducto", "aqueduct"),
    ("observatory", "observatory"),
    ("observatoire", "observatory"),
    ("observatorio", "observatory"),
    ("stilt", "stilthouse"),
    ("adobe", "adobe"),
    ("mudbrick", "adobe"),
    ("kasbah", "adobe"),
    ("ksar", "adobe"),
    ("wembley", "wembley"),
    ("anfield", "football_stadium"),
    ("old trafford", "football_stadium"),
    ("etihad stadium", "football_stadium"),
    ("st james' park", "football_stadium"),
    ("elland road", "football_stadium"),
    ("villa park", "football_stadium"),
    ("celtic park", "football_stadium"),
    ("ibrox", "football_stadium"),
    ("hampden", "football_stadium"),
    ("hillsborough", "football_stadium"),
    ("bramall lane", "football_stadium"),
    ("st mary's stadium", "football_stadium"),
    ("windsor park", "football_stadium"),
    ("murrayfield", "football_stadium"),
    ("easter road", "football_stadium"),
    ("ashton gate", "football_stadium"),
    ("city ground", "football_stadium"),
    ("emirates stadium", "football_stadium"),
    ("tottenham hotspur stadium", "football_stadium"),
    ("goodison", "football_stadium"),
    ("capitol", "capitol"),
    ("tabernacle", "dome"),
    ("observatory", "dome"),
    ("courthouse", "cityhall"),
    ("borough hall", "cityhall"),
    ("mission", "church"),
    ("tower of the americas", "needle"),
    # specific named landmarks first — exact archetype portraits
    ("sydney tower", "needle"),
    ("telstra tower", "needle"),
    ("shrine of remembrance", "monument"),
    ("christ the redeemer", "redeemer"),
    ("cristo redentor", "redeemer"),
    ("cathedral of bras\u00edlia", "brasilia_cathedral"),
    ("cathedral of brasilia", "brasilia_cathedral"),
    ("catedral de bras\u00edlia", "brasilia_cathedral"),
    ("national congress", "congress"),
    ("congresso nacional", "congress"),
    ("sugarloaf", "rock"),
    ("p\u00e3o de a\u00e7\u00facar", "rock"),
    ("maracan\u00e3", "football_stadium"),
    ("maracana", "football_stadium"),
    ("man\u00e9 garrincha", "football_stadium"),
    ("mane garrincha", "football_stadium"),
    ("mineir\u00e3o", "football_stadium"),
    ("mineirao", "football_stadium"),
    ("beira-rio", "football_stadium"),
    ("teatro amazonas", "dome"),
    ("est\u00e1dio", "stadium"),
    ("bas\u00edlica", "basilica"),
    ("theatro", "museum"),
    ("elevador lacerda", "tower"),
    ("gas\u00f4metro", "tower"),
    ("gasometro", "tower"),
    ("convento", "church"),
    ("igreja", "church"),
    ("mosteiro", "church"),
    ("obelisco", "obelisk"),
    ("farol", "lighthouse"),
    ("forte", "fort"),
    ("selar\u00f3n", "steps"),
    ("selaron", "steps"),
    ("torres de parque central", "skyscraper"),
    ("puerta de la ciudadela", "gate"),
    ("casa de la libertad", "museum"),
    ("market", "museum"),
    ("sky tower", "needle"),
    ("skytree", "needle"),
    ("la pyramide", "pyramid"),
    ("la pagode", "pagoda"),
    ("kigali convention centre", "dome"),
    ("house of wonders", "palace"),
    ("heroes acre", "monument"),
    ("rova", "palace"),
    ("tintenpalast", "parliament"),
    ("executive mansion", "government"),
    ("towers", "towers"),
    ("pillar", "monument"),
    ("union buildings", "government"),
    ("bibliotheca alexandrina", "museum"),
    ("sphinx", "monument"),
    ("cocoa house", "skyscraper"),
    ("twin center", "twintowers"),
    ("national christian centre", "church"),
    ("national christian center", "church"),
    ("mapo hall", "cityhall"),
    ("cultural centre", "museum"),
    ("cultural center", "museum"),
    ("olumo rock", "monument"),
    ("centenary hall", "cityhall"),
    ("canal authority", "government"),
    ("atiba hall", "cityhall"),
    ("granary", "monument"),
    ("medina wall", "fort"),
    ("fountain", "monument"),
    ("kasbah", "fort"),
    ("bab ", "gate"),
    ("medersa", "mosque"),
    ("mellah", "monument"),
    ("koutoubia", "minaret"),
    ("hassan ii", "mosque"),
    ("djamaa", "mosque"),
    ("grande mosquée", "mosque"),
    ("yamoussoukro basilica", "basilica"),
    ("basilica of our lady of peace", "basilica"),
    ("cairo tower", "needle"),
    ("kicc", "skyscraper"),
    ("carlton centre", "skyscraper"),
    ("ponte city", "skyscraper"),
    ("maidan", "monument"),
    ("zuma rock", "monument"),
    ("aso rock", "monument"),
    ("third mainland bridge", "bridge"),
    ("chor minor", "mosque"),
    ("sheger", "monument"),
    ("madrasa", "mosque"),
    ("minarets", "minaret"),
    ("dzong", "fort"),
    ("clocktower", "clocktower"),
    ("sports city", "stadium"),
    ("burj al arab", "skyscraper"),
    ("dubai frame", "arch"),
    ("etihad towers", "towers"),
    ("azrieli towers", "towers"),
    ("flame towers", "towers"),
    ("kuwait towers", "towers"),
    ("bahrain world trade center", "twintowers"),
    ("western wall", "monument"),
    # mexican/central-american exacts — what these structures actually are
    ("hospicio cabanas", "dome"),  # neoclassical complex crowned by a chapel dome
    ("capilla", "church"),  # spanish: chapel
    ("templo", "church"),  # spanish catholic temple = church building
    ("oratory", "church"),
    ("oratorio", "church"),
    ("biosphere", "dome"),  # montreal's is literally a geodesic dome
    ("palafoxiana", "museum"),  # historic library-museum
    ("at&t center", "stadium"),
    ("arco de", "arch"),  # queretaro/zapopan/tijuana landmark archways
    ("arco del", "arch"),
    ("mision", "church"),  # spanish mission church (accent-folded)
    ("ermita", "church"),  # spanish: hermitage chapel
    ("rotonda de los", "monument"),  # statuary rotunda
    ("place ville marie", "skyscraper"),  # montreal's cruciform tower
    ("forum cultural", "museum"),  # cultural complex with museum halls
    ("casa de morelos", "museum"),  # morelos house-museum
    ("cerro de las campanas", "monument"),  # hill monument-chapel
    ("kirkja", "church"),  # icelandic: church (compounds: hallgrimskirkja)
    ("vollur", "stadium"),  # icelandic: field/ground (laugardalsvollur)
    ("tarn", "tower"),  # danish/norwegian: tower (rundetarn, folded)
    ("pantheon", "temple"),  # the pantheon is a roman temple
    ("altare della patria", "monument"),  # vittoriano altar-monument
    ("grande arche", "arch"),  # la defense — literally a giant arch
    ("notre-dame de paris", "cathedral"),
    ("ostankino", "needle"),  # 540m tv needle, not a boxy tower
    ("moscow state university", "skyscraper"),  # stalinist main tower
    ("keyuan", "pagoda"),  # classical garden of tiered pavilions
    ("ancient lotus pond", "pagoda"),  # baoding classical garden-pavilion
    ("ancient kiln", "monument"),  # industrial heritage structure
    ("ancient city", "fort"),  # walled historic town fabric
    ("governor office", "government"),  # zhili yamen — literally administrative
    (
        "kenyatta international convention centre",
        "tower",
    ),  # nairobi's 32-storey tower
    ("world financial center", "skyscraper"),
    ("yu garden", "pagoda"),  # classical pavilion garden
    ("customs house", "clocktower"),  # bund big-chime tower
    ("golden hall", "temple"),  # wudang gilded bronze hall
    ("shihu", "pagoda"),  # classical garden pavilions
    ("ruins", "monument"),  # archaeological sites read as monuments
        ("mandir", "temple"),  # hindi: temple — real vocabulary
        ("world trade center", "skyscraper"),
        ("ancient town", "fort"),  # historic walled fabric, like ancient city
        ("zuibaichi", "pagoda"),  # classical garden pavilions
        ("sports exhibition center", "stadium"),
        ("sculptures", "monument"),  # grotto/cliff sculpture sites
        ("fortifications", "fort"),  # city walls — xi'an et al.
        ("golghar", "dome"),  # patna's beehive granary — literally domed
        ("gurudwara", "temple"), ("gurdwara", "temple"),  # sikh temples
        ("takht sri", "temple"),  # sikh takht shrines
        ("sports complex", "stadium"),
        ("pandavleni", "monument"),  # rock-cut buddhist cave monuments
        ("masjid", "mosque"),  # arabic: mosque — real vocabulary
        ("masajid", "mosque"),  # plural form (taj-ul-masajid)
        ("site", "monument"),  # archaeological sites (dongtuanshan site etc.)
        ("qing yan", "pagoda"),  # huai'an classical garden
        ("diaolou", "towerhouses"),  # kaiping fortified watchtower houses — exact match
        ("congtai", "monument"),  # handan's historic terrace platform
        ("xiangtangshan", "monument"),  # rock-cut buddhist cave complex
        ("tombs", "monument"),  # plural word-boundary fix
        ("cemetery", "monument"),  # memorial grounds
        ("flyover", "bridge"),
        ("gumbad", "dome"),  # persian/urdu domed tomb
        ("haveli", "palace"),  # traditional mansion
        ("ring of life", "monument"),  # fushun's giant ring
        ("dam", "monument"),  # monumental civil structures
        ("rock paintings", "monument"),  # archaeological rock art
        ("former residence", "museum"),  # historic house-museums
        ("international circuit", "stadium"),  # f1-grade racing venue
        ("qiuxia", "pagoda"),  # jiading classical garden
        ("war criminals management centre", "museum"),  # fushun heritage museum
        ("chengtoushan", "monument"),  # neolithic city-site museum complex
        ("city wall", "fort"),  # defensive wall fabric
        ("stad linite", "stadium"),  # seychellois creole: the national stadium
        ("sports park", "stadium"),
        ("baitur rauf", "mosque"),  # the architecturally famous dhaka mosque
        ("science park", "museum"),  # science museum complexes
        ("churchyard", "monument"),  # like cemetery
        ("civic centre", "government"),  # municipal administration
        ("ins kursura", "museum"),  # vizag's submarine museum — literally
        ("bavikonda", "monument"),  # buddhist hill site
    ("centro cultural", "museum"),
    ("ark of bukhara", "fort"),
    ("chor minor", "mosque"),
    ("khan shatyr", "pyramid"),
    ("cascade steps", "steps"),
    ("crystal hall", "stadium"),
    ("istana nurul iman", "palace"),
    ("ryugyong", "pyramid"),
    ("grand peoples study house", "museum"),
    ("islamic centre", "mosque"),
    ("islamic center", "mosque"),
    ("minar", "minaret"),
    ("pura", "temple"),
    ("stupa", "dome"),
    ("vidhana soudha", "government"),
    ("charminar", "mosque"),
    ("jaswant thada", "monument"),
    ("eden gardens", "stadium"),
    ("imambara", "mosque"),
    ("chhatrapati shivaji terminus", "clocktower"),
    ("ghat steps", "steps"),
    ("gedung sate", "government"),
    ("tjong a fie", "museum"),
    ("graha maria", "church"),
    ("lawang sewu", "museum"),
    ("sultan abdul samad", "government"),
    ("pha that luang", "pagoda"),
    ("haw phra kaew", "temple"),
    ("thian hock keng", "temple"),
    ("ahsan manzil", "palace"),
    ("mazar-e-quaid", "monument"),
    ("frere hall", "museum"),
    ("pavilion", "pagoda"),
    ("pagodas", "pagoda"),
    ("sculpture", "statue"),
    ("olympic sports centre", "stadium"),
    ("olympic sports center", "stadium"),
    ("sports centre", "stadium"),
    ("sports center", "stadium"),
    ("tianjin eye", "wheel"),
    ("nanchang star", "wheel"),
    ("ruins of st paul", "cathedral"),
    ("leal senado", "cityhall"),
    ("grand lisboa", "skyscraper"),
    ("international commerce centre", "skyscraper"),
    ("ping an finance", "skyscraper"),
    ("cctv headquarters", "skyscraper"),
    ("diwang mansion", "skyscraper"),
    ("xiamen international center", "skyscraper"),
    ("new century global center", "skyscraper"),
    ("elephant trunk hill", "monument"),
    ("yuelu academy", "temple"),
    ("tianxin pavilion", "pagoda"),
    ("nine dragon wall", "monument"),
    ("zunyi conference hall", "museum"),
    ("old dragon head", "fort"),
    ("sunlight rock", "monument"),
    ("grand theatre", "opera"),
    ("tengwang", "pagoda"),
    ("daikannon", "statue"),
    ("kannon", "temple"),
    ("gyeongbokgung", "palace"),
    ("changdeokgung", "palace"),
    ("deoksugung", "palace"),
    ("daemun", "gate"),
    ("namdaemun", "gate"),
    ("dongdaemun", "gate"),
    ("tomb", "monument"),
    ("shitenno-ji", "temple"),
    ("tofuku-ji", "temple"),
    ("donghwasa", "temple"),
    ("yonggungsa", "temple"),
    ("jeondeungsa", "temple"),
    ("vantelin dome", "stadium"),
    ("sapporo dome", "stadium"),
    ("paypay dome", "stadium"),
    ("metropolitan government", "cityhall"),
    ("umeda sky", "skyscraper"),
    ("sumiyoshi taisha", "temple"),
    ("kanteibyo", "temple"),
    ("tokyo tower", "eiffel"),
    ("oriental pearl", "orb_tower"),
    ("petronas", "twintowers"),
    ("burj khalifa", "skyscraper"),
    ("taj mahal", "dome"),
    ("mahal", "palace"),
    ("buddha", "buddha"),
    ("merlion", "statue"),
    ("wat", "temple"),
    ("gateway of india", "arch"),
    ("jantar mantar", "observatory"),
    ("kinkaku-ji", "temple"),
    ("senso-ji", "temple"),
    ("todai-ji", "temple"),
    ("kiyomizu-dera", "temple"),
    ("meiji shrine", "temple"),
    ("itsukushima", "gate"),
    ("temple of literature", "temple"),
    ("potala", "palace"),
    ("registan", "mosque"),
    ("grand buddha", "statue"),
    ("batu caves", "statue"),
    ("toren", "tower"),
    ("stadion", "stadium"),
    ("minster", "cathedral"),
    ("església", "church"),
    ("kerk", "church"),
    ("monolith", "monument"),
    ("mermaid", "statue"),
    ("landtag", "parliament"),
    ("reichstag", "parliament"),
    ("binnenhof", "parliament"),
    ("rijksmuseum", "museum"),
    ("kunstmuseum", "museum"),
    ("mauritshuis", "museum"),
    ("mudam", "museum"),
    ("westerkerk", "church"),
    ("grossmünster", "church"),
    ("fraumünster", "church"),
    ("hallgrímskirkja", "church"),
    ("notre-dame-de-la-treille", "cathedral"),
    ("het steen", "castle"),
    ("gravensteen", "castle"),
    ("boerentoren", "tower"),
    ("zytglogge", "clocktower"),
    ("rundetårn", "tower"),
    ("näsinneula", "needle"),
    ("karlatornet", "skyscraper"),
    ("feskekörka", "church"),
    ("skansen kronan", "fort"),
    ("perlan", "dome"),
    ("harpa", "opera"),
    ("sun voyager", "statue"),
    ("ullevi", "stadium"),
    ("letzigrund", "stadium"),
    ("laugardalsvöllur", "stadium"),
    ("páirc uí chaoimh", "stadium"),
    ("miguelete", "clocktower"),
    ("dom luís", "arch_bridge"),
    ("stairs", "steps"),
    ("column", "monument"),
    ("turm", "tower"),
    ("rheinturm", "needle"),
    ("olympiaturm", "needle"),
    ("euromast", "needle"),
    ("riesenrad", "wheel"),
    ("semperoper", "opera"),
    ("elbphilharmonie", "opera"),
    ("oper", "opera"),
    ("römer", "cityhall"),
    ("kunsthaus", "museum"),
    ("derzhprom", "skyscraper"),
    ("barbican", "fort"),
    ("völkerschlachtdenkmal", "monument"),
    ("national library of belarus", "skyscraper"),
    ("fisherman", "castle"),
    ("villa tugendhat", "museum"),
    ("rheinenergiestadion", "football_stadium"),
    ("volksparkstadion", "football_stadium"),
    ("de kuip", "football_stadium"),
    ("mhparena", "football_stadium"),
    ("germanisches nationalmuseum", "museum"),
    ("saratov conservatory", "opera"),
    ("astronomical clock", "clocktower"),
    ("racławice panorama", "museum"),
    ("church on the blood", "onion"),
    ("motherland calls", "statue"),
    ("fernsehturm", "needle"),
    ("schloss", "palace"),
    ("soyembika", "tower"),
    ("salavat yulaev", "statue"),
    ("gediminas", "tower"),
    ("uzupis", "monument"),
    ("camp nou", "football_stadium"),
    ("san siro", "football_stadium"),
    ("allianz riviera", "football_stadium"),
    ("parc olympique lyonnais", "football_stadium"),
    ("zubizuri", "bridge"),
    ("two towers", "towers"),
    ("neptune fountain", "statue"),
    ("santo stefano", "church"),
    ("grand théâtre", "opera"),
    ("cité du vin", "museum"),
    ("athenaeum", "opera"),
    ("puerta de alcalá", "arch"),
    ("notre-dame de la garde", "basilica"),
    ("mucem", "museum"),
    ("castel", "castle"),
    ("certosa", "church"),
    ("basilique", "basilica"),
    ("villa masséna", "museum"),
    ("guaita", "castle"),
    ("cesta tower", "castle"),
    ("montale tower", "castle"),
    ("vijećnica", "cityhall"),
    ("alcázar", "palace"),
    ("plaza de españa", "palace"),
    ("warrior on a horse", "statue"),
    ("barrage vauban", "bridge"),
    ("couvent", "church"),
    ("mole antonelliana", "needle"),
    ("torres de serranos", "gate"),
    ("llotja", "palace"),
    ("museums", "museum"),
    ("ca' d'oro", "palace"),
    ("bosuilstadion", "stadium"),
    ("frauenkirche", "cathedral"),
    ("stephansdom", "cathedral"),
    ("berliner dom", "cathedral"),
    ("campanile", "clocktower"),
    ("belfry", "clocktower"),
    ("musée", "museum"),
    ("musee", "museum"),
    ("cinquantenaire", "arch"),
    ("alexander nevsky", "onion"),
    ("uspenski", "onion"),
    ("lavra", "onion"),
    ("teatro", "opera"),
    ("amphitheatre", "colosseum"),
    ("amphitheater", "colosseum"),
    ("roman theatre", "colosseum"),
    ("giralda", "minaret"),
    ("25 de abril", "golden_gate"),
    ("petřín", "eiffel"),
    ("petrin", "eiffel"),
    ("capitole", "cityhall"),
    ("christiansborg", "parliament"),
    ("casa de la vall", "parliament"),
    ("rotunda", "dome"),
    ("casino", "palace"),
    ("spire of dublin", "needle"),
    ("uhrturm", "clocktower"),
    ("neboticnik", "skyscraper"),
    ("tombs", "monument"),
    ("nan madol", "monument"),
    ("bell tower", "clocktower"),
    ("eden park", "stadium"),
    ("beehive", "dome"),
    ("cardboard cathedral", "church"),
    ("maneaba ni maungatabu", "parliament"),
    ("falekaupule", "stilthouse"),
    ("cristo", "redeemer"),
    ("la bombonera", "football_stadium"),
    ("estadio centenario", "football_stadium"),
    ("gran torre santiago", "skyscraper"),
    ("palacio salvo", "skyscraper"),
    ("torre del reloj", "clocktower"),
    ("chan chan", "adobe"),
    ("huaca", "pyramid"),
    ("qorikancha", "temple"),
    ("coricancha", "temple"),
    ("sacsayhuam\u00e1n", "fort"),
    ("sacsayhuaman", "fort"),
    ("casa rosada", "palace"),
    ("virgen del panecillo", "statue"),
    ("monserrate", "church"),
    ("faro", "lighthouse"),
    ("fuerte", "fort"),
    ("fortaleza", "fort"),
    ("monumento", "monument"),
    ("monasterio", "church"),
    ("estatua", "statue"),
    ("pante\u00f3n", "dome"),
    ("panteon", "dome"),
    ("harbour bridge", "arch_bridge"),
    ("harbor bridge", "arch_bridge"),
    ("story bridge", "arch_bridge"),
    ("sydney opera house", "opera"),
    ("cricket ground", "stadium"),
    ("adelaide oval", "stadium"),
    ("carillon", "clocktower"),
    ("flinders street", "dome"),
    ("q1", "q1"),
    ("soul", "skyscraper"),
    ("circle on cavill", "skyscraper"),
    ("eureka tower", "skyscraper"),
    ("transamerica", "transamerica"),
    ("golden gate", "golden_gate"),
    ("tower bridge", "tower_bridge"),
    ("empire state", "empire_state"),
    ("chrysler building", "chrysler"),
    ("united states capitol", "capitol"),
    ("us capitol", "capitol"),
    ("capitol building", "capitol"),
    ("white house", "white_house"),
    ("dragon bridge", "dragon_bridge"),
    ("cầu rồng", "dragon_bridge"),
    ("cau rong", "dragon_bridge"),
    ("turtle tower", "turtle_tower"),
    ("tháp rùa", "turtle_tower"),
    ("thap rua", "turtle_tower"),
    ("thien mu", "thien_mu"),
    ("thiên mụ", "thien_mu"),
    ("one world trade", "one_wtc"),
    ("freedom tower", "one_wtc"),
    ("1 world trade", "one_wtc"),
    ("sagrada", "basilica"),
    ("hagia sophia", "mosque"),
    ("angkor", "temple"),
    ("borobudur", "temple"),
    ("alhambra", "fort"),
    ("neuschwanstein", "castle"),
    ("versailles", "palace"),
    ("westminster", "church"),
    ("guggenheim", "museum"),
    ("taj mahal", "mosque"),
    ("eiffel", "eiffel"),
    ("statue of liberty", "statue"),
    ("colosseum", "colosseum"),
    ("coliseum", "colosseum"),
    ("atomium", "atomium"),
    ("kremlin", "kremlin"),
    ("dome of the rock", "dome_rock"),
    ("acropolis", "acropolis"),
    ("parthenon", "acropolis"),
    ("marina bay sands", "mbs"),
    ("opera house", "opera"),
    ("space needle", "needle"),
    ("cn tower", "needle"),
    ("big ben", "clocktower"),
    ("elizabeth tower", "clocktower"),
    ("london eye", "wheel"),
    ("ferris wheel", "wheel"),
    ("gateway arch", "arch"),
    ("arc de triomphe", "arch"),
    ("triumphal arch", "arch"),
    ("parliament", "parliament"),
    ("city hall", "cityhall"),
    ("town hall", "cityhall"),
    ("clock tower", "clocktower"),
    ("bell tower", "clocktower"),
    ("belfry", "clocktower"),
    ("minaret", "minaret"),
    ("mosque", "mosque"),
    ("masjid", "mosque"),
    ("cathedral", "cathedral"),
    ("basilica", "basilica"),
    ("pagoda", "pagoda"),
    ("church", "church"),
    ("chapel", "church"),
    ("abbey", "church"),
    ("monastery", "church"),
    ("convent", "church"),
    ("synagogue", "dome"),
    ("temple", "temple"),
    ("shrine", "temple"),
    ("castle", "castle"),
    ("palace", "palace"),
    ("citadel", "fort"),
    ("fortress", "fort"),
    ("fort", "fort"),
    ("bridge", "bridge"),
    ("lighthouse", "lighthouse"),
    ("windmill", "windmill"),
    ("pyramid", "pyramid"),
    ("obelisk", "obelisk"),
    ("stadium", "stadium"),
    ("arena", "stadium"),
    ("opera", "opera"),
    ("museum", "museum"),
    ("gallery", "museum"),
    ("theatre", "museum"),
    ("theater", "museum"),
    ("memorial", "monument"),
    ("monument", "monument"),
    ("statue", "statue"),
    ("mausoleum", "dome"),
    ("arch", "arch"),
    ("gate", "gate"),
    ("wheel", "wheel"),
    ("tv tower", "needle"),
    ("television tower", "needle"),
    ("skyscraper", "skyscraper"),
    ("cathédrale", "cathedral"),
    ("cattedrale", "cathedral"),
    ("catedral", "cathedral"),
    ("duomo", "cathedral"),
    ("sobor", "onion"),
    ("église", "church"),
    ("iglesia", "church"),
    ("igreja", "church"),
    ("chiesa", "church"),
    ("kirche", "church"),
    ("kerk", "church"),
    ("kreuzkirche", "church"),
    ("rathaus", "cityhall"),
    ("stadhuis", "cityhall"),
    ("ayuntamiento", "cityhall"),
    ("hôtel de ville", "cityhall"),
    ("mairie", "cityhall"),
    ("cami", "mosque"),
    ("camii", "mosque"),
    ("jinja", "temple"),
    ("schloss", "palace"),
    ("château", "castle"),
    ("castillo", "castle"),
    ("castello", "castle"),
    ("castelo", "castle"),
    ("kasteel", "castle"),
    ("burg", "castle"),
    ("palacio", "palace"),
    ("palazzo", "palace"),
    ("palácio", "palace"),
    ("palais", "palace"),
    ("saray", "palace"),
    ("kulturpalast", "palace"),
    ("ponte", "bridge"),
    ("puente", "bridge"),
    ("brücke", "bridge"),
    ("brug", "bridge"),
    ("köprü", "bridge"),
    ("pont", "bridge"),
    ("stadion", "stadium"),
    ("stadio", "stadium"),
    ("stade", "stadium"),
    ("estadio", "stadium"),
    ("museo", "museum"),
    ("museu", "museum"),
    ("musée", "museum"),
    ("galleria", "museum"),
    ("teatro", "museum"),
    ("opéra", "opera"),
    ("turm", "tower"),
    ("torre", "tower"),
    ("toren", "tower"),
    ("tour", "tower"),
    ("tower", "tower"),
]


def fold_accents(text):
    """Strip diacritics so cabañas/cabanas, església/esglesia pair up."""
    import unicodedata

    return "".join(
        ch
        for ch in unicodedata.normalize("NFD", text.lower())
        if unicodedata.category(ch) != "Mn"
    )


LANDMARK_PATTERNS = [
    (re.compile(r"\b" + re.escape(fold_accents(keyword)) + r"\b"), feature)
    for keyword, feature in LANDMARK_RULES
]


def classify_landmark(title):
    """Map a Wikipedia landmark title to a canonical FEATURES key, or None."""
    text = fold_accents(title)
    for pattern, feature in LANDMARK_PATTERNS:
        if pattern.search(text):
            return feature
    return None


def load_landmarks():
    """landmarks.csv rows keyed by city_id, sorted by rank."""
    import csv

    rows = {}
    path = DATA_DIR / "landmarks.csv"
    if not path.exists():
        return rows
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            rows.setdefault(row["city_id"], []).append((int(row["rank"]), row["title"]))
    for city_rows in rows.values():
        city_rows.sort()
    return rows


def landmark_features(titles, limit=2):
    """Distinct classified archetypes from ranked landmark titles."""
    picks = []
    for _rank, title in titles:
        feature = classify_landmark(title)
        if feature and feature not in picks:
            picks.append(feature)
        if len(picks) >= limit:
            break
    return picks


# Feature palettes for procedurally composed non-capital scenes. The first pick is
# the region's cultural flavour; modern towers join often because every corpus city
# is a major urban agglomeration. Only canonical FEATURES keys may appear here.
REGION_FEATURES = {
    "Western Europe": ["cathedral", "castle", "clocktower", "palace", "bridge"],
    "Northern Europe": ["church", "castle", "clocktower", "bridge", "windmill"],
    "Southern Europe": ["cathedral", "basilica", "castle", "dome", "fort", "aqueduct"],
    "Eastern Europe": ["onion", "church", "castle", "cathedral", "monument"],
    "Western Asia": ["mosque", "minaret", "fort", "adobe", "dome", "skyscraper"],
    "Central Asia": ["mosque", "minaret", "adobe", "dome", "monument"],
    "Southern Asia": ["temple", "mosque", "dome", "minaret", "monument"],
    "East Asia": ["pagoda", "gate", "temple", "skyscraper", "towers"],
    "Southeast Asia": ["pagoda", "temple", "stilthouse", "towers", "monument"],
    "Northern Africa": ["mosque", "adobe", "minaret", "fort", "dome"],
    "Western Africa": ["mosque", "adobe", "minaret", "monument", "towers"],
    "Eastern Africa": ["mosque", "church", "monument", "towers"],
    "Middle Africa": ["church", "monument", "towers"],
    "Southern Africa": ["church", "monument", "towers", "skyscraper"],
    "Caribbean": ["church", "fort", "monument"],
    "Central America": ["cathedral", "church", "monument", "pyramid"],
    "South America": ["cathedral", "church", "monument", "skyscraper"],
    "Northern America": ["skyscraper", "towers", "twintowers", "church", "observatory"],
    "Australia and New Zealand": ["towers", "skyscraper", "bridge", "church"],
    "Melanesia": ["church", "stilthouse", "towers", "monument"],
    "Micronesia": ["church", "towers"],
    "Polynesia": ["church", "towers"],
}


def load_countries():
    """countries.csv rows keyed by ISO code: name/code/capital/continent/region."""
    import csv

    rows = {}
    with open(DATA_DIR / "countries.csv", newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            rows[row["code"]] = row
    return rows


def load_cities():
    """cities.csv rows in file order: id/name/province_state/country_code."""
    import csv

    with open(DATA_DIR / "cities.csv", newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def authored_by_country():
    """Hand-authored CAPITALS rows keyed by country name."""
    return {row[0]: row for row in CAPITALS}


def procedural_features(region, rng):
    palette = REGION_FEATURES.get(region, ["towers", "monument", "church"])
    modern_features = {"towers", "skyscraper", "twintowers"}
    cultural_palette = [
        feature for feature in palette if feature not in modern_features
    ]
    picks = rng.sample(
        cultural_palette or palette,
        k=min(len(cultural_palette or palette), rng.randint(2, 3)),
    )
    if rng.random() < 0.65:
        picks.append(rng.choice(["towers", "skyscraper"]))
    return picks


CURATED_TITLES = {
    "toronto": [
        "CN Tower",
        "Rogers Centre",
        "Casa Loma",
        "Toronto City Hall",
        "Royal Ontario Museum",
    ],
    "guatemala-city": [
        "Palacio Nacional de la Cultura",
        "Catedral Metropolitana de Guatemala",
        "Torre del Reformador",
        "Mapa en Relieve",
        "Teatro Nacional Miguel Ángel Asturias",
    ],
    "belmopan": [
        "National Assembly of Belize",
        "Independence Plaza",
        "St Paul's Anglican Cathedral Belmopan",
        "Belmopan Civic Center",
        "Guanacaste Park Monument Tree",
    ],
    "san-salvador": [
        "Monumento al Divino Salvador del Mundo",
        "Catedral Metropolitana de San Salvador",
        "Palacio Nacional de El Salvador",
        "Teatro Nacional de San Salvador",
        "Iglesia El Rosario",
    ],
    "tegucigalpa": [
        "Basílica de Suyapa",
        "Catedral de San Miguel Arcángel",
        "Palacio Legislativo de Honduras",
        "Cristo de El Picacho",
        "Teatro Nacional Manuel Bonilla",
    ],
    "managua": [
        "Antigua Catedral de Managua",
        "Catedral Metropolitana de Managua",
        "Palacio de la Cultura Managua",
        "Teatro Nacional Rubén Darío",
        "Monumento a Rubén Darío",
    ],
    "san-jose": [
        "Teatro Nacional de Costa Rica",
        "Catedral Metropolitana de San José",
        "Museo Nacional de Costa Rica",
        "Edificio Metálico",
        "Estadio Nacional de Costa Rica",
    ],
    "panama-city": [
        "Biomuseo",
        "F&F Tower",
        "Catedral Basílica Santa María la Antigua",
        "Torre de Panamá Viejo",
        "Panama Canal Administration Building",
    ],
    "kingston": [
        "Devon House",
        "Holy Trinity Cathedral Kingston",
        "Ward Theatre",
        "National Heroes Park Monument",
        "Bob Marley Museum",
    ],
    "port-au-prince": [
        "Marché en Fer",
        "Cathédrale Notre-Dame de Port-au-Prince",
        "Palais National",
        "MUPANAH",
        "Monument aux Vertières",
    ],
    "santo-domingo": [
        "Alcázar de Colón",
        "Catedral Primada de América",
        "Faro a Colón",
        "Fortaleza Ozama",
        "Panteón Nacional de la República Dominicana",
    ],
    "nassau": [
        "Queen's Staircase",
        "Fort Fincastle",
        "Parliament Square Nassau",
        "Government House Nassau",
        "Atlantis Royal Towers",
    ],
    "port-of-spain": [
        "Red House Trinidad",
        "Queen's Royal College",
        "National Academy for the Performing Arts Trinidad",
        "Cathedral of the Immaculate Conception Port of Spain",
        "Whitehall",
    ],
    "bridgetown": [
        "Parliament Buildings Barbados",
        "St. Michael's Cathedral Barbados",
        "Independence Arch Bridgetown",
        "Chamberlain Bridge",
        "Garrison Savannah Clock Tower",
    ],
    "saint-john-s": [
        "St. John's Cathedral Antigua",
        "Museum of Antigua and Barbuda",
        "Government House Antigua",
        "Fort James Antigua",
        "Cathedral of the Holy Family",
    ],
    "roseau": [
        "Roseau Cathedral",
        "Dominica Museum",
        "Fort Young",
        "Roseau Bayfront Bandstand",
        "Morne Bruce Cross",
    ],
    "saint-george-s": [
        "Fort George Grenada",
        "Cathedral of the Immaculate Conception Grenada",
        "St. George's Market Square",
        "Grenada National Museum",
        "Sendall Tunnel",
    ],
    "basseterre": [
        "Berkeley Memorial",
        "Independence Square Basseterre",
        "St. George's Anglican Church Basseterre",
        "Immaculate Conception Cathedral Basseterre",
        "National Museum Basseterre",
    ],
    "castries": [
        "Cathedral Basilica of the Immaculate Conception Castries",
        "Derek Walcott Square",
        "Castries Market",
        "Government House Saint Lucia",
        "Morne Fortuné Battery",
    ],
    "kingstown": [
        "St. George's Cathedral Kingstown",
        "Cathedral of the Assumption Kingstown",
        "Kingstown Market Building",
        "Kingstown Methodist Church",
        "Botanic Gardens Gatehouse Kingstown",
    ],
    "athens": [
        "Acropolis of Athens",
        "Panathenaic Stadium",
        "Temple of Olympian Zeus",
        "Acropolis Museum",
        "Arch of Hadrian",
    ],
    "barcelona": [
        "Sagrada Família",
        "Camp Nou",
        "Torre Glòries",
        "Barcelona Cathedral",
        "Montjuïc Castle",
    ],
    "belgrade": [
        "Kalemegdan Fortress",
        "Church of Saint Sava",
        "Avala Tower",
        "Gardoš Tower",
        "Red Star Stadium",
    ],
    "bucharest": [
        "Palace of the Parliament",
        "Romanian Athenaeum",
        "Arch of Triumph Bucharest",
        "Stavropoleos Monastery",
        "Arena Națională",
    ],
    "lisbon": [
        "Belém Tower",
        "Jerónimos Monastery",
        "São Jorge Castle",
        "25 de Abril Bridge",
        "Cristo Rei",
    ],
    "ljubljana": [
        "Ljubljana Castle",
        "Triple Bridge",
        "Dragon Bridge Ljubljana",
        "Ljubljana Cathedral",
        "Stožice Stadium",
    ],
    "madrid": [
        "Royal Palace of Madrid",
        "Museo del Prado",
        "Santiago Bernabéu Stadium",
        "Almudena Cathedral",
        "Puerta de Alcalá",
    ],
    "milan": [
        "Milan Cathedral",
        "Castello Sforzesco",
        "San Siro",
        "Torre Velasca",
        "Galleria Vittorio Emanuele II",
    ],
    "monaco": [
        "Prince's Palace of Monaco",
        "Monte Carlo Casino",
        "Oceanographic Museum of Monaco",
        "Monaco Cathedral",
        "Stade Louis II",
    ],
    "podgorica": [
        "Cathedral of the Resurrection of Christ Podgorica",
        "Millennium Bridge",
        "Podgorica Clock Tower",
        "Podgorica City Stadium",
        "Ribnica Fortress",
    ],
    "san-marino": [
        "Guaita",
        "Cesta Tower",
        "Palazzo Pubblico San Marino",
        "Basilica di San Marino",
        "Montale Tower",
    ],
    "sarajevo": [
        "Gazi Husrev-beg Mosque",
        "Sacred Heart Cathedral Sarajevo",
        "Vijećnica",
        "Latin Bridge",
        "Avaz Twist Tower",
    ],
    "skopje": [
        "Skopje Fortress",
        "Stone Bridge Skopje",
        "Mustafa Pasha Mosque",
        "Toše Proeski Arena",
        "Warrior on a Horse",
    ],
    "tirana": [
        "Et'hem Bey Mosque",
        "Pyramid of Tirana",
        "Clock Tower of Tirana",
        "Resurrection Cathedral Tirana",
        "Arena Kombëtare",
    ],
    "valletta": [
        "St John's Co-Cathedral",
        "Grandmaster's Palace Valletta",
        "Fort Saint Elmo",
        "Manoel Theatre",
        "National Stadium Ta' Qali",
    ],
    "vatican-city": [
        "St Peter's Basilica",
        "Vatican Obelisk",
        "Vatican Museums",
        "Sistine Chapel",
        "Apostolic Palace",
    ],
    "zagreb": [
        "Zagreb Cathedral",
        "Church of St Mark Zagreb",
        "Lotrščak Tower",
        "Croatian National Theatre Zagreb",
        "Stadion Maksimir",
    ],
    "bratislava": [
        "Bratislava Castle",
        "St Martin's Cathedral Bratislava",
        "Michael's Gate",
        "UFO Bridge",
        "Slovak National Theatre",
    ],
    "budapest": [
        "Hungarian Parliament",
        "Buda Castle",
        "Széchenyi Chain Bridge",
        "St Stephen's Basilica",
        "Fisherman's Bastion",
    ],
    "chisinau": [
        "Nativity Cathedral Chișinău",
        "Triumphal Arch Chișinău",
        "Parliament of Moldova",
        "Eternitate Memorial",
        "Stephen the Great Monument",
    ],
    "hamburg": [
        "Elbphilharmonie",
        "St Michaelis Church",
        "Hamburg City Hall",
        "Heinrich Hertz Tower",
        "Volksparkstadion",
    ],
    "kharkiv": [
        "Derzhprom",
        "Annunciation Cathedral Kharkiv",
        "Metalist Stadium",
        "Pokrovsky Monastery Kharkiv",
        "Kharkiv Opera Theatre",
    ],
    "kyiv": [
        "Motherland Monument",
        "Saint Sophia Cathedral",
        "St Michael's Golden-Domed Monastery",
        "Kyiv Pechersk Lavra",
        "Olimpiyskiy Stadium",
    ],
    "minsk": [
        "Holy Spirit Cathedral Minsk",
        "Church of Saints Simon and Helena",
        "Island of Tears Chapel",
        "Minsk-Arena",
        "National Library of Belarus",
    ],
    "munich": [
        "Munich Frauenkirche",
        "Munich New Town Hall",
        "Allianz Arena",
        "Olympiaturm",
        "Nymphenburg Palace",
    ],
    "novosibirsk": [
        "Novosibirsk Opera and Ballet Theatre",
        "Alexander Nevsky Cathedral Novosibirsk",
        "Novosibirsk Metro Bridge",
        "St Nicholas Chapel Novosibirsk",
        "Bugrinsky Bridge",
    ],
    "prague": [
        "Charles Bridge",
        "Prague Castle",
        "Prague Astronomical Clock",
        "St Vitus Cathedral",
        "Petřín Lookout Tower",
    ],
    "riga": [
        "Riga Cathedral",
        "St Peter's Church Riga",
        "Freedom Monument Riga",
        "Riga TV Tower",
        "Nativity Cathedral Riga",
    ],
    "saint-petersburg": [
        "Saint Isaac's Cathedral",
        "Church of the Savior on Blood",
        "Peter and Paul Fortress",
        "Winter Palace",
        "Gazprom Arena",
    ],
    "sofia": [
        "Alexander Nevsky Cathedral Sofia",
        "Ivan Vazov National Theatre",
        "Banya Bashi Mosque",
        "St George Rotunda Sofia",
        "Vasil Levski National Stadium",
    ],
    "tallinn": [
        "Toompea Castle",
        "Alexander Nevsky Cathedral Tallinn",
        "Tallinn Town Hall",
        "St Olaf's Church Tallinn",
        "Tallinn TV Tower",
    ],
    "vienna": [
        "Stephansdom",
        "Schönbrunn Palace",
        "Hofburg Palace",
        "Vienna State Opera",
        "Wiener Riesenrad",
    ],
    "vilnius": [
        "Gediminas Tower",
        "Vilnius Cathedral",
        "St Anne's Church Vilnius",
        "Gate of Dawn",
        "Vilnius TV Tower",
    ],
    "warsaw": [
        "Palace of Culture and Science",
        "Royal Castle Warsaw",
        "Sigismund's Column",
        "Warsaw Uprising Monument",
        "National Stadium Warsaw",
    ],
    "yekaterinburg": [
        "Church on the Blood",
        "Vysotsky Skyscraper",
        "Ekaterinburg Arena",
        "Rastorguyev-Kharitonov Palace",
        "Yekaterinburg Opera Theatre",
    ],
    "osaka": [
        "Osaka Castle",
        "Tsutenkaku Tower",
        "Shitenno-ji",
        "Umeda Sky Building",
        "Sumiyoshi Taisha",
    ],
    "kyoto": [
        "Kinkaku-ji",
        "Kiyomizu-dera",
        "Fushimi Inari Shrine",
        "Kyoto Tower",
        "Tofuku-ji",
    ],
    "yokohama": [
        "Yokohama Landmark Tower",
        "Yokohama Marine Tower",
        "Kanteibyo Temple Yokohama",
        "Nissan Stadium",
        "Yokohama Bay Bridge",
    ],
    "nagoya": [
        "Nagoya Castle",
        "Nagoya TV Tower",
        "Atsuta Shrine",
        "Osu Kannon",
        "Vantelin Dome Nagoya",
    ],
    "sapporo": [
        "Sapporo TV Tower",
        "Sapporo Clock Tower",
        "Hokkaido Shrine",
        "Sapporo Dome",
        "Sapporo Beer Museum",
    ],
    "kobe": [
        "Kobe Port Tower",
        "Ikuta Shrine",
        "Kobe City Hall Observation",
        "Noevir Stadium Kobe",
        "Akashi Kaikyo Bridge",
    ],
    "fukuoka": [
        "Fukuoka Tower",
        "Fukuoka Castle Ruins",
        "Kushida Shrine",
        "Fukuoka PayPay Dome",
        "Hakozaki Shrine",
    ],
    "saitama": [
        "Saitama Super Arena",
        "Hikawa Shrine",
        "Omiya Bonsai Museum",
        "Saitama Stadium 2002",
        "Tobu Zoo Tower",
    ],
    "seoul": [
        "N Seoul Tower",
        "Gyeongbokgung",
        "Changdeokgung",
        "Namdaemun",
        "Seoul World Cup Stadium",
    ],
    "busan": [
        "Busan Tower",
        "Haedong Yonggungsa",
        "Gwangan Bridge",
        "Busan Asiad Stadium",
        "Jagalchi Market",
    ],
    "incheon": [
        "Incheon Bridge",
        "Jeondeungsa",
        "Incheon Munhak Stadium",
        "Wolmido Lighthouse",
        "Incheon City Hall Tower",
    ],
    "daegu": [
        "Daegu 83 Tower",
        "Donghwasa",
        "Daegu World Cup Stadium",
        "Seomun Market Gate",
        "Daegu Cathedral",
    ],
    "daejeon": [
        "Expo Tower",
        "Daejeon World Cup Stadium",
        "Bomunsan Fortress",
        "Daejeon Cathedral",
        "Daejeon Museum of Art",
    ],
    "gwangju": [
        "Gwangju World Cup Stadium",
        "Mudeungsan Tower",
        "Gwangju Cathedral",
        "May 18 Memorial Tower",
        "Wonhyosa Temple",
    ],
    "beijing": [
        "Temple of Heaven",
        "Forbidden City Palace",
        "Tiananmen Gate",
        "Beijing National Stadium",
        "CCTV Headquarters",
    ],
    "shanghai": [
        "Oriental Pearl Tower",
        "Shanghai Tower",
        "Yu Garden Temple",
        "Jing'an Temple",
        "Shanghai Stadium",
    ],
    "xi-an": [
        "Big Wild Goose Pagoda",
        "Xi'an City Wall Gate",
        "Bell Tower of Xi'an",
        "Drum Tower of Xi'an",
        "Small Wild Goose Pagoda",
    ],
    "xian": [
        "Big Wild Goose Pagoda",
        "Xi'an City Wall Gate",
        "Bell Tower of Xi'an",
        "Drum Tower of Xi'an",
        "Small Wild Goose Pagoda",
    ],
    "chengdu": [
        "Wuhou Shrine",
        "Kuanzhai Alley Gate",
        "Chengdu TV Tower",
        "New Century Global Center",
        "Chengdu Phoenix Hill Stadium",
    ],
    "chongqing": [
        "Chongqing Grand Theatre",
        "Hongya Cave Stilt Houses",
        "Chaotianmen Gate",
        "Chongqing Olympic Stadium",
        "Jiefangbei Monument",
    ],
    "guangzhou": [
        "Canton Tower",
        "Five Rams Statue",
        "Chen Clan Ancestral Temple",
        "Sacred Heart Cathedral Guangzhou",
        "Tianhe Stadium",
    ],
    "shenzhen": [
        "Ping An Finance Centre",
        "Diwang Mansion",
        "Hongfa Temple",
        "Shenzhen Bay Stadium",
        "Chiwan Tianhou Temple",
    ],
    "tianjin": [
        "Tianjin Eye",
        "Tianjin TV Tower",
        "Tianjin Cathedral",
        "Ancient Culture Street Gate",
        "Tianjin Olympic Center Stadium",
    ],
    "wuhan": [
        "Yellow Crane Tower",
        "Guiyuan Temple",
        "Wuhan Yangtze River Bridge",
        "Wuhan Sports Center Stadium",
        "Gude Temple",
    ],
    "nanjing": [
        "Sun Yat-sen Mausoleum",
        "Nanjing City Wall Zhonghua Gate",
        "Confucius Temple Nanjing",
        "Xuanwu Lake Pagoda",
        "Nanjing Olympic Sports Centre",
    ],
    "suzhou": [
        "Humble Administrator Garden Pavilion",
        "North Temple Pagoda",
        "Panmen Gate Suzhou",
        "Tiger Hill Pagoda",
        "Suzhou Olympic Sports Centre",
    ],
    "hangzhou": [
        "Leifeng Pagoda",
        "Lingyin Temple",
        "Liuhe Pagoda",
        "West Lake Causeway Bridge",
        "Hangzhou Olympic Stadium",
    ],
    "qingdao": [
        "Zhanqiao Pier Pavilion",
        "St Michael's Cathedral Qingdao",
        "May Fourth Square Sculpture",
        "Qingdao TV Tower",
        "Qingdao Guoxin Stadium",
    ],
    "dalian": [
        "Dalian Xinghai Square Monument",
        "Dalian Stadium",
        "Bangchuidao Lighthouse",
        "Dalian TV Tower",
        "Lushun Fort Russo-Japanese",
    ],
    "xiamen": [
        "Nanputuo Temple",
        "Gulangyu Sunlight Rock",
        "Xiamen International Center",
        "Xiamen Stadium",
        "Hulishan Fortress",
    ],
    "kunming": [
        "Golden Temple Kunming",
        "Yuantong Temple",
        "East and West Pagodas Kunming",
        "Kunming Stadium",
        "Daguan Pavilion",
    ],
    "harbin": [
        "Saint Sophia Cathedral Harbin",
        "Harbin Flood Control Monument",
        "Harbin Ice Lantern Pavilion",
        "Harbin Grand Theatre",
        "Harbin International Stadium",
    ],
    "shenyang": [
        "Mukden Palace",
        "Zhao Mausoleum",
        "Shenyang TV Tower",
        "Shenyang Olympic Stadium",
        "South Tower Shenyang",
    ],
    "zhengzhou": [
        "Erqi Memorial Tower",
        "Shaolin Monastery Pagoda",
        "Henan Museum",
        "Zhengzhou Stadium",
        "City God Temple Zhengzhou",
    ],
    "changsha": [
        "Yuelu Academy",
        "Tianxin Pavilion",
        "Orange Isle Mao Statue",
        "Helong Stadium",
        "Hunan Provincial Museum",
    ],
    "jinan": [
        "Baotu Spring Pavilion",
        "Daming Lake Pavilion",
        "Thousand Buddha Temple",
        "Jinan Olympic Stadium",
        "Hongjialou Cathedral",
    ],
    "fuzhou": [
        "White Pagoda Fuzhou",
        "Xichan Temple",
        "Fuzhou Cathedral",
        "Fuzhou Olympic Stadium",
        "Three Lanes Gate",
    ],
    "nanning": [
        "Nanning Bridge",
        "Guangxi Museum of Nationalities",
        "Nanning Mosque",
        "Guangxi Sports Centre",
        "Yongjiang Pagoda",
    ],
    "taiyuan": [
        "Twin Pagoda Temple Taiyuan",
        "Jinci Temple",
        "Taiyuan Cathedral",
        "Shanxi Stadium",
        "Drum Tower Taiyuan",
    ],
    "shijiazhuang": [
        "Zhaozhou Bridge Museum",
        "Xumi Pagoda Zhengding",
        "Longxing Temple",
        "Shijiazhuang Stadium",
        "Hebei Museum",
    ],
    "lanzhou": [
        "White Pagoda Lanzhou",
        "Zhongshan Bridge",
        "Yellow River Mother Statue",
        "Lanzhou Stadium",
        "Xiguan Mosque",
    ],
    "urumqi": [
        "Grand Bazaar Urumqi Tower",
        "Red Hill Pagoda Urumqi",
        "Shaanxi Grand Mosque Urumqi",
        "Xinjiang Sports Centre",
        "Peoples Monument Urumqi",
    ],
    "haikou": [
        "Haikou Clock Tower",
        "Five Officials Temple",
        "Hairui Tomb",
        "Hainan Stadium",
        "Haikou Century Bridge",
    ],
    "guilin": [
        "Sun and Moon Pagodas",
        "Elephant Trunk Hill",
        "Jingjiang Palace Gate",
        "Guilin Stadium",
        "Fubo Hill Pavilion",
    ],
    "luoyang": [
        "Longmen Grottoes Buddha",
        "White Horse Temple",
        "Luoyang Museum",
        "Guanlin Temple",
        "Luoyang Stadium",
    ],
    "kaifeng": [
        "Iron Pagoda Kaifeng",
        "Dragon Pavilion Kaifeng",
        "Kaifeng City Wall Gate",
        "Xiangguo Temple",
        "Kaifeng Stadium",
    ],
    "datong": [
        "Yungang Grottoes Buddha",
        "Hanging Temple",
        "Datong City Wall Gate",
        "Nine Dragon Wall Datong",
        "Huayan Temple",
    ],
    "nanchang": [
        "Tengwang Pavilion",
        "Nanchang Star Wheel",
        "Bayi Monument",
        "Nanchang Stadium",
        "Youmin Temple",
    ],
    "hefei": [
        "Mingjiao Temple",
        "Bao Park Memorial Temple",
        "Hefei TV Tower",
        "Hefei Olympic Sports Centre",
        "Lord Bao Statue",
    ],
    "ningbo": [
        "Tianyi Pavilion",
        "Tianfeng Pagoda",
        "Ningbo Cathedral",
        "Ningbo Olympic Sports Centre",
        "King Ashoka Temple",
    ],
    "wuxi": [
        "Grand Buddha at Ling Shan",
        "Huishan Temple Pagoda",
        "Nanchan Temple",
        "Wuxi Olympic Stadium",
        "Taihu Lake Pavilion",
    ],
    "guiyang": [
        "Jiaxiu Tower",
        "Qianling Temple",
        "Guiyang Cathedral",
        "Guiyang Olympic Stadium",
        "Nanming River Bridge",
    ],
    "xining": [
        "Dongguan Mosque Xining",
        "Ta'er Monastery",
        "North Mountain Temple Xining",
        "Xining TV Tower",
        "Xining Stadium",
    ],
    "yinchuan": [
        "Western Xia Mausoleum Pagoda",
        "Haibao Pagoda Temple",
        "Yinchuan Mosque",
        "Yinchuan Stadium",
        "Drum Tower Yinchuan",
    ],
    "hohhot": [
        "Five Pagoda Temple",
        "Dazhao Temple",
        "Xilituzhao Temple",
        "Hohhot Stadium",
        "Inner Mongolia Museum",
    ],
    "zhuhai": [
        "Zhuhai Fisher Girl Statue",
        "Jintai Temple",
        "Zhuhai Grand Theatre",
        "Zhuhai Stadium",
        "Hong Kong Zhuhai Macau Bridge",
    ],
    "yichang": [
        "Three Gorges Dam Monument",
        "Natural Pagoda Yichang",
        "Yichang Stadium",
        "Qu Yuan Temple",
        "Chinese Sturgeon Museum",
    ],
    "zunyi": [
        "Zunyi Conference Hall",
        "Xiangshan Temple Zunyi",
        "Zunyi City Wall Gate",
        "Zunyi Stadium",
        "Phoenix Hill Monument Zunyi",
    ],
    "agra": [
        "Taj Mahal",
        "Agra Fort",
        "Itimad-ud-Daulah Tomb",
        "Mehtab Bagh Pavilion",
        "Jama Masjid Agra",
    ],
    "ahmedabad": [
        "Sidi Saiyyed Mosque",
        "Sabarmati Ashram Memorial",
        "Adalaj Stepwell Steps",
        "Narendra Modi Stadium",
        "Jama Masjid Ahmedabad",
    ],
    "bengaluru": [
        "Bangalore Palace",
        "Vidhana Soudha",
        "Bull Temple Bangalore",
        "Bangalore Fort",
        "Kanteerava Stadium",
    ],
    "bhopal": [
        "Taj-ul-Masajid",
        "Sanchi Stupa",
        "Bhimbetka Monument",
        "Bhopal Lake Bridge",
        "Tatya Tope Stadium",
    ],
    "chennai": [
        "Kapaleeshwarar Temple",
        "Fort St George India",
        "Santhome Basilica",
        "Marina Lighthouse",
        "Chepauk Stadium",
    ],
    "new-delhi": [
        "India Gate",
        "Qutb Minar",
        "Red Fort",
        "Humayun's Tomb",
        "Jama Masjid Delhi",
    ],
    "hyderabad": [
        "Charminar",
        "Golconda Fort",
        "Mecca Masjid",
        "Falaknuma Palace",
        "Rajiv Gandhi Stadium Hyderabad",
    ],
    "jaipur": [
        "Hawa Mahal",
        "Amber Fort",
        "City Palace Jaipur",
        "Jantar Mantar Jaipur",
        "Nahargarh Fort",
    ],
    "kanpur": [
        "Kanpur Memorial Church",
        "JK Temple Kanpur",
        "Green Park Stadium",
        "Allen Forest Zoo Gate",
        "Kanpur Sangrahalaya Museum",
    ],
    "kolkata": [
        "Victoria Memorial Kolkata",
        "Howrah Bridge",
        "Dakshineswar Kali Temple",
        "St Paul's Cathedral Kolkata",
        "Eden Gardens",
    ],
    "lucknow": [
        "Bara Imambara",
        "Rumi Darwaza Gate",
        "Chota Imambara",
        "Ambedkar Memorial",
        "Hazratganj Clock Tower",
    ],
    "madurai": [
        "Meenakshi Temple",
        "Thirumalai Nayakkar Palace",
        "Alagar Temple",
        "Madurai Cathedral",
        "Gandhi Memorial Museum Madurai",
    ],
    "mumbai": [
        "Gateway of India",
        "Chhatrapati Shivaji Terminus",
        "Siddhivinayak Temple",
        "Haji Ali Dargah Mosque",
        "Wankhede Stadium",
    ],
    "nagpur": [
        "Deekshabhoomi Stupa",
        "Nagpur Central Museum",
        "Sitabuldi Fort",
        "Orange City Cathedral",
        "Vidarbha Cricket Stadium",
    ],
    "patna": [
        "Golghar Dome",
        "Takht Sri Patna Sahib",
        "Patna Museum",
        "Mahavir Mandir",
        "Moin-ul-Haq Stadium",
    ],
    "pune": [
        "Shaniwar Wada Fort",
        "Dagadusheth Halwai Ganapati Temple",
        "Aga Khan Palace",
        "Sinhagad Fort",
        "Shree Shiv Chhatrapati Stadium",
    ],
    "surat": [
        "Surat Castle",
        "Swaminarayan Temple Surat",
        "Dutch Garden Mausoleum",
        "Surat Diamond Bourse",
        "Sardar Vallabhbhai Patel Museum",
        "Chintamani Jain Temple",
    ],
    "vadodara": [
        "Lakshmi Vilas Palace",
        "EME Temple Vadodara",
        "Sayaji Baug Museum",
        "Kirti Mandir Vadodara",
        "Vadodara International Stadium",
    ],
    "jakarta": [
        "National Monument Indonesia",
        "Istiqlal Mosque",
        "Jakarta Cathedral",
        "Gelora Bung Karno Stadium",
        "Fatahillah Museum",
    ],
    "bandung": [
        "Gedung Sate",
        "Bandung Cathedral",
        "Grand Mosque of Bandung",
        "Si Jalak Harupat Stadium",
        "Asia Africa Conference Museum",
    ],
    "surabaya": [
        "Heroes Monument Surabaya",
        "Cheng Hoo Mosque",
        "Ampel Mosque",
        "Gelora Bung Tomo Stadium",
        "Surabaya Submarine Monument",
    ],
    "medan": [
        "Maimun Palace",
        "Grand Mosque of Medan",
        "Tjong A Fie Mansion",
        "Graha Maria Annai Velangkanni",
        "Teladan Stadium",
    ],
    "makassar": [
        "Fort Rotterdam",
        "99 Dome Mosque Makassar",
        "Floating Mosque Makassar",
        "Gelora BJ Habibie Stadium",
        "Paotere Harbor Lighthouse",
    ],
    "semarang": [
        "Lawang Sewu",
        "Great Mosque of Central Java",
        "Sam Poo Kong Temple",
        "Blenduk Church Semarang",
        "Jatidiri Stadium",
    ],
    "palembang": [
        "Ampera Bridge",
        "Great Mosque of Palembang",
        "Sriwijaya Stadium",
        "Kuto Besak Fortress",
        "Al Munawwar Mosque",
    ],
    "manila": [
        "Rizal Monument",
        "San Agustin Church",
        "Fort Santiago",
        "Manila Cathedral",
        "Rizal Memorial Stadium",
    ],
    "quezon-city": [
        "Quezon Memorial Shrine",
        "Smart Araneta Coliseum",
        "Manila Cathedral",
        "Quezon City Hall",
        "Ninoy Aquino Stadium",
    ],
    "davao": [
        "San Pedro Cathedral Davao",
        "Lon Wa Buddhist Temple",
        "Rizal Park Monument Davao",
        "Davao City Hall",
        "UP Mindanao Stadium",
    ],
    "bangkok": [
        "Grand Palace Bangkok",
        "Wat Arun",
        "Wat Pho",
        "Wat Saket Golden Mount",
        "Rajamangala Stadium",
    ],
    "kuala-lumpur": [
        "Petronas Twin Towers",
        "KL Tower",
        "Batu Caves",
        "Sultan Abdul Samad Building",
        "Masjid Negara",
    ],
    "yangon": [
        "Shwedagon Pagoda",
        "Sule Pagoda",
        "Chaukhtatgyi Buddha",
        "Karaweik Palace",
        "Thuwunna Stadium",
    ],
    "phnom-penh": [
        "Royal Palace Phnom Penh",
        "Wat Phnom",
        "Independence Monument Phnom Penh",
        "Silver Pagoda",
        "Olympic Stadium Phnom Penh",
    ],
    "vientiane": [
        "Pha That Luang",
        "Patuxai Victory Monument",
        "Wat Si Saket",
        "Haw Phra Kaew",
        "Laos National Stadium",
    ],
    "singapore": [
        "Marina Bay Sands",
        "Merlion",
        "Sultan Mosque Singapore",
        "Thian Hock Keng",
        "Singapore National Stadium",
    ],
    "kathmandu": [
        "Boudhanath Stupa",
        "Swayambhunath Temple",
        "Pashupatinath Temple",
        "Kathmandu Durbar Square Palace",
        "Dasharath Stadium",
    ],
    "dhaka": [
        "Ahsan Manzil",
        "Baitul Mukarram Mosque",
        "Lalbagh Fort",
        "Dhakeshwari Temple",
        "Sher-e-Bangla Cricket Stadium",
    ],
    "chittagong": [
        "Chittagong Court Building",
        "Guliakhali Mosque",
        "Ethnological Museum Chittagong",
        "MA Aziz Stadium",
        "Bayazid Bostami Shrine",
    ],
    "chattogram": [
        "Chittagong Court Building",
        "Guliakhali Mosque",
        "Ethnological Museum Chittagong",
        "MA Aziz Stadium",
        "Bayazid Bostami Shrine",
    ],
    "lahore": [
        "Badshahi Mosque",
        "Lahore Fort",
        "Minar-e-Pakistan",
        "Lahore Museum",
        "Gaddafi Stadium",
    ],
    "karachi": [
        "Mazar-e-Quaid",
        "Frere Hall",
        "Mohatta Palace",
        "National Stadium Karachi",
        "Chaukhandi Monument",
    ],
    "islamabad": [
        "Faisal Mosque",
        "Pakistan Monument",
        "Margalla Hills Pavilion",
        "Jinnah Stadium",
        "Lok Virsa Museum",
    ],
    "rawalpindi": [
        "Ayub National Park Monument",
        "Rawalpindi Cricket Stadium",
        "St Paul's Church Rawalpindi",
        "Railway Station Rawalpindi",
        "Sarafa Bazaar Gate",
        "Army Museum Rawalpindi",
    ],
    "peshawar": [
        "Bala Hissar Fort",
        "Mahabat Khan Mosque",
        "Peshawar Museum",
        "Islamia College Peshawar",
        "Arbab Niaz Stadium",
        "Cunningham Clock Tower Peshawar",
    ],
    "multan": [
        "Shrine of Bahauddin Zakariya",
        "Multan Fort Ruins",
        "Ghanta Ghar Multan",
        "Shah Rukn-e-Alam Tomb",
        "Multan Cricket Stadium",
    ],
    "faisalabad": [
        "Gumti Water Fountain",
        "Clock Tower Faisalabad",
        "Lyallpur Museum",
        "Iqbal Stadium",
        "St Thomas Church Faisalabad",
    ],
    "sri-jayawardenepura-kotte": [
        "Sri Lankan Parliament",
        "Diyatha Uyana Pagoda",
        "Dipendranatha Temple",
        "Beddegana Monument",
        "Jayawardenepura Museum",
    ],
    "istanbul": [
        "Hagia Sophia",
        "Blue Mosque",
        "Galata Tower",
        "Topkapi Palace",
        "Maiden's Tower",
    ],
    "ankara": [
        "Anitkabir Mausoleum",
        "Ankara Castle",
        "Kocatepe Mosque",
        "Ankara Opera House",
        "Ankara 19 Mayis Stadium",
    ],
    "izmir": [
        "Izmir Clock Tower",
        "Kadifekale Fortress",
        "Asansor Tower",
        "Izmir Ataturk Stadium",
        "Konak Mosque",
    ],
    "bursa": [
        "Grand Mosque of Bursa",
        "Green Mosque Bursa",
        "Bursa City Walls",
        "Bursa Ataturk Stadium",
        "Emir Sultan Mosque",
        "Green Tomb Bursa",
    ],
    "antalya": [
        "Yivli Minaret",
        "Hadrian's Gate Antalya",
        "Hidirlik Tower",
        "Antalya Museum",
        "Antalya Stadium",
    ],
    "konya": [
        "Mevlana Museum Mausoleum",
        "Ince Minaret Mosque",
        "Selimiye Mosque Konya",
        "Konya Stadium",
        "Alaeddin Mosque",
    ],
    "adana": [
        "Sabanci Merkez Mosque",
        "Taskopru Bridge",
        "Great Clock Tower Adana",
        "Adana Museum",
        "New Adana Stadium",
    ],
    "gaziantep": [
        "Gaziantep Castle",
        "Copper Bazaar Gate",
        "Kurtulus Mosque",
        "Gaziantep Museum",
        "Kalyon Stadium",
    ],
    "diyarbakr": [
        "Diyarbakir City Walls",
        "Grand Mosque of Diyarbakir",
        "Goat Tower Diyarbakir",
        "Diyarbakir Stadium",
        "Suluklu Han Tower",
    ],
    "kayseri": [
        "Kayseri Castle",
        "Hunat Mosque",
        "Döner Minaret",
        "Kayseri Museum",
        "Kadir Has Stadium",
    ],
    "tehran": [
        "Azadi Tower",
        "Milad Tower",
        "Golestan Palace",
        "Shah Mosque Tehran",
        "Azadi Stadium",
    ],
    "isfahan": [
        "Shah Mosque Isfahan",
        "Sheikh Lotfollah Mosque",
        "Ali Qapu Palace",
        "Si-o-se-pol Bridge",
        "Vank Cathedral",
    ],
    "mashhad": [
        "Imam Reza Shrine",
        "Goharshad Mosque",
        "Tomb of Nader Shah",
        "Mashhad Museum",
        "Imam Reza Stadium",
    ],
    "tabriz": [
        "Blue Mosque Tabriz",
        "Arg of Tabriz",
        "Tabriz Grand Bazaar Gate",
        "Tabriz Municipality Palace",
        "Tabriz Stadium",
    ],
    "karaj": [
        "Karaj Municipality Tower",
        "Golestan Mosque Karaj",
        "Karaj Stadium",
        "Shah Abbasi Palace Karaj",
        "Karaj Clock Tower",
    ],
    "baghdad": [
        "Al-Shaheed Monument",
        "Baghdad Tower",
        "Al-Kadhimiya Mosque",
        "Mustansiriya Madrasa",
        "Zawraa Stadium",
    ],
    "basra": [
        "Basra Grand Mosque",
        "Basra Museum",
        "Shatt al-Arab Bridge",
        "Basra International Stadium",
        "Sayyid Ali Mosque",
    ],
    "basrah": [
        "Basra Grand Mosque",
        "Basra Museum",
        "Shatt al-Arab Bridge",
        "Basra International Stadium",
        "Sayyid Ali Mosque",
    ],
    "erbil": [
        "Erbil Citadel",
        "Great Mosque of Erbil",
        "Qaysari Bazaar Gate",
        "Erbil Stadium",
        "Muzaffar Minaret",
    ],
    "mosul": [
        "Al-Nuri Mosque Ruins",
        "Old Mosul Bridge",
        "Nineveh Walls Gate",
        "Mosul Museum",
        "Mosul Stadium",
    ],
    "riyadh": [
        "Kingdom Centre Tower",
        "Masmak Fortress",
        "Al Rajhi Grand Mosque",
        "King Fahd Stadium",
        "Al Faisaliah Tower",
    ],
    "jeddah": [
        "King Fahd Fountain Monument",
        "Jeddah Tower Construction",
        "Al-Rahmah Floating Mosque",
        "King Abdullah Sports City",
        "Historic Jeddah Gate",
    ],
    "makkah": [
        "Abraj Al-Bait Clock Tower",
        "Masjid al-Haram Kaaba",
        "Jannat al-Mualla Cemetery Gate",
        "Ajyad Fortress",
        "Mina Jamarat Bridge",
    ],
    "sanaa": [
        "Bab al-Yemen Gate",
        "Great Mosque of Sanaa",
        "Dar al-Hajar Palace",
        "Al Saleh Mosque",
        "Althawra Stadium Sanaa",
    ],
    "sana-a": [
        "Bab al-Yemen Gate",
        "Great Mosque of Sanaa",
        "Dar al-Hajar Palace",
        "Al Saleh Mosque",
        "Althawra Stadium Sanaa",
    ],
    "abu-dhabi": [
        "Sheikh Zayed Grand Mosque",
        "Emirates Palace",
        "Etihad Towers",
        "Qasr Al Hosn Fort",
        "Zayed Sports City Stadium",
    ],
    "sharjah": [
        "Al Noor Mosque",
        "Sharjah Museum Fort",
        "King Faisal Mosque",
        "Eye of the Emirates Wheel",
        "Sharjah Stadium",
    ],
    "jerusalem": [
        "Dome of the Rock",
        "Western Wall Plaza Steps",
        "Church of the Holy Sepulchre",
        "Tower of David Citadel",
        "Jaffa Gate",
    ],
    "amman": [
        "Roman Theatre Amman",
        "Amman Citadel Temple",
        "King Abdullah I Mosque",
        "Blue Mosque Amman",
        "Amman International Stadium",
    ],
    "beirut": [
        "Pigeons Rock Monument",
        "Mohammad Al-Amin Mosque",
        "St George Cathedral Beirut",
        "Beirut Clock Tower",
        "Camille Chamoun Stadium",
    ],
    "damascus": [
        "Umayyad Mosque",
        "Saladin Mausoleum",
        "Damascus Citadel",
        "Bab Touma Gate",
        "Abbasiyyin Stadium",
    ],
    "aleppo": [
        "Aleppo Citadel",
        "Great Mosque of Aleppo",
        "Aleppo Souk Gate",
        "Baron Hotel Tower",
        "Aleppo International Stadium",
    ],
    "tashkent": [
        "Tashkent TV Tower",
        "Amir Timur Monument",
        "Minor Mosque Tashkent",
        "Hazrati Imam Mosque",
        "Bunyodkor Stadium",
    ],
    "almaty": [
        "Zenkov Cathedral",
        "Kok Tobe TV Tower",
        "Central Mosque Almaty",
        "Kazakh Museum of Musical Instruments",
        "Almaty Central Stadium",
    ],
    "bishkek": [
        "Ala-Too Square Monument",
        "Central Mosque Bishkek",
        "National Philharmonic Tower",
        "Kurmanzhan Datka Statue",
        "Dolen Omurzakov Stadium",
    ],
    "kabul": [
        "Darul Aman Palace",
        "Shah-Do Shamshira Mosque",
        "Kabul Museum",
        "Ghazi Stadium",
        "Abdul Rahman Mosque",
    ],
    "yerevan": [
        "Mother Armenia Statue",
        "Cascade Steps Yerevan",
        "Blue Mosque Yerevan",
        "Yerevan Opera Theatre",
        "Vazgen Sargsyan Stadium",
    ],
    "baku": [
        "Flame Towers",
        "Maiden Tower Baku",
        "Heydar Mosque",
        "Baku Crystal Hall",
        "Baku Olympic Stadium",
    ],
    "tbilisi": [
        "Narikala Fortress",
        "Sameba Cathedral",
        "Mother of Georgia Statue",
        "Metekhi Church",
        "Boris Paichadze Stadium",
    ],
    "manama": [
        "Al-Fateh Grand Mosque",
        "Bahrain National Museum",
        "Bahrain Fort",
        "Bahrain World Trade Center",
        "Bahrain National Stadium",
    ],
    "bandar-seri-begawan": [
        "Omar Ali Saifuddien Mosque",
        "Jame Asr Hassanil Bolkiah Mosque",
        "Istana Nurul Iman",
        "Kampong Ayer Stilt Village",
        "Hassanal Bolkiah Stadium",
    ],
    "thimphu": [
        "Tashichho Dzong",
        "Buddha Dordenma Statue",
        "Memorial Chorten Thimphu",
        "Changlimithang Stadium",
        "Thimphu Clocktower",
    ],
    "nicosia": [
        "Selimiye Mosque Nicosia",
        "Kyrenia Gate",
        "Shacolas Tower",
        "Nicosia Cathedral",
        "GSP Stadium",
    ],
    "pyongyang": [
        "Juche Tower",
        "Ryugyong Hotel",
        "Arch of Triumph Pyongyang",
        "Grand Peoples Study House",
        "Rungrado May Day Stadium",
    ],
    "kuwait-city": [
        "Kuwait Towers",
        "Grand Mosque of Kuwait",
        "Liberation Tower Kuwait",
        "Kuwait National Museum",
        "Jaber Al-Ahmad Stadium",
    ],
    "male": [
        "Hukuru Miskiy Mosque",
        "Grand Friday Mosque Male",
        "Tsunami Monument",
        "Male Islamic Centre",
        "Male National Stadium",
    ],
    "muscat": [
        "Sultan Qaboos Grand Mosque",
        "Muttrah Fort",
        "Al Jalali Fort",
        "Royal Opera House Muscat",
        "Sultan Qaboos Stadium",
    ],
    "ramallah": [
        "Yasser Arafat Mausoleum",
        "Ramallah Cultural Palace",
        "Al Amari Mosque",
        "Mukataa Government Compound",
        "Dura International Stadium",
    ],
    "doha": [
        "Aspire Tower",
        "Museum of Islamic Art Doha",
        "Souq Waqif Gate",
        "National Museum of Qatar",
        "Khalifa International Stadium",
    ],
    "dushanbe": [
        "Dushanbe Flagpole Monument",
        "Palace of Nations Dushanbe",
        "Haji Yakoub Mosque",
        "Rudaki Monument",
        "Pamir Stadium",
    ],
    "dili": [
        "Cristo Rei of Dili",
        "Immaculate Conception Cathedral Dili",
        "Tasi Tolu Monument",
        "Dili Stadium",
        "Presidential Palace Dili",
    ],
    "ashgabat": [
        "Arch of Neutrality",
        "Independence Monument Ashgabat",
        "Turkmenbashi Mosque",
        "Wedding Palace Dome",
        "Ashgabat Stadium",
    ],
    "lagos": [
        "National Theatre Lagos",
        "Cathedral Church of Christ Lagos",
        "National Stadium Lagos",
        "Third Mainland Bridge",
        "Tinubu Square Fountain",
    ],
    "abuja": [
        "Nigerian National Mosque",
        "National Christian Centre",
        "Aso Rock",
        "Zuma Rock",
        "Moshood Abiola National Stadium",
    ],
    "ibadan": [
        "Cocoa House",
        "Mapo Hall",
        "Tower of Hope Ibadan",
        "Bower Memorial Tower",
        "Ibadan National Museum",
    ],
    "kano": [
        "Kano City Wall Gate",
        "Emir Palace Kano",
        "Kano Central Mosque",
        "Gidan Makama Museum",
        "Sani Abacha Stadium",
    ],
    "port-harcourt": [
        "Port Harcourt City Hall",
        "Corpus Christi Cathedral Port Harcourt",
        "Liberation Stadium",
        "Port Harcourt Pleasure Park Tower",
        "Bonny Camp Fort",
    ],
    "benin-city": [
        "Benin City National Museum",
        "Emotan Statue",
        "Oba Palace Benin",
        "Samuel Ogbemudia Stadium",
        "Holy Cross Cathedral Benin",
    ],
    "kaduna": [
        "Kaduna Central Mosque",
        "Kaduna City Hall",
        "Ahmadu Bello Stadium",
        "Lord Lugard Tower",
        "Kajuru Castle",
    ],
    "onitsha": [
        "Onitsha Main Market Gate",
        "Holy Trinity Cathedral Onitsha",
        "Onitsha City Stadium",
        "Niger Bridge Onitsha",
        "Basilica of the Most Holy Trinity",
    ],
    "casablanca": [
        "Hassan II Mosque",
        "Casablanca Cathedral",
        "Old Medina Gate Casablanca",
        "Stade Mohammed V",
        "Twin Center Casablanca",
    ],
    "rabat": [
        "Hassan Tower",
        "Kasbah of the Udayas",
        "Mausoleum of Mohammed V",
        "Chellah Gate",
        "Prince Moulay Abdellah Stadium",
    ],
    "alexandria": [
        "Bibliotheca Alexandrina",
        "Citadel of Qaitbay",
        "Pompey Pillar",
        "Montaza Palace",
        "Alexandria Stadium",
    ],
    "giza": [
        "Great Pyramid of Giza",
        "Sphinx of Giza",
        "Pyramid of Khafre",
        "Egyptian Museum Annex",
        "30 June Stadium Cairo",
    ],
    "cape-town": [
        "Table Mountain Aerial Tower",
        "Castle of Good Hope",
        "Bo-Kaap Museum",
        "Cape Town Stadium",
        "City Hall Cape Town",
    ],
    "durban": [
        "Moses Mabhida Stadium",
        "Durban City Hall",
        "Kwa Muhle Museum",
        "Wilson Wharf Tower",
        "Emmanuel Cathedral",
    ],
    "pretoria": [
        "Union Buildings",
        "Voortrekker Monument",
        "Church Square Pretoria",
        "Loftus Versfeld Stadium",
        "Pretoria City Hall",
    ],
    "soweto": [
        "Orlando Towers",
        "Hector Pieterson Memorial",
        "Regina Mundi Church",
        "FNB Stadium",
        "Vilakazi Street Museum",
    ],
    "algiers": [
        "Maqam Echahid Monument",
        "Notre-Dame d'Afrique Basilica",
        "Ketchaoua Mosque",
        "Casbah of Algiers Gate",
        "Stade 5 Juillet",
    ],
    "luanda": [
        "Fortress of Sao Miguel Luanda",
        "Iron Palace Luanda",
        "Luanda Cathedral",
        "Estadio 11 de Novembro",
        "Agostinho Neto Mausoleum",
    ],
    "abidjan": [
        "St Paul's Cathedral Abidjan",
        "Houphouët-Boigny Bridge",
        "Grand Mosque of Abidjan",
        "La Pyramide Abidjan",
        "Felix Houphouet-Boigny Stadium",
    ],
    "yamoussoukro": [
        "Basilica of Our Lady of Peace",
        "Yamoussoukro Presidential Palace",
        "Museum of Civilisations of Côte dIvoire",
        "Stade de Yamoussoukro",
        "Grand Mosque Yamoussoukro",
    ],
    "abobo": [
        "Abobo Municipal Stadium",
        "Abobo Central Mosque",
        "St Jean Cathedral Abobo",
        "Abobo Market Gate",
        "Abobo Cultural Centre",
    ],
    "addis-ababa": [
        "Holy Trinity Cathedral Addis Ababa",
        "National Museum of Ethiopia",
        "Menelik Palace",
        "Meskel Square Monument",
        "Addis Ababa Stadium",
    ],
    "dakar": [
        "African Renaissance Monument",
        "Grand Mosque of Dakar",
        "Cathedral of Our Lady of Victories",
        "Museum of Black Civilisations",
        "Stade Leopold Senghor",
    ],
    "tunis": [
        "Zitouna Mosque",
        "Cathedral of St Vincent de Paul",
        "Bab el Bahr Gate",
        "Bardo National Museum",
        "Stade Olympique Rades",
    ],
    "tripoli": [
        "Red Castle Museum",
        "Gurgi Mosque",
        "Marcus Aurelius Arch",
        "Al Fateh Tower",
        "Tripoli Grand Stadium",
    ],
    "khartoum": [
        "Republican Palace Khartoum",
        "Khartoum Cathedral",
        "Nilian Mosque",
        "National Museum of Sudan",
        "Khartoum Stadium",
    ],
    "omdurman": [
        "Mahdi Tomb Omdurman",
        "Omdurman Grand Market Gate",
        "Al Nilin Mosque",
        "Omdurman Stadium",
        "Khalifa House Museum",
    ],
    "lubumbashi": [
        "Cathedral of Sts Peter and Paul Lubumbashi",
        "Lubumbashi Zoo Gate",
        "TP Mazembe Stadium",
        "Lubumbashi National Museum",
        "Grand Mosque Lubumbashi",
    ],
    "kisangani": [
        "Kisangani Cathedral",
        "Kisangani Central Mosque",
        "Tshopo River Bridge",
        "Kisangani Stadium",
        "Wagenia Falls Monument",
    ],
    "mbuji-mayi": [
        "Mbuji-Mayi Cathedral",
        "Mbuji-Mayi Central Mosque",
        "Mbuji-Mayi Stadium",
        "Tshibwe Bridge Monument",
        "Kasai Oriental Museum",
    ],
    "brazzaville": [
        "Basilique Sainte-Anne Brazzaville",
        "Nabemba Tower",
        "Pierre Savorgnan de Brazza Memorial",
        "Felix Eboue Stadium",
        "Corniche Bridge",
    ],
    "douala": [
        "Cathedral of Sts Peter and Paul Douala",
        "La Pagode Douala",
        "Bonanjo Maritime Museum",
        "Reunification Stadium",
        "Wouri Bridge",
    ],
    "yaounde": [
        "Cathedral of Our Lady of Victories Yaounde",
        "Yaounde Central Mosque",
        "Monument of Reunification",
        "Ahmadou Ahidjo Stadium",
        "Hilton Yaounde Tower",
    ],
    "kigali": [
        "Kigali Genocide Memorial",
        "Kigali Convention Centre",
        "Sainte-Famille Cathedral",
        "Amahoro Stadium",
        "Kigali City Tower",
    ],
    "kampala": [
        "Uganda National Mosque",
        "Namirembe Cathedral",
        "Kasubi Royal Tombs",
        "Mandela National Stadium",
        "Uganda Museum",
    ],
    "dar-es-salaam": [
        "Askari Monument Dar es Salaam",
        "St Joseph Cathedral Dar es Salaam",
        "Azania Front Church",
        "Benjamin Mkapa Stadium",
        "PPF Tower",
    ],
    "dodoma": [
        "Dodoma Cathedral",
        "Gaddafi Mosque Dodoma",
        "Bunge Parliament Tanzania",
        "Jamhuri Stadium Dodoma",
        "Dodoma Museum",
    ],
    "harare": [
        "National Heroes Acre",
        "Anglican Cathedral Harare",
        "Kopje Monument",
        "National Sports Stadium Zimbabwe",
        "Harare Museum",
    ],
    "lusaka": [
        "Freedom Statue Lusaka",
        "Cathedral of the Holy Cross Lusaka",
        "National Museum Lusaka",
        "National Heroes Stadium",
        "Nkwazi House Tower",
    ],
    "maputo": [
        "Maputo Cathedral",
        "Fortress of Maputo",
        "Maputo Central Mosque",
        "Natural History Museum Maputo",
        "Estadio do Zimpeto",
    ],
    "kakamega": [
        "Kakamega Cathedral",
        "Kakamega Central Mosque",
        "Bukhungu Stadium",
        "Crying Stone Monument",
        "Kakamega Forest Gate",
    ],
    "mogadishu": [
        "Arba'a Rukun Mosque",
        "Cathedral of Mogadishu Ruins",
        "Mogadishu Lighthouse",
        "Mogadishu Stadium",
        "Union Mosque Mogadishu",
    ],
    "juba": [
        "Juba Cathedral",
        "Juba Grand Mosque",
        "Dr John Garang Mausoleum",
        "Juba National Stadium",
        "Juba Clock Tower",
    ],
    "antananarivo": [
        "Rova of Antananarivo",
        "Andafiavaratra Palace",
        "Cathedral of the Immaculate Conception Antananarivo",
        "Mahamasina Stadium",
        "Lake Anosy Monument",
    ],
    "port-louis": [
        "Port Louis Theatre",
        "Jummah Mosque",
        "St Louis Cathedral Port Louis",
        "Fort Adelaide",
        "Aapravasi Ghat Museum",
    ],
    "victoria": [
        "Immaculate Conception Cathedral Victoria",
        "Victoria Clocktower",
        "National Museum Seychelles",
        "Stad Linite",
        "Arulmigu Navasakti Temple",
    ],
    "moroni": [
        "Grande Mosquée du Vendredi",
        "Moroni Cathedral",
        "Moroni Lighthouse",
        "Stade de Moroni",
        "Ancienne Mosquée Monument",
    ],
    "praia": [
        "Nossa Senhora da Graca Cathedral Praia",
        "Fort Real de Sao Filipe",
        "Presidential Palace Praia",
        "Estadio da Varzea",
        "Farol de Donga Maria",
    ],
    "sao-tome": [
        "Sao Tome Cathedral",
        "Fort Sao Sebastao",
        "Presidential Palace Sao Tome",
        "Estadio 12 de Julho",
        "Independence Monument Sao Tome",
    ],
    "asmara": [
        "Asmara Cathedral",
        "Enda Mariam Orthodox Cathedral",
        "Al Khulafa Al Rashiudin Mosque",
        "Fiat Tagliero Tower",
        "Cinema Impero Tower",
    ],
    "djibouti-city": [
        "Hamoudi Mosque",
        "Djibouti Cathedral",
        "People's Palace Djibouti",
        "Djibouti Port Lighthouse",
        "Stade du Ville",
    ],
    "windhoek": [
        "Christ Church Windhoek",
        "Tintenpalast",
        "Alte Feste Fort",
        "Independence Memorial Museum",
        "Independence Stadium Windhoek",
    ],
    "gaborone": [
        "Three Dikgosi Monument",
        "Christ the King Cathedral Gaborone",
        "National Museum Botswana",
        "Botswana National Stadium",
        "Parliament of Botswana",
    ],
    "maseru": [
        "Cathedral of Our Lady of Victories Maseru",
        "Maseru Central Mosque",
        "Basotho Hat Tower",
        "Setsoto Stadium",
        "Parliament of Lesotho",
    ],
    "mbabane": [
        "Our Lady of the Assumption Cathedral Mbabane",
        "Mbabane Mosque",
        "Somhlolo National Stadium",
        "King Sobhuza II Memorial",
        "Parliament of Eswatini",
    ],
    "libreville": [
        "St Michael Cathedral Libreville",
        "Hassan II Mosque Libreville",
        "National Museum Gabon",
        "Stade Omar Bongo",
        "Ministry of Mines Tower",
    ],
    "malabo": [
        "Malabo Cathedral",
        "Malabo Grand Mosque",
        "Estadio de Malabo",
        "La Paz Tower Malabo",
        "Independence Monument Malabo",
    ],
    "lome": [
        "Sacred Heart Cathedral Lome",
        "Lome Grand Mosque",
        "Independence Monument Lome",
        "Stade de Kegue",
        "Togo National Museum",
    ],
    "porto-novo": [
        "Porto-Novo Cathedral",
        "Grande Mosquée Porto-Novo",
        "Royal Palace Museum",
        "Palais des Congres",
        "Stade Charles de Gaulle",
    ],
    "bamako": [
        "Grand Mosque of Bamako",
        "Bamako Cathedral",
        "National Museum of Mali",
        "Stade du 26 Mars",
        "Monument de l'Independance Bamako",
    ],
    "ouagadougou": [
        "Ouagadougou Cathedral",
        "Grand Mosque of Ouagadougou",
        "Monument of National Heroes",
        "Stade du 4 Aout",
        "Ouagadougou City Hall",
    ],
    "niamey": [
        "Grand Mosque of Niamey",
        "Cathedral of Our Lady of Perpetual Help Niamey",
        "National Museum of Niger",
        "Stade General Seyni Kountche",
        "Kennedy Bridge Niamey",
    ],
    "n-djamena": [
        "Grand Mosque of N'Djamena",
        "N'Djamena Cathedral",
        "National Museum of Chad",
        "Stade Idriss Deby",
        "Monument de la Nation",
    ],
    "nouakchott": [
        "Grand Mosque of Nouakchott",
        "Cathedral of St Joseph Nouakchott",
        "National Museum of Mauritania",
        "Olympic Stadium Nouakchott",
        "Port de l'Amitie Lighthouse",
    ],
    "bangui": [
        "Bangui Cathedral",
        "Central Mosque Bangui",
        "Monument of Independence Bangui",
        "Barthelemy Boganda Stadium",
        "Notre Dame of Fatima Church",
    ],
    "gitega": [
        "Gitega National Museum",
        "Gitega Cathedral",
        "Ingoma Stadium",
        "Royal Palace of Gitega",
        "Gitega Central Mosque",
    ],
    "conakry": [
        "Grand Mosque of Conakry",
        "Cathedral of St Mary Conakry",
        "Monument du 22 Novembre",
        "Stade du 28 Septembre",
        "National Museum Guinea",
    ],
    "camayenne": [
        "Camayenne Mosque",
        "Camayenne Beach Lighthouse",
        "Camayenne Cultural Centre",
        "Hotel Camayenne Tower",
        "Camayenne Stadium",
    ],
    "bissau": [
        "Bissau Cathedral",
        "Bissau Central Mosque",
        "Fortaleza d'Amura",
        "Estadio 24 de Setembro",
        "Monumento dos Herois da Independencia",
    ],
    "freetown": [
        "St George Cathedral Freetown",
        "Freetown Central Mosque",
        "Cotton Tree Monument",
        "National Stadium Sierra Leone",
        "Cape Sierra Leone Lighthouse",
    ],
    "monrovia": [
        "Monrovia Cathedral",
        "Providence Baptist Church",
        "Monrovia Grand Mosque",
        "Antoinette Tubman Stadium",
        "Executive Mansion Liberia",
    ],
    "kumasi": [
        "Kumasi Central Mosque",
        "Manhyia Palace",
        "Asafo Market Gate",
        "Baba Yara Stadium",
        "Kumasi Cathedral",
    ],
    "banjul": [
        "Arch 22",
        "King Fahad Mosque",
        "St Joseph Cathedral Banjul",
        "Independence Stadium Gambia",
        "Albert Market Gate",
    ],
    "lilongwe": [
        "Lilongwe Cathedral",
        "Lilongwe Central Mosque",
        "Bingu National Stadium",
        "Parliament of Malawi",
        "Kamuzu Mausoleum",
    ],
    "amsterdam": [
        "Rijksmuseum",
        "Westerkerk",
        "Royal Palace of Amsterdam",
        "Magere Brug",
        "Johan Cruyff Arena",
    ],
    "andorra-la-vella": [
        "Casa de la Vall",
        "Sant Esteve Church",
        "Església de Sant Andreu",
        "Andorra National Stadium",
        "Pont de París",
    ],
    "berlin": [
        "Brandenburg Gate",
        "Reichstag",
        "Berlin Television Tower",
        "Berliner Dom",
        "Kaiser Wilhelm Memorial Church",
    ],
    "bern": [
        "Zytglogge",
        "Federal Palace of Switzerland",
        "Bern Minster",
        "Wankdorf Stadium",
        "Nydegg Church",
    ],
    "brussels": [
        "Atomium",
        "Brussels Town Hall",
        "St Michael and St Gudula Cathedral",
        "Royal Palace of Brussels",
        "Cinquantenaire",
    ],
    "copenhagen": [
        "Christiansborg",
        "Rosenborg Castle",
        "Rundetårn",
        "The Little Mermaid",
        "Parken Stadium",
    ],
    "dublin": [
        "Spire of Dublin",
        "Dublin Castle",
        "St Patrick's Cathedral Dublin",
        "Aviva Stadium",
        "Ha'penny Bridge",
    ],
    "helsinki": [
        "Helsinki Cathedral",
        "Uspenski Cathedral",
        "Temppeliaukio Church",
        "Helsinki Olympic Stadium",
        "Sibelius Monument",
    ],
    "luxembourg": [
        "Adolphe Bridge",
        "Grand Ducal Palace Luxembourg",
        "Notre-Dame Cathedral Luxembourg",
        "Mudam",
        "Stade de Luxembourg",
    ],
    "oslo": [
        "Oslo Opera House",
        "Akershus Fortress",
        "Royal Palace Oslo",
        "Oslo City Hall",
        "Vigeland Monolith",
    ],
    "reykjavik": [
        "Hallgrímskirkja",
        "Perlan",
        "Harpa Concert Hall",
        "Sun Voyager",
        "Laugardalsvöllur",
    ],
    "stockholm": [
        "Stockholm City Hall",
        "Royal Palace Stockholm",
        "Vasa Museum",
        "Riddarholmen Church",
        "Friends Arena",
    ],
    "vaduz": [
        "Vaduz Castle",
        "Cathedral of St Florin",
        "Kunstmuseum Liechtenstein",
        "Landtag of Liechtenstein",
        "Rheinpark Stadion",
    ],
    "auckland": [
        "Sky Tower (Auckland)",
        "Auckland Harbour Bridge",
        "Auckland War Memorial Museum",
        "Eden Park",
        "Holy Trinity Cathedral, Auckland",
    ],
    "wellington": [
        "Beehive (New Zealand)",
        "Museum of New Zealand Te Papa Tongarewa",
        "Wellington Regional Stadium",
        "Sacred Heart Cathedral, Wellington",
        "Wellington Cathedral of St Paul",
    ],
    "suva": [
        "Sacred Heart Cathedral, Suva",
        "Fiji Museum",
        "ANZ National Stadium",
        "Suva City Hall",
        "Holy Trinity Cathedral, Suva",
    ],
    "honiara": [
        "Holy Cross Cathedral, Honiara",
        "Guadalcanal American Memorial",
        "Honiara Central Market",
        "Lawson Tama Stadium",
        "National Museum of Solomon Islands",
    ],
    "nukualofa": [
        "Royal Palace, Tonga",
        "Centenary Church of Tonga",
        "Teufaiva Sport Stadium",
        "Basilica of St Anthony of Padua",
        "Royal Tombs of Tonga",
    ],
    "port-vila": [
        "National Museum of Vanuatu",
        "Sacred Heart Cathedral, Port Vila",
        "Port Vila Central Market",
        "Korman Stadium",
        "Parliament House of Vanuatu",
    ],
    "funafuti": [
        "Teone Church",
        "Funafuti Stadium",
        "Tuvalu Parliament House",
        "Funafuti Falekaupule",
        "Funafuti Town Hall",
    ],
    "yaren": [
        "Parliament House of Nauru",
        "Denigomodu Church",
        "Nauru National Stadium",
        "Christ the King Cathedral",
        "Nauru Civic Centre",
    ],
    "south-tarawa": [
        "Maneaba ni Maungatabu",
        "Sacred Heart Cathedral, Tarawa",
        "Betio Memorial",
        "Bairiki National Stadium",
        "Kiribati Parliament Library",
    ],
    "majuro": [
        "Cathedral of the Assumption, Majuro",
        "Marshall Islands Capitol",
        "Marshall Islands National Stadium",
        "Alele Museum",
        "Majuro Peace Park Memorial",
    ],
    "palikir": [
        "Palikir Capitol",
        "Immaculate Heart of Mary Cathedral, Palikir",
        "Pohnpei State Stadium",
        "Nan Madol",
        "Kolonia Church Bell Tower",
    ],
    # argentina
    "buenos-aires": [
        "Obelisco de Buenos Aires",
        "Casa Rosada",
        "Teatro Col\u00f3n",
        "La Bombonera",
        "Puente de la Mujer",
    ],
    "cordoba": [
        "Iglesia de los Capuchinos",
        "Estadio Mario Alberto Kempes",
        "Palacio Ferreyra",
        "Teatro del Libertador San Mart\u00edn",
        "C\u00f3rdoba Cathedral",
    ],
    # bolivia
    "la-paz": [
        "Iglesia de San Francisco de La Paz",
        "La Paz Cathedral",
        "Estadio Hernando Siles",
        "Palacio Quemado",
        "Teatro Municipal de La Paz",
    ],
    "sucre": [
        "Sucre Cathedral",
        "Convento de La Recoleta",
        "Palacio de la Glorieta",
        "Casa de la Libertad",
        "Estadio Ol\u00edmpico Patria",
    ],
    "santa-cruz-de-la-sierra": [
        "Santa Cruz de la Sierra Cathedral",
        "Estadio Ram\u00f3n Tahuichi Aguilera",
        "Teatro Municipal de Santa Cruz",
        "Palacio de la Prefectura",
        "Monumento a la Bandera de Santa Cruz",
    ],
    # chile
    "santiago": [
        "Gran Torre Santiago",
        "Palacio de La Moneda",
        "Santiago Metropolitan Cathedral",
        "Estadio Nacional Julio Mart\u00ednez Pr\u00e1danos",
        "Palacio Cousi\u00f1o",
    ],
    # colombia
    "bogota": [
        "Primatial Cathedral of Bogot\u00e1",
        "Torre Colpatria",
        "Museo del Oro",
        "Estadio El Camp\u00edn",
        "Monserrate Sanctuary",
    ],
    "medellin": [
        "Medell\u00edn Cathedral",
        "Estadio Atanasio Girardot",
        "Teatro Pablo Tob\u00f3n Uribe",
        "Museo de Antioquia",
        "Palacio de la Cultura",
    ],
    "cali": [
        "Cristo Rey",
        "Estadio Ol\u00edmpico Pascual Guerrero",
        "Cali Cathedral",
        "Iglesia de San Antonio",
        "Teatro Jorge Isaacs",
    ],
    # ecuador
    "quito": [
        "Virgen del Panecillo",
        "Bas\u00edlica del Voto Nacional",
        "Iglesia de la Compa\u00f1\u00eda de Jes\u00fas",
        "Estadio Ol\u00edmpico Atahualpa",
        "Cathedral of Quito",
    ],
    "guayaquil": [
        "Guayaquil Cathedral",
        "Estadio Monumental Isidro Romero Carbo",
        "Faro Cerro Santa Ana",
        "Teatro Centro de Arte",
        "Palacio Municipal de Guayaquil",
    ],
    # peru
    "lima": [
        "Huaca Pucllana",
        "Lima Cathedral",
        "Monasterio de San Francisco",
        "Estadio Nacional del Per\u00fa",
        "Palacio de Gobierno",
    ],
    # venezuela
    "caracas": [
        "Caracas Cathedral",
        "Teatro Teresa Carre\u00f1o",
        "Pante\u00f3n Nacional de Venezuela",
        "Estadio Ol\u00edmpico de la UCV",
        "Torres de Parque Central",
    ],
    "maracaibo": [
        "Bas\u00edlica de Nuestra Se\u00f1ora de Chiquinquir\u00e1",
        "Puente General Rafael Urdaneta",
        "Teatro Baralt",
        "Estadio Jos\u00e9 Encarnaci\u00f3n Romero",
        "Palacio de los C\u00f3ndores",
    ],
    "valencia-ve": [
        "Teatro Municipal de Valencia",
        "Estadio Jos\u00e9 Bernardo P\u00e9rez",
        "Valencia Cathedral",
        "Monumento a la Batalla de Carabobo",
        "Palacio Municipal de Valencia",
    ],
    # paraguay / uruguay / suriname / guyana
    "asuncion": [
        "Palacio de los L\u00f3pez",
        "Pante\u00f3n Nacional de los H\u00e9roes",
        "Asunci\u00f3n Cathedral",
        "Estadio Defensores del Chaco",
        "Teatro Municipal de Asunci\u00f3n",
    ],
    "montevideo": [
        "Palacio Salvo",
        "Teatro Sol\u00eds",
        "Estadio Centenario",
        "Montevideo Cathedral",
        "Puerta de la Ciudadela",
    ],
    "paramaribo": [
        "Saint Peter and Paul Cathedral",
        "Fort Zeelandia",
        "Neveh Shalom Synagogue",
        "Mosque Keizerstraat",
        "Presidential Palace of Suriname",
    ],
    "georgetown": [
        "St. George's Cathedral",
        "Georgetown Lighthouse",
        "Parliament Building of Guyana",
        "Stabroek Market",
        "City Hall Georgetown",
    ],
    "mexico-city": [
        "Torre Latinoamericana",
        "Palacio de Bellas Artes",
        "Basilica of Our Lady of Guadalupe",
        "Angel de la Independencia",
        "Museo Soumaya",
    ],
    "havana": [
        "El Capitolio",
        "Morro Castle Havana",
        "Gran Teatro de La Habana",
        "Hotel Nacional de Cuba",
        "Jose Marti Memorial",
    ],
    "rio-de-janeiro": [
        "Christ the Redeemer",
        "Sugarloaf Mountain",
        "Rio de Janeiro Cathedral",
        "Maracana Stadium",
        "Museum of Tomorrow",
    ],
    "sydney": [
        "Sydney Opera House",
        "Sydney Harbour Bridge",
        "Sydney Tower",
        "St Mary's Cathedral, Sydney",
        "Sydney Town Hall",
    ],
    "port-moresby": [
        "National Parliament House Papua New Guinea",
        "National Museum and Art Gallery Papua New Guinea",
        "Brian Bell Plaza",
        "Bisini Parade Sports Complex",
        "Koki Fish Market",
    ],
    "ngerulmud": [
        "Capitol of Palau",
        "Bai ra Rengarairrai",
        "Koror-Babeldaob Bridge",
        "Belau National Museum",
        "Japanese Memorial Palau",
    ],
    "apia": [
        "Immaculate Conception Cathedral, Apia",
        "Samoa Parliament House",
        "Vailima Robert Louis Stevenson Museum",
        "Apia Clock Tower",
        "Baha\u2019i House of Worship Samoa",
    ],
    "dubai": [
        "Burj Khalifa",
        "Burj Al Arab",
        "Dubai Frame",
        "Cayan Tower",
        "Emirates Towers",
    ],
    "astana": [
        "Bayterek Tower",
        "Khan Shatyr",
        "Palace of Peace and Reconciliation",
        "Hazrat Sultan Mosque",
        "Ak Orda Presidential Palace",
    ],
    "delhi": [
        "India Gate",
        "Lotus Temple",
        "Humayun's Tomb",
        "Qutub Minar",
        "Red Fort",
    ],
    "tokyo": [
        "Tokyo Tower",
        "Tokyo Skytree",
        "Senso-ji Pagoda",
        "Mode Gakuen Cocoon Tower",
        "Tokyo Metropolitan Government Building",
    ],
    "paris": [
        "Eiffel Tower",
        "Arc de Triomphe",
        "Sacre-Coeur Basilica",
        "Notre-Dame de Paris",
        "Grande Arche",
    ],
    "rome": [
        "Colosseum",
        "St Peter's Basilica",
        "Pantheon Rome",
        "Castel Sant'Angelo",
        "Altare della Patria",
    ],
    "moscow": [
        "Saint Basil's Cathedral",
        "Spasskaya Tower",
        "Moscow State University Main Building",
        "Ostankino Tower",
        "Cathedral of Christ the Savior",
    ],
    "sao-paulo": [
        "S\u00e3o Paulo Cathedral",
        "Obelisk of S\u00e3o Paulo",
        "Est\u00e1dio do Morumbi",
        "S\u00e3o Paulo Museum of Art",
        "Mosteiro de S\u00e3o Bento",
    ],
    "brasilia": [
        "Cathedral of Bras\u00edlia",
        "National Congress of Brazil",
        "Pal\u00e1cio da Alvorada",
        "Bras\u00edlia TV Tower",
        "Est\u00e1dio Nacional Man\u00e9 Garrincha",
    ],
    "salvador": [
        "Farol da Barra",
        "Elevador Lacerda",
        "Igreja do Bonfim",
        "Arena Fonte Nova",
        "Rio Branco Palace",
    ],
    "manaus": [
        "Teatro Amazonas",
        "Rio Negro Bridge",
        "Catedral Metropolitana de Manaus",
        "Est\u00e1dio Vivald\u00e3o",
        "Pal\u00e1cio Rio Negro",
    ],
    "recife": [
        "Torre Malakoff",
        "Teatro Santa Isabel",
        "Catedral de S\u00e3o Pedro dos Cl\u00e9rigos",
        "Ponte Maur\u00edcio de Nassau",
        "Est\u00e1dio do Arruda",
    ],
    "fortaleza": [
        "Catedral Metropolitana de Fortaleza",
        "Theatro Jos\u00e9 de Alencar",
        "Est\u00e1dio Castel\u00e3o",
        "Ponte dos Ingleses",
        "Farol do Mucuripe",
    ],
    "belo-horizonte": [
        "S\u00e3o Francisco de Assis Church",
        "Est\u00e1dio Mineir\u00e3o",
        "Pal\u00e1cio da Liberdade",
        "Catedral Metropolitana de Belo Horizonte",
        "Museu de Arte da Pampulha",
    ],
    "curitiba": [
        "Arena da Baixada",
        "Cathedral Basilica Minor of Our Lady of Light",
        "Gua\u00edra Theatre",
        "Oscar Niemeyer Museum",
        "Panoramic Tower",
    ],
    "porto-alegre": [
        "Porto Alegre Cathedral",
        "Est\u00e1dio Beira-Rio",
        "Pal\u00e1cio Piratini",
        "Teatro S\u00e3o Pedro",
        "Usina do Gas\u00f4metro",
    ],
    "belem": [
        "Bas\u00edlica de Nazar\u00e9",
        "Teatro da Paz",
        "Forte do Pres\u00e9pio",
        "Bel\u00e9m Cathedral",
        "Est\u00e1dio Mangueir\u00e3o",
    ],
    "goiania": [
        "Catedral Metropolitana de Goi\u00e2nia",
        "Teatro Rio Vermelho",
        "Est\u00e1dio Serra Dourada",
        "Pal\u00e1cio das Esmeraldas",
        "Museu de Arte de Goi\u00e2nia",
    ],
    "guarulhos": [
        "Catedral S\u00e3o Miguel Arcanjo",
        "Est\u00e1dio Ant\u00f4nio Soares de Oliveira",
        "Teatro Guarulhos",
        "Ponte Presidente Dutra",
        "Parque Maia",
    ],
    # ------------------------------------------------------ africa
    "cairo": [
        "Great Pyramid of Giza",
        "Great Sphinx of Giza",
        "Sultan Hassan Mosque",
        "Mosque of Muhammad Ali",
        "Cairo Tower",
    ],
    "accra": [
        "Independence Arch",
        "National Theatre of Ghana",
        "Osu Castle",
        "Jamestown Lighthouse",
        "Kwame Nkrumah Mausoleum",
    ],
    "nairobi": [
        "Times Tower",
        "Jamia Mosque",
        "Parliament Buildings",
        "Uhuru Gardens Monument",
        "Kenyatta International Convention Centre",
        "Kenyatta International Convention Centre",
    ],
    "kinshasa": [
        "Palais de la Nation",
        "Basilique Sainte-Anne du Congo",
        "Stade des Martyrs",
        "Kinshasa Democratic Republic of the Congo Temple",
        "Tour de l'Echangeur",
    ],
    "johannesburg": [
        "Nelson Mandela Bridge",
        "Soccer City",
        "Ponte City",
        "Carlton Centre",
        "Hillbrow Tower",
        "FNB Stadium",
    ],
    "melbourne": [
        "Flinders Street railway station",
        "Eureka Tower",
        "Shrine of Remembrance",
        "Melbourne Cricket Ground",
        "St Paul's Cathedral, Melbourne",
    ],
    "canberra": [
        "Parliament House, Canberra",
        "Australian War Memorial",
        "Telstra Tower",
        "National Carillon",
        "National Gallery of Australia",
    ],
    "brisbane": [
        "Story Bridge",
        "Brisbane City Hall",
        "Wheel of Brisbane",
        "Suncorp Stadium",
        "St John's Cathedral, Brisbane",
    ],
    "perth": [
        "The Bell Tower, Perth",
        "Optus Stadium",
        "St Mary's Cathedral, Perth",
        "Perth Town Hall",
        "RAC Arena",
    ],
    "adelaide": [
        "Adelaide Oval",
        "St Peter's Cathedral, Adelaide",
        "Adelaide Town Hall",
        "Art Gallery of South Australia",
        "South Australian Museum",
    ],
    # ----------------------------------------------------------- vietnam
    "hanoi": [
        "Ho Chi Minh Mausoleum",
        "Temple of Literature",
        "Turtle Tower",
        "Long Bien Bridge",
        "Thang Long Citadel",
    ],
    "hue": [
        "Thien Mu Pagoda",
        "Hue Imperial Citadel",
        "Hue Museum of Royal Fine Arts",
        "Truong Tien Bridge",
        "Hue Cathedral",
    ],
    "can-tho": [
        "Can Tho Museum",
        "Ong Pagoda",
        "Can Tho Bridge",
        "Binh Thuy Temple",
        "Ninh Kieu Pier Tower",
    ],
    "hai-phong": [
        "Hai Phong Opera House",
        "Binh Bridge",
        "Lach Tray Stadium",
        "Du Hang Pagoda",
        "Hai Phong Museum",
    ],
    "haiphong": [
        "Hai Phong Opera House",
        "Binh Bridge",
        "Lach Tray Stadium",
        "Du Hang Pagoda",
        "Hai Phong Museum",
    ],
    # ------------------------------------------------------- united kingdom
    "london": [
        "Wembley Stadium",
        "Tower Bridge",
        "Big Ben",
        "Westminster Abbey",
        "Emirates Stadium",
    ],
    # -------------------------------------------------------- united states
    "new-york-city": [
        "Statue of Liberty",
        "Empire State Building",
        "Chrysler Building",
        "Brooklyn Bridge",
        "One World Trade Center",
    ],
    "manhattan": [
        "Empire State Building",
        "Chrysler Building",
        "One World Trade Center",
        "Metropolitan Museum of Art",
        "St Patrick's Cathedral",
    ],
    "brooklyn": [
        "Brooklyn Bridge",
        "Brooklyn Museum",
        "Williamsburg Bridge",
        "Manhattan Bridge",
        "Greenpoint Church",
    ],
    "queens": [
        "Queensboro Bridge",
        "Queens Museum",
        "Triborough Bridge",
        "Flushing Meadows Stadium",
        "Queens Borough Hall",
    ],
    "the-bronx": [
        "Yankee Stadium",
        "Bronx Museum of the Arts",
        "High Bridge",
        "Bronx County Courthouse Palace",
        "Kingsbridge Armory Castle",
    ],
    "los-angeles": [
        "Los Angeles City Hall",
        "Wilshire Grand Tower",
        "Cathedral of Our Lady of the Angels",
        "Griffith Observatory",
        "Sixth Street Viaduct Bridge",
    ],
    "chicago": [
        "Willis Tower",
        "John Hancock Center Tower",
        "Chicago Water Tower",
        "Museum of Science and Industry",
        "DuSable Bridge",
    ],
    "washington-d-c": [
        "United States Capitol",
        "White House",
        "Washington Monument",
        "Lincoln Memorial",
        "Jefferson Memorial",
    ],
    "philadelphia": [
        "Philadelphia City Hall",
        "Independence Hall Tower",
        "Philadelphia Museum of Art",
        "Ben Franklin Bridge",
        "Cathedral Basilica of Saints Peter and Paul",
    ],
    "houston": [
        "JPMorgan Chase Tower",
        "Houston Museum of Fine Arts",
        "Williams Tower",
        "Astrodome Stadium",
        "Houston City Hall",
    ],
    "dallas": [
        "Reunion Tower",
        "Dallas Museum of Art",
        "Bank of America Plaza Tower Dallas",
        "Margaret Hunt Hill Bridge",
        "Dallas Cathedral",
    ],
    "san-diego": [
        "San Diego Museum of Art",
        "Coronado Bridge",
        "San Diego Stadium",
        "California Tower San Diego",
        "San Diego Cathedral",
    ],
    "phoenix": [
        "Arizona State Capitol",
        "Phoenix Art Museum",
        "Chase Tower Phoenix",
        "Phoenix Cathedral",
        "State Farm Stadium",
    ],
    "baoshan": [
        "Wusong Fort Baoshan",
        "Baoshan Museum",
        "Baoshan Stadium",
        "Baoshan Temple",
        "Baoshan Church",
    ],
    "huai-an": [
        "Ciyun Temple (Huai'an)",
        "Qing Yan Garden",
        "Huai'an Museum",
        "Huai'an Stadium",
        "Zhou Enlai Memorial Hall",
    ],
    "bazhong": [
        "Southern Cliff Buddhist Sculptures",
        "Bazhong Museum",
        "Bazhong Stadium",
        "Bazhong Confucius Temple",
        "Bazhong Church",
    ],
    "lianjiang": [
        "Lianjiang Museum",
        "Lianjiang Stadium",
        "Lianjiang Confucius Temple",
        "Lianjiang Mosque",
        "Lianjiang Church",
    ],
    "qujing": [
        "Qujing Cultural and Sports Park",
        "Qujing Museum",
        "Qujing Confucius Temple",
        "Qujing Mosque",
        "Qujing Church",
    ],
    "jinjiang": [
        "Jinjiang Museum",
        "Jinjiang Stadium",
        "Jinjiang Confucius Temple",
        "Jinjiang Mosque",
        "Jinjiang Church",
    ],
    "shangqiu": [
        "Guide Fu Confucian Temple",
        "Shangqiu Museum",
        "Shangqiu Stadium",
        "Shangqiu Mosque",
        "Shangqiu Church",
    ],
    "suqian": [
        "Suqian Museum",
        "Suqian Stadium",
        "Suqian Confucius Temple",
        "Suqian Mosque",
        "Suqian Church",
    ],
    "heze": [
        "Heze Museum",
        "Heze Stadium",
        "Heze Confucius Temple",
        "Heze Mosque",
        "Heze Church",
    ],
    "puning": [
        "Puning Museum",
        "Puning Stadium",
        "Puning Confucius Temple",
        "Puning Mosque",
        "Puning Church",
    ],
    "fushun": [
        "Ring of Life",
        "Fushun War Criminals Management Centre",
        "Fushun Museum",
        "Fushun Stadium",
        "Fushun Mosque",
    ],
    "gazipur": [
        "Baitur Rauf",
        "Masjid Al Mustafa",
        "Gazipur Stadium",
        "Gazipur Central Mosque",
        "Gazipur Church",
    ],
    "kallakurichi": [
        "Our Lady of Rosary Church Kallakurichi",
        "Kallakurichi Stadium",
        "Kallakurichi Temple",
        "Kallakurichi Mosque",
        "Kallakurichi Museum",
    ],
    "pimpri-chinchwad": [
        "Pimpri Chinchwad Science Park",
        "Saint Patrick's Churchyard",
        "Dilawar Khan's Tomb and Mosque",
        "Pimpri Chinchwad Stadium",
        "Pimpri Chinchwad Temple",
    ],
    "faridabad": [
        "Faridabad Stadium",
        "Faridabad Central Mosque",
        "Faridabad Temple",
        "Faridabad Church",
        "Faridabad Museum",
    ],
    "najafgarh": [
        "Najafgarh Stadium",
        "Najafgarh Mosque",
        "Najafgarh Temple",
        "Najafgarh Church",
        "Najafgarh Fort",
    ],
    "bannu": [
        "Thal Gumbad Mosque",
        "Bannu Museum",
        "Bannu Stadium",
        "Bannu Fort",
        "Bannu Church",
    ],
    "gujranwala": [
        "St. Mary's Catholic Church Gujranwala",
        "Haveli of Maharaja Ranjit Singh",
        "Gujranwala Stadium",
        "Gujranwala Central Mosque",
        "Gujranwala Clock Tower",
    ],
    "al-mawsil-al-jadidah": [
        "Mosul Grand Mosque",
        "Mosul Museum",
        "Mosul Stadium",
        "Mosul Old City Wall",
        "Mosul Church",
    ],
    "south-tangerang": [
        "South Tangerang Stadium",
        "South Tangerang Grand Mosque",
        "South Tangerang Church",
        "South Tangerang City Hall",
        "South Tangerang Museum",
    ],
    "depok": [
        "Depok Grand Mosque",
        "Depok Stadium",
        "Depok Church",
        "Depok City Hall",
        "Depok Museum",
    ],
    "bayan-nur": [
        "Yinshan Rock Paintings",
        "Bayannur Museum",
        "Bayannur Stadium",
        "Bayannur Mosque",
        "Bayannur Catholic Church",
    ],
    "luliang": [
        "Luliang Museum",
        "Luliang Stadium",
        "Luliang Confucius Temple",
        "Luliang Mosque",
        "Luliang Church",
    ],
    "xinyang": [
        "Xiahewan Iron Works Site",
        "Xinyang Museum",
        "Xinyang Stadium",
        "Xinyang Confucius Temple",
        "Xinyang Mosque",
    ],
    "changde": [
        "Chengtoushan",
        "Changde Museum",
        "Changde Stadium",
        "Changde Confucius Temple",
        "Changde Mosque",
    ],
    "dazhou": [
        "Dazhou Museum",
        "Dazhou Stadium",
        "Dazhou Confucius Temple",
        "Dazhou Mosque",
        "Dazhou Church",
    ],
    "fuyang": [
        "Fuyang Museum",
        "Fuyang Stadium",
        "Fuyang Confucius Temple",
        "Fuyang Mosque",
        "Fuyang Christian Church",
    ],
    "yiwu": [
        "Yiwu Museum",
        "Yiwu Stadium",
        "Yiwu Mosque",
        "Yiwu Catholic Church",
        "Guyue Bridge",
    ],
    "zhaoqing": [
        "Zhaoqing Yuejiang Bridge",
        "Zhaoqing Museum",
        "Zhaoqing Stadium",
        "Zhaoqing Confucius Temple",
        "Chongxi Pagoda",
    ],
    "zhanjiang": [
        "Zhanjiang Bay Bridge",
        "South China Sea Fleet Military History Museum",
        "Zhanjiang Stadium",
        "Zhanjiang Catholic Church",
        "Zhanjiang Confucius Temple",
    ],
    "yancheng": [
        "Yancheng Museum",
        "Yancheng Stadium",
        "Yancheng Confucius Temple",
        "Yancheng Mosque",
        "Yancheng Christian Church",
    ],
    "yunfu": [
        "Yunfu Museum",
        "Yunfu Stadium",
        "Yunfu Confucius Temple",
        "Yunfu Mosque",
        "Yunfu Church",
    ],
    "qingyuan": [
        "Feilai Temple (Qingyuan)",
        "Qingyuan City Wall",
        "Qingyuan Museum",
        "Qingyuan Stadium",
        "Qingyuan Mosque",
    ],
    "mianyang": [
        "Yuquan Temple",
        "Beichuan Earthquake Museum",
        "Mianyang Museum",
        "Mianyang Stadium",
        "Mianyang Mosque",
    ],
    "jinhua": [
        "Bayong Tower",
        "Jinhua Museum",
        "Jinhua Stadium",
        "Jinhua Confucius Temple",
        "Taiping Tianguo Palace",
    ],
    "changshu": [
        "Xingfu Temple (Changshu)",
        "Changshu Museum",
        "Changshu Christian Church",
        "Tomb of Yanzi",
        "Changshu Stadium",
    ],
    "cixi": [
        "Cixi Museum",
        "Tongji Bridge",
        "Ningbo Cixi Stadium",
        "Cixi Temple",
        "Cixi Catholic Church",
    ],
    "chengtangcun": [
        "Tengzhou Museum",
        "Tengzhou Olympic Center Stadium",
        "Tengzhou Pagoda",
        "Tengzhou Confucius Temple",
        "Tengzhou Church",
    ],
    "taian": [
        "Dai Temple",
        "Taishan Red Gate Temple",
        "Taian Museum",
        "Taian Stadium",
        "Taishan Azure Clouds Temple",
    ],
    "quanzhou": [
        "Kaiyuan Temple Quanzhou",
        "Qingjing Mosque",
        "Luoyang Bridge",
        "Quanzhou Museum",
        "Quanzhou Stadium",
    ],
    "chaozhou": [
        "Guangji Bridge",
        "Kaiyuan Temple Chaozhou",
        "Chaozhou Museum",
        "Chaozhou Stadium",
        "Chaozhou Paifang Gate",
    ],
    "handan": [
        "Congtai Terrace",
        "Xiangtangshan Caves",
        "Handan Museum",
        "Handan Stadium",
        "Handan Confucius Temple",
    ],
    "daqing": [
        "Iron Man Wang Jinxi Memorial",
        "Daqing Museum",
        "Daqing Olympic Stadium",
        "Daqing Oil Field Monument",
        "Daqing Radio Tv Tower",
    ],
    "baoji": [
        "Famen Temple",
        "Baoji Bronze Ware Museum",
        "Baoji Stadium",
        "Baoji Confucius Temple",
        "Jintai Temple",
    ],
    "putian": [
        "Meizhou Mazu Temple",
        "Putian Museum",
        "Putian Sports Center Stadium",
        "Guanghua Temple",
        "Putian Bell Tower",
    ],
    "jinzhou": [
        "Guangji Temple Pagoda Jinzhou",
        "Jinzhou Museum",
        "Jinzhou Stadium",
        "Fengguo Temple",
        "Jinzhou Confucius Temple",
    ],
    "liuzhou": [
        "Liuzhou Museum",
        "Yufeng Mountain Temple",
        "Liuzhou Sports Center Stadium",
        "Liuzhou Confucius Temple",
        "Xilai Temple",
    ],
    "nanyang": [
        "Nanyang Wuhou Temple",
        "Nanyang Museum",
        "Nanyang Stadium",
        "Nanyang Confucius Temple",
        "Nanyang Tower",
    ],
    "jilin": [
        "Jilin Confucius Temple",
        "Beishan Temple",
        "Jilin Museum",
        "Jilin Stadium",
        "Jilin Catholic Church",
    ],
    "jiangmen": [
        "Kaiping Diaolou",
        "Chikan Ancient Town",
        "Jiangmen Museum",
        "Jiangmen Sports Center Stadium",
        "Cha'an Temple",
    ],
    "nanchong": [
        "Langzhong Ancient City",
        "Nanchong Museum",
        "Nanchong Sports Center Stadium",
        "Nanchong Confucius Temple",
        "White Pagoda Nanchong",
    ],
    "tangerang": [
        "Benteng Heritage Museum",
        "Boen Tek Bio Temple",
        "Al-Azhom Grand Mosque",
        "Tangerang Stadium",
        "Tangerang City Hall",
    ],
    "bekasi": [
        "Patriot Candrabhaga Stadium",
        "Al-Barkah Grand Mosque",
        "Hok Lay Kiong Temple",
        "Bekasi City Hall",
        "Bekasi Clock Tower",
    ],
    "rajkot": [
        "Watson Museum",
        "Rajkot Clock Tower",
        "ISKCON Rajkot Temple",
        "Saurashtra Cricket Stadium",
        "Rajkot City Hall",
    ],
    "thane": [
        "Kopineshwar Temple",
        "Thane Ghantali Temple",
        "St John the Baptist Church Thane",
        "Thane Municipal Stadium",
        "Thane Museum",
    ],
    "ludhiana": [
        "Ludhiana Clock Tower",
        "Punjab Agricultural University Museum",
        "Jama Masjid Ludhiana",
        "Guru Nanak Stadium",
        "Gurdwara Dukhniwaran Sahib",
    ],
    "quetta": [
        "Quetta Fort",
        "Quetta Museum",
        "Jinnah Road Clock Tower",
        "Bugti Stadium",
        "Quetta Cantonment Church",
    ],
    "kawasaki": [
        "Kawasaki Daishi Temple",
        "Fujiko F Fujio Museum",
        "Todoroki Stadium",
        "Kawasaki Marien Tower",
        "Kawasaki Shrine",
    ],
    "ulaanbaatar": [
        "Gandan Monastery",
        "Zaisan Memorial",
        "Choijin Lama Temple Museum",
        "Bogd Khan Palace",
        "National Stadium Ulaanbaatar",
    ],
    "naypyidaw": [
        "Uppatasanti Pagoda",
        "National Museum Naypyidaw",
        "Naypyidaw Parliament Complex",
        "Thatta Thattaha Maha Bawdi Pagoda",
        "Wunna Theikdi Stadium",
    ],
    "nashik": [
        "Kalaram Temple",
        "Pandavleni Caves",
        "Trimbakeshwar Temple",
        "Nashik Stadium",
        "Sita Gumpha Temple",
    ],
    "tirunelveli": [
        "Nellaiappar Temple",
        "Tirunelveli Cathedral",
        "Manimuttam Church",
        "VOC Stadium Tirunelveli",
        "Krishnapuram Temple",
    ],
    "khulna": [
        "Sixty Dome Mosque",
        "Khan Jahan Ali Shrine",
        "Khulna Circuit House Museum",
        "Khulna Stadium",
        "Khulna Clock Tower",
    ],
    "caloocan": [
        "Bonifacio Monument",
        "San Roque Cathedral",
        "Caloocan Sports Complex",
        "Caloocan City Hall",
        "Caloocan Central Mosque",
    ],
    "ganzhou": [
        "Yugutai Pavilion",
        "Ganzhou Pontoon Bridge",
        "Ganzhou Museum",
        "Ganzhou Sports Center Stadium",
        "Bajingtai Pagoda",
    ],
    "minhang": [
        "Qibao Ancient Town",
        "Minhang Museum",
        "Minhang Sports Center Stadium",
        "Longhua Temple Minhang",
        "Minhang Cultural Square Tower",
    ],
    "nanhai": [
        "Xiqiao Mountain Temple",
        "Nanhai Guanyin Temple",
        "Nanhai Museum",
        "Nanhai Sports Center Stadium",
        "Kangshan Pagoda",
    ],
    "bao-an": [
        "Fenghuang Temple",
        "Bao'an Stadium",
        "Shenzhen Bay Sports Center",
        "Xixiang Temple",
        "Bao'an Library Tower",
    ],
    "huizhou": [
        "Sizhou Pagoda",
        "Huizhou West Lake Pavilion",
        "Huizhou Museum",
        "Huizhou Olympic Stadium",
        "Dongpo Temple",
    ],
    "baotou": [
        "Wudang Zhao Monastery",
        "Baotou Museum",
        "Baotou Olympic Sports Center",
        "Nanhai Temple",
        "Baotou Paradise Temple",
    ],
    "navi-mumbai": [
        "DY Patil Stadium",
        "Nerul Balaji Temple",
        "Kharghar Hills Tower",
        "CBD Belapur Mosque",
        "Karnala Fort",
    ],
    "yangzhou": [
        "Daming Temple",
        "Wuting Bridge",
        "Yangzhou Museum",
        "Wenchang Tower",
        "Yangzhou Sports Park Stadium",
    ],
    "changzhou": [
        "Tianning Pagoda",
        "Tianning Temple",
        "Changzhou Museum",
        "Changzhou Olympic Sports Centre",
        "Hongmei Pavilion",
    ],
    "wenzhou": [
        "Jiangxin Temple",
        "Wenzhou Museum",
        "Wenzhou Olympic Sports Center",
        "Wenzhou World Trade Center",
        "Mochi Pagoda",
    ],
    "shaoxing": [
        "Lu Xun Memorial Hall",
        "Dayu Mausoleum",
        "Shaoxing Museum",
        "Shaoxing Sports Center Stadium",
        "Bazi Bridge",
    ],
    "nantong": [
        "Nantong Museum",
        "Langshan Temple",
        "Nantong Sports Exhibition Center",
        "Wenfeng Pagoda",
        "Nantong Bell Tower",
    ],
    "indore": [
        "Rajwada Palace",
        "Kanch Mandir",
        "Holkar Cricket Stadium",
        "Lal Bagh Palace",
        "Indore Museum",
    ],
    "lianyungang": [
        "Huaguo Mountain Temple",
        "Lianyungang Museum",
        "Lianyungang Sports Center Stadium",
        "Haiwei Temple",
        "Lianyungang Tower",
    ],
    "ordos": [
        "Ordos Museum",
        "Genghis Khan Mausoleum",
        "Ordos Sports Center Stadium",
        "Ordos Grand Theatre",
        "Zhungeer Temple",
    ],
    "kunshan": [
        "Tinglin Park Pavilion",
        "Kunshan Museum",
        "Kunshan Sports Center Stadium",
        "Jinxi Ancient Town",
        "Huiju Temple",
    ],
    "songjiang": [
        "Zuibaichi Garden",
        "Xilin Temple",
        "Songjiang Mosque",
        "Songjiang Museum",
        "Songjiang Stadium",
    ],
    "coimbatore": [
        "Marudamalai Temple",
        "Perur Temple",
        "VOC Park Stadium",
        "Gass Forest Museum",
        "Vellingiri Hill Temple",
    ],
    "pudong": [
        "Shanghai Tower",
        "Jin Mao Tower",
        "Shanghai World Financial Center",
        "Oriental Sports Center",
        "Shanghai Science and Technology Museum",
    ],
    "puxi": [
        "Yu Garden",
        "Jing'an Temple",
        "Shanghai Museum",
        "Shanghai Customs House",
        "Longhua Temple",
    ],
    "shiyan": [
        "Wudang Golden Hall",
        "Zixiao Temple",
        "Shiyan Museum",
        "Shiyan Sports Center Stadium",
        "Nanyan Temple",
    ],
    "weifang": [
        "Weifang World Kite Museum",
        "Shihu Garden",
        "Weifang Sports Center Stadium",
        "Wenxing Pagoda",
        "Weifang Confucius Temple",
    ],
    "wuzhong": [
        "108 Pagodas",
        "Wuzhong Mosque",
        "Wuzhong Museum",
        "Wuzhong Stadium",
        "Yellow River Tower",
    ],
    "zaozhuang": [
        "Taierzhuang Ancient City",
        "Zaozhuang Museum",
        "Zaozhuang Sports Center Stadium",
        "Baoduguang Temple",
        "Qingtan Temple",
    ],
    "puyang": [
        "Puyang Dragon Museum",
        "Qicheng Ruins",
        "Puyang Stadium",
        "Puyang Confucius Temple",
        "Puyang Tower",
    ],
    "dongguan": [
        "Keyuan Garden",
        "Humen Fort",
        "Opium War Museum",
        "Dongguan Sports Centre",
        "Guanyin Temple",
    ],
    "foshan": [
        "Foshan Ancestral Temple",
        "Nanfeng Ancient Kiln",
        "Century Lotus Stadium",
        "Foshan Tower",
        "Xiqiao Mountain Temple",
    ],
    "yantai": [
        "Penglai Pavilion",
        "Yantai Hill Lighthouse",
        "Nanshan Temple",
        "Yantai Sports Park Stadium",
        "Yantai Museum",
    ],
    "changchun": [
        "Puppet Manchurian Palace Museum",
        "Banruo Temple",
        "Nanling Stadium",
        "Changchun World Sculpture Park Museum",
        "Changchun Confucius Temple",
    ],
    "zibo": [
        "Zibo Ceramic Museum",
        "Qi Kingdom Museum",
        "Zibo Sports Center Stadium",
        "Zhoucun Ancient City",
        "Liaozhai Temple",
    ],
    "tangshan": [
        "Tangshan Earthquake Memorial",
        "Kailuan Museum",
        "Tangshan Sports Center Stadium",
        "Dachengshan Pagoda",
        "Tangshan Nanhu Park Tower",
    ],
    "anshan": [
        "Jade Buddha Garden",
        "Qianshan Temple",
        "Anshan Stadium",
        "Anshan Museum",
        "Yufoshan Temple",
    ],
    "baoding": [
        "Ancient Lotus Pond",
        "Zhili Governor Office",
        "Baoding People's Stadium",
        "Daci Temple",
        "Baoding Museum",
    ],
    "shantou": [
        "Shantou Mazu Temple",
        "Shantou Museum",
        "Shantou Sports Center Stadium",
        "Sun Yat-sen Memorial Pavilion",
        "Queshi Pagoda",
    ],
    "zhongshan": [
        "Sun Yat-sen Memorial Hall",
        "Zhongshan Museum",
        "Zhongshan Sports Center Stadium",
        "Qijiang Park Tower",
        "Zhongshan Confucius Temple",
    ],
    "guadalajara": [
        "Guadalajara Cathedral",
        "Hospicio Cabañas",
        "Teatro Degollado",
        "Rotonda de los Jaliscienses Ilustres",
        "Minerva Fountain",
    ],
    "puebla": [
        "Puebla Cathedral",
        "Capilla del Rosario",
        "Biblioteca Palafoxiana",
        "Fort of Loreto",
        "Estadio Cuauhtémoc",
    ],
    "santiago-de-queretaro": [
        "Aqueduct of Querétaro",
        "Templo de Santa Rosa de Viterbo",
        "Teatro de la República",
        "Cerro de las Campanas",
        "Estadio Corregidora",
    ],
    "leon": [
        "León Cathedral",
        "Arco de la Calzada",
        "Templo Expiatorio",
        "Estadio León",
        "Forum Cultural Guanajuato",
    ],
    "leon-de-los-aldama": [
        "León Cathedral",
        "Arco de la Calzada",
        "Templo Expiatorio",
        "Estadio León",
        "Forum Cultural Guanajuato",
    ],
    "ciudad-juarez": [
        "Cathedral of Ciudad Juárez",
        "Misión de Guadalupe",
        "Museo de la Revolución en la Frontera",
        "Monumento a la Mexicanidad",
        "Estadio Olímpico Benito Juárez",
    ],
    "zapopan": [
        "Basílica de Zapopan",
        "Arcos de Zapopan",
        "Estadio Akron",
        "Templo de San Pedro Apóstol",
        "Centro Cultural Zapopan",
    ],
    "tijuana": [
        "Tijuana Cathedral",
        "Centro Cultural Tijuana",
        "Estadio Caliente",
        "Arco del Reloj",
        "Misión de Guadalupe",
    ],
    "ecatepec-de-morelos": [
        "Catedral del Sagrado Corazón de Jesús",
        "Casa de Morelos",
        "Estadio Neza 86",
        "Templo de San Cristóbal",
        "Museo Casa de la Cultura",
    ],
    "iztapalapa": [
        "Ermita de la Santa Cruz",
        "Museo Cabeza de Juárez",
        "Templo de San Lucas",
        "Estadio Neza 86",
        "Museo de Culturas Populares",
    ],
    "ottawa": [
        "Parliament Hill",
        "Peace Tower",
        "Château Laurier",
        "National Gallery of Canada",
        "Canadian Museum of History",
    ],
    "montreal": [
        "Notre-Dame Basilica of Montreal",
        "Olympic Stadium Montreal",
        "Saint Joseph's Oratory",
        "Place Ville Marie",
        "Montreal Biosphere",
    ],
    "san-antonio": [
        "Alamo Mission",
        "Tower of the Americas",
        "San Antonio Museum of Art",
        "Cathedral of San Fernando",
        "AT&T Center",
    ],
}


def build_corpus():
    """Join cities.csv + countries.csv + the hand-authored CAPITALS table into a
    render plan: one row per city with env, features, and nested output path."""
    countries = load_countries()
    cities = load_cities()
    landmarks = load_landmarks()
    authored = authored_by_country()
    order = {continent: index for index, continent in enumerate(CONTINENT_ORDER)}

    errors = []
    for code, row in countries.items():
        if row["name"] not in authored:
            errors.append(
                f"countries.csv row has no authored capital: {row['name']} ({code})"
            )
    for country in authored:
        if country not in {row["name"] for row in countries.values()}:
            errors.append(
                f"authored capital country missing from countries.csv: {country}"
            )
    if errors:
        raise SystemExit("\n".join(sorted(errors)))

    plan = []
    for city in cities:
        country = countries.get(city["country_code"])
        if country is None:
            raise SystemExit(
                f"city {city['id']} references unknown country code "
                f"{city['country_code']}"
            )
        authored_row = authored[country["name"]]
        is_capital = city["name"] == country["capital"]
        rng = random.Random(f"{country['name']}:{city['name']}")
        csv_picks = landmark_features(landmarks.get(city["id"], []))
        curated_picks = list(CITY_LANDMARKS.get(city["id"], []))
        classified = list(curated_picks)
        # hand-curated real landmark titles outrank the noisy geosearch corpus,
        # so scenes lead with what the city is actually famous for
        curated_title_picks = landmark_features(
            [(i + 1, t) for i, t in enumerate(CURATED_TITLES.get(city["id"], []))]
        )
        for pick in curated_title_picks:
            if pick not in classified and len(classified) < 5:
                classified.append(pick)
        for pick in csv_picks:
            if pick not in classified and len(classified) < 5:
                classified.append(pick)
        env = authored_row[2]
        if is_capital:
            # Hand-authored scenes stay primary; one extra real landmark may
            # join when it differs from the authored forms and there is room.
            feature_names = list(authored_row[3])
            canonical = {canonical_feature(name) for name in feature_names}
            extras = [f for f in classified if f not in canonical]
            if extras and len(feature_names) < 4:
                feature_names.append(extras[0])
        else:
            # The city's real landmarks lead: curated icons first, then
            # archetypes classified from landmarks.csv. Cultural filler keeps
            # every scene to at least two forms, and a modern tower often joins
            # because every corpus city is a major urban agglomeration.
            if not classified:
                feature_names = procedural_features(country["region"], rng)
            else:
                feature_names = list(classified)
                while len(feature_names) < 2:
                    palette = [
                        f
                        for f in REGION_FEATURES.get(country["region"], ["towers"])
                        if f not in feature_names
                    ]
                    if not palette:
                        break
                    feature_names.append(rng.choice(palette))
                if rng.random() < 0.6 and len(feature_names) < 3:
                    modern = rng.choice(["towers", "skyscraper"])
                    if modern not in feature_names:
                        feature_names.append(modern)
        path = (
            Path(slugify(country["continent"]))
            / slugify(country["region"])
            / slugify(country["name"])
            / f"{city['id']}.png"
        )
        plan.append(
            {
                "country": country["name"],
                "city": city["name"],
                "code": country["code"],
                "continent": country["continent"],
                "region": country["region"],
                "is_capital": is_capital,
                "lat": float(city["lat"]),
                "lon": float(city["lon"]),
                "timezone": city.get("timezone", ""),
                "id": city["id"],
                "env": env,
                "features": feature_names,
                "path": path,
                "sort": (
                    order[country["continent"]],
                    country["region"],
                    country["name"],
                    not is_capital,
                    city["name"].lower(),
                ),
            }
        )
    plan.sort(key=lambda row: row["sort"])
    return plan


def write_manifest(rows, out_dir):
    manifest = {
        "width": W,
        "height": H,
        "pixel_size": 1,
        "count": len(rows),
        "note": (
            "Colored nearest-neighbor pixel-art city scenes. Capitals are "
            "hand-authored in the CAPITALS table and may add one classified "
            "real landmark; non-capital scenes lead with landmark archetypes "
            "classified from landmarks.csv titles, falling back to regional "
            "palettes plus street furniture; vehicles are exported as sprite "
            "names per entry for the app's animated overlay rather than "
            "baked in. Entries are "
            "keyed for the Swift shell: capital carries the city display name, "
            "is_capital marks true national capitals."
        ),
        "capitals": rows,
    }
    (out_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    )


def select_entry(value, plan):
    """Resolve a --only selector as city or country:city, rejecting ambiguity."""
    if ":" in value:
        country_selector, city_selector = value.split(":", 1)
        matches = [
            entry
            for entry in plan
            if slugify(entry["country"]) == slugify(country_selector)
            and slugify(entry["city"]) == slugify(city_selector)
        ]
    else:
        matches = [entry for entry in plan if slugify(entry["city"]) == slugify(value)]

    if not matches:
        raise SystemExit(f"unknown city selector: {value}")
    if len(matches) > 1:
        choices = ", ".join(f"{entry['country']}:{entry['city']}" for entry in matches)
        raise SystemExit(f"ambiguous city selector {value}; use one of: {choices}")
    return matches[0]


def manifest_row(entry):
    rel = entry["path"]
    return {
        "country": entry["country"],
        "capital": entry["city"],
        "file": str(rel),
        "environment": entry["env"],
        "continent": entry["continent"],
        "code": entry["code"],
        "region": entry["region"],
        "is_capital": entry["is_capital"],
        "lat": entry["lat"],
        "lon": entry["lon"],
        "timezone": entry["timezone"],
        "vehicles": vehicles_for(entry["code"], entry["region"]),
        "water": entry["env"] in {"river", "canal", "sea", "harbor", "lake"},
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--force", action="store_true", help="overwrite existing PNG files"
    )
    parser.add_argument(
        "--only",
        help="render one city by city name/slug or country:city selector",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=OUT_DIR,
        help="asset output directory (default: packages/assets/arts/cities)",
    )
    args = parser.parse_args()

    validate_capitals()
    plan = build_corpus()
    out_dir = args.output_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    selected_entry = select_entry(args.only, plan) if args.only else None

    rows = []
    rendered = 0
    skipped = 0

    for entry in plan:
        rel = entry["path"]
        path = out_dir / rel
        rows.append(manifest_row(entry))
        if selected_entry and entry is not selected_entry:
            continue
        if path.exists() and not args.force:
            skipped += 1
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        canvas = render_capital(
            entry["country"],
            entry["city"],
            entry["env"],
            entry["features"],
            region=entry["region"],
            code=entry["code"],
            city_id=entry["id"],
        )
        canvas.write_png(path)
        rendered += 1

    write_manifest(rows, out_dir)

    expected = len(rows) if selected_entry is None else 1
    if selected_entry is None:
        existing = sum(1 for row in rows if (out_dir / row["file"]).exists())
    else:
        selected_file = str(selected_entry["path"])
        existing = int((out_dir / selected_file).exists())
    print(
        f"rendered={rendered} skipped={skipped} "
        f"assets={existing}/{expected} out={out_dir}"
    )
    if existing != expected:
        missing = [row["file"] for row in rows if not (out_dir / row["file"]).exists()]
        raise SystemExit("missing assets: " + ", ".join(missing[:10]))


if __name__ == "__main__":
    main()
