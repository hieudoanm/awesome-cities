"""Bespoke landmark portraits for Saint George S — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, rgb


CITY_ID = "saint-george-s"


def draw_fort_george_gd(c, x, base):
    """Fort George: the promontory fortress over the careenage — ochre ramparts
    with arrowhead bastion corners, commanding the inner harbour."""
    ochre = rgb(206, 168, 108)
    dark = rgb(162, 126, 72)
    width = 24
    x0 = x - width // 2
    # main rampart
    c.fill_rect(x0 + 2, base - 6, x0 + width - 2, base, ochre)
    c.fill_rect(x0 + width - 4, base - 6, x0 + width - 2, base, dark)
    # arrowhead bastions at the corners — angled projections
    for bx, sign in ((x0, -1), (x0 + width - 2, 1)):
        for i in range(4):
            y = base - 2 - i
            c.set(bx + sign * i // 2, y, ochre)
            c.set(bx + sign * (i // 2 + 1), y, ochre)
        c.line(bx, base - 6, bx, base, ochre)
    # crenellation line
    for mx in range(x0 + 3, x0 + width - 3, 4):
        c.line(mx, base - 6, mx, base - 8, ochre)
    # gun slits
    for sx in range(x0 + 4, x0 + width - 4, 5):
        c.set(sx, base - 3, INK)

def draw_cathedral_grenada(c, x, base):
    """Cathedral of the Immaculate Conception: the pink sandstone gothic tower
    rising over the harbour — tall square belfry with pointed crown."""
    pink = rgb(216, 168, 152)
    dark = rgb(172, 128, 112)
    width = 18
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 5, base - 8, x0 + width, base, pink)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    for wx in range(x0 + 7, x0 + width - 2, 4):
        c.line(wx, base - 6, wx, base - 2, INK)
        c.set(wx, base - 7, INK)
    # tall square tower — the harbour landmark
    tx = x0
    height = 18
    top = base - height
    c.fill_rect(tx, top, tx + 5, base, pink)
    c.line(tx + 4, top, tx + 4, base, dark)
    # belfry lancets
    c.fill_rect(tx + 1, top + 2, tx + 3, top + 6, INK)
    c.line(tx + 2, top + 2, tx + 2, top + 6, pink)
    # crenellated crown + corner pinnacles
    for bx in range(tx, tx + 6, 2):
        c.line(bx, top, bx, top - 2, pink)
    for px in (tx, tx + 4):
        c.line(px, top - 2, px, top - 4, dark)

def draw_market_square_gd(c, x, base):
    """St. George's market square: the colorful open market halls — bright
    painted gabled sheds in a row, red yellow green like the spice isle."""
    colors = [rgb(200, 72, 56), rgb(228, 182, 72), rgb(96, 150, 92)]
    dark = rgb(120, 100, 80)
    width = 24
    x0 = x - width // 2
    # row of painted gabled sheds
    for si, col in enumerate(colors):
        sx = x0 + si * 8
        c.fill_rect(sx, base - 5, sx + 6, base, col)
        # gabled roof
        for i in range(3):
            span = 3 - i
            y = base - 6 - i
            c.line(sx + 3 - span, y, sx + 3 + span, y, dark)
        # open front — dark market mouth
        c.fill_rect(sx + 1, base - 3, sx + 5, base, rgb(60, 50, 42))
        # produce color dabs inside
        c.set(sx + 2, base, rgb(240, 190, 60))
        c.set(sx + 4, base, rgb(190, 80, 60))

def draw_national_museum_gd(c, x, base):
    """Grenada National Museum: the old french barracks — long two-storey
    stone-and-timber range, external wooden gallery, shingle roof."""
    stone = rgb(186, 172, 148)
    timber = rgb(140, 104, 66)
    width = 22
    x0 = x - width // 2
    # stone ground floor + timber upper
    c.fill_rect(x0, base - 4, x0 + width, base, stone)
    c.fill_rect(x0, base - 8, x0 + width, base - 4, timber)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, rgb(100, 74, 46))
    # external wooden gallery — posts + rail
    for px in range(x0 + 1, x0 + width, 4):
        c.line(px, base - 7, px, base - 5, rgb(100, 74, 46))
    c.line(x0, base - 5, x0 + width, base - 5, rgb(100, 74, 46))
    # windows rhythm in the timber tier
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 6, INK)
    # stone arches below
    for ax in range(x0 + 2, x0 + width - 2, 5):
        c.fill_rect(ax, base - 3, ax + 2, base, INK)
        c.set(ax + 1, base - 3, stone)
    # shingle roof
    for i in range(3):
        span = width // 2 + 1 - i * 3
        y = base - 9 - i
        c.line(x - span, y, x + span, y, rgb(118, 86, 54))

def draw_sendall_tunnel_gd(c, x, base):
    """Sendall Tunnel: the 19th-century pedestrian tunnel boring through the
    old town ridge — dark arched mouth in the stone retaining face."""
    stone = rgb(176, 164, 144)
    dark = rgb(132, 120, 102)
    width = 18
    x0 = x - width // 2
    # stone retaining face
    c.fill_rect(x0, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # masonry coursing
    for wy in range(base - 6, base, 3):
        c.line(x0, wy, x0 + width, wy, dark)
    # the dark tunnel mouth — central arch
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.line(x - 3, base - 5, x + 3, base - 5, INK)
    # dressed arch ring in lighter stone
    white = rgb(216, 208, 194)
    c.set(x - 3, base - 4, white)
    c.set(x + 3, base - 4, white)
    c.line(x - 3, base - 5, x + 3, base - 6, white)
    # parapet + railing above
    c.line(x0, base - 8, x0 + width, base - 8, dark)
    for rx in range(x0, x0 + width + 1, 3):
        c.set(rx, base - 9, dark)

LANDMARKS = [
    ("fort-george-grenada", draw_fort_george_gd, 20),
    ("cathedral-of-the-immaculate-conception-grenada", draw_cathedral_grenada, 56),
    ("st-george-s-market-square", draw_market_square_gd, 92),
    ("grenada-national-museum", draw_national_museum_gd, 128),
    ("sendall-tunnel", draw_sendall_tunnel_gd, 160),
]
