"""Bespoke landmark portraits for Bangkok — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, rgb


CITY_ID = "bangkok"


def draw_grand_palace_bangkok(c, x, base):
    """Grand Palace Bangkok: the Temple of the Emerald Buddha complex —
    gilt chedi spire beside the multi-tiered bot with orange-green tiled
    cascading roofs and golden chofa finials."""
    gold = rgb(220, 176, 70)
    gd = rgb(180, 138, 48)
    tile = rgb(200, 110, 52)
    td = rgb(160, 84, 40)
    white = rgb(234, 228, 214)
    # white perimeter base
    c.fill_rect(x - 13, base - 2, x + 13, base, white)
    # the bot — cascading triple roofs, orange tiles
    c.fill_rect(x - 9, base - 7, x - 1, base - 2, white)
    for wx in range(x - 8, x - 1, 2):
        c.line(wx, base - 6, wx, base - 3, rgb(170, 160, 140))
    cx = x - 5
    c.fill_poly([(cx - 7, base - 7), (cx - 2, base - 11), (cx + 2, base - 11), (cx + 7, base - 7)], tile)
    c.fill_poly([(cx - 5, base - 10), (cx - 1, base - 14), (cx + 1, base - 14), (cx + 5, base - 10)], tile)
    c.fill_poly([(cx - 3, base - 13), (cx, base - 17), (cx + 3, base - 13)], tile)
    # chofa — the sky-tassel finials lifting off every ridge end
    c.line(cx, base - 17, cx, base - 20, gold)
    c.set(cx - 7, base - 8, gold)
    c.set(cx + 7, base - 8, gold)
    # gilt chedi beside — the gleaming bell spire
    gx = x + 8
    c.fill_rect(gx - 3, base - 5, gx + 3, base - 2, gold)
    c.fill_ellipse(gx, base - 5, 3, 3, gold)
    c.fill_poly([(gx - 2, base - 8), (gx, base - 17), (gx + 2, base - 8)], gold)
    c.line(gx, base - 17, gx, base - 20, gd)
    c.set(gx, base - 21, gold)
    c.line(gx - 2, base - 8, gx + 2, base - 8, gd)

def draw_wat_arun(c, x, base):
    """Wat Arun: the Temple of Dawn — the great Khmer-style prang, a
    porcelain-encrusted corncob tower with steep steps, ringed by four
    smaller prangs."""
    porcelain = rgb(214, 200, 172)
    dark = rgb(172, 158, 132)
    accent = rgb(120, 140, 120)
    height = 38
    top = base - height
    # central prang — stepped corncob tapering hard
    widths = [7, 7, 6, 6, 5, 5, 4, 4, 3, 3, 2, 2, 2, 1, 1]
    y = base
    for i, half in enumerate(widths):
        for dy in range(2):
            yy = base - i * 2 - dy
            c.line(x - half, yy, x + half, yy, porcelain)
            c.set(x - half, yy, dark)
            c.set(x + half, yy, dark)
    # porcelain mosaic bands — the floral encrustation
    for i in range(3, 28, 4):
        yy = base - i
        half = widths[min(len(widths) - 1, i // 2)]
        c.line(x - half, yy, x + half, yy, accent)
    # steep stair hint up the front
    c.line(x, base, x, base - 10, dark)
    # the seven-spired crown finial
    c.line(x, base - 28, x, top, dark)
    c.line(x - 1, base - 30, x + 1, base - 30, GOLD)
    # corner prangs — smaller echoes
    for sx in (x - 11, x + 11):
        c.fill_poly([(sx - 3, base), (sx, base - 14), (sx + 3, base)], porcelain)
        c.line(sx, base - 14, sx, base - 17, dark)
        c.line(sx - 3, base - 6, sx + 3, base - 6, accent)

def draw_wat_pho(c, x, base):
    """Wat Pho: the Reclining Buddha temple — the long low bot hall with
    layered red-orange roofs, ringed by the four great striped chedis of
    the kings."""
    tile = rgb(198, 96, 48)
    td = rgb(158, 74, 36)
    gold = rgb(216, 172, 66)
    white = rgb(230, 224, 210)
    green = rgb(96, 140, 96)
    # long hall — the reclining buddha housing, horizontally emphasized
    c.fill_rect(x - 12, base - 6, x + 12, base, white)
    for wx in range(x - 10, x + 11, 3):
        c.line(wx, base - 5, wx, base - 1, rgb(168, 158, 140))
    # layered roof — three overlapping lengths
    c.fill_poly([(x - 13, base - 6), (x - 6, base - 10), (x + 6, base - 10), (x + 13, base - 6)], tile)
    c.fill_poly([(x - 9, base - 9), (x - 3, base - 13), (x + 3, base - 13), (x + 9, base - 9)], tile)
    c.line(x - 3, base - 13, x + 3, base - 13, td)
    c.line(x, base - 13, x, base - 15, gold)
    # the four royal chedis behind — striped colored spires
    for i, cx in enumerate((x - 9, x - 3, x + 3, x + 9)):
        col = [green, white, gold, tile][i]
        c.fill_poly([(cx - 1, base - 10), (cx, base - 18), (cx + 1, base - 10)], col)
        c.line(cx - 1, base - 13, cx + 1, base - 13, td)
        c.line(cx - 1, base - 15, cx + 1, base - 15, td)

def draw_wat_saket(c, x, base):
    """Wat Saket Golden Mount: the white-and-gold chedi crowning the
    artificial hill — the circular golden stupa on the stepped mount,
    wrapped by the spiral stair."""
    white = rgb(234, 230, 220)
    gold = rgb(218, 176, 72)
    gd = rgb(178, 138, 48)
    green = rgb(88, 128, 80)
    stone = rgb(196, 190, 176)
    # the mount — stepped green-clad cone
    c.fill_poly([(x - 12, base), (x - 5, base - 12), (x + 5, base - 12), (x + 12, base)], green)
    c.fill_poly([(x - 8, base), (x - 3, base - 9), (x + 3, base - 9), (x + 8, base)], stone)
    for gy in range(base - 3, base - 11, -3):
        span = 8 - (base - gy)
        c.line(x - span, gy, x + span, gy, rgb(76, 112, 70))
    # white circular base of the chedi
    c.fill_rect(x - 4, base - 15, x + 4, base - 12, white)
    c.line(x - 4, base - 13, x + 4, base - 13, gd)
    # the golden chedi — bell and spire
    c.fill_ellipse(x, base - 15, 3, 3, gold)
    c.fill_poly([(x - 2, base - 18), (x, base - 24), (x + 2, base - 18)], gold)
    c.line(x, base - 24, x, base - 26, gd)
    c.set(x, base - 27, gold)

def draw_rajamangala(c, x, base):
    """Rajamangala National Stadium: the sweeping crescent grandstand —
    two great cantilevered side roofs curving like wings, open endzones."""
    white = rgb(224, 226, 228)
    dark = rgb(180, 184, 190)
    steel = rgb(150, 154, 160)
    # bowl — open at the ends
    c.fill_rect(x - 10, base - 4, x + 10, base, white)
    c.fill_rect(x - 8, base - 5, x + 8, base - 4, rgb(110, 116, 126))
    # wing roofs — shallow arcs over each long side
    c.fill_poly([(x - 13, base - 6), (x - 4, base - 10), (x - 1, base - 8), (x - 4, base - 6)], white)
    c.fill_poly([(x + 13, base - 6), (x + 4, base - 10), (x + 1, base - 8), (x + 4, base - 6)], white)
    c.line(x - 13, base - 6, x - 4, base - 10, dark)
    c.line(x + 13, base - 6, x + 4, base - 10, dark)
    # end pylons
    for px in (x - 15, x + 15):
        c.line(px, base, px, base - 8, steel)
        c.set(px, base - 9, rgb(226, 96, 96))

LANDMARKS = [
    ("grand-palace-bangkok", draw_grand_palace_bangkok, 20),
    ("wat-arun", draw_wat_arun, 56),
    ("wat-pho", draw_wat_pho, 94),
    ("wat-saket-golden-mount", draw_wat_saket, 130),
    ("rajamangala-stadium", draw_rajamangala, 162),
]
