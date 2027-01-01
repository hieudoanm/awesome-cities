#!/usr/bin/env python3
"""Generate awesome-cities.png: a 180x60 colored pixel-art London skyline."""

import struct
import zlib
from pathlib import Path

W, H = 180, 60
ROOT = Path(__file__).resolve().parent.parent


def rgba(r, g, b, a=255):
    return (r, g, b, a)


SKY1 = rgba(116, 190, 242)
SKY2 = rgba(149, 211, 248)
SKY3 = rgba(187, 231, 252)
CLOUD = rgba(246, 251, 255)
CLOUD_SHADE = rgba(218, 235, 246)
SUN = rgba(255, 213, 73)
SUN_EDGE = rgba(245, 166, 47)
RIVER = rgba(34, 116, 177)
RIVER_DARK = rgba(19, 82, 139)
RIVER_LIGHT = rgba(92, 178, 220)
EYE = rgba(42, 74, 104)
EYE_LIGHT = rgba(104, 151, 181)
CAPSULE = rgba(235, 72, 76)
STONE = rgba(191, 141, 76)
STONE_DARK = rgba(132, 89, 49)
CLOCK = rgba(250, 238, 188)
ROOF = rgba(54, 91, 91)
SHARD = rgba(72, 157, 193)
SHARD_LIGHT = rgba(154, 218, 235)
SHARD_DARK = rgba(34, 97, 132)
PAUL = rgba(196, 193, 175)
PAUL_DARK = rgba(126, 128, 123)
DOME = rgba(103, 139, 154)
BRIDGE = rgba(119, 181, 213)
BRIDGE_LIGHT = rgba(217, 238, 244)
BRIDGE_DARK = rgba(43, 93, 135)
RED = rgba(209, 45, 45)
BLACK = rgba(25, 35, 45)
WHITE = rgba(250, 252, 255)
YELLOW = rgba(255, 200, 75)

pixels = bytearray(W * H * 4)


def set_px(x, y, c):
    x = int(x)
    y = int(y)
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 4
        pixels[i : i + 4] = bytes(c)


def fill_rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H - 1, y1) + 1):
        for x in range(max(0, x0), min(W - 1, x1) + 1):
            set_px(x, y, c)


def line(x0, y0, x1, y1, c):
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
        set_px(x0, y0, c)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def rect(x0, y0, x1, y1, c):
    line(x0, y0, x1, y0, c)
    line(x1, y0, x1, y1, c)
    line(x1, y1, x0, y1, c)
    line(x0, y1, x0, y0, c)


def fill_poly(points, c):
    ys = [p[1] for p in points]
    for y in range(max(0, min(ys)), min(H - 1, max(ys)) + 1):
        nodes = []
        j = len(points) - 1
        for i in range(len(points)):
            xi, yi = points[i]
            xj, yj = points[j]
            if (yi < y and yj >= y) or (yj < y and yi >= y):
                nodes.append(int(xi + (y - yi) / (yj - yi) * (xj - xi)))
            j = i
        nodes.sort()
        for k in range(0, len(nodes), 2):
            if k + 1 < len(nodes):
                for x in range(nodes[k], nodes[k + 1] + 1):
                    set_px(x, y, c)


def circle(cx, cy, r, c):
    x = r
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
            set_px(cx + px, cy + py, c)
        y += 1
        if err <= 0:
            err += 2 * y + 1
        if err > 0:
            x -= 1
            err -= 2 * x + 1


def fill_circle(cx, cy, r, c):
    for y in range(-r, r + 1):
        span = int((r * r - y * y) ** 0.5)
        line(cx - span, cy + y, cx + span, cy + y, c)


# Sky in flat pixel-art bands.
fill_rect(0, 0, W - 1, 19, SKY1)
fill_rect(0, 20, W - 1, 36, SKY2)
fill_rect(0, 37, W - 1, 51, SKY3)

# Sun.
fill_circle(164, 8, 5, SUN_EDGE)
fill_circle(164, 8, 4, SUN)

# Clouds.
for base_x, base_y, width in [(8, 7, 16), (92, 6, 20), (126, 13, 16)]:
    fill_rect(base_x, base_y + 2, base_x + width, base_y + 4, CLOUD)
    fill_circle(base_x + 4, base_y + 2, 3, CLOUD)
    fill_circle(base_x + 9, base_y + 1, 4, CLOUD)
    fill_circle(base_x + 14, base_y + 2, 3, CLOUD)
    line(base_x + 1, base_y + 5, base_x + width - 1, base_y + 5, CLOUD_SHADE)

# London Eye: rim, spokes, hub, support legs, and red capsules.
eye_cx, eye_cy, eye_r = 27, 35, 21
circle(eye_cx, eye_cy, eye_r, EYE)
circle(eye_cx, eye_cy, eye_r - 1, EYE_LIGHT)
for ex, ey in [
    (eye_cx, eye_cy - eye_r),
    (eye_cx + 15, eye_cy - 15),
    (eye_cx + eye_r, eye_cy),
    (eye_cx + 15, eye_cy + 15),
    (eye_cx, eye_cy + eye_r),
    (eye_cx - 15, eye_cy + 15),
    (eye_cx - eye_r, eye_cy),
    (eye_cx - 15, eye_cy - 15),
]:
    line(eye_cx, eye_cy, ex, ey, EYE)
fill_circle(eye_cx, eye_cy, 2, EYE)
for ex, ey in [
    (27, 14),
    (42, 20),
    (48, 35),
    (42, 50),
    (27, 56),
    (12, 50),
    (6, 35),
    (12, 20),
]:
    fill_rect(ex - 1, ey - 1, ex + 1, ey + 1, CAPSULE)
line(20, 52, 27, 38, EYE)
line(34, 52, 27, 38, EYE)
line(16, 52, 38, 52, EYE)

# Palace of Westminster behind Big Ben.
fill_rect(50, 40, 89, 52, STONE)
fill_rect(51, 38, 87, 40, STONE_DARK)
for x in range(53, 87, 5):
    line(x, 38, x + 2, 35, STONE_DARK)
    line(x + 2, 35, x + 4, 38, STONE_DARK)
for x in range(53, 86, 6):
    fill_rect(x, 43, x + 2, 47, CLOCK)
    set_px(x + 1, 43, STONE_DARK)
line(49, 52, 90, 52, STONE_DARK)

# Elizabeth Tower (Big Ben).
fill_rect(62, 19, 73, 52, STONE)
line(62, 19, 73, 19, STONE_DARK)
line(62, 52, 73, 52, STONE_DARK)
fill_poly([(61, 19), (67, 8), (74, 19)], ROOF)
line(67, 8, 67, 4, ROOF)
set_px(67, 3, SUN)
fill_rect(64, 22, 71, 29, CLOCK)
circle(67, 25, 4, BLACK)
circle(67, 25, 3, CLOCK)
line(67, 25, 67, 22, BLACK)
line(67, 25, 70, 26, BLACK)
for y in [32, 36, 40, 44, 48]:
    fill_rect(64, y, 66, y + 1, CLOCK)
    fill_rect(69, y, 71, y + 1, CLOCK)
line(62, 31, 73, 31, STONE_DARK)
line(62, 50, 73, 50, STONE_DARK)

# The Shard.
fill_poly([(96, 52), (104, 7), (112, 52)], SHARD_DARK)
fill_poly([(100, 52), (104, 7), (112, 52)], SHARD)
line(104, 7, 104, 52, SHARD_LIGHT)
for x0, y0, x1, y1 in [(101, 20, 108, 20), (99, 31, 109, 31), (98, 42, 110, 42)]:
    line(x0, y0, x1, y1, SHARD_LIGHT)
line(104, 7, 104, 2, SHARD_LIGHT)

# Walkie-talkie / city block between Shard and St Paul's.
fill_rect(114, 34, 123, 52, rgba(84, 130, 153))
fill_rect(115, 31, 122, 34, rgba(109, 158, 181))
for y in [37, 41, 45, 49]:
    line(116, y, 121, y, SHARD_LIGHT)

# St Paul's Cathedral: dome, drum, pediment and columns.
fill_rect(127, 42, 151, 52, PAUL)
fill_poly([(126, 42), (139, 35), (152, 42)], PAUL_DARK)
fill_rect(131, 35, 147, 43, PAUL)
for x in range(132, 148, 4):
    line(x, 38, x, 43, PAUL_DARK)
# stepped pixel dome
fill_rect(135, 31, 143, 36, DOME)
fill_rect(133, 33, 145, 36, DOME)
fill_rect(137, 28, 141, 31, DOME)
fill_rect(138, 25, 140, 28, DOME)
line(139, 25, 139, 21, PAUL_DARK)
set_px(139, 20, SUN)
line(135, 31, 143, 31, rgba(171, 203, 211))
line(128, 52, 151, 52, PAUL_DARK)

# Tower Bridge.
# Horizontal deck and approach.
fill_rect(151, 45, 179, 48, BRIDGE_DARK)
fill_rect(151, 43, 179, 44, BRIDGE)
# Towers.
for tx in [154, 169]:
    fill_rect(tx, 27, tx + 6, 48, BRIDGE_LIGHT)
    line(tx, 27, tx + 6, 27, BRIDGE_DARK)
    fill_poly([(tx - 1, 27), (tx + 3, 19), (tx + 7, 27)], BRIDGE_DARK)
    line(tx + 3, 19, tx + 3, 16, BRIDGE_DARK)
    fill_rect(tx + 2, 31, tx + 4, 36, BRIDGE)
    fill_rect(tx + 2, 40, tx + 4, 44, BRIDGE)
# Suspension cables.
line(151, 43, 157, 29, BRIDGE_DARK)
line(160, 29, 166, 34, BRIDGE_DARK)
line(166, 34, 172, 29, BRIDGE_DARK)
line(175, 29, 179, 43, BRIDGE_DARK)
line(157, 29, 172, 29, BRIDGE_DARK)
# Vertical suspender pixels.
for x, y in [(153, 38), (155, 33), (162, 31), (164, 33), (174, 34), (177, 38)]:
    line(x, y, x, 43, BRIDGE_DARK)

# Tiny red double-decker bus crossing Tower Bridge.
fill_rect(160, 39, 168, 43, RED)
line(160, 39, 168, 39, BLACK)
for x in [161, 163, 165, 167]:
    set_px(x, 40, WHITE)
set_px(162, 44, BLACK)
set_px(166, 44, BLACK)

# River Thames.
fill_rect(0, 52, W - 1, 59, RIVER)
# Bridge/city reflection strips.
for x0, x1, y, c in [
    (8, 43, 54, RIVER_LIGHT),
    (15, 37, 57, RIVER_DARK),
    (51, 89, 54, STONE_DARK),
    (61, 74, 57, YELLOW),
    (96, 112, 54, SHARD_LIGHT),
    (127, 151, 55, PAUL),
    (151, 179, 55, BRIDGE),
    (156, 175, 58, RIVER_LIGHT),
]:
    line(x0, y, x1, y, c)
# Waves.
for x in range(0, 180, 18):
    line(x, 56, x + 5, 56, RIVER_LIGHT)
    line(x + 8, 58, x + 14, 58, RIVER_DARK)


def write_png(path, width=W, height=H, data=pixels, scale=1):
    ww, hh = width * scale, height * scale
    if scale == 1:
        scaled = data
    else:
        scaled = bytearray(ww * hh * 4)
        for y in range(hh):
            for x in range(ww):
                src = ((y // scale) * width + (x // scale)) * 4
                dst = (y * ww + x) * 4
                scaled[dst : dst + 4] = data[src : src + 4]
    raw = b"".join(b"\x00" + scaled[y * ww * 4 : (y + 1) * ww * 4] for y in range(hh))

    def chunk(tag, payload):
        return (
            struct.pack(">I", len(payload))
            + tag
            + payload
            + struct.pack(">I", zlib.crc32(tag + payload) & 0xFFFFFFFF)
        )

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", ww, hh, 8, 6, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


if __name__ == "__main__":
    output = ROOT / "london-classic.png"
    write_png(output)
    print(f"wrote {output}")
