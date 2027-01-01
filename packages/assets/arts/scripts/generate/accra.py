"""Bespoke landmark portraits for Accra — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, CONCRETE, GLASS_DARK, rgb, shade


CITY_ID = "accra"


def draw_independence_arch(c, x, base):
    """Independence Arch (Black Star Gate): wide triumphal arch of cream
    concrete, the black star seated on the entablature."""
    cream = rgb(238, 228, 204)
    dark = rgb(200, 188, 162)
    width = 20
    x0 = x - width // 2
    # piers
    c.fill_rect(x0, base - 12, x0 + 4, base, cream)
    c.fill_rect(x0 + width - 4, base - 12, x0 + width, base, cream)
    c.line(x0 + 4, base - 12, x0 + 4, base, dark)
    c.line(x0 + width - 1, base - 12, x0 + width - 1, base, dark)
    # entablature spanning the void
    c.fill_rect(x0 - 1, base - 15, x0 + width + 1, base - 12, cream)
    c.line(x0 - 1, base - 12, x0 + width + 1, base - 12, dark)
    # arch curve biting into the opening's top corners
    c.set(x0 + 5, base - 11, cream)
    c.set(x0 + width - 5, base - 11, cream)
    # black star on top — the one unmissable detail
    sy = base - 16
    c.set(x, sy, INK)
    c.line(x, sy - 1, x, sy - 3, INK)
    c.line(x - 2, sy - 1, x + 2, sy - 1, INK)
    c.set(x - 1, sy - 2, INK)
    c.set(x + 1, sy - 2, INK)
    c.set(x - 1, sy, INK)
    c.set(x + 1, sy, INK)

def draw_national_theatre_ghana(c, x, base):
    """National Theatre of Ghana: white sail-like concrete shells rising over
    a dark glass base — reads as a ship or open palms."""
    shell = rgb(240, 240, 232)
    dark = rgb(198, 198, 188)
    width = 24
    x0 = x - width // 2
    # dark recessed base band
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, GLASS_DARK)
    c.fill_rect(x0, base - 2, x0 + width, base, CONCRETE)
    # two sweeping shells curving up and inward
    for i in range(10):
        y = base - 5 - i
        c.line(x0 + 1 + i, y, x0 + 3 + i // 2, y, shell)
        c.line(x0 + width - 1 - i, y, x0 + width - 3 - i // 2, y, shell)
    # shell edge shading
    for i in range(6):
        y = base - 5 - i
        c.set(x0 + 3 + i // 2, y, dark)
        c.set(x0 + width - 3 - i // 2, y, dark)
    # low connecting roof between the shells
    c.fill_rect(x - 4, base - 6, x + 4, base - 5, shell)

def draw_osu_castle(c, x, base):
    """Osu Castle: whitewashed fort — crenellated curtain wall, small corner
    bastion and a squat tower, all white against the sky."""
    white = rgb(242, 242, 236)
    grey = rgb(208, 208, 198)
    width = 26
    x0 = x - width // 2
    # curtain wall
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, grey)
    # battlements
    for bx in range(x0, x0 + width + 1, 3):
        c.line(bx, base - 7, bx, base - 9, white)
    # gun slits
    for sx in range(x0 + 2, x0 + width - 2, 5):
        c.set(sx, base - 4, INK)
    # corner bastion — squat round tower at left
    c.fill_rect(x0 - 3, base - 9, x0 + 1, base, white)
    c.fill_rect(x0 - 4, base - 10, x0 + 2, base - 9, grey)
    # taller watch tower behind right end
    c.fill_rect(x0 + width - 8, base - 13, x0 + width - 4, base - 7, white)
    c.fill_rect(x0 + width - 9, base - 14, x0 + width - 3, base - 13, grey)
    c.set(x0 + width - 6, base - 11, INK)

def draw_jamestown_lighthouse(c, x, base):
    """Jamestown Lighthouse: red-and-white banded cylinder on a small gallery
    platform with the lantern room on top."""
    red = rgb(204, 52, 48)
    white = rgb(244, 242, 234)
    # gallery base structure
    c.fill_rect(x - 4, base - 2, x + 4, base, CONCRETE)
    # banded tower — slightly tapering
    bands = [white, red, white, red, white]
    for i, col in enumerate(bands):
        y1 = base - 3 - i * 3
        y0 = y1 - 2
        half = 2 if i % 2 == 0 else 2
        c.fill_rect(x - half, y0, x + half, y1, col)
        c.line(x + half, y0, x + half, y1, shade(col, 0.78))
    # gallery railing + lantern room
    c.line(x - 3, base - 18, x + 3, base - 18, INK)
    c.fill_rect(x - 1, base - 21, x + 1, base - 19, GLASS_DARK)
    c.line(x - 1, base - 22, x + 1, base - 22, INK)
    c.line(x, base - 23, x, base - 24, INK)

def draw_nkrumah_mausoleum(c, x, base):
    """Kwame Nkrumah Mausoleum: the inverted-V marble clad monument — like a
    swooping tent or a tree of hands — on a stepped plinth."""
    marble = rgb(228, 226, 220)
    dark = rgb(186, 184, 176)
    # stepped plinth
    c.fill_rect(x - 8, base - 2, x + 8, base, dark)
    c.fill_rect(x - 6, base - 3, x + 6, base - 2, marble)
    # the great inverted-V: two sweeping slabs meeting at the apex
    for i in range(11):
        y = base - 4 - i
        spread = 6 - i // 2
        c.line(x - spread, y, x - spread + 1, y, marble)
        c.line(x + spread - 1, y, x + spread, y, marble)
        if i % 3 == 0:
            c.set(x + spread, y, dark)
    # apex star hint
    c.set(x, base - 15, INK)
    # dark opening under the vault
    c.fill_rect(x - 1, base - 5, x + 1, base - 3, INK)

LANDMARKS = [
    ("independence-arch", draw_independence_arch, 22),
    ("national-theatre-of-ghana", draw_national_theatre_ghana, 58),
    ("osu-castle", draw_osu_castle, 92),
    ("jamestown-lighthouse", draw_jamestown_lighthouse, 124),
    ("kwame-nkrumah-mausoleum", draw_nkrumah_mausoleum, 158),
]
