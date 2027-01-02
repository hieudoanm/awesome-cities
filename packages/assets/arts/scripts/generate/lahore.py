"""Bespoke landmark portraits for Lahore — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "lahore"


def draw_badshahi_mosque(c, x, base):
    """Badshahi Mosque: the emperor's mosque — vast red sandstone mass,
    three white marble domes, four towering corner minarets, the grand
    courtyard — the mughal empire's final architectural thunder."""
    red = rgb(186, 92, 60)
    dark = rgb(148, 70, 44)
    marble = rgb(240, 238, 232)
    width = 22
    x0 = x - width // 2
    # the red sandstone prayer hall mass
    c.fill_rect(x0, base - 7, x0 + width, base, red)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    # carved white inlay bands — the mosque's marble filigree lines
    c.line(x0, base - 4, x0 + width, base - 4, marble)
    # three white marble domes — the great trio
    for dx in (x - 5, x, x + 5):
        c.fill_rect(dx - 1, base - 8, dx + 1, base - 7, red)
        c.fill_ellipse(dx, base - 8, 2, 2, marble)
        c.line(dx, base - 10, dx, base - 12, GOLD)
    # the great central dome larger
    c.fill_ellipse(x, base - 9, 2, 2, marble)
    # arched entries
    for ax in range(x0 + 2, x0 + width - 1, 5):
        c.fill_rect(ax, base - 3, ax, base - 1, INK)
    # four towering corner minarets — the red sandstone giants
    for tx in (x0 - 2, x0 + width + 1):
        c.fill_rect(tx, base - 15, tx + 1, base, red)
        c.fill_rect(tx - 1, base - 11, tx + 2, base - 10, marble)
        c.fill_rect(tx - 1, base - 7, tx + 2, base - 6, marble)
        c.fill_poly([(tx - 1, base - 15), (tx, base - 17), (tx + 2, base - 15)], marble)
        c.line(tx, base - 17, tx, base - 19, GOLD)


def draw_lahore_fort(c, x, base):
    """Lahore Fort — Shahi Qila: the mughal citadel — massive red walls,
    the pictured wall's tile mosaic hint, alamgiri gate drums, the
    fort akbar rebuilt brick by brick."""
    red = rgb(180, 94, 64)
    dark = rgb(142, 70, 46)
    tile = rgb(104, 148, 148)
    width = 16
    x0 = x - width // 2
    # massive curtain walls
    c.fill_rect(x0, base - 6, x0 + width, base, red)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # crenellation
    for cx in range(x0 + 1, x0 + width, 2):
        c.set(cx, base - 7, red)
    # pictured wall hint — tile mosaic band
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, tile)
    # alamgiri gate drums — the great twin bastions
    for tx in (x0 - 1, x0 + width - 2):
        c.fill_rect(tx, base - 9, tx + 2, base, red)
        c.line(tx, base - 9, tx, base, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 10, red)
    # deep gate arch
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_minar_e_pakistan(c, x, base):
    """Minar-e-Pakistan: the resolution tower — the great tapering
    concrete petal-shaft rising from its star-shaped base, blooming
    into the viewing balconies — where the lahore resolution was passed."""
    concrete = rgb(210, 204, 194)
    dark = rgb(170, 164, 154)
    tile = rgb(104, 148, 148)
    # star base platform
    c.fill_rect(x - 5, base - 1, x + 5, base, concrete)
    # tapering petal shaft — flaring then waisting then blooming
    c.fill_poly([(x - 3, base - 1), (x - 1, base - 6), (x + 1, base - 6), (x + 3, base - 1)], concrete)
    c.fill_poly([(x - 1, base - 6), (x - 1, base - 14), (x + 1, base - 14), (x + 1, base - 6)], concrete)
    c.line(x - 3, base - 1, x - 1, base - 6, dark)
    c.line(x + 3, base - 1, x + 1, base - 6, dark)
    # inlaid tile banding — the calligraphy rings
    c.line(x - 1, base - 4, x + 1, base - 4, tile)
    c.line(x - 1, base - 9, x + 1, base - 9, tile)
    # the blooming crown — widening viewing balconies
    c.fill_rect(x - 2, base - 15, x + 2, base - 14, concrete)
    c.fill_rect(x - 3, base - 17, x + 3, base - 15, concrete)
    c.line(x - 3, base - 17, x + 3, base - 17, dark)
    # dome finial
    c.fill_ellipse(x, base - 17, 1, 1, concrete)
    c.line(x, base - 18, x, base - 20, GOLD)


def draw_lahore_museum(c, x, base):
    """Lahore Museum: Bhai Ram Singh's indo-saracenic red-brick frontispiece —
    the tall stupa-like central dome, corner chatris, deep arched veranda."""
    brick = rgb(174, 82, 52)
    dark = rgb(132, 58, 38)
    cream = rgb(232, 216, 184)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, brick)
    c.line(x0, base - 2, x0 + width, base - 2, dark)
    # deep arched veranda rhythm
    for ax in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(ax, base - 3, ax + 1, base, INK)
        c.set(ax, base - 4, INK)
    # central raised frontispiece and the stupa-like dome
    c.fill_rect(x - 3, base - 8, x + 3, base - 5, brick)
    c.fill_ellipse(x, base - 8, 3, 2, cream)
    c.line(x, base - 10, x, base - 13, cream)
    c.set(x, base - 14, GOLD)
    # small corner chatris — the pavilion caps
    for dx in (x0 + 1, x0 + width - 2):
        c.fill_rect(dx, base - 7, dx + 1, base - 5, brick)
        c.fill_ellipse(dx, base - 7, 1, 1, cream)
        c.set(dx, base - 9, GOLD)


def draw_gaddafi_stadium(c, x, base):
    """Gaddafi Stadium: Nayyar Ali Dada’s red-brick cricket colosseum — repeated arches beneath the sweeping white roof"""
    concrete = rgb(176, 88, 58)
    seat = rgb(64, 108, 76)
    shell = rgb(232, 230, 220)
    accent = rgb(168, 48, 38)
    dark = rgb(118, 122, 126)
    width = 29
    x0 = x - width // 2
    # stepped concrete bowl and colored seat tiers
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, concrete)
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 5, seat)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 4, x0 + width - 4, base - 4, dark)
    # arched brick facade beneath a slim sweeping roof
    for ax in range(x0 + 4, x0 + width - 3, 5):
        c.fill_rect(ax, base - 3, ax + 1, base, INK)
        c.set(ax, base - 4, INK)
    c.fill_poly([(x0 + 2, base - 7), (x, base - 11), (x0 + width - 2, base - 7), (x0 + width - 3, base - 6), (x0 + 3, base - 6)], shell)
    c.line(x0 + 2, base - 7, x, base - 11, dark)
    # identity stripe in the stadium livery
    c.line(x0 + 2, base - 6, x0 + width - 2, base - 6, accent)


LANDMARKS = [
    ("badshahi-mosque", draw_badshahi_mosque, 20),
    ("lahore-fort", draw_lahore_fort, 56),
    ("minar-e-pakistan", draw_minar_e_pakistan, 94),
    ("lahore-museum", draw_lahore_museum, 130),
    ("gaddafi-stadium", draw_gaddafi_stadium, 162),
]
