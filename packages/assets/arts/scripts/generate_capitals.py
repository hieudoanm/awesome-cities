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
import sys
import unicodedata
import zlib
from pathlib import Path

W, H = 180, 60
BASE_Y = H - 1  # buildings touch the bottom edge; no ground strip
ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "sprites" / "cities"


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


def draw_skyline(c, env, features, rng, landmark_xs=None, landmark_spans=None):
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
    # dense bespoke scenes carry five monuments edge-to-edge: the fabric's job
    # is continuous low infill the landmarks rise out of, not thinned-out
    # framing — sparse coverage here reads as dead gaps between the portraits
    dense = len(landmark_xs) >= 4
    x = 2
    while x < W - 4:
        bw = rng.randint(5, 10)
        if landmark_spans:
            overlap = any(x <= hi + 1 and x + bw >= lo - 1 for lo, hi in landmark_spans)
            near_landmark = overlap or any(
                x <= hi + 5 and x + bw >= lo - 5 for lo, hi in landmark_spans
            )
        else:
            overlap = False
            dist = min((abs((x + bw // 2) - lx) for lx in landmark_xs), default=99)
            near_landmark = dist < (12 if dense else 15)
        gap_chance = (0.10 if near_landmark else 0.05) if dense else (0.45 if near_landmark else 0.10)
        if rng.random() < gap_chance:
            x += bw + rng.randint(2, 5)
            continue
        bh = rng.randint(10, 24) + (rng.randint(6, 18) if modern and not dense else 0)
        if overlap:
            bh = min(bh, rng.randint(8, 13))
        elif near_landmark:
            bh = min(bh, rng.randint(8, 15))
        elif dense:
            bh = min(bh, rng.randint(12, 20))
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
    """Boulder: angular faceted silhouette — a lit top plane, a mid-tone
    flank and a shadowed foot, so it reads as hard stone instead of a smooth
    mound."""
    mid = rgb(126, 119, 105)
    lite = rgb(158, 150, 134)
    dark = rgb(101, 95, 84)
    # faceted outline: flat base, kinked asymmetric faces, no smooth curve
    c.fill_poly(
        [
            (x - 5, y),
            (x - 4, y - 2),
            (x - 2, y - 4),
            (x + 1, y - 3),
            (x + 3, y - 3),
            (x + 5, y - 1),
            (x + 5, y),
        ],
        mid,
    )
    # lit top plane
    c.line(x - 2, y - 4, x - 1, y - 4, lite)
    c.line(x - 3, y - 3, x + 2, y - 3, lite)
    c.set(x - 1, y - 2, lite)
    # shadowed foot and right underside
    c.line(x - 5, y, x + 5, y, dark)
    c.line(x + 4, y - 1, x + 4, y, dark)
    c.set(x + 3, y - 2, dark)
    # one facet crease
    c.set(x, y - 2, dark)
    c.set(x + 1, y - 1, dark)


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
    """Observation needle: legs flare at the foot and taper to the pod, the
    pod reads as a ringed disk with a lit rim, mast tip above."""
    lite = rgb(214, 216, 210)
    # flared foot tapering into the shaft
    c.line(x - 2, base, x - 1, base - 12, CONCRETE_DARK)
    c.line(x + 2, base, x + 1, base - 12, CONCRETE_DARK)
    c.line(x, base, x, base - 30, CONCRETE_DARK)
    c.line(x - 1, base - 8, x - 1, base - 30, CONCRETE)
    c.line(x + 1, base - 8, x + 1, base - 30, CONCRETE)
    c.line(x - 1, base - 30, x - 2, base - 33, CONCRETE)
    c.line(x + 1, base - 30, x + 2, base - 33, CONCRETE)
    # ringed pod: disk with lit top rim, dark underside, window band
    c.fill_ellipse(x, base - 31, 6, 3, CONCRETE)
    c.line(x - 5, base - 32, x + 5, base - 32, lite)
    c.line(x - 5, base - 30, x + 5, base - 30, INK)
    c.line(x - 4, base - 29, x + 4, base - 29, CONCRETE_DARK)
    c.line(x, base - 34, x, base - 38, CONCRETE_DARK)
    c.line(x, base - 38, x, base - 44, CONCRETE_DARK)
    c.set(x, base - 44, rgb(255, 96, 82))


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
    """National Congress of Brazil: the iconic twin administrative slabs
    flanked by the upturned bowl of the Chamber of Deputies on one side and
    the smaller Senate dome on the other, on the low podium — Niemeyer's
    most recognisable skyline composition."""
    pale = rgb(214, 216, 210)
    lit = rgb(234, 236, 230)
    shade_c = rgb(160, 164, 158)
    glass = rgb(64, 78, 88)
    # podium platform
    c.fill_rect(x - 22, base - 2, x + 22, base, shade_c)
    c.fill_rect(x - 22, base - 3, x + 22, base - 2, pale)
    # chamber bowl (left): wider at the rim than the foot — the upturned dome
    bx = x - 15
    c.fill_poly(
        [(bx - 8, base - 12), (bx + 8, base - 12), (bx + 4, base - 3), (bx - 4, base - 3)],
        pale,
    )
    c.line(bx - 8, base - 12, bx - 4, base - 3, shade_c)
    c.line(bx - 8, base - 12, bx + 8, base - 12, lit)
    c.fill_rect(bx - 2, base - 4, bx + 2, base - 3, shade_c)
    # senate dome (right): half-sphere on a drum
    dx = x + 15
    c.fill_rect(dx - 5, base - 6, dx + 5, base - 3, shade_c)
    c.fill_ellipse(dx, base - 8, 5, 4, lit)
    c.fill_rect(dx - 5, base - 8, dx + 5, base - 5, lit)
    c.line(dx + 3, base - 10, dx + 4, base - 6, pale)
    c.line(dx - 4, base - 6, dx + 4, base - 6, shade_c)
    c.set(dx, base - 12, lit)
    # twin slabs: two parallel towers with a light seam between them, the
    # horizontal storeys reading as fine window lines
    for tx in (x - 4, x + 2):
        c.fill_rect(tx, base - 28, tx + 2, base - 3, pale)
        c.line(tx, base - 28, tx, base - 3, lit)
        c.line(tx + 2, base - 28, tx + 2, base - 3, shade_c)
        for wy in range(base - 26, base - 4, 3):
            c.line(tx, wy, tx + 2, wy, glass)
    c.fill_rect(x - 4, base - 29, x + 4, base - 28, lit)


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
    """Table mesa: flat caprock, banded sedimentary strata stepping down the
    shaded face, talus spill at the foot — reads as weathered geology instead
    of a smooth mound."""
    cap = rgb(168, 132, 96)
    mid = rgb(144, 112, 82)
    dark = rgb(112, 84, 62)
    lite = rgb(190, 154, 114)
    # silhouette: flat top, stepped cliffs, sloping talus
    c.fill_poly(
        [
            (x - 20, base),
            (x - 17, base - 6),
            (x - 13, base - 8),
            (x - 12, base - 16),
            (x - 10, base - 17),
            (x - 9, base - 22),
            (x + 8, base - 22),
            (x + 10, base - 17),
            (x + 12, base - 16),
            (x + 13, base - 8),
            (x + 17, base - 6),
            (x + 20, base),
        ],
        mid,
    )
    # caprock rim in light, then strata bands stepping down the face
    c.line(x - 9, base - 22, x + 8, base - 22, lite)
    c.line(x - 10, base - 18, x + 10, base - 18, dark)
    c.line(x - 11, base - 14, x + 12, base - 14, dark)
    c.line(x - 12, base - 10, x + 13, base - 10, dark)
    c.line(x - 15, base - 6, x + 16, base - 6, dark)
    # sunlit left face versus shadowed right face
    c.line(x - 9, base - 21, x - 15, base - 3, lite)
    c.line(x + 9, base - 21, x + 17, base - 3, dark)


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


# ---------------------------------------------------------------------------
# Country landmark portraits: Asia and Europe.
# ---------------------------------------------------------------------------

    # open void of the frame — guaranteed empty middle
    # (nothing drawn between towers below the bridge)


    # arch between the feet — the negative space signature: nothing drawn


# ---------------------------------------------------------------------------
# Country landmark portraits: the Americas and Oceania.
# ---------------------------------------------------------------------------

# Bespoke per-city landmark sprites: hand-authored portraits of specific real
# buildings with hand-tuned x positions, taking precedence over the generic
# archetype layer. value: [(slug, draw_fn, x), ...] left-to-right paint order.
# ---------------------------------------------------------------------------
# Country landmark portraits: North America — Northern & Central America.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Country landmark portraits: North America — the Caribbean.
# ---------------------------------------------------------------------------

# All bespoke portraits live in per-city modules under scripts/generate/ —
# the loaders at the bottom of this file populate this table.
BESPOKE_LANDMARKS = {}

# Per-city bespoke modules live in scripts/generate/<city>.py so authors work
# in separate files instead of contending over this one. Each module exposes
# BESPOKE = {city_id: [(slug, draw_fn, x), ...]} and imports the drawing
# primitives from this module. Loading happens here — after every primitive
# and the dict itself are defined — so the circular import resolves through
# sys.modules.
def _load_bespoke_modules():
    import importlib.util

    folder = Path(__file__).resolve().parent / "generate"
    if not folder.is_dir():
        return
    # Modules import shared kits (e.g. `from _ealib import ...`) as flat
    # siblings — the generate/ folder must be importable for them to resolve.
    folder_str = str(folder)
    if folder_str not in sys.path:
        sys.path.insert(0, folder_str)
    for module_path in sorted(folder.glob("*.py")):
        if module_path.stem.startswith("_"):
            continue
        spec = importlib.util.spec_from_file_location(
            f"generate_{module_path.stem}", module_path
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for city_id, entries in getattr(module, "BESPOKE", {}).items():
            if city_id in BESPOKE_LANDMARKS:
                raise ValueError(
                    f"{module_path.name}: {city_id} already registered in "
                    "generate_capitals.py — move the entry into the module"
                )
            BESPOKE_LANDMARKS[city_id] = list(entries)


_load_bespoke_modules()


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


_BESPOKE_SPANS = {}


def bespoke_span(draw):
    """Horizontal ink extent of a bespoke landmark relative to its draw anchor,
    measured once from real pixels — same overlap oracle as feature_span."""
    if draw not in _BESPOKE_SPANS:
        probe = Canvas()
        draw(probe, W // 2, BASE_Y)
        xs = [
            x
            for y in range(H)
            for x in range(W)
            if probe.pixels[(y * W + x) * 4 + 3] > 0
        ]
        center = W // 2
        _BESPOKE_SPANS[draw] = (
            (min(xs) - center, max(xs) - center) if xs else (-5, 5)
        )
    return _BESPOKE_SPANS[draw]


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
    spans = None
    if city_id in BESPOKE_LANDMARKS:
        entries = BESPOKE_LANDMARKS[city_id]
        positions = [x for _slug, _draw, x in entries]
        spans = [
            (x + bespoke_span(draw)[0], x + bespoke_span(draw)[1])
            for _slug, draw, x in entries
        ]
    else:
        positions = positions_for(len(features), features) if features else []
    draw_backdrop(c, env, rng)
    draw_skyline(
        c, env, feature_names, rng,
        landmark_xs=positions or None, landmark_spans=spans,
    )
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
    "bozhou": [
        "Huaxilou Flower Theatre",
        "Cao Cao Underground Troop Passage",
        "Huazu Temple",
        "Nanjing Lane Money House",
        "Bozhou Museum",
    ],
    "guankou": [
        "Liuyang Sky Theatre",
        "Liuyang Confucian Temple",
        "Liuyang Museum",
        "China Fireworks Culture Museum",
        "Former Residence of Tan Sitong",
    ],
    "huainan": [
        "Shouxian Ancient City Wall",
        "Anhui Chu Culture Museum",
        "Shouzhou Confucian Temple",
        "Bao'en Temple Shouxian",
        "Huainan Olympic Sports Center Stadium",
    ],
    "jiading": [
        "Fahua Pagoda",
        "Jiading Confucius Temple",
        "Qiuxiapu Garden",
        "Guyi Garden",
        "Jiading Museum",
    ],
    "jiangyin": [
        "Jiangyin Yangtze River Bridge",
        "Xingguo Pagoda",
        "Xu Xiake Former Residence",
        "Huaxi Golden Tower",
        "Jiangyin Fortress Museum",
    ],
    "jieyang": [
        "Jinxian Gate",
        "Jieyang Confucian Temple",
        "Jieyang Tower",
        "Jieyang City God Temple",
        "Former Residence of Ding Richang",
    ],
    "linyi": [
        "Linyi Radio and Television Tower",
        "Wang Xizhi Former Residence",
        "Yinqueshan Han Tombs Bamboo Slips Museum",
        "Linyi Museum",
        "Menglianggu Battle Memorial Hall",
    ],
    "liupanshui": [
        "Duge Bridge",
        "Guizhou Third Front Construction Museum",
        "Minghu Rainbow Bridge",
        "Wumeng Grassland",
        "Yushe National Forest Park",
    ],
    "luan": [
        "Duobao'an Pagoda",
        "Guanyin Temple Pagoda Lu'an",
        "Wanxi Museum",
        "Dabieshan Revolutionary History Memorial Hall",
        "Yunlu Bridge",
    ],
    "qingyang": [
        "North Grotto Temple",
        "Zhouzu Mausoleum",
        "Qingyang Museum",
        "Nanliang Revolutionary Memorial Hall",
        "Ningshou Temple Pagoda",
    ],
    "taizhou": [
        "Wanghai Tower",
        "Mei Lanfang Memorial Hall",
        "Guangxiao Temple Taizhou",
        "Taizhou Museum",
        "Memorial Hall of the Birthplace of the PLA Navy",
    ],
    "wanzhou": [
        "Xishan Clock Tower",
        "Tianshengcheng Fortress Ruins",
        "Chongqing Three Gorges Immigration Memorial",
        "Ciyun Temple Wanzhou",
        "Second Wanzhou Yangtze River Bridge",
    ],
    "wuhu": [
        "Zhongjiang Pagoda",
        "Guangji Temple Wuhu",
        "Wuhu Catholic Church",
        "Zhe Pagoda",
        "Wuhu Yangtze River Bridge",
    ],
    "zhangjiagang": [
        "Lingfeng Tower Xiangshan",
        "Xiangshan Temple Zhangjiagang",
        "Dongdu Yuan Jianzhen Monument",
        "Zhangjiagang Museum",
        "Shanghai-Suzhou-Nantong Yangtze River Bridge",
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
        "Santo Domingo Church Quezon City",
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
    "ho-chi-minh-city": [
        "Notre-Dame Cathedral Basilica",
        "Independence Palace",
        "Ben Thanh Market",
        "Bitexco Financial Tower",
        "Landmark 81",
    ],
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
        "Gongchen Gate Shangqiu",
        "Guidefu Confucian Temple",
        "Yingtian Academy",
        "Ebo Terrace",
        "Shangqiu Museum",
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
        "Ulagalanda Perumal Temple",
        "Veeratteswarar Temple Thirukkoilur",
        "Melnariyappanoor Church",
        "Gomukhi Dam",
        "Adhi Thiruvarangam Temple",
    ],
    "pimpri-chinchwad": [
        "Pimpri Chinchwad Science Park",
        "Morya Gosavi Ganpati Mandir",
        "Bhakti Shakti Flag Mast",
        "Chapekar Wada",
        "Durga Tekdi Temple",
    ],
    "faridabad": [
        "Surajkund",
        "Raja Nahar Singh Palace",
        "Baba Farid Tomb",
        "Nahar Singh Cricket Stadium",
        "Anangpur Dam",
    ],
    "najafgarh": [
        "Najafgarh Fort",
        "Pavapuri Jain Temple",
        "Najafgarh Jheel",
        "Bijwasan Mosque",
        "Najafgarh Stadium",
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
        "Fenyang Wenfeng Pagoda",
        "Qikou Old Town",
        "Xuanzhong Temple",
        "North Wudang Mountain",
        "Zetian Temple",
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
        "Guyue Bridge",
        "Da’an Temple Pagoda",
        "Huangshan Bamian Hall",
        "Yiwu Museum",
        "Shuanglin Iron Pagoda",
    ],
    "zhaoqing": [
        "Chongxi Pagoda",
        "Yuejiang Tower",
        "Piyun Tower Zhaoqing",
        "Zhaoqing Museum",
        "Deqing Confucian Temple",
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
        "Hangzhou Bay Bridge",
        "Shanglin Lake Yue Kiln Sites",
        "Minghe Ancient Town",
        "Cixi Museum",
        "Wulei Temple",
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
        "Wudangzhao Lamasery",
        "Meidaizhao Monastery",
        "Baotou Museum",
        "Kundulun Monastery",
        "Baotou Olympic Sports Center",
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
    "jamshedpur": [
        "Jubilee Park Musical Fountain",
        "Keenan Stadium",
        "Dimna Lake Dam",
        "Bhuvaneshwari Temple",
        "Russi Mody Centre",
    ],
    "rasapudipalem": [
        "Simhachalam Temple",
        "INS Kursura Submarine Museum",
        "Kailasagiri Hill Park",
        "TU-142 Aircraft Museum",
        "Ramakrishna Beach Lighthouse",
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
        "Zixiao Palace",
        "Nanyan Palace",
        "Yuxu Palace Gate",
        "Danjiangkou Dam",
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
        "Tongxin Great Mosque",
        "Yellow River Tower",
        "Qingtongxia Dam",
        "Wuzhong Museum",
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
        help="asset output directory (default: packages/assets/arts/sprites/cities)",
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
