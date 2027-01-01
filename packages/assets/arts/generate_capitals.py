#!/usr/bin/env python3
"""Generate 180x60 colored pixel-art scenes for the awesome-cities corpus.

The renderer uses only integer coordinates and nearest-neighbor pixels. Each output is
an opaque RGBA PNG with no anti-aliasing or scaling artifacts.
"""
from pathlib import Path
import argparse
import json
import random
import struct
import unicodedata
import zlib

W, H = 180, 60
BASE_Y = 52
ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / "cities"


def rgb(r, g, b, a=255):
    return (r, g, b, a)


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
        x = int(round(x)); y = int(round(y))
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 4
            self.pixels[i:i+4] = bytes(color)

    def line(self, x0, y0, x1, y1, color):
        x0 = int(round(x0)); y0 = int(round(y0))
        x1 = int(round(x1)); y1 = int(round(y1))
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
        x = int(r); y = 0; err = 0
        while x >= y:
            for px, py in [(x,y),(y,x),(-y,x),(-x,y),(-x,-y),(-y,-x),(y,-x),(x,-y)]:
                self.set(cx + px, cy + py, color)
            y += 1
            if err <= 0:
                err += 2*y + 1
            if err > 0:
                x -= 1
                err -= 2*x + 1

    def fill_circle(self, cx, cy, r, color):
        for y in range(-int(r), int(r) + 1):
            span = int((r*r - y*y) ** 0.5)
            self.line(cx - span, cy + y, cx + span, cy + y, color)

    def fill_ellipse(self, cx, cy, rx, ry, color):
        for yy in range(-ry, ry + 1):
            if ry:
                span = int(rx * ((1 - (yy/ry) ** 2) ** 0.5))
                self.line(cx - span, cy + yy, cx + span, cy + yy, color)

    def write_png(self, path):
        raw = b''.join(b'\x00' + self.pixels[y*W*4:(y+1)*W*4] for y in range(H))
        def chunk(tag, payload):
            return struct.pack('>I', len(payload)) + tag + payload + struct.pack('>I', zlib.crc32(tag + payload) & 0xffffffff)
        png = b'\x89PNG\r\n\x1a\n'
        png += chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 6, 0, 0, 0))
        png += chunk(b'IDAT', zlib.compress(raw, 9))
        png += chunk(b'IEND', b'')
        Path(path).write_bytes(png)


def slugify(name):
    normalized = unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode('ascii')
    out = []
    dash = False
    for ch in normalized.lower():
        if ch.isalnum():
            out.append(ch); dash = False
        elif not dash:
            out.append('-'); dash = True
    return ''.join(out).strip('-')


SKIES = {
    'temperate': (rgb(111, 187, 239), rgb(149, 211, 248), rgb(191, 232, 252)),
    'tropical': (rgb(80, 184, 229), rgb(117, 210, 240), rgb(174, 235, 247)),
    'desert': (rgb(103, 179, 225), rgb(154, 211, 237), rgb(220, 229, 211)),
    'cold': (rgb(126, 174, 216), rgb(165, 205, 232), rgb(213, 235, 244)),
    'dry': (rgb(114, 184, 229), rgb(163, 213, 238), rgb(216, 231, 218)),
}


def env_kind(env):
    if env in {'sea', 'island', 'harbor', 'tropical', 'canal'}:
        return 'tropical'
    if env in {'desert', 'savanna'}:
        return 'desert'
    if env in {'snow', 'cold'}:
        return 'cold'
    if env in {'mountain', 'hills', 'plains'}:
        return 'dry'
    return 'temperate'


def draw_sky(c, env, rng):
    a, b, d = SKIES[env_kind(env)]
    c.fill_rect(0, 0, W - 1, 18, a)
    c.fill_rect(0, 19, W - 1, 36, b)
    c.fill_rect(0, 37, W - 1, BASE_Y, d)
    sun_x = rng.choice([18, 29, 145, 160])
    sun_y = rng.choice([7, 9, 11])
    c.fill_circle(sun_x, sun_y, 5, SUN_EDGE)
    c.fill_circle(sun_x, sun_y, 4, SUN)
    for base_x, base_y, width in [(rng.randint(4, 18), rng.randint(5, 10), 15), (rng.randint(88, 126), rng.randint(5, 13), 19)]:
        c.fill_rect(base_x, base_y + 2, base_x + width, base_y + 4, CLOUD)
        c.fill_circle(base_x + 4, base_y + 2, 3, CLOUD)
        c.fill_circle(base_x + 9, base_y + 1, 4, CLOUD)
        c.fill_circle(base_x + 14, base_y + 2, 3, CLOUD)
        c.line(base_x + 1, base_y + 5, base_x + width - 1, base_y + 5, CLOUD_SHADE)
    for _ in range(2):
        bx = rng.randint(30, 150); by = rng.randint(8, 18)
        c.line(bx - 2, by, bx, by - 1, INK)
        c.line(bx, by - 1, bx + 2, by, INK)


def draw_terrain(c, env, rng):
    if env == 'mountain' or env == 'snow':
        colors = [rgb(104, 129, 142), rgb(126, 151, 158)]
        for i in range(2):
            base = BASE_Y
            x0 = -30 + i * 72 + rng.randint(-8, 8)
            peak = rng.randint(18, 29)
            c.fill_poly([(x0, base), (x0 + 45, peak), (x0 + 95, base)], colors[i])
            c.fill_poly([(x0+36,peak+5),(x0+45,peak),(x0+55,peak+5),(x0+49,peak+8),(x0+43,peak+6)], WHITE)
    elif env in {'hills', 'forest'}:
        c.fill_poly([(0, BASE_Y), (28, 40), (58, BASE_Y)], rgb(103, 151, 111))
        c.fill_poly([(45, BASE_Y), (91, 37), (139, BASE_Y)], rgb(83, 132, 99))
        c.fill_poly([(113, BASE_Y), (151, 42), (190, BASE_Y)], rgb(103, 151, 111))
    elif env in {'desert', 'savanna'}:
        c.fill_poly([(0, BASE_Y), (35, 44), (80, BASE_Y)], rgb(219, 190, 126))
        c.fill_poly([(76, BASE_Y), (128, 42), (188, BASE_Y)], rgb(205, 172, 105))


def building_colors(env):
    if env in {'desert', 'savanna'}:
        return [rgb(191, 155, 99), rgb(174, 138, 91), rgb(207, 174, 116)]
    if env in {'mountain', 'snow'}:
        return [rgb(133, 153, 159), rgb(154, 170, 173), rgb(111, 136, 145)]
    return [rgb(103, 137, 157), rgb(126, 153, 169), rgb(91, 121, 147)]


def draw_skyline(c, env, features, rng):
    modern = bool({'towers','skyscraper','twintowers','needle','mbs','flame','orb_tower','tv_tower'} & set(features))
    colors = building_colors(env)
    x = 2
    while x < W - 4:
        bw = rng.randint(5, 10)
        bh = rng.randint(5, 13) + (rng.randint(3, 11) if modern else 0)
        top = BASE_Y - bh
        color = rng.choice(colors)
        c.fill_rect(x, top, min(x + bw, W - 1), BASE_Y, color)
        if rng.random() < 0.65:
            c.line(x, top, x + bw, top, CONCRETE_DARK)
        for wx in range(x + 2, x + bw - 1, 3):
            for wy in range(top + 3, BASE_Y - 2, 5):
                if rng.random() < 0.45:
                    c.set(wx, wy, GLASS_LIGHT)
        x += bw + rng.randint(1, 4)


def draw_water(c, y0=BASE_Y):
    c.fill_rect(0, y0, W - 1, H - 1, WATER)
    for x in range(0, W, 17):
        c.line(x, y0 + 4, x + 5, y0 + 4, WATER_LIGHT)
        c.line(x + 8, y0 + 6, x + 14, y0 + 6, WATER_DARK)


def draw_tree(c, x, y, palm=False):
    if palm:
        c.line(x, y, x + 1, y - 8, rgb(121, 82, 50))
        for dx, dy in [(-5,-2),(-3,-4),(0,-5),(3,-4),(5,-2)]:
            c.line(x + 1, y - 8, x + dx, y - 8 + dy, DARK_GREEN)
    else:
        c.line(x, y, x, y - 5, rgb(104, 69, 43))
        c.fill_circle(x, y - 7, 4, GREEN)
        c.fill_circle(x - 2, y - 5, 3, DARK_GREEN)


def draw_foreground(c, env, rng):
    if env in {'river', 'lake', 'canal'}:
        draw_water(c)
        c.line(0, BASE_Y, W - 1, BASE_Y, WATER_DARK)
    elif env in {'sea', 'island', 'harbor', 'tropical'}:
        c.fill_rect(0, BASE_Y, W - 1, 54, rgb(205, 183, 126))
        draw_water(c, 55)
    elif env in {'desert', 'savanna'}:
        c.fill_rect(0, BASE_Y, W - 1, H - 1, SAND)
        c.line(0, BASE_Y + 4, W - 1, BASE_Y + 4, SAND_DARK)
        for x in range(8, W, 31):
            c.line(x, BASE_Y + 2 + (x % 3), x + 8, BASE_Y + 2 + (x % 3), SAND_DARK)
    elif env == 'snow':
        c.fill_rect(0, BASE_Y, W - 1, H - 1, rgb(232, 241, 245))
        for x in range(0, W, 27):
            c.line(x, BASE_Y + 5, x + 8, BASE_Y + 5, rgb(183, 205, 216))
    else:
        c.fill_rect(0, BASE_Y, W - 1, H - 1, rgb(75, 139, 86))
        c.fill_rect(0, BASE_Y + 5, W - 1, H - 1, rgb(91, 99, 105))
        for x in range(3, W, 16):
            c.line(x, BASE_Y + 7, x + 5, BASE_Y + 7, rgb(224, 213, 145))
    if env in {'tropical', 'island', 'sea', 'harbor'}:
        draw_tree(c, 8, 57, True)
        draw_tree(c, 171, 57, True)
    elif env in {'forest', 'hills', 'mountain', 'plains'}:
        draw_tree(c, 8, 56, False)
        draw_tree(c, 171, 56, False)


def windows(c, x0, y0, x1, y1, step=4, color=GLASS_LIGHT):
    for x in range(x0, x1 + 1, step):
        for y in range(y0, y1 + 1, step):
            c.set(x, y, color)


def feature_towers(c, x, base, rng):
    for dx, w, h in [(-14, 9, 26), (-3, 10, 35), (10, 8, 22)]:
        c.fill_rect(x+dx, base-h, x+dx+w, base, GLASS_DARK)
        c.fill_rect(x+dx+1, base-h+1, x+dx+w-1, base, GLASS)
        windows(c, x+dx+2, base-h+4, x+dx+w-2, base-3, 4)


def feature_skyscraper(c, x, base, rng):
    c.fill_poly([(x-7,base),(x-5,base-33),(x+5,base-33),(x+7,base)], GLASS_DARK)
    c.fill_poly([(x-3,base),(x-2,base-35),(x+3,base-35),(x+5,base)], GLASS)
    c.line(x, base-35, x, base, GLASS_LIGHT)
    for y in range(base-29, base-2, 5):
        c.line(x-3, y, x+3, y, GLASS_LIGHT)


def feature_twintowers(c, x, base, rng):
    for tx in [x-8, x+5]:
        c.fill_rect(tx, base-34, tx+4, base, CONCRETE)
        c.line(tx, base-34, tx+2, base-41, CONCRETE_DARK)
        c.line(tx+4, base-34, tx+2, base-41, CONCRETE_DARK)
        windows(c, tx+1, base-30, tx+3, base-3, 4, WHITE)
    c.line(x-5, base-20, x+8, base-20, CONCRETE_DARK)
    c.line(x-5, base-19, x+8, base-19, CONCRETE_DARK)


def feature_needle(c, x, base, rng):
    c.line(x, base, x, base-38, CONCRETE_DARK)
    c.line(x-1, base, x, base-30, CONCRETE)
    c.line(x+1, base, x, base-30, CONCRETE)
    c.fill_ellipse(x, base-28, 6, 3, CONCRETE)
    c.rect(x-4, base-29, x+4, base-27, INK)
    c.line(x, base-38, x, base-44, CONCRETE_DARK)


def feature_eiffel(c, x, base, rng):
    iron = rgb(91, 76, 68)
    c.line(x-11, base, x, base-40, iron)
    c.line(x+11, base, x, base-40, iron)
    c.line(x-5, base, x, base-30, iron)
    c.line(x+5, base, x, base-30, iron)
    for y, half in [(base-8,9),(base-18,6),(base-28,4),(base-35,2)]:
        c.line(x-half, y, x+half, y, iron)
    c.line(x-8, base-13, x+8, base-23, iron)
    c.line(x+8, base-13, x-8, base-23, iron)
    c.line(x, base-40, x, base-44, iron)


def feature_arch(c, x, base, rng):
    c.fill_rect(x-10, base-14, x-6, base, STONE)
    c.fill_rect(x+6, base-14, x+10, base, STONE)
    c.fill_rect(x-12, base-18, x+12, base-14, STONE_DARK)
    c.fill_rect(x-9, base-21, x+9, base-18, STONE)
    c.line(x-5, base, x-5, base-9, STONE_DARK)
    c.line(x+5, base, x+5, base-9, STONE_DARK)
    c.line(x-5, base-9, x+5, base-9, STONE_DARK)


def feature_gate(c, x, base, rng):
    c.fill_rect(x-15, base-17, x+15, base-14, STONE_DARK)
    c.fill_rect(x-13, base-20, x+13, base-17, STONE)
    for dx in [-11,-7,-3,3,7,11]:
        c.line(x+dx, base-14, x+dx, base, STONE)
    c.fill_rect(x-15, base, x+15, base, STONE_DARK)


def feature_clocktower(c, x, base, rng):
    c.fill_rect(x-5, base-29, x+5, base, STONE)
    c.fill_poly([(x-6,base-29),(x,base-40),(x+6,base-29)], ROOF)
    c.line(x, base-40, x, base-43, ROOF)
    c.rect(x-4, base-26, x+4, base-19, STONE_DARK)
    c.fill_circle(x, base-22, 3, rgb(246, 235, 190))
    c.line(x, base-22, x, base-25, INK)
    c.line(x, base-22, x+2, base-21, INK)
    windows(c, x-2, base-15, x+2, base-4, 4, WHITE)


def feature_parliament(c, x, base, rng):
    c.fill_rect(x-17, base-12, x+17, base, STONE)
    c.fill_rect(x-15, base-15, x+15, base-12, STONE_DARK)
    for dx in range(-13, 14, 5):
        c.line(x+dx, base-11, x+dx, base-4, WHITE)
    c.fill_rect(x-4, base-22, x+4, base-12, STONE)
    c.fill_poly([(x-5,base-22),(x,base-28),(x+5,base-22)], ROOF)


def feature_wheel(c, x, base, rng):
    cy = base - 17; r = 16
    c.circle(x, cy, r, INK)
    c.circle(x, cy, r-1, GLASS_DARK)
    for ex, ey in [(x,cy-r),(x+11,cy-11),(x+r,cy),(x+11,cy+11),(x,cy+r),(x-11,cy+11),(x-r,cy),(x-11,cy-11)]:
        c.line(x, cy, ex, ey, GLASS_DARK)
        c.fill_rect(ex-1, ey-1, ex+1, ey+1, RED)
    c.fill_circle(x, cy, 2, INK)
    c.line(x-6, base, x, cy, INK)
    c.line(x+6, base, x, cy, INK)


def feature_bridge(c, x, base, rng):
    c.fill_rect(x-19, base-7, x+19, base-4, BRIDGE_DARK if (BRIDGE_DARK:=rgb(42,91,132)) else INK)
    c.line(x-20, base-8, x+20, base-8, WATER_DARK)
    for tx in [x-11, x+11]:
        c.fill_rect(tx-2, base-22, tx+2, base-4, rgb(176, 210, 222))
        c.fill_poly([(tx-3,base-22),(tx,base-28),(tx+3,base-22)], BLUE)
    c.line(x-19, base-8, x-11, base-21, BLUE)
    c.line(x-11, base-21, x+11, base-21, BLUE)
    c.line(x+11, base-21, x+19, base-8, BLUE)
    for dx in [-15,-5,0,5,15]:
        c.line(x+dx, base-16 if abs(dx)<12 else base-12, x+dx, base-8, BLUE)


def feature_cathedral(c, x, base, rng):
    c.fill_rect(x-11, base-14, x+11, base, STONE)
    c.fill_poly([(x-12,base-14),(x,base-22),(x+12,base-14)], STONE_DARK)
    for tx in [x-9, x+5]:
        c.fill_rect(tx, base-24, tx+4, base, STONE)
        c.fill_poly([(tx-1,base-24),(tx+2,base-34),(tx+5,base-24)], ROOF)
    c.circle(x, base-11, 3, GOLD)
    windows(c, x-6, base-9, x+6, base-4, 5, WHITE)


def feature_church(c, x, base, rng):
    c.fill_rect(x-8, base-13, x+8, base, STONE)
    c.fill_poly([(x-9,base-13),(x,base-20),(x+9,base-13)], ROOF)
    c.fill_rect(x-2, base-25, x+2, base-13, STONE)
    c.fill_poly([(x-3,base-25),(x,base-36),(x+3,base-25)], ROOF)
    c.line(x, base-36, x, base-39, GOLD)


def feature_modern_church(c, x, base, rng):
    c.fill_poly([(x-10,base),(x-7,base-18),(x-3,base-25),(x,base-38),(x+3,base-25),(x+7,base-18),(x+10,base)], CONCRETE)
    c.line(x, base-38, x, base, CONCRETE_DARK)
    for dx in [-5, 0, 5]:
        c.line(x+dx, base-12, x+dx, base-3, GLASS_DARK)


def feature_dome(c, x, base, rng):
    c.fill_rect(x-14, base-10, x+14, base, STONE)
    for dx in range(-11, 12, 5):
        c.line(x+dx, base-9, x+dx, base-2, WHITE)
    c.fill_rect(x-7, base-15, x+7, base-10, STONE_DARK)
    c.fill_ellipse(x, base-15, 8, 6, DOME if (DOME:=rgb(99,137,151)) else BLUE)
    c.line(x, base-21, x, base-25, GOLD)


def feature_basilica(c, x, base, rng):
    c.fill_rect(x-18, base-11, x+18, base, rgb(205, 190, 151))
    c.fill_rect(x-11, base-15, x+11, base-11, STONE_DARK)
    c.fill_ellipse(x, base-17, 11, 9, rgb(169, 166, 148))
    c.fill_rect(x-2, base-29, x+2, base-24, rgb(169, 166, 148))
    c.line(x, base-29, x, base-33, GOLD)
    for dx in range(-15, 16, 5):
        c.line(x+dx, base-10, x+dx, base-2, WHITE)


def feature_mosque(c, x, base, rng):
    c.fill_rect(x-12, base-10, x+12, base, rgb(212, 199, 163))
    c.fill_ellipse(x, base-12, 9, 7, rgb(91, 143, 151))
    c.line(x, base-19, x, base-23, GOLD)
    for tx in [x-16, x+16]:
        c.line(tx, base, tx, base-25, rgb(212, 199, 163))
        c.line(tx-1, base-17, tx+1, base-17, STONE_DARK)
        c.fill_poly([(tx-2,base-25),(tx,base-30),(tx+2,base-25)], ROOF)


def feature_minaret(c, x, base, rng):
    c.fill_rect(x-2, base-30, x+2, base, rgb(210, 194, 155))
    c.line(x-3, base-19, x+3, base-19, STONE_DARK)
    c.fill_poly([(x-3,base-30),(x,base-37),(x+3,base-30)], ROOF)
    c.line(x, base-37, x, base-40, GOLD)


def feature_pagoda(c, x, base, rng):
    colors = [rgb(159, 66, 51), rgb(190, 91, 55)]
    for level in range(4):
        y = base - level * 8
        half = 13 - level * 2
        c.fill_rect(x-half+3, y-6, x+half-3, y, colors[level % 2])
        c.line(x-half, y-6, x+half, y-6, ROOF)
        c.line(x-half, y-6, x-half+3, y-9, ROOF)
        c.line(x+half, y-6, x+half-3, y-9, ROOF)
    c.line(x, base-31, x, base-36, GOLD)


def feature_temple(c, x, base, rng):
    c.fill_rect(x-12, base-7, x+12, base, rgb(180, 87, 56))
    c.line(x-15, base-7, x+15, base-7, GOLD)
    c.line(x-15, base-7, x-10, base-11, GOLD)
    c.line(x+15, base-7, x+10, base-11, GOLD)
    c.fill_rect(x-8, base-15, x+8, base-7, rgb(197, 108, 62))
    c.line(x-11, base-15, x+11, base-15, GOLD)
    c.fill_poly([(x-8,base-15),(x,base-22),(x+8,base-15)], ROOF)
    c.line(x, base-22, x, base-26, GOLD)


def feature_castle(c, x, base, rng):
    c.fill_rect(x-15, base-12, x+15, base, rgb(142, 133, 119))
    for tx, h in [(x-15, 20), (x+10, 20), (x-3, 16)]:
        c.fill_rect(tx, base-h, tx+5, base, rgb(142, 133, 119))
        c.fill_poly([(tx-1,base-h),(tx+2,base-h-6),(tx+6,base-h)], ROOF)
    for dx in range(-14, 15, 5):
        c.fill_rect(x+dx, base-15, x+dx+2, base-12, rgb(142, 133, 119))


def feature_fort(c, x, base, rng):
    c.fill_rect(x-17, base-10, x+17, base, rgb(154, 119, 83))
    c.fill_rect(x-19, base-14, x-12, base, rgb(154, 119, 83))
    c.fill_rect(x+12, base-14, x+19, base, rgb(154, 119, 83))
    for dx in range(-16, 17, 6):
        c.fill_rect(x+dx, base-13, x+dx+3, base-10, rgb(154, 119, 83))


def feature_palace(c, x, base, rng):
    c.fill_rect(x-18, base-12, x+18, base, rgb(205, 181, 130))
    c.fill_rect(x-20, base-14, x+20, base-12, STONE_DARK)
    c.fill_rect(x-6, base-18, x+6, base-12, rgb(205, 181, 130))
    c.fill_ellipse(x, base-18, 7, 5, rgb(98, 132, 145))
    c.line(x, base-23, x, base-27, GOLD)
    for dx in range(-15, 16, 5):
        c.line(x+dx, base-10, x+dx, base-3, WHITE)


def feature_colosseum(c, x, base, rng):
    c.fill_ellipse(x, base-8, 17, 10, rgb(177, 139, 91))
    c.fill_ellipse(x, base-8, 13, 6, rgb(133, 96, 64))
    c.fill_ellipse(x, base-10, 16, 7, rgb(198, 160, 105))
    for dx in range(-12, 13, 6):
        c.line(x+dx, base-11, x+dx, base-5, rgb(112, 79, 52))


def feature_pyramid(c, x, base, rng):
    c.fill_poly([(x-20,base),(x-5,base-25),(x+10,base)], rgb(207, 166, 92))
    c.fill_poly([(x-5,base-25),(x+10,base),(x+1,base)], rgb(174, 130, 73))
    c.fill_poly([(x+7,base),(x+18,base-14),(x+28,base)], rgb(215, 177, 104))


def feature_kremlin(c, x, base, rng):
    c.fill_rect(x-18, base-10, x+18, base, rgb(157, 58, 49))
    for tx in [x-13, x, x+13]:
        c.fill_rect(tx-3, base-18, tx+3, base, rgb(157, 58, 49))
        c.fill_poly([(tx-4,base-18),(tx,base-27),(tx+4,base-18)], GREEN)
        c.fill_circle(tx, base-29, 2, GOLD)


def feature_onion(c, x, base, rng):
    c.fill_rect(x-11, base-10, x+11, base, rgb(202, 172, 120))
    for tx, col in [(x-8, RED), (x, BLUE), (x+8, GREEN)]:
        c.fill_rect(tx-2, base-18, tx+2, base-8, rgb(202, 172, 120))
        c.fill_circle(tx, base-22, 4, col)
        c.fill_poly([(tx-3,base-22),(tx,base-30),(tx+3,base-22)], col)
        c.line(tx, base-30, tx, base-33, GOLD)


def feature_obelisk(c, x, base, rng):
    c.fill_poly([(x-3,base),(x-2,base-31),(x,base-35),(x+2,base-31),(x+3,base)], CONCRETE)
    c.line(x, base-34, x, base, CONCRETE_DARK)
    c.fill_rect(x-6, base, x+6, base, CONCRETE_DARK)


def feature_monument(c, x, base, rng):
    c.fill_rect(x-5, base-3, x+5, base, STONE_DARK)
    c.fill_rect(x-3, base-7, x+3, base-3, STONE)
    c.fill_rect(x-1, base-25, x+1, base-7, CONCRETE)
    c.fill_circle(x, base-28, 3, GOLD)


def feature_statue(c, x, base, rng):
    c.fill_rect(x-5, base-5, x+5, base, CONCRETE_DARK)
    c.fill_rect(x-2, base-15, x+2, base-5, rgb(83, 125, 109))
    c.fill_circle(x, base-18, 3, rgb(83, 125, 109))
    c.line(x-2, base-13, x-7, base-18, rgb(83, 125, 109))
    c.line(x+2, base-13, x+6, base-10, rgb(83, 125, 109))


def feature_atomium(c, x, base, rng):
    pts = [(x,base-33),(x-10,base-23),(x+10,base-23),(x,base-13),(x-10,base-3),(x+10,base-3)]
    for a, b in [(0,1),(0,2),(1,3),(2,3),(3,4),(3,5),(1,4),(2,5)]:
        c.line(*pts[a], *pts[b], CONCRETE_DARK)
    for px, py in pts:
        c.fill_circle(px, py, 4, CONCRETE)
        c.circle(px, py, 4, CONCRETE_DARK)


def feature_flame(c, x, base, rng):
    for dx, h in [(-10,30),(0,39),(10,34)]:
        c.fill_poly([(x+dx-4,base),(x+dx-2,base-h),(x+dx+2,base-h-3),(x+dx+4,base)], GLASS_DARK)
        c.line(x+dx, base-h-2, x+dx, base, GLASS_LIGHT)


def feature_orb_tower(c, x, base, rng):
    c.line(x, base, x, base-30, CONCRETE_DARK)
    c.fill_circle(x, base-32, 5, GOLD)
    c.circle(x, base-32, 5, STONE_DARK)
    c.line(x, base-37, x, base-41, GOLD)
    c.fill_rect(x-5, base, x+5, base, CONCRETE_DARK)


def feature_lotus(c, x, base, rng):
    c.fill_poly([(x-2,base),(x,base-31),(x+2,base)], rgb(111, 150, 105))
    c.fill_circle(x, base-32, 5, rgb(185, 80, 112))
    c.fill_poly([(x-7,base-32),(x,base-39),(x+7,base-32),(x,base-28)], rgb(217, 114, 143))


def feature_mbs(c, x, base, rng):
    for tx in [x-12, x, x+12]:
        c.fill_rect(tx-3, base-27, tx+3, base, GLASS)
        windows(c, tx-1, base-23, tx+1, base-3, 4, WHITE)
    c.fill_ellipse(x, base-29, 18, 4, rgb(205, 213, 211))
    c.fill_rect(x-16, base-31, x+16, base-28, rgb(205, 213, 211))


def feature_brasilia(c, x, base, rng):
    c.fill_rect(x-4, base-30, x+4, base, CONCRETE)
    c.fill_rect(x-12, base-7, x+12, base, CONCRETE_DARK)
    c.fill_ellipse(x-15, base-11, 8, 5, CONCRETE)
    c.fill_ellipse(x+15, base-14, 8, 8, CONCRETE)
    c.line(x-15, base-16, x-15, base-7, CONCRETE_DARK)


def feature_faisal(c, x, base, rng):
    c.fill_poly([(x-16,base),(x,base-28),(x+16,base)], WHITE)
    c.line(x-16, base, x, base-28, CONCRETE_DARK)
    c.line(x+16, base, x, base-28, CONCRETE_DARK)
    for tx in [x-21, x+21]:
        feature_minaret(c, tx, base, rng)


def feature_opera(c, x, base, rng):
    c.fill_poly([(x-18,base),(x-12,base-12),(x-4,base),(x+1,base-18),(x+9,base),(x+14,base-8),(x+18,base)], WHITE)
    c.line(x-12, base-12, x-4, base, rgb(170, 191, 199))
    c.line(x+1, base-18, x+9, base, rgb(170, 191, 199))


def feature_cityhall(c, x, base, rng):
    c.fill_rect(x-14, base-12, x+14, base, BRICK)
    c.fill_rect(x-3, base-28, x+3, base, BRICK)
    c.fill_poly([(x-4,base-28),(x,base-35),(x+4,base-28)], GREEN)
    windows(c, x-10, base-9, x+10, base-3, 5, GOLD)


def feature_towerhouses(c, x, base, rng):
    for dx, w, h in [(-14,8,25),(-4,9,32),(7,8,22)]:
        c.fill_rect(x+dx, base-h, x+dx+w, base, rgb(159, 101, 67))
        for yy in range(base-h+4, base-2, 5):
            c.line(x+dx, yy, x+dx+w, yy, WHITE)


def feature_steps(c, x, base, rng):
    for i in range(6):
        c.fill_rect(x-18+i*2, base-i*4, x+18-i*2, base-i*4+2, CONCRETE)
    c.fill_rect(x-3, base-27, x+3, base-21, STONE)


def feature_rock(c, x, base, rng):
    c.fill_poly([(x-20,base),(x-14,base-12),(x-7,base-19),(x+4,base-23),(x+14,base-12),(x+20,base)], rgb(144, 112, 82))
    c.line(x-7, base-19, x+4, base-23, rgb(112, 84, 62))


def feature_lighthouse(c, x, base, rng):
    c.fill_poly([(x-5,base),(x-3,base-25),(x+3,base-25),(x+5,base)], WHITE)
    for y in [base-20, base-12]:
        c.line(x-4, y, x+4, y, RED)
    c.fill_rect(x-3, base-29, x+3, base-25, INK)
    c.fill_circle(x, base-27, 2, YELLOW if (YELLOW:=rgb(255,205,83)) else GOLD)


def feature_windmill(c, x, base, rng):
    c.fill_poly([(x-5,base),(x-3,base-18),(x+3,base-18),(x+5,base)], rgb(143, 101, 68))
    cx, cy = x, base-20
    c.fill_circle(cx, cy, 2, INK)
    for x1, y1 in [(cx-10,cy-8),(cx+10,cy+8),(cx+8,cy-10),(cx-8,cy+10)]:
        c.line(cx, cy, x1, y1, INK)


def feature_government(c, x, base, rng):
    c.fill_rect(x-15, base-15, x+15, base, CONCRETE)
    c.line(x-15, base-15, x+15, base-15, CONCRETE_DARK)
    windows(c, x-11, base-11, x+11, base-3, 5, GLASS_LIGHT)


def feature_tower(c, x, base, rng):
    c.fill_rect(x-5, base-31, x+5, base, STONE)
    c.fill_rect(x-7, base-34, x+7, base-31, STONE_DARK)
    windows(c, x-2, base-27, x+2, base-4, 5, WHITE)


def feature_canalhouses(c, x, base, rng):
    for i, dx in enumerate([-15,-5,5]):
        col = [rgb(157,75,63), rgb(190,126,70), rgb(105,126,142)][i]
        c.fill_rect(x+dx, base-22-i*2, x+dx+9, base, col)
        c.fill_poly([(x+dx,base-22-i*2),(x+dx+4,base-29-i*2),(x+dx+9,base-22-i*2)], INK)
        windows(c, x+dx+2, base-17, x+dx+7, base-4, 4, WHITE)


def feature_dome_rock(c, x, base, rng):
    c.fill_poly([(x-12,base),(x-12,base-9),(x-8,base-13),(x+8,base-13),(x+12,base-9),(x+12,base)], rgb(105, 144, 165))
    c.fill_ellipse(x, base-15, 10, 7, GOLD)
    c.line(x, base-22, x, base-26, GOLD)


def feature_acropolis(c, x, base, rng):
    c.fill_poly([(x-20,base),(x-13,base-8),(x+12,base-8),(x+20,base)], rgb(135, 112, 84))
    c.fill_rect(x-13, base-19, x+13, base-16, rgb(216, 203, 166))
    for dx in range(-10, 11, 4):
        c.line(x+dx, base-16, x+dx, base-8, rgb(216, 203, 166))
    c.fill_poly([(x-14,base-19),(x,base-25),(x+14,base-19)], rgb(216, 203, 166))


FEATURES = {
    'acropolis': feature_acropolis,
    'arch': feature_arch,
    'atomium': feature_atomium,
    'basilica': feature_basilica,
    'brasilia': feature_brasilia,
    'bridge': feature_bridge,
    'canalhouses': feature_canalhouses,
    'castle': feature_castle,
    'cathedral': feature_cathedral,
    'church': feature_church,
    'cityhall': feature_cityhall,
    'clocktower': feature_clocktower,
    'colosseum': feature_colosseum,
    'dome': feature_dome,
    'dome_rock': feature_dome_rock,
    'eiffel': feature_eiffel,
    'faisal': feature_faisal,
    'flame': feature_flame,
    'fort': feature_fort,
    'gate': feature_gate,
    'government': feature_government,
    'kremlin': feature_kremlin,
    'lighthouse': feature_lighthouse,
    'lotus': feature_lotus,
    'mbs': feature_mbs,
    'minaret': feature_minaret,
    'modern_church': feature_modern_church,
    'monument': feature_monument,
    'mosque': feature_mosque,
    'needle': feature_needle,
    'obelisk': feature_obelisk,
    'onion': feature_onion,
    'opera': feature_opera,
    'orb_tower': feature_orb_tower,
    'pagoda': feature_pagoda,
    'palace': feature_palace,
    'parliament': feature_parliament,
    'pyramid': feature_pyramid,
    'rock': feature_rock,
    'skyscraper': feature_skyscraper,
    'statue': feature_statue,
    'steps': feature_steps,
    'temple': feature_temple,
    'tower': feature_tower,
    'towerhouses': feature_towerhouses,
    'towers': feature_towers,
    'twintowers': feature_twintowers,
    'wheel': feature_wheel,
    'windmill': feature_windmill,
}
FEATURES['tv_tower'] = FEATURES['needle']
FEATURES['spire'] = FEATURES['monument']
FEATURES['shrine'] = FEATURES['temple']

# country, capital, foreground environment, representative built forms
CAPITALS = [
    ('Afghanistan', 'Kabul', 'mountain', ['palace', 'fort']),
    ('Albania', 'Tirana', 'mountain', ['clocktower', 'mosque']),
    ('Algeria', 'Algiers', 'sea', ['fort', 'minaret']),
    ('Andorra', 'Andorra la Vella', 'mountain', ['church', 'bridge']),
    ('Angola', 'Luanda', 'sea', ['fort', 'towers']),
    ('Antigua and Barbuda', 'Saint John\'s', 'island', ['cathedral', 'harbor']),
    ('Argentina', 'Buenos Aires', 'river', ['obelisk', 'towers']),
    ('Armenia', 'Yerevan', 'mountain', ['steps', 'monument']),
    ('Australia', 'Canberra', 'lake', ['parliament', 'monument']),
    ('Austria', 'Vienna', 'river', ['cathedral', 'palace', 'wheel']),
    ('Azerbaijan', 'Baku', 'sea', ['flame', 'tower']),
    ('Bahamas', 'Nassau', 'island', ['fort', 'lighthouse']),
    ('Bahrain', 'Manama', 'sea', ['towers', 'mosque']),
    ('Bangladesh', 'Dhaka', 'river', ['government', 'mosque']),
    ('Barbados', 'Bridgetown', 'harbor', ['parliament', 'bridge']),
    ('Belarus', 'Minsk', 'river', ['monument', 'church']),
    ('Belgium', 'Brussels', 'urban', ['atomium', 'cathedral']),
    ('Belize', 'Belmopan', 'forest', ['parliament']),
    ('Benin', 'Porto-Novo', 'tropical', ['mosque', 'church']),
    ('Bhutan', 'Thimphu', 'mountain', ['temple', 'fort']),
    ('Bolivia', 'Sucre', 'hills', ['cathedral', 'church']),
    ('Bosnia and Herzegovina', 'Sarajevo', 'mountain', ['mosque', 'bridge']),
    ('Botswana', 'Gaborone', 'savanna', ['government', 'monument']),
    ('Brazil', 'Brasília', 'plains', ['brasilia']),
    ('Brunei', 'Bandar Seri Begawan', 'river', ['mosque', 'palace']),
    ('Bulgaria', 'Sofia', 'mountain', ['cathedral', 'monument']),
    ('Burkina Faso', 'Ouagadougou', 'savanna', ['monument', 'mosque']),
    ('Burundi', 'Gitega', 'hills', ['palace', 'church']),
    ('Cabo Verde', 'Praia', 'island', ['fort', 'lighthouse']),
    ('Cambodia', 'Phnom Penh', 'river', ['temple', 'palace']),
    ('Cameroon', 'Yaoundé', 'hills', ['monument', 'cathedral']),
    ('Canada', 'Ottawa', 'river', ['parliament', 'clocktower']),
    ('Central African Republic', 'Bangui', 'river', ['monument', 'cathedral']),
    ('Chad', 'N\'Djamena', 'river', ['mosque', 'monument']),
    ('Chile', 'Santiago', 'mountain', ['towers', 'palace']),
    ('China', 'Beijing', 'urban', ['temple', 'gate', 'pagoda']),
    ('Colombia', 'Bogotá', 'mountain', ['church', 'towers']),
    ('Comoros', 'Moroni', 'island', ['mosque']),
    ('Congo', 'Brazzaville', 'river', ['tower', 'monument']),
    ('Costa Rica', 'San José', 'mountain', ['church', 'theater']),
    ('Côte d\'Ivoire', 'Yamoussoukro', 'plains', ['basilica']),
    ('Croatia', 'Zagreb', 'urban', ['cathedral', 'tower']),
    ('Cuba', 'Havana', 'sea', ['dome', 'fort']),
    ('Cyprus', 'Nicosia', 'dry', ['mosque', 'cathedral']),
    ('Czechia', 'Prague', 'river', ['castle', 'clocktower', 'bridge']),
    ('Democratic Republic of the Congo', 'Kinshasa', 'river', ['monument', 'towers']),
    ('Denmark', 'Copenhagen', 'harbor', ['palace', 'church', 'bridge']),
    ('Djibouti', 'Djibouti City', 'sea', ['mosque', 'lighthouse']),
    ('Dominica', 'Roseau', 'island', ['church', 'fort']),
    ('Dominican Republic', 'Santo Domingo', 'sea', ['cathedral', 'lighthouse']),
    ('Ecuador', 'Quito', 'mountain', ['cathedral', 'church']),
    ('Egypt', 'Cairo', 'river', ['pyramid', 'minaret', 'tower']),
    ('El Salvador', 'San Salvador', 'mountain', ['monument', 'cathedral']),
    ('Equatorial Guinea', 'Malabo', 'island', ['cathedral', 'towers']),
    ('Eritrea', 'Asmara', 'dry', ['cathedral', 'tower']),
    ('Estonia', 'Tallinn', 'sea', ['castle', 'church']),
    ('Eswatini', 'Mbabane', 'hills', ['government', 'church']),
    ('Ethiopia', 'Addis Ababa', 'mountain', ['cathedral', 'monument']),
    ('Fiji', 'Suva', 'island', ['parliament', 'church']),
    ('Finland', 'Helsinki', 'sea', ['cathedral', 'church']),
    ('France', 'Paris', 'river', ['eiffel', 'arch', 'dome']),
    ('Gabon', 'Libreville', 'sea', ['towers', 'church']),
    ('Gambia', 'Banjul', 'river', ['arch', 'mosque']),
    ('Georgia', 'Tbilisi', 'mountain', ['bridge', 'church', 'fort']),
    ('Germany', 'Berlin', 'river', ['gate', 'needle', 'cathedral']),
    ('Ghana', 'Accra', 'sea', ['arch', 'lighthouse']),
    ('Greece', 'Athens', 'hills', ['acropolis']),
    ('Grenada', 'Saint George\'s', 'island', ['fort', 'church']),
    ('Guatemala', 'Guatemala City', 'mountain', ['cathedral', 'monument']),
    ('Guinea', 'Conakry', 'sea', ['mosque', 'monument']),
    ('Guinea-Bissau', 'Bissau', 'river', ['fort', 'church']),
    ('Guyana', 'Georgetown', 'sea', ['church', 'lighthouse']),
    ('Haiti', 'Port-au-Prince', 'hills', ['cathedral', 'monument']),
    ('Honduras', 'Tegucigalpa', 'mountain', ['cathedral', 'church']),
    ('Hungary', 'Budapest', 'river', ['parliament', 'bridge', 'castle']),
    ('Iceland', 'Reykjavik', 'sea', ['modern_church']),
    ('India', 'New Delhi', 'plains', ['arch', 'government', 'minaret']),
    ('Indonesia', 'Jakarta', 'urban', ['monument', 'towers']),
    ('Iran', 'Tehran', 'mountain', ['arch', 'tower']),
    ('Iraq', 'Baghdad', 'river', ['monument', 'mosque']),
    ('Ireland', 'Dublin', 'river', ['monument', 'bridge']),
    ('Israel', 'Jerusalem', 'hills', ['dome_rock', 'fort']),
    ('Italy', 'Rome', 'river', ['colosseum', 'dome']),
    ('Jamaica', 'Kingston', 'harbor', ['government', 'church']),
    ('Japan', 'Tokyo', 'urban', ['needle', 'pagoda', 'towers']),
    ('Jordan', 'Amman', 'desert', ['acropolis', 'mosque']),
    ('Kazakhstan', 'Astana', 'plains', ['orb_tower', 'towers']),
    ('Kenya', 'Nairobi', 'savanna', ['tower', 'towers']),
    ('Kiribati', 'South Tarawa', 'island', ['church']),
    ('Kuwait', 'Kuwait City', 'sea', ['orb_tower', 'towers']),
    ('Kyrgyzstan', 'Bishkek', 'mountain', ['monument', 'government']),
    ('Laos', 'Vientiane', 'river', ['arch', 'temple']),
    ('Latvia', 'Riga', 'river', ['church', 'cathedral']),
    ('Lebanon', 'Beirut', 'sea', ['mosque', 'towers']),
    ('Lesotho', 'Maseru', 'mountain', ['government', 'church']),
    ('Liberia', 'Monrovia', 'sea', ['monument', 'church']),
    ('Libya', 'Tripoli', 'sea', ['fort', 'arch']),
    ('Liechtenstein', 'Vaduz', 'mountain', ['castle']),
    ('Lithuania', 'Vilnius', 'river', ['cathedral', 'tower']),
    ('Luxembourg', 'Luxembourg', 'river', ['fort', 'bridge', 'palace']),
    ('Madagascar', 'Antananarivo', 'hills', ['palace']),
    ('Malawi', 'Lilongwe', 'plains', ['government', 'monument']),
    ('Malaysia', 'Kuala Lumpur', 'urban', ['twintowers', 'needle']),
    ('Maldives', 'Malé', 'island', ['mosque']),
    ('Mali', 'Bamako', 'river', ['monument', 'mosque']),
    ('Malta', 'Valletta', 'harbor', ['fort', 'dome']),
    ('Marshall Islands', 'Majuro', 'island', ['church']),
    ('Mauritania', 'Nouakchott', 'desert', ['mosque', 'monument']),
    ('Mauritius', 'Port Louis', 'harbor', ['fort', 'mountain']),
    ('Mexico', 'Mexico City', 'mountain', ['monument', 'cathedral', 'towers']),
    ('Micronesia', 'Palikir', 'island', ['government']),
    ('Moldova', 'Chisinau', 'urban', ['cathedral', 'arch']),
    ('Monaco', 'Monaco', 'harbor', ['palace', 'towers']),
    ('Mongolia', 'Ulaanbaatar', 'mountain', ['temple', 'monument']),
    ('Montenegro', 'Podgorica', 'mountain', ['bridge', 'clocktower']),
    ('Morocco', 'Rabat', 'river', ['minaret', 'fort']),
    ('Mozambique', 'Maputo', 'sea', ['fort', 'dome']),
    ('Myanmar', 'Naypyidaw', 'plains', ['pagoda', 'government']),
    ('Namibia', 'Windhoek', 'desert', ['church', 'fort']),
    ('Nauru', 'Yaren', 'island', ['government']),
    ('Nepal', 'Kathmandu', 'mountain', ['pagoda', 'temple']),
    ('Netherlands', 'Amsterdam', 'canal', ['canalhouses', 'windmill']),
    ('New Zealand', 'Wellington', 'harbor', ['government', 'towers']),
    ('Nicaragua', 'Managua', 'lake', ['cathedral', 'monument']),
    ('Niger', 'Niamey', 'river', ['mosque', 'monument']),
    ('Nigeria', 'Abuja', 'savanna', ['rock', 'mosque']),
    ('North Korea', 'Pyongyang', 'river', ['monument', 'arch', 'tower']),
    ('North Macedonia', 'Skopje', 'river', ['bridge', 'statue', 'fort']),
    ('Norway', 'Oslo', 'harbor', ['opera', 'cityhall']),
    ('Oman', 'Muscat', 'sea', ['mosque', 'fort']),
    ('Pakistan', 'Islamabad', 'mountain', ['faisal']),
    ('Palau', 'Ngerulmud', 'island', ['government']),
    ('Palestine', 'Ramallah', 'hills', ['monument', 'church']),
    ('Panama', 'Panama City', 'sea', ['towers', 'bridge']),
    ('Papua New Guinea', 'Port Moresby', 'harbor', ['government', 'hills']),
    ('Paraguay', 'Asunción', 'river', ['palace', 'church']),
    ('Peru', 'Lima', 'desert', ['cathedral', 'monument']),
    ('Philippines', 'Manila', 'sea', ['fort', 'monument']),
    ('Poland', 'Warsaw', 'river', ['palace', 'monument', 'skyscraper']),
    ('Portugal', 'Lisbon', 'river', ['tower', 'bridge']),
    ('Qatar', 'Doha', 'sea', ['towers', 'skyscraper']),
    ('Romania', 'Bucharest', 'urban', ['palace', 'arch']),
    ('Russia', 'Moscow', 'river', ['kremlin', 'onion']),
    ('Rwanda', 'Kigali', 'hills', ['government', 'dome']),
    ('Saint Kitts and Nevis', 'Basseterre', 'island', ['church', 'fort']),
    ('Saint Lucia', 'Castries', 'island', ['cathedral', 'fort']),
    ('Saint Vincent and the Grenadines', 'Kingstown', 'island', ['church', 'fort']),
    ('Samoa', 'Apia', 'island', ['government', 'church']),
    ('San Marino', 'San Marino', 'mountain', ['castle']),
    ('Sao Tome and Principe', 'São Tomé', 'island', ['cathedral', 'fort']),
    ('Saudi Arabia', 'Riyadh', 'desert', ['skyscraper', 'fort']),
    ('Senegal', 'Dakar', 'sea', ['statue', 'mosque']),
    ('Serbia', 'Belgrade', 'river', ['fort', 'basilica']),
    ('Seychelles', 'Victoria', 'island', ['clocktower', 'church']),
    ('Sierra Leone', 'Freetown', 'sea', ['monument', 'church']),
    ('Singapore', 'Singapore', 'harbor', ['mbs', 'towers']),
    ('Slovakia', 'Bratislava', 'river', ['castle', 'bridge']),
    ('Slovenia', 'Ljubljana', 'river', ['castle', 'bridge']),
    ('Solomon Islands', 'Honiara', 'island', ['church']),
    ('Somalia', 'Mogadishu', 'sea', ['lighthouse', 'mosque']),
    ('South Africa', 'Pretoria', 'hills', ['monument', 'palace']),
    ('South Korea', 'Seoul', 'mountain', ['palace', 'needle', 'towers']),
    ('South Sudan', 'Juba', 'river', ['monument', 'church']),
    ('Spain', 'Madrid', 'urban', ['palace', 'gate']),
    ('Sri Lanka', 'Sri Jayawardenepura Kotte', 'lake', ['parliament', 'temple']),
    ('Sudan', 'Khartoum', 'river', ['bridge', 'mosque', 'tower']),
    ('Suriname', 'Paramaribo', 'river', ['fort', 'church']),
    ('Sweden', 'Stockholm', 'harbor', ['cityhall', 'bridge', 'palace']),
    ('Switzerland', 'Bern', 'river', ['clocktower', 'bridge']),
    ('Syria', 'Damascus', 'desert', ['mosque', 'fort']),
    ('Tajikistan', 'Dushanbe', 'mountain', ['monument', 'palace']),
    ('Tanzania', 'Dodoma', 'hills', ['mosque', 'government']),
    ('Thailand', 'Bangkok', 'river', ['temple', 'palace', 'pagoda']),
    ('Timor-Leste', 'Dili', 'sea', ['statue', 'church']),
    ('Togo', 'Lomé', 'sea', ['monument', 'church']),
    ('Tonga', 'Nukuʻalofa', 'island', ['palace', 'church']),
    ('Trinidad and Tobago', 'Port of Spain', 'harbor', ['towers', 'church']),
    ('Tunisia', 'Tunis', 'sea', ['mosque', 'arch']),
    ('Turkey', 'Ankara', 'hills', ['monument', 'fort']),
    ('Turkmenistan', 'Ashgabat', 'desert', ['monument', 'palace']),
    ('Tuvalu', 'Funafuti', 'island', ['church']),
    ('Uganda', 'Kampala', 'hills', ['mosque', 'church']),
    ('Ukraine', 'Kyiv', 'river', ['monument', 'church', 'dome']),
    ('United Arab Emirates', 'Abu Dhabi', 'sea', ['mosque', 'towers']),
    ('United Kingdom', 'London', 'river', ['wheel', 'clocktower', 'bridge']),
    ('United States', 'Washington, D.C.', 'urban', ['obelisk', 'dome']),
    ('Uruguay', 'Montevideo', 'sea', ['gate', 'tower']),
    ('Uzbekistan', 'Tashkent', 'plains', ['tv_tower', 'mosque']),
    ('Vanuatu', 'Port Vila', 'island', ['church', 'government']),
    ('Vatican City', 'Vatican City', 'urban', ['basilica', 'obelisk']),
    ('Venezuela', 'Caracas', 'mountain', ['towers', 'obelisk']),
    ('Vietnam', 'Hanoi', 'lake', ['temple', 'tower']),
    ('Yemen', 'Sana\'a', 'mountain', ['towerhouses', 'minaret']),
    ('Zambia', 'Lusaka', 'plains', ['monument', 'government']),
    ('Zimbabwe', 'Harare', 'plains', ['monument', 'tower']),
]

# A few entries intentionally use broad civic forms when a capital has no globally
# recognizable skyline symbol at this tiny resolution.
ALIASES = {
    'harbor': 'fort',
    'theater': 'dome',
    'mountain': 'rock',
    'hills': 'rock',
}

CONTINENT_ORDER = [
    'Europe',
    'Asia',
    'Africa',
    'North America',
    'South America',
    'Oceania',
]

CONTINENT_COUNTRIES = {
    'Europe': {
        'Albania', 'Andorra', 'Austria', 'Belarus', 'Belgium',
        'Bosnia and Herzegovina', 'Bulgaria', 'Croatia', 'Czechia', 'Denmark',
        'Estonia', 'Finland', 'France', 'Germany', 'Greece', 'Hungary',
        'Iceland', 'Ireland', 'Italy', 'Latvia', 'Liechtenstein', 'Lithuania',
        'Luxembourg', 'Malta', 'Moldova', 'Monaco', 'Montenegro', 'Netherlands',
        'North Macedonia', 'Norway', 'Poland', 'Portugal', 'Romania', 'Russia',
        'San Marino', 'Serbia', 'Slovakia', 'Slovenia', 'Spain', 'Sweden',
        'Switzerland', 'Ukraine', 'United Kingdom', 'Vatican City',
    },
    'Asia': {
        'Afghanistan', 'Armenia', 'Azerbaijan', 'Bahrain', 'Bangladesh',
        'Bhutan', 'Brunei', 'Cambodia', 'China', 'Cyprus', 'Georgia', 'India',
        'Indonesia', 'Iran', 'Iraq', 'Israel', 'Japan', 'Jordan', 'Kazakhstan',
        'Kuwait', 'Kyrgyzstan', 'Laos', 'Lebanon', 'Malaysia', 'Maldives',
        'Mongolia', 'Myanmar', 'Nepal', 'North Korea', 'Oman', 'Pakistan',
        'Palestine', 'Philippines', 'Qatar', 'Saudi Arabia', 'Singapore',
        'South Korea', 'Sri Lanka', 'Syria', 'Tajikistan', 'Thailand',
        'Timor-Leste', 'Turkey', 'Turkmenistan', 'United Arab Emirates',
        'Uzbekistan', 'Vietnam', 'Yemen',
    },
    'Africa': {
        'Algeria', 'Angola', 'Benin', 'Botswana', 'Burkina Faso', 'Burundi',
        'Cabo Verde', 'Cameroon', 'Central African Republic', 'Chad', 'Comoros',
        'Congo', 'Democratic Republic of the Congo', 'Côte d\'Ivoire', 'Djibouti',
        'Egypt', 'Equatorial Guinea', 'Eritrea', 'Eswatini', 'Ethiopia', 'Gabon',
        'Gambia', 'Ghana', 'Guinea', 'Guinea-Bissau', 'Kenya', 'Lesotho',
        'Liberia', 'Libya', 'Madagascar', 'Malawi', 'Mali', 'Mauritania',
        'Mauritius', 'Morocco', 'Mozambique', 'Namibia', 'Niger', 'Nigeria',
        'Rwanda', 'Sao Tome and Principe', 'Senegal', 'Seychelles',
        'Sierra Leone', 'Somalia', 'South Africa', 'South Sudan', 'Sudan',
        'Tanzania', 'Togo', 'Tunisia', 'Uganda', 'Zambia', 'Zimbabwe',
    },
    'North America': {
        'Antigua and Barbuda', 'Bahamas', 'Barbados', 'Belize', 'Canada',
        'Costa Rica', 'Cuba', 'Dominica', 'Dominican Republic', 'El Salvador',
        'Grenada', 'Guatemala', 'Haiti', 'Honduras', 'Jamaica', 'Mexico',
        'Nicaragua', 'Panama', 'Saint Kitts and Nevis', 'Saint Lucia',
        'Saint Vincent and the Grenadines', 'Trinidad and Tobago', 'United States',
    },
    'South America': {
        'Argentina', 'Bolivia', 'Brazil', 'Chile', 'Colombia', 'Ecuador',
        'Guyana', 'Paraguay', 'Peru', 'Suriname', 'Uruguay', 'Venezuela',
    },
    'Oceania': {
        'Australia', 'Fiji', 'Kiribati', 'Marshall Islands', 'Micronesia',
        'Nauru', 'New Zealand', 'Palau', 'Papua New Guinea', 'Samoa',
        'Solomon Islands', 'Tonga', 'Tuvalu', 'Vanuatu',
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


def positions_for(count):
    if count == 1:
        return [90]
    if count == 2:
        return [58, 122]
    if count == 3:
        return [36, 90, 144]
    return [28, 70, 112, 154][:count]


def render_capital(country, capital, env, feature_names):
    slug = slugify(capital)
    rng = random.Random(f'{country}:{capital}')
    c = Canvas()
    draw_sky(c, env, rng)
    draw_terrain(c, env, rng)
    draw_skyline(c, env, feature_names, rng)
    draw_foreground(c, env, rng)

    features = []
    for name in feature_names:
        canonical = canonical_feature(name)
        if canonical not in features:
            features.append(canonical)
    positions = positions_for(len(features))
    for feature, x in zip(features, positions):
        FEATURES[feature](c, x, BASE_Y, rng)

    # A few tiny foreground sparkles/birds keep each deterministic scene lively without
    # introducing anti-aliasing or extra colors.
    for _ in range(3):
        x = rng.randint(12, 168)
        y = rng.randint(53, 58)
        if env in {'river', 'lake', 'sea', 'harbor', 'island', 'tropical', 'canal'}:
            c.set(x, y, WATER_LIGHT)
        elif env in {'desert', 'savanna'}:
            c.set(x, y, SAND_DARK)
    return c


def validate_capitals():
    errors = []
    if len(CAPITALS) != 195:
        errors.append(f'expected 195 capitals, found {len(CAPITALS)}')
    countries = [row[0] for row in CAPITALS]
    capitals = [row[1] for row in CAPITALS]
    if len(countries) != len(set(countries)):
        errors.append('duplicate countries in CAPITALS')
    if len(capitals) != len(set(capitals)):
        errors.append('duplicate capitals in CAPITALS')
    expected_countries = set(countries)
    mapped_countries = set(COUNTRY_TO_CONTINENT)
    if expected_countries != mapped_countries:
        missing = sorted(expected_countries - mapped_countries)
        unexpected = sorted(mapped_countries - expected_countries)
        errors.append(f'continent mapping mismatch missing={missing} unexpected={unexpected}')
    for country, capital, env, feature_names in CAPITALS:
        for feature in feature_names:
            canonical = canonical_feature(feature)
            if canonical not in FEATURES:
                errors.append(f'{country}/{capital}: unknown feature {feature}')
    if errors:
        raise SystemExit('\n'.join(errors))



DATA_DIR = (ROOT / '..' / '..' / 'data').resolve()

# Feature palettes for procedurally composed non-capital scenes. The first pick is
# the region's cultural flavour; modern towers join often because every corpus city
# is a major urban agglomeration. Only canonical FEATURES keys may appear here.
REGION_FEATURES = {
    'Western Europe': ['cathedral', 'castle', 'clocktower', 'palace', 'bridge'],
    'Northern Europe': ['church', 'castle', 'clocktower', 'bridge', 'windmill'],
    'Southern Europe': ['cathedral', 'basilica', 'castle', 'dome', 'fort'],
    'Eastern Europe': ['onion', 'church', 'castle', 'cathedral', 'monument'],
    'Western Asia': ['mosque', 'minaret', 'fort', 'dome', 'skyscraper'],
    'Central Asia': ['mosque', 'minaret', 'dome', 'monument'],
    'Southern Asia': ['temple', 'mosque', 'dome', 'minaret', 'monument'],
    'East Asia': ['pagoda', 'gate', 'temple', 'skyscraper', 'towers'],
    'Southeast Asia': ['pagoda', 'temple', 'towers', 'monument'],
    'Northern Africa': ['mosque', 'minaret', 'fort', 'dome'],
    'Western Africa': ['mosque', 'minaret', 'monument', 'towers'],
    'Eastern Africa': ['mosque', 'church', 'monument', 'towers'],
    'Middle Africa': ['church', 'monument', 'towers'],
    'Southern Africa': ['church', 'monument', 'towers', 'skyscraper'],
    'Caribbean': ['church', 'fort', 'monument'],
    'Central America': ['cathedral', 'church', 'monument', 'pyramid'],
    'South America': ['cathedral', 'church', 'monument', 'skyscraper'],
    'Northern America': ['skyscraper', 'towers', 'twintowers', 'church'],
    'Australia and New Zealand': ['towers', 'skyscraper', 'bridge', 'church'],
    'Melanesia': ['church', 'towers', 'monument'],
    'Micronesia': ['church', 'towers'],
    'Polynesia': ['church', 'towers'],
}


def load_countries():
    """countries.csv rows keyed by ISO code: name/code/capital/continent/region."""
    import csv
    rows = {}
    with open(DATA_DIR / 'countries.csv', newline='', encoding='utf-8') as fh:
        for row in csv.DictReader(fh):
            rows[row['code']] = row
    return rows


def load_cities():
    """cities.csv rows in file order: id/name/province_state/country_code."""
    import csv
    with open(DATA_DIR / 'cities.csv', newline='', encoding='utf-8') as fh:
        return list(csv.DictReader(fh))


def authored_by_country():
    """Hand-authored CAPITALS rows keyed by country name."""
    return {row[0]: row for row in CAPITALS}


def procedural_features(region, rng):
    palette = REGION_FEATURES.get(region, ['towers', 'monument', 'church'])
    picks = rng.sample(palette, k=min(len(palette), rng.randint(1, 2)))
    if rng.random() < 0.65:
        picks.append(rng.choice(['towers', 'skyscraper']))
    return picks


def build_corpus():
    """Join cities.csv + countries.csv + the hand-authored CAPITALS table into a
    render plan: one row per city with env, features, and nested output path."""
    countries = load_countries()
    cities = load_cities()
    authored = authored_by_country()
    order = {continent: index for index, continent in enumerate(CONTINENT_ORDER)}

    errors = []
    for code, row in countries.items():
        if row['name'] not in authored:
            errors.append(f"countries.csv row has no authored capital: {row['name']} ({code})")
    for country in authored:
        if country not in {row['name'] for row in countries.values()}:
            errors.append(f'authored capital country missing from countries.csv: {country}')
    if errors:
        raise SystemExit('\n'.join(sorted(errors)))

    plan = []
    for city in cities:
        country = countries.get(city['country_code'])
        if country is None:
            raise SystemExit(f"city {city['id']} references unknown country code {city['country_code']}")
        authored_row = authored[country['name']]
        is_capital = city['name'] == country['capital']
        rng = random.Random(f"{country['name']}:{city['name']}")
        if is_capital:
            env = authored_row[2]
            feature_names = authored_row[3]
        else:
            # National-climate heuristic: non-capital scenes inherit the capital's
            # environment; landmarks come from the region palette, seeded per city.
            env = authored_row[2]
            feature_names = procedural_features(country['region'], rng)
        path = Path(slugify(country['continent'])) / slugify(country['region']) / slugify(country['name']) / f"{city['id']}.png"
        plan.append({
            'country': country['name'],
            'city': city['name'],
            'code': country['code'],
            'continent': country['continent'],
            'region': country['region'],
            'is_capital': is_capital,
            'env': env,
            'features': feature_names,
            'path': path,
            'sort': (order[country['continent']], country['region'], country['name'], not is_capital, city['name'].lower()),
        })
    plan.sort(key=lambda row: row['sort'])
    return plan

def write_manifest(rows):
    manifest = {
        'width': W,
        'height': H,
        'pixel_size': 1,
        'count': len(rows),
        'note': 'Colored nearest-neighbor pixel-art city scenes. Capitals are hand-authored in the CAPITALS table; non-capital scenes are composed procedurally from region feature palettes. Entries are keyed for the Swift shell: capital carries the city display name, is_capital marks true national capitals.',
        'capitals': rows,
    }
    (OUT_DIR / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--force', action='store_true', help='overwrite existing PNG files')
    parser.add_argument('--only', help='render one city by exact city name or slug')
    args = parser.parse_args()

    validate_capitals()
    plan = build_corpus()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    rows = []
    rendered = 0
    skipped = 0
    selected = slugify(args.only) if args.only else None

    for entry in plan:
        rel = entry['path']
        path = OUT_DIR / rel
        rows.append({
            'country': entry['country'],
            'capital': entry['city'],
            'file': str(rel),
            'environment': entry['env'],
            'continent': entry['continent'],
            'code': entry['code'],
            'region': entry['region'],
            'is_capital': entry['is_capital'],
        })
        if selected and slugify(entry['city']) != selected:
            continue
        if path.exists() and not args.force:
            skipped += 1
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        canvas = render_capital(entry['country'], entry['city'], entry['env'], entry['features'])
        canvas.write_png(path)
        rendered += 1

    write_manifest(rows)

    expected = len(rows) if not selected else 1
    existing = sum(1 for row in rows if (OUT_DIR / row['file']).exists())
    if selected:
        existing = sum(1 for row in rows if slugify(row['capital']) == selected and (OUT_DIR / row['file']).exists())
    print(f'rendered={rendered} skipped={skipped} assets={existing}/{expected} out={OUT_DIR}')
    if not selected and existing != expected:
        missing = [row['file'] for row in rows if not (OUT_DIR / row['file']).exists()]
        raise SystemExit('missing assets: ' + ', '.join(missing[:10]))


if __name__ == '__main__':
    main()
