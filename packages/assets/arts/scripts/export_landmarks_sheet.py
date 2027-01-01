"""Compose sprites/landmarks/landmarks.png — one contact sheet of every
landmark sprite in the tree, ordered by continent/region/country/city.

Self-contained codec (same minimal 8-bit RGBA format the pipeline writes)
so this can run independently of the sprite exporter. Scaling and pasting
use extended-slice assignment rather than per-pixel loops: doubling rows
channel-wise is memcpy-speed, which matters across thousands of sprites.
"""

import struct
import sys
import zlib
from pathlib import Path

SPRITES = Path(__file__).resolve().parent.parent / "sprites"
OUT = SPRITES / "landmarks" / "landmarks.png"
SCALE = 2
COLS = 12
PAD = 6


def read_png(path):
    data = Path(path).read_bytes()
    pos = 8
    width = height = 0
    idat = bytearray()
    while pos < len(data):
        length = struct.unpack(">I", data[pos : pos + 4])[0]
        tag = data[pos + 4 : pos + 8]
        payload = data[pos + 8 : pos + 8 + length]
        if tag == b"IHDR":
            width, height, depth, ctype, _comp, _filt, interlace = struct.unpack(
                ">IIBBBBB", payload
            )
            assert depth == 8 and ctype == 6 and interlace == 0
        elif tag == b"IDAT":
            idat += payload
        pos += 12 + length
    raw = zlib.decompress(bytes(idat))
    stride = width * 4
    pixels = bytearray(width * height * 4)
    prev = bytearray(stride)
    off = 0
    for y in range(height):
        ftype = raw[off]
        line = bytearray(raw[off + 1 : off + 1 + stride])
        off += 1 + stride
        if ftype == 1:
            for i in range(4, stride):
                line[i] = (line[i] + line[i - 4]) & 0xFF
        elif ftype == 2:
            for i in range(stride):
                line[i] = (line[i] + prev[i]) & 0xFF
        elif ftype == 3:
            for i in range(stride):
                a = line[i - 4] if i >= 4 else 0
                line[i] = (line[i] + (a + prev[i]) // 2) & 0xFF
        elif ftype == 4:
            for i in range(stride):
                a = line[i - 4] if i >= 4 else 0
                b = prev[i]
                cc = prev[i - 4] if i >= 4 else 0
                pp = a + b - cc
                pa, pb, pc = abs(pp - a), abs(pp - b), abs(pp - cc)
                pred = a if pa <= pb and pa <= pc else (b if pb <= pc else cc)
                line[i] = (line[i] + pred) & 0xFF
        pixels[y * stride : (y + 1) * stride] = line
        prev = line
    return pixels, width, height


def encode_png(pixels, width, height):
    def chunk(tag, payload):
        body = tag + payload
        return struct.pack(">I", len(payload)) + body + struct.pack(">I", zlib.crc32(body))

    stride = width * 4
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        raw += pixels[y * stride : (y + 1) * stride]
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
        + chunk(b"IEND", b"")
    )


def doubled_rows(pixels, width, height):
    """Nearest-neighbor 2x rows via channel-wise slice duplication."""
    stride = width * 4
    out_stride = stride * 2
    rows = []
    for y in range(height):
        row = pixels[y * stride : (y + 1) * stride]
        big = bytearray(out_stride)
        for channel in range(4):
            big[channel::8] = row[channel::4]
            big[channel + 4 :: 8] = row[channel::4]
        rows.append(big)
    return rows, out_stride


def main():
    pngs = sorted(
        p
        for p in SPRITES.glob("landmarks/*/*/*/*/*.png")
    )
    if not pngs:
        print("no landmark sprites found", file=sys.stderr)
        return 1
    loaded = []
    max_w = max_h = 0
    for png in pngs:
        pixels, w, h = read_png(png)
        rows, stride = doubled_rows(pixels, w, h)
        loaded.append((rows, stride, h * SCALE))
        max_w = max(max_w, stride // 4)
        max_h = max(max_h, h * SCALE)

    cw = max_w + PAD
    chh = max_h + PAD
    nrows = (len(loaded) + COLS - 1) // COLS
    width, height = COLS * cw + PAD, nrows * chh + PAD
    sheet = bytearray(width * height * 4)

    for idx, (rows, stride, sh) in enumerate(loaded):
        ox = PAD + (idx % COLS) * cw + (cw - PAD - stride // 4) // 2
        oy = PAD + (idx // COLS) * chh + (chh - PAD - sh) // 2
        for sy, big in enumerate(rows):
            for copy in range(SCALE):
                di = ((oy + sy * SCALE + copy) * width + ox) * 4
                sheet[di : di + stride] = big

    OUT.write_bytes(encode_png(sheet, width, height))
    print(
        f"landmarks sheet: {len(loaded)} sprites, {width}x{height} -> {OUT}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
