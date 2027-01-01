"""Bespoke landmark portraits for Brasilia — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import INK, rgb


def draw_cathedral_of_brasilia(c, x, base):
    """Cathedral of Brasilia: Niemeyer's crown of thorns — sixteen curved
    concrete ribs sweeping up and inward to the ring crown, the glass
    nave sunk behind them."""
    concrete = rgb(232, 228, 220)
    glass = rgb(140, 170, 196)
    # ribs: pairs of curved lines converging to the crown ring, drawn as
    # stepped arcs on both sides of the axis
    for i in range(4):
        spread = 8 - i * 2
        for sign in (-1, 1):
            bx = x + sign * (spread + 1)
            # stepped curve inward as it rises
            pts = []
            for dy in range(13):
                pinch = (dy * spread) // 13
                pts.append((bx - sign * pinch, base - dy))
            for px, py in pts:
                c.set(px, py, concrete)
    # crown ring where the ribs meet
    c.fill_rect(x - 1, base - 13, x + 1, base - 12, concrete)
    # blue glass glimpsed between the ribs
    c.fill_rect(x - 3, base - 4, x + 3, base - 1, glass)
    c.fill_rect(x - 5, base - 3, x - 4, base - 1, glass)
    c.fill_rect(x + 4, base - 3, x + 5, base - 1, glass)
    # sunken baptistry hint at the flank: the small white dome
    c.fill_circle(x + 9, base - 1, 2, concrete)


def draw_national_congress(c, x, base):
    """National Congress of Brazil: the most famous silhouette of
    modernism — the flat horizontal platform, the dome of the Senate and
    the inverted bowl of the Chamber, the twin slab towers between."""
    white = rgb(234, 230, 220)
    dark = rgb(192, 188, 178)
    # the long flat platform
    c.fill_rect(x - 15, base - 3, x + 15, base, white)
    c.line(x - 15, base - 3, x + 15, base - 3, dark)
    # the twin towers — two slim slabs with a narrow gap
    c.fill_rect(x - 3, base - 18, x - 1, base - 3, white)
    c.fill_rect(x + 1, base - 18, x + 3, base - 3, white)
    for fy in range(base - 16, base - 4, 3):
        c.line(x - 3, fy, x - 1, fy, dark)
        c.line(x + 1, fy, x + 3, fy, dark)
    c.line(x - 3, base - 18, x - 1, base - 18, dark)
    c.line(x + 1, base - 18, x + 3, base - 18, dark)
    # the Senate dome on the left — a smooth hemisphere
    c.fill_circle(x - 10, base - 5, 4, white)
    c.fill_rect(x - 14, base - 5, x - 6, base - 3, white)
    # the Chamber bowl on the right — an inverted hemisphere, wider rim
    c.fill_poly(
        [
            (x + 5, base - 7),
            (x + 15, base - 7),
            (x + 13, base - 3),
            (x + 7, base - 3),
        ],
        white,
    )
    c.line(x + 5, base - 7, x + 15, base - 7, dark)


def draw_palacio_da_alvorada(c, x, base):
    """Palacio da Alvorada: the presidential residence — Niemeyer's
    iconic screen of hammock-arched columns in front of a low glass box,
    the most elegant colonnade in modern architecture."""
    white = rgb(238, 234, 226)
    glass = rgb(130, 160, 184)
    dark = rgb(196, 192, 182)
    # low glass box behind
    c.fill_rect(x - 12, base - 5, x + 12, base, glass)
    # the signature columns: inverted-hammock arches repeated
    for cx in range(x - 12, x + 13, 3):
        # stem
        c.line(cx, base - 4, cx, base, white)
        # the hammock flare at the top: two diagonals up-and-out
        c.set(cx - 1, base - 5, white)
        c.set(cx + 1, base - 5, white)
        c.set(cx - 1, base - 6, white)
        c.set(cx + 1, base - 6, white)
    # thin continuous roof slab the arches carry
    c.fill_rect(x - 13, base - 8, x + 13, base - 7, white)
    c.line(x - 13, base - 8, x + 13, base - 8, dark)


def draw_brasilia_tv_tower(c, x, base):
    """Brasilia TV Tower: the lattice steel needle — tapering truss mast
    with the round observation deck partway up."""
    steel = rgb(150, 148, 140)
    dark = rgb(112, 110, 102)
    # lattice mast tapering to the antenna
    for dy in range(22):
        spread = max(3 - dy // 8, 0)
        y = base - dy
        c.set(x - spread, y, steel)
        c.set(x + spread, y, steel)
        if dy % 3 == 0:
            c.line(x - spread, y, x + spread, y, steel)
        if dy % 3 == 1:
            c.line(x - spread, y, x + spread, y - 1, dark)
    # observation deck disc a third of the way up
    c.fill_rect(x - 5, base - 9, x + 5, base - 7, rgb(180, 178, 170))
    c.line(x - 5, base - 9, x + 5, base - 9, dark)
    c.fill_rect(x - 4, base - 8, x + 4, base - 8, INK)
    # antenna tip
    c.line(x, base - 22, x, base - 26, dark)


def draw_mane_garrincha(c, x, base):
    """Estadio Nacional Mane Garrincha: the vast circular ring — hundreds
    of slender perimeter columns carrying the flat circular roof disc,
    the densest colonnade in world stadium architecture."""
    concrete = rgb(190, 184, 172)
    dark = rgb(148, 142, 130)
    # dense column ring — the signature
    for fx in range(x - 16, x + 17, 2):
        c.line(fx, base - 8, fx, base, concrete)
    c.fill_rect(x - 16, base - 1, x + 16, base, dark)
    # the flat circular roof slab floating on the columns
    c.fill_rect(x - 17, base - 10, x + 17, base - 8, rgb(224, 218, 206))
    c.line(x - 17, base - 10, x + 17, base - 10, dark)
    # upper rim lip
    c.fill_rect(x - 15, base - 11, x + 15, base - 10, rgb(224, 218, 206))


BESPOKE = {
    "brasilia": [
        ("cathedral-of-brasilia", draw_cathedral_of_brasilia, 20),
        ("national-congress-of-brazil", draw_national_congress, 56),
        ("palacio-da-alvorada", draw_palacio_da_alvorada, 94),
        ("brasilia-tv-tower", draw_brasilia_tv_tower, 130),
        ("estadio-nacional-mane-garrincha", draw_mane_garrincha, 162),
    ]
}
