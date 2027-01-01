"""Invariant tests for the pixel-art pipeline (docs/09-testing-strategy).

Pure stdlib: PNGs are decoded with zlib + manual un-filtering so the suite
itself honors the zero-dependency rule it protects.
"""

import hashlib
import re
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ARTS = Path(__file__).resolve().parent.parent
CITIES = ARTS / "cities"
GENERATOR = ARTS / "generate_capitals.py"

SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*\.png$")


def read_png(path):
    """Decode a color-type-6, bit-depth-8 PNG with stdlib only.

    Returns (width, height, raw RGBA bytes).
    """
    data = path.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", f"{path.name}: bad PNG signature"
    pos = 8
    width = height = None
    bit_depth = color_type = None
    idat = bytearray()
    while pos < len(data):
        (length,) = struct.unpack(">I", data[pos : pos + 4])
        ctype = data[pos + 4 : pos + 8]
        body = data[pos + 8 : pos + 8 + length]
        if ctype == b"IHDR":
            width, height, bit_depth, color_type = struct.unpack(">IIBB", body[:10])
        elif ctype == b"IDAT":
            idat += body
        elif ctype == b"IEND":
            break
        pos += 12 + length
    assert bit_depth == 8, f"{path.name}: bit depth {bit_depth}, expected 8"
    assert color_type == 6, f"{path.name}: color type {color_type}, expected RGBA (6)"
    raw = zlib.decompress(bytes(idat))
    stride = width * 4
    out = bytearray()
    prev = bytearray(stride)
    i = 0
    for _y in range(height):
        filt = raw[i]
        i += 1
        line = bytearray(raw[i : i + stride])
        i += stride
        for x in range(stride):
            a = line[x - 4] if x >= 4 else 0
            b = prev[x]
            c = prev[x - 4] if x >= 4 else 0
            if filt == 1:
                line[x] = (line[x] + a) & 0xFF
            elif filt == 2:
                line[x] = (line[x] + b) & 0xFF
            elif filt == 3:
                line[x] = (line[x] + (a + b) // 2) & 0xFF
            elif filt == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pred = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                line[x] = (line[x] + pred) & 0xFF
        out += line
        prev = line
    return width, height, bytes(out)


def png_files():
    return sorted(CITIES.glob("*/*/*/*.png"))


def test_dimensions():
    files = png_files()
    assert files, "no city PNGs found"
    for f in files:
        w, h, rgba = read_png(f)
        assert (w, h) == (180, 60), f"{f.name}: {w}x{h}, expected 180x60"


def test_transparent_silhouette():
    """Scenes are transparent-background silhouettes: the sky/background stays
    fully transparent, alpha is only ever 0 or 255 (no anti-aliasing), the top
    corners are always empty, and buildings touch the bottom edge."""
    for f in png_files():
        w, h, rgba = read_png(f)
        alphas = rgba[3::4]
        assert all(a in (0, 255) for a in alphas), f"{f.name}: intermediate alpha"
        assert alphas[0] == 0 and alphas[w - 1] == 0, f"{f.name}: top corners not transparent"
        assert any(a == 0 for a in alphas), f"{f.name}: nothing transparent"
        stride = w * 4
        bottom = rgba[(h - 1) * stride + 3 : h * stride : 4]
        coverage = sum(1 for a in bottom if a == 255) / w
        assert coverage >= 0.5, f"{f.name}: bottom-row coverage {coverage:.0%}, buildings must touch the bottom"


def test_slug_naming():
    for f in png_files():
        assert SLUG_RE.match(f.name), f"{f.name}: not a lowercase slug"


def test_nested_layout():
    """Art groups as <continent>/<region>/<country>/<city>.png — exactly 4 levels."""
    import json

    files = png_files()
    assert files, "no city PNGs found"
    for f in files:
        rel = f.relative_to(CITIES)
        assert len(rel.parts) == 4, f"{rel}: expected continent/region/country/city.png"
        for part in rel.parts[:-1]:
            assert re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", part), f"{rel}: non-slug directory {part}"
    import importlib.util

    spec = importlib.util.spec_from_file_location("gen", GENERATOR)
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)

    manifest = json.loads((CITIES / "manifest.json").read_text())
    expected = set()
    for entry in manifest["capitals"]:
        path = (
            Path(gen.slugify(entry["continent"]))
            / gen.slugify(entry["region"])
            / gen.slugify(entry["country"])
            / Path(entry["file"]).name
        )
        expected.add(str(path))
    actual = {str(f.relative_to(CITIES)) for f in files}
    assert expected == actual, "layout does not match manifest continent/region/country"


def test_corpus_size_matches_cities_csv():
    """One scene per row in packages/data/cities.csv."""
    csv_path = ARTS.parent.parent / "data" / "cities.csv"
    rows = csv_path.read_text().strip().splitlines()
    expected = len(rows) - 1  # header
    files = png_files()
    assert len(files) == expected, f"{len(files)} scenes, expected {expected} from cities.csv"


def test_deterministic_regeneration(tmp_path):
    """Re-rendering a capital reproduces the committed bytes exactly."""
    import json

    manifest = json.loads((CITIES / "manifest.json").read_text())
    entry = manifest["capitals"][0]
    slug = entry["file"]
    target = CITIES / slug
    before = hashlib.sha256(target.read_bytes()).hexdigest()
    subprocess.run(
        [sys.executable, str(GENERATOR), "--only", entry["capital"], "--force"],
        check=True,
        capture_output=True,
        cwd=ARTS,
    )
    after = hashlib.sha256(target.read_bytes()).hexdigest()
    assert before == after, f"{slug}: regeneration not byte-identical"


def test_manifest_consistency():
    import json

    manifest = json.loads((CITIES / "manifest.json").read_text())
    assert manifest["width"] == 180
    assert manifest["height"] == 60
    files_in_manifest = {c["file"] for c in manifest["capitals"]}
    files_on_disk = {str(f.relative_to(CITIES)) for f in png_files()}
    missing = files_in_manifest - files_on_disk
    extra = files_on_disk - files_in_manifest
    assert not missing, f"manifest entries without files: {sorted(missing)[:5]}"
    assert not extra, f"files without manifest entries: {sorted(extra)[:5]}"
