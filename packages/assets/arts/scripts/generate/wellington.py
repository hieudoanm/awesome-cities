"""Bespoke landmark portraits for Wellington — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "wellington"


def draw_beehive(c, x, base):
    """The Beehive: the circular tiered executive wing — stacked concentric
    rings stepping up like its namesake, copper-brown cladding."""
    clad = rgb(168, 148, 120)
    dark = rgb(130, 112, 88)
    # stacked circular tiers — widest at the base, stepping inward
    c.fill_rect(x - 10, base - 3, x + 10, base, clad)
    c.fill_rect(x - 9, base - 6, x + 9, base - 3, clad)
    c.fill_rect(x - 8, base - 9, x + 8, base - 6, clad)
    c.fill_rect(x - 6, base - 12, x + 6, base - 9, clad)
    c.fill_rect(x - 4, base - 14, x + 4, base - 12, clad)
    # the horizontal banding — window strips per floor
    for band, bw in ((base - 2, 10), (base - 5, 9), (base - 8, 8), (base - 11, 6)):
        for wx in range(x - bw + 1, x + bw, 3):
            c.set(wx, band, rgb(70, 78, 88))
    c.line(x - 4, base - 14, x + 4, base - 14, dark)


def draw_te_papa(c, x, base):
    """Te Papa Tongarewa: the national museum — layered modernist plates,
    sweeping angled walls and projecting blade-like fins over the
    waterfront."""
    cream = rgb(220, 214, 200)
    dark = rgb(180, 174, 160)
    # layered horizontal plates
    c.fill_rect(x - 13, base - 4, x + 13, base, cream)
    c.fill_rect(x - 10, base - 7, x + 12, base - 4, cream)
    c.fill_rect(x - 6, base - 10, x + 9, base - 7, cream)
    # plate shadow gaps
    c.line(x - 13, base - 4, x + 13, base - 4, dark)
    c.line(x - 10, base - 7, x + 12, base - 7, dark)
    # angled blade fins projecting upward
    c.line(x - 3, base - 10, x - 5, base - 15, dark)
    c.line(x + 2, base - 10, x + 4, base - 14, dark)
    c.line(x + 6, base - 10, x + 8, base - 13, dark)


def draw_cake_tin(c, x, base):
    """Wellington Regional Stadium — the Cake Tin: the perfect circular
    silver drum, continuous ring of the bowl with its curved roof lip."""
    silver = rgb(196, 200, 206)
    dark = rgb(156, 160, 166)
    width = 28
    x0 = x - width // 2
    # the round drum — solid continuous ring
    c.fill_ellipse(x, base - 4, width // 2, 5, silver)
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, silver)
    # horizontal cladding bands
    c.line(x0 + 1, base - 2, x0 + width - 1, base - 2, dark)
    c.line(x0 + 1, base - 4, x0 + width - 1, base - 4, dark)
    # curved roof lip overhanging
    c.fill_ellipse(x, base - 8, width // 2 - 2, 2, silver)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)
    # the dark opening of the bowl
    c.fill_ellipse(x, base - 7, width // 2 - 5, 1, rgb(70, 76, 86))


def draw_sacred_heart_wellington(c, x, base):
    """Sacred Heart Cathedral, Wellington: the brick basilica — columned
    portico front and the tall campanile-like tower with pyramidal cap."""
    brick = rgb(170, 110, 82)
    dark = rgb(134, 82, 58)
    slate = rgb(98, 102, 110)
    # basilica body with portico
    c.fill_rect(x - 9, base - 8, x + 5, base, brick)
    for cx in range(x - 8, x + 5, 2):
        c.line(cx, base - 6, cx, base - 1, dark)
    c.fill_poly([(x - 9, base - 8), (x - 2, base - 12), (x + 5, base - 8)], slate)
    # tower
    tx = x + 8
    c.fill_rect(tx - 2, base - 15, tx + 2, base, brick)
    c.line(tx - 2, base - 15, tx - 2, base, dark)
    c.line(tx + 2, base - 15, tx + 2, base, dark)
    c.fill_rect(tx - 1, base - 13, tx + 1, base - 10, INK)
    c.fill_poly([(tx - 3, base - 15), (tx, base - 20), (tx + 3, base - 15)], slate)
    c.set(tx, base - 21, GOLD)


def draw_st_pauls_wellington(c, x, base):
    """Wellington Cathedral of St Paul: the modernist concrete cathedral —
    massive folded-plate roof planes, sheer flat walls, small flèche."""
    concrete = rgb(198, 192, 182)
    dark = rgb(158, 152, 142)
    slate = rgb(100, 104, 112)
    # massive gabled bulk — the folded roof dominates
    c.fill_rect(x - 11, base - 7, x + 11, base, concrete)
    c.fill_poly([(x - 11, base - 7), (x, base - 15), (x + 11, base - 7)], slate)
    c.line(x - 11, base - 7, x, base - 15, dark)
    c.line(x, base - 15, x + 11, base - 7, dark)
    # folded-plate rhythm — vertical fins across the facade
    for fx in range(x - 9, x + 11, 4):
        c.line(fx, base - 1, fx, base - 5, dark)
    # small flèche at the crossing
    c.fill_poly([(x - 1, base - 15), (x, base - 21), (x + 1, base - 15)], slate)
    c.line(x, base - 21, x, base - 23, GOLD)
    # entrance slit
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


LANDMARKS = [
    ("beehive", draw_beehive, 20),
    ("museum-of-new-zealand-te-papa-tongarewa", draw_te_papa, 56),
    ("wellington-regional-stadium", draw_cake_tin, 94),
    ("sacred-heart-cathedral-wellington", draw_sacred_heart_wellington, 130),
    ("wellington-cathedral-of-st-paul", draw_st_pauls_wellington, 162),
]
