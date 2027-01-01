"""Bespoke landmark portraits for Dallas — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, rgb, shade


CITY_ID = "dallas"


def draw_reunion_tower(c, x, base):
    """Reunion Tower, Dallas: the slender concrete stem crowned by the great
    geodesic ball — 'the Ball' — its lattice of light nodes reading as a
    dotted sphere wider than the shaft."""
    concrete = rgb(196, 188, 172)
    dark = rgb(150, 142, 128)
    ball = rgb(224, 216, 196)
    ball_dk = rgb(176, 166, 146)
    height = 34
    top = base - height
    # flared four-leg base — the shaft sits on splayed feet
    for i in range(5):
        y = base - i
        spread = 5 - i
        c.set(x - spread, y, concrete)
        c.set(x + spread, y, concrete)
    c.line(x - 4, base, x - 1, base - 5, dark)
    c.line(x + 4, base, x + 1, base - 5, dark)
    # solid stem — three pixels wide with rib shading
    c.fill_rect(x - 1, top + 8, x + 1, base - 4, concrete)
    c.line(x + 1, top + 8, x + 1, base - 4, dark)
    # the Ball — geodesic sphere, wider than everything below
    br = 6  # radius
    cy = top + 7  # sphere bottom meets the stem
    for dy in range(1, 2 * br):
        span2 = br * br - (dy - br) * (dy - br)
        if span2 <= 0:
            continue
        span = int(span2**0.5)
        y = cy - dy
        c.line(x - span, y, x + span, y, ball)
        if span > 1:
            c.line(x + span - 1, y, x + span, y, ball_dk)
    # geodesic lattice — dotted light nodes in offset rows
    for dy in range(2, 2 * br - 1, 2):
        span2 = br * br - (dy - br) * (dy - br)
        if span2 <= 0:
            continue
        span = int(span2**0.5) - 1
        y = cy - dy
        for lx in range(x - span, x + span + 1, 3):
            c.set(lx + (dy % 2), y, ball_dk)
    # equator ring accent
    c.line(x - br + 1, cy - br, x + br - 1, cy - br, ball_dk)
    # beacon mast
    c.line(x, cy - 2 * br, x, cy - 2 * br - 2, INK)
    c.set(x, cy - 2 * br - 3, rgb(226, 96, 96))


def draw_dallas_museum_of_art(c, x, base):
    """Dallas Museum of Art: low Indiana-limestone gallery blocks organized
    around the great barrel-vaulted ceremonial entrance."""
    stone = rgb(196, 184, 154)
    dark = shade(stone, 0.55)
    # asymmetric rectilinear gallery blocks
    c.fill_rect(x - 14, base - 7, x - 5, base, stone)
    c.fill_rect(x + 5, base - 8, x + 14, base, stone)
    c.fill_rect(x - 5, base - 6, x + 5, base, stone)
    # central barrel vault: stepped semicircular crown over a dark arch
    for y, hw in ((base - 12, 3), (base - 11, 5), (base - 10, 6), (base - 9, 7), (base - 8, 7)):
        c.line(x - hw, y, x + hw, y, stone)
    c.fill_poly([(x - 4, base), (x - 3, base - 8), (x + 3, base - 8), (x + 4, base)], INK)
    # sparse slit windows and limestone shadow lines
    for wx in (x - 11, x - 8, x + 8, x + 11):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)
    c.line(x - 14, base - 7, x - 5, base - 7, dark)
    c.line(x + 5, base - 8, x + 14, base - 8, dark)
    c.line(x - 14, base, x + 14, base, dark)


def draw_bank_of_america_plaza_tower_dallas(c, x, base):
    """Bank of America Plaza: faceted blue-glass 72-story tower outlined in
    the green argon lighting that earned it the nickname 'The Pickle'."""
    glass = rgb(78, 139, 173)
    glass_dark = rgb(42, 91, 127)
    band = rgb(139, 150, 151)
    green = rgb(80, 220, 130)
    height = 39
    top = base - height
    # faceted shaft with shallow upper setbacks
    c.fill_poly([(x - 6, base), (x - 5, top + 8), (x - 4, top), (x + 4, top),
                 (x + 5, top + 8), (x + 6, base)], glass)
    c.fill_poly([(x + 2, top), (x + 4, top), (x + 5, top + 8), (x + 6, base),
                 (x + 3, base)], glass_dark)
    # grey marble slab bands
    for yy in range(top + 5, base - 1, 6):
        c.line(x - 5, yy, x + 5, yy, band)
    # green edge lighting tracing the outer silhouette and facet corners
    c.line(x - 6, base, x - 4, top, green)
    c.line(x + 6, base, x + 4, top, green)
    c.line(x - 4, top, x + 4, top, green)
    c.line(x - 2, base, x - 2, top + 2, green)
    c.line(x + 2, base, x + 2, top + 2, green)
    c.line(x - 6, base, x + 6, base, green)


def draw_margaret_hunt_hill_bridge(c, x, base):
    """Margaret Hunt Hill Bridge: Calatrava's white parabolic arch with a
    radial fan of cables over the Trinity River deck."""
    white = rgb(224, 226, 218)
    cable = rgb(172, 181, 184)
    deck = rgb(104, 116, 124)
    half = 16
    c.line(x - half, base - 4, x + half, base - 4, deck)
    c.line(x - half, base, x + half, base, rgb(42, 106, 151))
    # central parabolic arch, drawn continuously from sampled points
    pts = []
    for px in range(x - 8, x + 9):
        t = (px - x) / 8
        yy = base - 5 - int(24 * max(0, 1 - t * t))
        pts.append((px, yy))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        c.line(x0, y0, x1, y1, white)
    # fan cables from the arch crown and shoulders to the deck
    for anchor in range(x - 14, x + 15, 4):
        crown_x = x + (anchor - x) // 5
        crown_y = base - 27 + abs(anchor - x) // 2
        c.line(crown_x, crown_y, anchor, base - 4, cable)
    # small piers under the deck
    for px in (x - 10, x, x + 10):
        c.line(px, base - 4, px, base, deck)


def draw_dallas_cathedral(c, x, base):
    """Cathedral Santuario de Guadalupe: red-brick Victorian Gothic nave with
    Nicholas Clayton's single soaring 224-foot spire and carillon tower."""
    brick = rgb(154, 65, 48)
    trim = rgb(205, 176, 132)
    dark = shade(brick, 0.52)
    # broad gabled nave
    c.fill_rect(x - 10, base - 11, x + 8, base, brick)
    c.fill_poly([(x - 10, base - 11), (x - 1, base - 17), (x + 8, base - 11)], brick)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    # pointed Gothic windows with pale sandstone trim
    for wx in (x - 7, x - 4, x + 4, x + 7):
        c.fill_rect(wx - 1, base - 8, wx, base - 4, INK)
        c.set(wx, base - 9, trim)
    # asymmetric massive tower and needle-like spire
    tx = x + 9
    c.fill_rect(tx - 3, base - 24, tx + 3, base, brick)
    c.fill_rect(tx - 2, base - 22, tx + 2, base - 17, INK)
    c.fill_poly([(tx - 4, base - 24), (tx, base - 38), (tx + 4, base - 24)], trim)
    c.line(tx, base - 38, tx, base - 41, trim)
    c.set(tx, base - 42, trim)
    c.line(x - 10, base, x + 12, base, dark)

LANDMARKS = [
    ("reunion-tower", draw_reunion_tower, 20),
    ("dallas-museum-of-art", draw_dallas_museum_of_art, 56),
    ("bank-of-america-plaza-tower-dallas", draw_bank_of_america_plaza_tower_dallas, 94),
    ("margaret-hunt-hill-bridge", draw_margaret_hunt_hill_bridge, 128),
    ("dallas-cathedral", draw_dallas_cathedral, 162),
]
