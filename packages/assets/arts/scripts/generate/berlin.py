"""Bespoke landmark portraits for Berlin — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb


CITY_ID = "berlin"


def draw_brandenburg_gate(c, x, base):
    """Brandenburg Gate: the neoclassical sandstone propylon — six Doric
    columns between massive end pavilions, deep entablature, and the
    Quadriga chariot silhouetted on top."""
    stone = rgb(216, 202, 170)
    dark = rgb(176, 162, 132)
    width = 26
    x0 = x - width // 2
    # column screen — six pillars with gaps
    c.fill_rect(x0, base - 10, x0 + width, base, stone)
    for gx in range(x0 + 3, x0 + width - 2, 4):
        c.fill_rect(gx, base - 9, gx + 1, base, rgb(60, 56, 50))
    # end pavilions solid
    c.fill_rect(x0, base - 10, x0 + 2, base, stone)
    c.fill_rect(x0 + width - 2, base - 10, x0 + width, base, stone)
    # entablature — the deep horizontal band
    c.fill_rect(x0 - 1, base - 13, x0 + width + 1, base - 10, stone)
    c.line(x0 - 1, base - 11, x0 + width + 1, base - 11, dark)
    c.line(x0 - 1, base - 13, x0 + width + 1, base - 13, dark)
    # quadriga — chariot with four horses lumped into a forward-straining
    # silhouette on the center of the parapet
    c.fill_rect(x - 2, base - 15, x + 2, base - 14, rgb(96, 118, 88))
    c.line(x + 2, base - 15, x + 4, base - 16, rgb(96, 118, 88))
    c.set(x - 2, base - 16, rgb(96, 118, 88))
    c.set(x + 4, base - 15, rgb(96, 118, 88))

def draw_reichstag(c, x, base):
    """Reichstag: the heavy stone parliament block — rusticated facade,
    corner towers, DEM DEUTSCHEN VOLKE frieze band, crowned by Foster's
    glass dome with its mirrored cone."""
    stone = rgb(198, 184, 158)
    dark = rgb(158, 144, 120)
    glass = rgb(158, 190, 208)
    width = 30
    x0 = x - width // 2
    # main block
    c.fill_rect(x0, base - 9, x0 + width, base, stone)
    for wx in range(x0 + 3, x0 + width - 2, 4):
        c.line(wx, base - 7, wx, base - 3, dark)
    # corner towers
    for tx in (x0, x0 + width - 4):
        c.fill_rect(tx, base - 12, tx + 4, base, stone)
        c.fill_rect(tx, base - 13, tx + 4, base - 12, dark)
    # central portico + frieze band
    c.fill_rect(x - 5, base - 11, x + 5, base, stone)
    c.fill_poly([(x - 5, base - 11), (x, base - 14), (x + 5, base - 11)], dark)
    # the glass dome — the luminous modern cupola
    c.fill_ellipse(x, base - 13, 5, 3, glass)
    c.line(x, base - 16, x, base - 18, rgb(200, 214, 222))

def draw_berlin_tv_tower(c, x, base):
    """Berliner Fernsehturm: the tallest needle in Germany — slim concrete
    shaft, the great mirror sphere two-thirds up, red-white antenna
    continuing skyward."""
    concrete = rgb(196, 194, 188)
    dark = rgb(156, 154, 148)
    sphere = rgb(170, 196, 210)
    height = 46
    top = base - height
    # flared base
    c.fill_poly([(x - 3, base), (x - 1, base - 6), (x + 1, base - 6), (x + 3, base)], concrete)
    # slim shaft
    c.fill_rect(x - 1, base - 22, x + 1, base - 6, concrete)
    c.line(x - 1, base - 22, x - 1, base - 6, dark)
    # the sphere — the mirrored ball, with its equator band
    c.fill_circle(x, base - 26, 4, sphere)
    c.line(x - 3, base - 26, x + 3, base - 26, dark)
    c.line(x - 2, base - 28, x + 2, base - 28, rgb(210, 224, 232))
    # antenna mast continuing to the tip, red-white painted
    y = base - 30
    red = True
    while y > top:
        col = rgb(200, 70, 60) if red else rgb(236, 236, 232)
        c.line(x, y, x, y - 1, col)
        red = not red
        y -= 2
    c.set(x, top - 1, INK)

def draw_berliner_dom(c, x, base):
    """Berliner Dom: the protestant cathedral — massive verdigris central
    dome with its lantern, flanking corner cupolas, ornate baroque facade
    with the columned portico."""
    stone = rgb(208, 196, 172)
    dark = rgb(168, 156, 134)
    copper = rgb(96, 148, 128)
    cdark = rgb(70, 118, 100)
    # facade block
    c.fill_rect(x - 10, base - 10, x + 10, base, stone)
    # arched windows
    for wx in (x - 6, x, x + 6):
        c.line(wx, base - 3, wx - 1, base - 7, INK)
        c.line(wx, base - 3, wx + 1, base - 7, INK)
    # corner cupolas
    for tx in (x - 9, x + 6):
        c.fill_rect(tx, base - 13, tx + 3, base - 10, stone)
        c.fill_ellipse(tx + 1, base - 13, 2, 2, copper)
    # the great central dome on its drum
    c.fill_rect(x - 4, base - 14, x + 4, base - 10, stone)
    c.fill_ellipse(x, base - 14, 5, 5, copper)
    c.line(x - 3, base - 16, x + 3, base - 16, cdark)
    # lantern + cross
    c.fill_rect(x - 1, base - 21, x + 1, base - 19, stone)
    c.line(x, base - 21, x, base - 24, GOLD)
    c.line(x - 1, base - 23, x + 1, base - 23, GOLD)

def draw_kaiser_wilhelm_church(c, x, base):
    """Kaiser Wilhelm Memorial Church: the broken crown — the bombed spire
    stump with its jagged silhouette, beside the modern blue-glass
    honeycomb tower of the new church."""
    stone = rgb(172, 158, 136)
    dark = rgb(134, 122, 102)
    blue = rgb(90, 132, 176)
    bd = rgb(64, 102, 144)
    # ruined spire stump — hollow jagged top
    tx = x - 6
    c.fill_rect(tx - 3, base - 18, tx + 3, base, stone)
    # jagged broken crownline
    c.set(tx - 3, base - 19, stone)
    c.set(tx - 1, base - 19, stone)
    c.set(tx + 2, base - 19, stone)
    c.set(tx - 2, base - 20, stone)
    c.set(tx + 1, base - 20, stone)
    # empty window sockets
    c.fill_rect(tx - 1, base - 12, tx + 1, base - 8, rgb(48, 44, 40))
    c.line(tx - 3, base - 18, tx + 3, base - 18, dark)
    c.line(tx - 2, base - 4, tx + 2, base - 4, dark)
    # modern hexagonal tower beside — blue honeycomb concrete glass
    nx = x + 7
    c.fill_rect(nx - 3, base - 22, nx + 3, base, blue)
    # honeycomb grid
    for wy in range(base - 2, base - 21, -3):
        c.line(nx - 3, wy, nx + 3, wy, bd)
    for wx in (nx - 1, nx + 1):
        c.line(wx, base, wx, base - 22, bd)
    c.line(nx - 3, base - 22, nx + 3, base - 22, bd)
    c.line(nx, base - 22, nx, base - 25, INK)

LANDMARKS = [
    ("brandenburg-gate", draw_brandenburg_gate, 20),
    ("reichstag", draw_reichstag, 56),
    ("berlin-television-tower", draw_berlin_tv_tower, 94),
    ("berliner-dom", draw_berliner_dom, 130),
    ("kaiser-wilhelm-memorial-church", draw_kaiser_wilhelm_church, 162),
]
