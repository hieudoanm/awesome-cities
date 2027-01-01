"""Bespoke landmark portraits for San Salvador — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, WHITE, GOLD, CONCRETE_DARK, rgb, paint_dome


CITY_ID = "san-salvador"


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

LANDMARKS = [
    ("monumento-al-divino-salvador-del-mundo", draw_divino_salvador, 20),
    ("catedral-metropolitana-de-san-salvador", draw_catedral_san_salvador, 56),
    ("palacio-nacional-de-el-salvador", draw_palacio_nacional_sv, 92),
    ("teatro-nacional-de-san-salvador", draw_teatro_nacional_sv, 128),
    ("iglesia-el-rosario", draw_iglesia_rosario, 160),
]
