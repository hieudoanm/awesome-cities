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
ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / "cities"


def rgb(r, g, b, a=255):
    return (r, g, b, a)


def shade(color, factor):
    """Darken an rgb tuple toward black by factor (0..1) for shadow faces."""
    r, g, b = color[0], color[1], color[2]
    return (int(r * factor), int(g * factor), int(b * factor), color[3])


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


def draw_skyline(c, env, features, rng):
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
    landmark_xs = positions_for(min(len(features), 5)) if features else []
    x = 2
    while x < W - 4:
        bw = rng.randint(5, 10)
        near_landmark = any(abs((x + bw // 2) - lx) < 15 for lx in landmark_xs)
        gap_chance = 0.55 if near_landmark else 0.12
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
        c.line(x, y, x + 1, y - 8, trunk)
        c.line(x + 1, y, x + 1, y - 8, trunk)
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
        c.fill_circle(x, y - 8, 4, GREEN)
        c.fill_circle(x - 3, y - 6, 3, DARK_GREEN)
        c.fill_circle(x + 3, y - 6, 3, DARK_GREEN)
        c.fill_circle(x, y - 5, 2, rgb(38, 96, 60))
        for hx, hy in [(-1, -10), (2, -8), (-3, -7), (1, -11)]:
            c.set(x + hx, y + hy, rgb(96, 160, 96))


def draw_bush(c, x, y):
    c.fill_circle(x - 3, y - 1, 2, DARK_GREEN)
    c.fill_circle(x, y - 2, 3, GREEN)
    c.fill_circle(x + 3, y - 1, 2, DARK_GREEN)
    c.fill_rect(x - 5, y - 1, x + 5, y, DARK_GREEN)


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
    petals = [
        rgb(226, 84, 92),
        rgb(246, 205, 82),
        rgb(178, 124, 220),
        rgb(238, 238, 240),
    ]
    for i, (dx, height) in enumerate([(-4, 3), (-1, 4), (1, 3), (4, 4), (2, 2)]):
        c.line(x + dx, y, x + dx, y - height, rgb(46, 118, 60))
        c.set(x + dx, y - height - 1, petals[i % len(petals)])
        c.set(x + dx - 1, y - height, petals[i % len(petals)])
    c.set(x - 2, y, rgb(46, 118, 60))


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
    c.line(x, y, x, y - 10, INK)
    c.line(x, y - 10, x + 3, y - 10, INK)
    c.set(x, y - 1, INK)
    c.fill_rect(x + 2, y - 9, x + 4, y - 8, rgb(255, 214, 124))
    c.set(x + 3, y - 7, rgb(255, 233, 164))
    c.set(x + 3, y - 6, rgb(255, 233, 164))
    c.set(x + 3, y - 10, INK)


def draw_bench(c, x, y):
    wood = rgb(146, 100, 58)
    # seat slat, then a gap, then the backrest slat — air between them is
    # what makes it read as a bench rather than a crate
    c.fill_rect(x - 5, y - 3, x + 5, y - 3, wood)
    c.fill_rect(x - 5, y - 6, x - 5, y - 5, wood)
    c.fill_rect(x - 4, y - 6, x + 5, y - 6, wood)
    c.fill_rect(x - 4, y - 2, x - 3, y, INK)
    c.fill_rect(x + 3, y - 2, x + 4, y, INK)


def draw_bin(c, x, y):
    body = rgb(70, 98, 74)
    c.fill_rect(x - 2, y - 5, x + 2, y, body)
    c.fill_rect(x - 3, y - 6, x + 3, y - 5, rgb(52, 74, 56))
    c.line(x - 2, y - 3, x + 2, y - 3, rgb(52, 74, 56))
    c.set(x, y - 4, rgb(28, 42, 32))


def draw_signpost(c, x, y):
    c.line(x, y, x, y - 9, INK)
    board = rgb(42, 110, 170)
    c.fill_rect(x - 4, y - 9, x + 2, y - 8, board)
    c.fill_poly([(x + 2, y - 10), (x + 5, y - 8), (x + 2, y - 7)], board)
    c.fill_rect(x - 2, y - 6, x + 4, y - 5, rgb(196, 55, 55))
    c.fill_poly([(x - 2, y - 7), (x - 5, y - 5), (x - 2, y - 4)], rgb(196, 55, 55))
    for bx in range(x - 3, x + 1):
        c.set(bx, y - 8, WHITE)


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
    water = rgb(120, 190, 228)
    c.fill_rect(x - 5, y - 2, x + 5, y, stone)
    c.fill_rect(x - 4, y - 1, x + 4, y - 1, water)
    c.line(x - 5, y - 2, x + 5, y - 2, rgb(140, 144, 150))
    c.fill_rect(x - 1, y - 4, x + 1, y - 3, stone)
    c.set(x, y - 5, water)
    c.set(x, y - 6, water)
    c.set(x - 1, y - 6, water)
    c.set(x + 1, y - 7, water)
    c.set(x - 2, y - 5, water)
    c.set(x + 2, y - 5, water)


def draw_car(c, x, y, color=None):
    color = color or RED
    c.fill_rect(x - 5, y - 3, x + 5, y - 1, color)
    c.fill_rect(x - 3, y - 5, x + 2, y - 3, color)
    c.fill_rect(x - 2, y - 5, x, y - 4, GLASS_LIGHT)
    c.set(x + 1, y - 4, GLASS_LIGHT)
    c.line(x - 5, y - 2, x + 5, y - 2, SAND_DARK)
    for wx in (x - 3, x + 3):
        c.set(wx, y, INK)
        c.set(wx, y - 1, INK)
        c.set(wx + (1 if wx < x else -1), y, INK)
    c.set(x - 5, y - 3, rgb(255, 226, 128))
    c.set(x + 5, y - 3, rgb(196, 42, 48))


def draw_boat(c, x, y):
    hull = rgb(128, 77, 48)
    c.fill_poly(
        [(x - 8, y - 2), (x + 8, y - 2), (x + 5, y), (x - 5, y)],
        hull,
    )
    c.line(x - 7, y - 2, x + 7, y - 2, rgb(96, 55, 32))
    c.line(x - 5, y - 1, x + 5, y - 1, rgb(96, 55, 32))
    c.line(x, y - 2, x, y - 11, INK)
    c.set(x + 1, y - 12, RED)
    c.line(x + 1, y - 12, x + 3, y - 11, RED)
    c.fill_poly([(x + 1, y - 11), (x + 1, y - 3), (x + 7, y - 3)], WHITE)
    c.fill_poly([(x - 1, y - 10), (x - 1, y - 3), (x - 6, y - 3)], CLOUD_SHADE)
    c.line(x - 1, y - 6, x - 5, y - 4, rgb(226, 232, 240))
    c.line(x + 1, y - 7, x + 5, y - 4, rgb(226, 232, 240))


def draw_bus(c, x, y, color=None):
    color = color or rgb(219, 128, 43)
    c.fill_rect(x - 7, y - 6, x + 7, y - 1, color)
    for wx in range(x - 5, x + 5, 3):
        c.fill_rect(wx, y - 5, wx + 1, y - 4, GLASS_LIGHT)
    c.line(x - 7, y - 3, x + 7, y - 3, SAND_DARK)
    c.line(x + 4, y - 6, x + 4, y - 1, INK)
    for wx in (x - 5, x + 5):
        c.set(wx, y, INK)
        c.set(wx + (1 if wx < x else -1), y, INK)
        c.set(wx, y - 1, INK)
    c.set(x + 7, y - 2, rgb(255, 226, 128))
    c.set(x - 7, y - 2, rgb(196, 42, 48))


def draw_doubledecker(c, x, y):
    red = rgb(196, 42, 48)
    c.fill_rect(x - 7, y - 8, x + 7, y - 1, red)
    for wx in range(x - 5, x + 5, 3):
        c.fill_rect(wx, y - 7, wx + 1, y - 6, GLASS_LIGHT)
        c.fill_rect(wx, y - 4, wx + 1, y - 3, GLASS_LIGHT)
    c.line(x - 7, y - 5, x + 7, y - 5, WHITE)
    c.set(x - 5, y, INK)
    c.set(x + 5, y, INK)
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
    c.fill_rect(x - 3, y - 6, x + 3, y - 5, roof)
    c.set(x - 4, y - 5, roof)
    c.set(x + 4, y - 5, roof)
    c.fill_rect(x - 3, y - 4, x + 3, y - 1, body)
    c.fill_rect(x + 1, y - 4, x + 3, y - 3, GLASS_LIGHT)
    c.set(x - 2, y, INK)
    c.set(x + 2, y, INK)
    c.set(x, y, INK)


def draw_scooter(c, x, y):
    c.set(x - 3, y, INK)
    c.set(x + 3, y, INK)
    c.line(x - 2, y - 1, x + 2, y - 1, INK)
    c.line(x + 2, y - 1, x + 3, y - 4, INK)
    c.fill_rect(x - 2, y - 4, x, y - 2, rgb(28, 62, 122))
    c.fill_circle(x, y - 6, 1, rgb(222, 80, 62))
    c.line(x + 1, y - 3, x + 3, y - 4, rgb(28, 62, 122))


def draw_bicycle(c, x, y):
    c.set(x - 3, y, INK)
    c.set(x - 3, y - 1, INK)
    c.set(x + 3, y, INK)
    c.set(x + 3, y - 1, INK)
    c.line(x - 3, y - 1, x, y - 3, INK)
    c.line(x + 3, y - 1, x, y - 3, INK)
    c.line(x, y - 3, x + 3, y - 1, INK)
    c.fill_rect(x - 1, y - 6, x, y - 4, rgb(62, 92, 128))
    c.fill_circle(x, y - 7, 1, rgb(226, 178, 132))


def draw_jeepney(c, x, y):
    silver = rgb(196, 204, 208)
    c.fill_rect(x - 8, y - 5, x + 8, y - 1, silver)
    for wx in range(x - 6, x + 6, 3):
        c.fill_rect(wx, y - 4, wx + 1, y - 3, GLASS_DARK)
    c.line(x - 8, y - 2, x + 8, y - 2, rgb(214, 48, 49))
    c.line(x - 8, y - 6, x + 8, y - 6, rgb(45, 112, 178))
    c.set(x - 6, y, INK)
    c.set(x + 6, y, INK)
    c.set(x + 8, y - 3, rgb(255, 226, 128))


def draw_tram(c, x, y, color=None):
    color = color or rgb(228, 175, 55)
    c.fill_rect(x - 8, y - 7, x + 8, y - 1, color)
    for wx in range(x - 6, x + 6, 4):
        c.fill_rect(wx, y - 6, wx + 2, y - 4, GLASS_LIGHT)
    c.line(x - 8, y - 2, x + 8, y - 2, INK)
    c.line(x, y - 8, x + 3, y - 11, INK)
    c.set(x - 5, y, INK)
    c.set(x + 5, y, INK)


def draw_pickup(c, x, y, color=None):
    color = color or rgb(232, 236, 238)
    c.fill_rect(x - 6, y - 3, x + 6, y - 1, color)
    c.fill_rect(x + 1, y - 5, x + 5, y - 3, color)
    c.fill_rect(x + 2, y - 5, x + 4, y - 4, GLASS_LIGHT)
    c.line(x - 6, y - 3, x, y - 3, CONCRETE_DARK)
    c.set(x - 4, y, INK)
    c.set(x + 4, y, INK)


def draw_phonebox(c, x, y):
    red = rgb(176, 32, 40)
    c.fill_rect(x - 2, y - 9, x + 2, y, red)
    c.set(x - 1, y - 10, red)
    c.set(x, y - 10, red)
    c.set(x + 1, y - 10, red)
    c.set(x, y - 11, red)
    for wy in (y - 7, y - 5, y - 3):
        c.fill_rect(x - 1, wy, x + 1, wy, rgb(238, 231, 213))
    c.line(x, y - 8, x, y - 1, red)


def draw_postbox(c, x, y, color=None):
    color = color or rgb(196, 42, 48)
    c.fill_rect(x - 1, y - 5, x + 1, y, color)
    c.set(x - 1, y - 6, color)
    c.set(x, y - 6, color)
    c.set(x + 1, y - 6, color)
    c.line(x - 1, y - 4, x + 1, y - 4, INK)
    c.set(x, y - 2, rgb(255, 230, 150))


def draw_hydrant(c, x, y):
    red = rgb(210, 60, 48)
    c.fill_rect(x - 1, y - 3, x + 1, y, red)
    c.set(x, y - 4, red)
    c.set(x - 2, y - 2, red)
    c.set(x + 2, y - 2, red)
    c.set(x, y - 5, rgb(240, 210, 90))


def draw_vendingmachine(c, x, y):
    body = rgb(228, 232, 238)
    c.fill_rect(x - 2, y - 8, x + 2, y, body)
    c.fill_rect(x - 1, y - 7, x + 1, y - 3, rgb(178, 224, 240))
    for wy in (y - 6, y - 4):
        c.line(x - 1, wy, x + 1, wy, rgb(240, 250, 252))
    c.line(x - 2, y - 2, x + 2, y - 2, INK)
    c.set(x + 2, y - 7, rgb(224, 60, 60))


def draw_trafficlight(c, x, y):
    c.line(x, y, x, y - 8, INK)
    c.fill_rect(x - 1, y - 11, x + 1, y - 8, INK)
    c.set(x, y - 10, rgb(232, 70, 56))
    c.set(x, y - 9, rgb(245, 196, 66))
    c.set(x, y - 8, rgb(90, 200, 110))


def draw_lantern(c, x, y):
    c.line(x, y, x, y - 9, INK)
    c.line(x, y - 9, x + 3, y - 9, INK)
    c.line(x + 3, y - 9, x + 3, y - 8, INK)
    c.fill_ellipse(x + 3, y - 6, 2, 2, rgb(224, 60, 52))
    c.set(x + 3, y - 4, rgb(245, 196, 66))


def draw_airplane(c, x, y):
    """Jet airliner in side view, nose right; y is the fuselage center line."""
    body = rgb(236, 240, 244)
    belly = rgb(178, 190, 200)
    fin = rgb(196, 55, 55)
    c.fill_rect(x - 7, y - 1, x + 5, y, body)
    c.line(x - 7, y, x + 5, y, belly)
    c.set(x + 6, y - 1, body)
    c.set(x + 6, y, body)
    c.set(x + 7, y - 1, body)
    c.set(x - 8, y, body)
    c.set(x + 5, y - 1, GLASS_DARK)
    c.set(x + 4, y - 1, GLASS_DARK)
    for wx in range(x - 4, x + 2, 2):
        c.set(wx, y - 1, GLASS_DARK)
    # tail fin and horizontal stabilizer
    c.line(x - 7, y - 2, x - 6, y - 4, fin)
    c.line(x - 8, y - 2, x - 7, y - 3, fin)
    c.line(x - 8, y - 1, x - 10, y - 2, body)
    # main wing sweeping back under the fuselage, with an engine pod
    c.line(x + 2, y + 1, x - 2, y + 4, body)
    c.line(x + 1, y + 1, x - 3, y + 4, body)
    c.set(x - 3, y + 3, belly)
    c.set(x - 2, y + 3, belly)


def draw_helicopter(c, x, y):
    """Light helicopter, nose right; y is the skid line."""
    body = rgb(214, 84, 60)
    dark = rgb(31, 42, 55)
    c.fill_rect(x - 4, y - 5, x + 2, y - 2, body)
    c.fill_rect(x + 1, y - 5, x + 2, y - 3, GLASS_LIGHT)
    c.set(x + 3, y - 4, GLASS_LIGHT)
    c.set(x - 5, y - 4, body)
    c.set(x - 5, y - 3, body)
    c.line(x - 5, y - 4, x - 10, y - 5, body)
    c.line(x - 5, y - 3, x - 10, y - 4, body)
    c.line(x - 10, y - 3, x - 10, y - 7, dark)
    c.line(x - 11, y - 6, x - 9, y - 6, dark)
    c.set(x - 10, y - 8, dark)
    c.line(x - 1, y - 6, x - 1, y - 7, dark)
    c.line(x - 7, y - 8, x + 5, y - 8, dark)
    c.line(x - 3, y - 1, x - 3, y, dark)
    c.line(x + 1, y - 1, x + 1, y, dark)
    c.line(x - 5, y, x + 3, y, dark)
    c.line(x - 4, y - 2, x + 2, y - 2, shade(body, 0.7))


def draw_motorcycle(c, x, y):
    frame = rgb(196, 55, 55)
    # chunky wheel pairs, rear and front
    c.fill_rect(x - 4, y - 1, x - 3, y, INK)
    c.fill_rect(x + 2, y - 1, x + 3, y, INK)
    # low red frame rail connecting the wheels, with tank and seat
    c.line(x - 2, y - 2, x + 2, y - 2, frame)
    c.set(x, y - 3, frame)
    c.set(x + 1, y - 3, frame)
    c.set(x - 2, y - 3, INK)
    c.set(x - 1, y - 3, INK)
    # front fork and handlebar
    c.line(x + 2, y - 3, x + 1, y - 5, INK)
    c.set(x + 1, y - 6, INK)
    # rider leaning forward, dark leathers, bright full-face helmet
    c.fill_rect(x - 2, y - 6, x - 1, y - 4, rgb(40, 48, 60))
    c.set(x, y - 5, rgb(40, 48, 60))
    c.fill_circle(x, y - 8, 1, rgb(232, 238, 242))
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
    c.fill_rect(
        x - 19,
        base - 7,
        x + 19,
        base - 4,
        BRIDGE_DARK if (BRIDGE_DARK := rgb(42, 91, 132)) else INK,
    )
    c.line(x - 20, base - 8, x + 20, base - 8, WATER_DARK)
    for tx in [x - 11, x + 11]:
        c.fill_rect(tx - 2, base - 22, tx + 2, base - 4, rgb(176, 210, 222))
        c.fill_poly([(tx - 3, base - 22), (tx, base - 28), (tx + 3, base - 22)], BLUE)
    c.line(x - 19, base - 8, x - 11, base - 21, BLUE)
    c.line(x - 11, base - 21, x + 11, base - 21, BLUE)
    c.line(x + 11, base - 21, x + 19, base - 8, BLUE)
    for dx in [-15, -5, 0, 5, 15]:
        c.line(x + dx, base - 16 if abs(dx) < 12 else base - 12, x + dx, base - 8, BLUE)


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
    c.fill_poly(
        [
            (x - 18, base),
            (x - 12, base - 12),
            (x - 4, base),
            (x + 1, base - 18),
            (x + 9, base),
            (x + 14, base - 8),
            (x + 18, base),
        ],
        WHITE,
    )
    c.line(x - 12, base - 12, x - 4, base, rgb(170, 191, 199))
    c.line(x + 1, base - 18, x + 9, base, rgb(170, 191, 199))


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


# Bespoke per-city landmark sprites: hand-authored portraits of specific real
# buildings with hand-tuned x positions, taking precedence over the generic
# archetype layer. value: [(slug, draw_fn, x), ...] left-to-right paint order.
BESPOKE_LANDMARKS = {
    "ho-chi-minh-city": [
        ("notre-dame-cathedral-basilica", draw_notre_dame_saigon, 20),
        ("independence-palace", draw_independence_palace, 54),
        ("ben-thanh-market", draw_ben_thanh_market, 95),
        ("bitexco-financial-tower", draw_bitexco_tower, 138),
        ("landmark-81", draw_landmark81, 166),
    ],
}


def positions_for(count):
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
    draw_backdrop(c, env, rng)
    draw_skyline(c, env, feature_names, rng)
    draw_foreground(c, env, rng)

    if city_id in BESPOKE_LANDMARKS:
        for _slug, draw, x in BESPOKE_LANDMARKS[city_id]:
            draw(c, x, BASE_Y)
    else:
        features = []
        for name in feature_names:
            canonical = canonical_feature(name)
            if canonical not in features:
                features.append(canonical)
        positions = positions_for(len(features))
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
    "sydney": ["opera", "bridge"],
    "melbourne": ["tower", "towers"],
    "auckland": ["needle", "towers"],
    # north america
    "new-york-city": ["statue", "skyscraper"],
    "san-francisco": ["bridge"],
    "seattle": ["needle", "skyscraper"],
    "chicago": ["skyscraper", "twintowers"],
    "philadelphia": ["cityhall"],
    "boston": ["church", "towers"],
    "toronto": ["needle", "skyscraper"],
    "montreal": ["stadium", "towers"],
    "vancouver": ["towers", "skyscraper"],
    "las-vegas": ["wheel", "towers"],
    # latin america
    "rio-de-janeiro": ["statue", "towers"],
    "sao-paulo": ["skyscraper", "towers"],
    "cartagena": ["fort", "church"],
    "cusco": ["cathedral", "temple"],
    # europe
    "barcelona": ["basilica", "towers"],
    "seville": ["cathedral", "minaret"],
    "valencia": ["cityhall", "towers"],
    "bilbao": ["museum", "bridge"],
    "lyon": ["basilica", "towers"],
    "marseille": ["basilica", "fort"],
    "milan": ["cathedral", "castle"],
    "florence": ["cathedral", "dome"],
    "venice": ["canalhouses", "basilica"],
    "naples": ["castle", "church"],
    "turin": ["needle", "palace"],
    "edinburgh": ["castle", "clocktower"],
    "glasgow": ["cathedral", "towers"],
    "liverpool": ["clocktower", "towers"],
    "manchester": ["tower", "skyscraper"],
    "cologne": ["cathedral"],
    "hamburg": ["opera", "bridge"],
    "frankfurt": ["skyscraper", "twintowers"],
    "munich": ["cityhall", "church"],
    "stuttgart": ["needle", "towers"],
    "krakow": ["castle", "church"],
    "antwerp": ["cathedral", "towers"],
    "ghent": ["clocktower", "canalhouses"],
    "rotterdam": ["skyscraper", "bridge"],
    "geneva": ["cathedral", "towers"],
    "zurich": ["church", "towers"],
    "salzburg": ["fort", "church"],
    "saint-petersburg": ["onion", "palace"],
    # asia
    "istanbul": ["mosque", "minaret"],
    "dubai": ["needle", "skyscraper"],
    "osaka": ["castle", "towers"],
    "kyoto": ["pagoda", "temple"],
    "nagoya": ["castle"],
    "yokohama": ["wheel", "towers"],
    "shanghai": ["orb_tower", "skyscraper"],
    "hong-kong": ["skyscraper", "towers"],
    "shenzhen": ["skyscraper", "towers"],
    "guangzhou": ["needle", "towers"],
    "agra": ["mosque", "minaret"],
    "mumbai": ["gate", "skyscraper"],
    "kolkata": ["dome", "monument"],
    "chennai": ["temple"],
    "jaipur": ["palace", "fort"],
    "varanasi": ["temple", "steps"],
    "siem-reap": ["temple"],
    "luang-prabang": ["temple", "pagoda"],
    # africa
    "cape-town": ["rock", "stadium"],
    "johannesburg": ["skyscraper", "towers"],
    "casablanca": ["mosque", "minaret"],
    "marrakech": ["minaret", "fort"],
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
    ("christ the redeemer", "statue"),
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
    ("sobor", "cathedral"),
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

LANDMARK_PATTERNS = [
    (re.compile(r"\b" + re.escape(keyword) + r"\b"), feature)
    for keyword, feature in LANDMARK_RULES
]


def classify_landmark(title):
    """Map a Wikipedia landmark title to a canonical FEATURES key, or None."""
    text = title.lower()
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
    # ----------------------------------------------------------- vietnam
    "hanoi": [
        "Ho Chi Minh Mausoleum",
        "Temple of Literature",
        "Turtle Tower",
        "Long Bien Bridge",
        "Thang Long Citadel",
    ],
    "da-nang": [
        "Dragon Bridge",
        "Museum of Cham Sculpture",
        "Da Nang Cathedral",
        "Han River Bridge",
        "Thuan Phuoc Bridge",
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
    "vinh": [
        "Vinh Stadium",
        "Hong Son Temple",
        "Ben Thuy Bridge",
        "Nghe An Museum",
        "Vinh Cathedral",
    ],
    "thanh-hoa": [
        "Ham Rong Bridge",
        "Thanh Hoa Stadium",
        "Thanh Hoa Cathedral",
        "Ho Citadel",
        "Thanh Hoa Museum",
    ],
    "bien-hoa": [
        "Citadel of Bien Hoa",
        "Buu Long Pagoda",
        "Bien Hoa Cathedral",
        "Dong Nai Bridge",
        "Bien Hoa Museum",
    ],
    # ------------------------------------------------------- united kingdom
    "liverpool": [
        "Anfield",
        "Goodison Park",
        "Liverpool Cathedral",
        "Royal Liver Building Tower",
        "Walker Art Gallery",
    ],
    "manchester": [
        "Old Trafford",
        "Etihad Stadium",
        "Manchester Cathedral",
        "Manchester City Hall",
        "Manchester Museum",
    ],
    "london": [
        "Wembley Stadium",
        "Tower Bridge",
        "Big Ben",
        "Westminster Abbey",
        "Emirates Stadium",
    ],
    "newcastle-upon-tyne": [
        "St James' Park",
        "Tyne Bridge",
        "Newcastle Castle",
        "Grey's Monument",
        "Newcastle Cathedral",
    ],
    "leeds": [
        "Elland Road",
        "Leeds City Hall",
        "Leeds Cathedral",
        "Kirkstall Abbey",
        "Leeds Minster Church",
    ],
    "birmingham": [
        "Villa Park",
        "Birmingham Museum",
        "St Philip's Cathedral",
        "Birmingham Council House Palace",
        "BT Tower Birmingham",
    ],
    "glasgow": [
        "Celtic Park",
        "Ibrox Stadium",
        "Hampden Park",
        "Glasgow Cathedral",
        "Glasgow City Chambers Palace",
    ],
    "sheffield": [
        "Hillsborough Stadium",
        "Bramall Lane",
        "Sheffield Cathedral",
        "Sheffield City Hall",
        "Sheffield Castle",
    ],
    "southampton": [
        "St Mary's Stadium",
        "Southampton Castle",
        "Southampton City Art Gallery",
        "St Mary's Church Southampton",
        "Southampton Civic Centre Tower",
    ],
    "belfast": [
        "Windsor Park",
        "Belfast City Hall",
        "Belfast Castle",
        "St Anne's Cathedral Belfast",
        "Albert Memorial Clock Belfast",
    ],
    "edinburgh": [
        "Edinburgh Castle",
        "Murrayfield Stadium",
        "Easter Road",
        "St Giles' Cathedral",
        "Scott Monument",
    ],
    "bristol": [
        "Ashton Gate",
        "Clifton Suspension Bridge",
        "Bristol Cathedral",
        "Bristol Museum",
        "Cabot Tower Bristol",
    ],
    "nottingham": [
        "City Ground",
        "Nottingham Castle",
        "Ye Olde Trip to Jerusalem Church",
        "Nottingham Cathedral",
        "Trent Bridge Stadium",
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
    "san-francisco": [
        "Golden Gate Bridge",
        "Transamerica Pyramid",
        "Coit Tower",
        "Palace of Fine Arts",
        "San Francisco City Hall",
    ],
    "washington-d-c": [
        "United States Capitol",
        "White House",
        "Washington Monument",
        "Lincoln Memorial",
        "Jefferson Memorial",
    ],
    "washington": [
        "United States Capitol",
        "White House",
        "Washington Monument",
        "Lincoln Memorial",
        "National Cathedral",
    ],
    "boston": [
        "Boston City Hall",
        "Trinity Church Boston",
        "Boston Museum of Fine Arts",
        "Zakim Bridge",
        "Old North Church",
    ],
    "philadelphia": [
        "Philadelphia City Hall",
        "Independence Hall Tower",
        "Philadelphia Museum of Art",
        "Ben Franklin Bridge",
        "Cathedral Basilica of Saints Peter and Paul",
    ],
    "seattle": [
        "Space Needle",
        "Seattle Art Museum",
        "Smith Tower",
        "Aurora Bridge",
        "Seattle Great Wheel",
    ],
    "st-louis": [
        "Gateway Arch",
        "St Louis Cathedral Basilica",
        "St Louis Art Museum",
        "Eads Bridge",
        "Civil Courts Building Tower",
    ],
    "las-vegas": [
        "Stratosphere Tower",
        "Mob Museum",
        "Las Vegas Stadium",
        "Caesars Palace",
        "Luxor Pyramid",
    ],
    "miami": [
        "Freedom Tower Miami",
        "Miami Museum Tower",
        "Vizcaya Museum",
        "Cathedral of Saint Mary Miami",
        "American Airlines Arena Stadium",
    ],
    "atlanta": [
        "Bank of America Plaza Tower",
        "Atlanta Fox Theatre",
        "Atlanta History Center Museum",
        "Mercedes-Benz Stadium",
        "Atlanta City Hall",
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
    "denver": [
        "Denver Art Museum",
        "Colorado State Capitol",
        "Denver Cathedral",
        "Mile High Stadium",
        "Daniels and Fisher Tower",
    ],
    "detroit": [
        "Detroit Institute of Arts Museum",
        "Michigan Central Station Tower",
        "Ambassador Bridge",
        "Cathedral of the Most Blessed Sacrament",
        "Fisher Building Tower",
    ],
    "minneapolis": [
        "Minneapolis Institute of Art Museum",
        "Stone Arch Bridge",
        "Basilica of Saint Mary",
        "US Bank Stadium",
        "Foshay Tower",
    ],
    "cincinnati": [
        "Cincinnati Museum Center",
        "Roebling Suspension Bridge",
        "Cincinnati Cathedral",
        "Carew Tower",
        "Cincinnati City Hall",
    ],
    "nashville": [
        "Nashville Parthenon",
        "Ryman Auditorium Palace",
        "Country Music Hall of Fame Museum",
        "Shelby Street Bridge",
        "Tennessee State Museum",
        "Tennessee State Capitol",
    ],
    "orlando": [
        "Orlando Eye Wheel",
        "Orlando Museum of Art",
        "St James Cathedral Orlando",
        "Camping World Stadium",
        "Orlando City Hall Tower",
    ],
    "salt-lake-city": [
        "Salt Lake Temple",
        "Utah State Capitol",
        "Salt Lake City Hall",
        "Natural History Museum of Utah",
        "Salt Lake Tabernacle",
    ],
    "portland": [
        "Portland Art Museum",
        "St Johns Bridge",
        "Portland Cathedral",
        "Providence Park Stadium",
        "Portlandia Statue",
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
    "pittsburgh": [
        "Cathedral of Learning Tower",
        "Pittsburgh Steel Bridge",
        "Carnegie Museum",
        "Heinz Field Stadium",
        "Pittsburgh City County Building Palace",
    ],
    "cleveland": [
        "Terminal Tower",
        "Cleveland Museum of Art",
        "Cleveland Cathedral",
        "Rock Hall Museum Pyramid",
        "Cleveland Stadium",
    ],
    "baltimore": [
        "Baltimore Washington Monument",
        "Baltimore Museum of Art",
        "Baltimore Basilica",
        "Camden Yards Stadium",
        "Baltimore City Hall",
    ],
    "buffalo": [
        "Buffalo City Hall",
        "Albright Knox Gallery",
        "Buffalo Cathedral",
        "Peace Bridge",
        "Buffalo Central Terminal Tower",
    ],
    "milwaukee": [
        "Milwaukee Art Museum",
        "Milwaukee Cathedral",
        "Milwaukee City Hall",
        "Miller Park Stadium",
        "Northwestern Mutual Tower",
    ],
    "indianapolis": [
        "Soldiers and Sailors Monument",
        "Indianapolis Museum of Art",
        "Lucas Oil Stadium",
        "Indianapolis Cathedral",
        "Circle Tower",
    ],
    "kansas-city": [
        "Kansas City City Hall",
        "Nelson Atkins Museum",
        "Kansas City Cathedral",
        "Arrowhead Stadium",
        "Kansas City Power and Light Tower",
    ],
    "columbus": [
        "Ohio State Capitol",
        "Columbus Museum of Art",
        "Columbus Cathedral",
        "Ohio Stadium",
        "LeVeque Tower",
    ],
    "charlotte": [
        "Bank of America Stadium",
        "Mint Museum",
        "Charlotte Cathedral",
        "Bank of America Corporate Center Tower",
        "Charlotte City Hall",
    ],
    "memphis": [
        "Memphis Pyramid",
        "Memphis Brooks Museum",
        "Memphis Cathedral",
        "Hernando de Soto Bridge",
        "Memphis Sterick Tower",
    ],
    "louisville": [
        "Louisville Cathedral",
        "Speed Art Museum",
        "Louisville Slugger Museum Tower",
        "Kennedy Bridge Louisville",
        "Louisville Metro Hall Palace",
    ],
    "jacksonville": [
        "Basilica of the Immaculate Conception Jacksonville",
        "Jacksonville Museum",
        "EverBank Stadium",
        "Main Street Bridge Jacksonville",
        "Jacksonville City Hall Tower",
    ],
    "new-orleans": [
        "St Louis Cathedral New Orleans",
        "New Orleans Museum of Art",
        "Superdome Stadium",
        "Crescent City Connection Bridge",
        "New Orleans City Hall Tower",
    ],
    "tampa": [
        "Tampa Museum of Art",
        "Raymond James Stadium",
        "Tampa Theatre",
        "Sunshine Skyway Bridge",
        "Plant Hall Minaret Tampa",
    ],
    "raleigh": [
        "North Carolina State Capitol",
        "North Carolina Museum of Art",
        "Raleigh Cathedral",
        "PNC Arena Stadium",
        "Raleigh Memorial Auditorium",
    ],
    "sacramento": [
        "California State Capitol",
        "Sacramento Tower Bridge",
        "Crocker Art Museum",
        "Sacramento Cathedral",
        "Sacramento Memorial Auditorium",
    ],
    "san-jose-us": [
        "San Jose City Hall",
        "San Jose Museum of Art",
        "Cathedral Basilica of St Joseph",
        "SAP Center Stadium",
        "San Jose Electric Light Tower",
    ],
    "san-antonio": [
        "Alamo Mission",
        "Tower of the Americas",
        "San Antonio Museum of Art",
        "Cathedral of San Fernando",
        "Tobin Center",
    ],
    "tucson": [
        "Arizona Stadium",
        "Tucson Museum of Art",
        "San Xavier Mission Church",
        "Tucson Cathedral",
        "Pima County Courthouse",
    ],
    "fort-worth": [
        "Fort Worth Water Gardens Monument",
        "Kimbell Art Museum",
        "Fort Worth Cathedral",
        "AT&T Stadium",
        "Fort Worth City Hall Tower",
    ],
    "austin": [
        "Texas State Capitol",
        "Austin Cathedral",
        "Austin Museum Tower",
        "Pennybacker Bridge",
        "Frost Bank Tower",
    ],
    "honolulu": [
        "Iolani Palace",
        "Honolulu Cathedral",
        "Aloha Tower",
        "Honolulu Museum of Art",
        "Diamond Head Lighthouse",
    ],
    "anchorage": [
        "Anchorage Museum",
        "Holy Family Cathedral Anchorage",
        "Alaska Stadium Anchorage",
        "Fourth Avenue Theatre Anchorage",
        "Captain Cook Statue",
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
