"""Bespoke landmark portraits for Dallas — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, rgb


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

LANDMARKS = [
    ("reunion-tower", draw_reunion_tower, 90),
]
