"""Bespoke landmark portraits for Paris — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, rgb, paint_dome, paint_onion


CITY_ID = "paris"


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

LANDMARKS = [
    ("eiffel-tower", draw_eiffel_tower, 22),
    ("arc-de-triomphe", draw_arc_de_triomphe, 58),
    ("sacre-coeur-basilica", draw_sacre_coeur, 95),
    ("notre-dame-de-paris", draw_notre_dame_paris, 130),
    ("grande-arche", draw_grande_arche, 162),
]
