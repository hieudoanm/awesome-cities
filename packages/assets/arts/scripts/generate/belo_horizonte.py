"""Bespoke landmark portraits for Belo Horizonte — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import INK, rgb


def draw_sao_francisco_pampulha(c, x, base):
    """Sao Francisco de Assis, Pampulha: Niemeyer's little masterpiece —
    the wave of four parabolic concrete vaults marching down the nave,
    the separate vertical tile-covered bell wall behind."""
    concrete = rgb(226, 220, 208)
    dark = rgb(184, 178, 166)
    # the marching parabolic vaults — biggest at the front, stepping down,
    # overlapping so the wave reads as one continuous concrete shell
    vaults = [
        (x - 8, 4, 10),
        (x - 3, 4, 8),
        (x + 2, 3, 7),
        (x + 6, 3, 5),
    ]
    for vx, vw, vh in vaults:
        for dy in range(vh):
            span = vw - (dy * vw) // max(vh - 1, 1) - 1
            span = max(span, 0)
            c.line(vx - span, base - dy, vx + span + 1, base - dy, concrete)
    c.line(x - 12, base, x + 9, base, dark)
    # the vertical bell wall behind, covered in tiles, cross on top
    c.fill_rect(x + 9, base - 15, x + 10, base, rgb(170, 190, 200))
    c.set(x + 9, base - 16, dark)
    c.line(x + 9, base - 18, x + 9, base - 17, dark)


def draw_estadio_mineirao(c, x, base):
    """Mineirao: one of Brazil's great World Cup bowls — the vast
    continuous ring with its rhythmic perimeter of concrete fins and the
    light roof disc floating above."""
    concrete = rgb(188, 182, 170)
    dark = rgb(146, 140, 128)
    c.fill_rect(x - 16, base - 7, x + 16, base, concrete)
    c.line(x - 16, base - 2, x + 16, base - 2, dark)
    c.line(x - 16, base - 4, x + 16, base - 4, dark)
    # rhythmic vertical fins around the whole perimeter
    for fx in range(x - 15, x + 16, 3):
        c.line(fx, base - 7, fx, base, dark)
    # the floating roof ring
    c.fill_rect(x - 14, base - 9, x + 14, base - 8, rgb(222, 216, 204))
    c.line(x - 14, base - 9, x + 14, base - 9, dark)


def draw_palacio_da_liberdade(c, x, base):
    """Palacio da Liberdade: the eclectic state palace — rose-rendered
    facades, mansard corner pavilions, the columned central entrance."""
    rose = rgb(214, 172, 158)
    dark = rgb(176, 134, 120)
    slate = rgb(110, 104, 96)
    c.fill_rect(x - 11, base - 8, x + 11, base, rose)
    c.line(x - 11, base, x + 11, base, dark)
    # mansard end pavilions
    for rx in (x - 11, x + 7):
        c.fill_poly(
            [
                (rx, base - 8),
                (rx + 1, base - 12),
                (rx + 3, base - 12),
                (rx + 4, base - 8),
            ],
            slate,
        )
    # window pairs
    for wx in range(x - 9, x + 10, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
        c.fill_rect(wx, base - 3, wx + 1, base - 1, INK)
    # central columned entrance with pediment
    c.fill_rect(x - 2, base - 4, x + 2, base, rgb(158, 118, 104))
    for cx in (x - 1, x + 1):
        c.line(cx, base - 4, cx, base, rose)
    c.fill_rect(x, base - 2, x, base, INK)
    c.fill_poly(
        [(x - 3, base - 8), (x, base - 11), (x + 3, base - 8)],
        rose,
    )
    c.line(x - 3, base - 8, x, base - 11, dark)
    c.line(x, base - 11, x + 3, base - 8, dark)


def draw_bh_cathedral(c, x, base):
    """Catedral Metropolitana de Belo Horizonte: the modern cathedral —
    a crown of tall narrow arches ringing the circular nave, tapering
    slightly as they rise."""
    concrete = rgb(210, 200, 186)
    dark = rgb(170, 160, 146)
    # ring of tall narrow pointed arches
    for ax in range(x - 8, x + 9, 2):
        peak = base - 13 + abs(ax - x) // 2
        c.line(ax, base, ax, peak + 1, concrete)
        c.line(ax + 1, base, ax + 1, peak + 2, concrete)
    # dark voids between the arch ribs
    for ax in range(x - 7, x + 8, 2):
        c.fill_rect(ax, base - 6, ax, base - 2, INK)
    c.fill_rect(x - 8, base - 1, x + 8, base, dark)
    c.fill_rect(x - 8, base, x + 8, base, concrete)


def draw_museu_arte_pampulha(c, x, base):
    """Museu de Arte da Pampulha: the low modernist art pavilion —
    continuous horizontal ribbon under a thin floating flat roof slab on
    slender pilotis, pure Mies-by-way-of-Niemeyer."""
    white = rgb(232, 228, 218)
    dark = rgb(190, 186, 176)
    glass = rgb(120, 150, 170)
    # floating roof slab
    c.fill_rect(x - 11, base - 7, x + 11, base - 6, white)
    c.line(x - 11, base - 7, x + 11, base - 7, dark)
    # glass ribbon wall behind it
    c.fill_rect(x - 9, base - 6, x + 9, base - 2, glass)
    for mx in range(x - 8, x + 10, 3):
        c.line(mx, base - 6, mx, base - 2, dark)
    # recessed ground line on slender pilotis
    c.fill_rect(x - 9, base - 1, x + 9, base, INK)
    for px in range(x - 8, x + 9, 4):
        c.line(px, base - 1, px, base, white)


BESPOKE = {
    "belo-horizonte": [
        ("sao-francisco-de-assis-church", draw_sao_francisco_pampulha, 20),
        ("estadio-mineirao", draw_estadio_mineirao, 56),
        ("palacio-da-liberdade", draw_palacio_da_liberdade, 94),
        ("catedral-metropolitana-de-belo-horizonte", draw_bh_cathedral, 130),
        ("museu-de-arte-da-pampulha", draw_museu_arte_pampulha, 162),
    ]
}
