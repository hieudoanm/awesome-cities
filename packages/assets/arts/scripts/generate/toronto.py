"""Bespoke landmark portraits for Toronto — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GLASS_DARK, rgb, paint_dome


CITY_ID = "toronto"


def draw_cn_tower(c, x, base):
    """CN Tower: tapering concrete shaft swelling into the multi-level
    observation pod — the SpaceNeedle-on-steroids profile with mast."""
    concrete = rgb(202, 198, 188)
    dark = rgb(156, 152, 142)
    height = 40
    top = base - height
    # tapering hex shaft — deliberately slim so the pod dominates
    for i in range(height - 9):
        y = base - i
        half = max(0, 2 - i // 14)
        c.line(x - half, y, x + half, y, concrete)
        c.set(x + half, y, dark)
    # main observation pod — wide multi-level bulge, the signature feature
    c.fill_rect(x - 8, top + 5, x + 8, top + 9, concrete)
    c.line(x - 8, top + 9, x + 8, top + 9, dark)
    c.line(x - 8, top + 5, x + 8, top + 5, dark)
    # glass band wrapping the pod
    c.fill_rect(x - 7, top + 6, x + 7, top + 7, GLASS_DARK)
    # skypod — smaller upper bulge
    c.fill_rect(x - 5, top + 1, x + 5, top + 3, concrete)
    c.line(x - 5, top + 3, x + 5, top + 3, dark)
    c.line(x - 4, top + 2, x + 4, top + 2, GLASS_DARK)
    # flared base — the concrete skirt at ground level
    c.fill_rect(x - 3, base - 1, x + 3, base, concrete)
    c.line(x + 3, base - 1, x + 3, base, dark)
    # mast
    c.line(x, top, x, top - 3, INK)

def draw_rogers_centre(c, x, base):
    """Rogers Centre (SkyDome): the great retractable-roof stadium — massive
    white dome shell with the curved roof track lines and dark mouth."""
    white = rgb(226, 228, 230)
    dark = rgb(182, 186, 192)
    width = 32
    x0 = x - width // 2
    # low bowl base
    c.fill_rect(x0 + 2, base - 2, x0 + width - 2, base, white)
    # sweeping dome shell — shallow arcs rising mid-span
    spans = [(3, 14), (5, 12), (7, 9), (8, 5)]
    for yd, half in spans:
        y = base - yd
        c.line(x - half, y, x + half, y, white)
        c.line(x + half - 2, y, x + half, y, dark)
    # retractable roof panel seams — curved track lines
    for dx in (-6, 0, 6):
        c.line(x + dx, base - 3, x + dx // 2, base - 8, dark)
    # hotel windows strip on the shell
    for wx in range(x - 9, x + 9, 4):
        c.set(wx, base - 3, GLASS_DARK)

def draw_casa_loma(c, x, base):
    """Casa Loma: Toronto's castle — crenellated stone mass with the tall
    Norman tower and the shorter Scottish tower, red roofs behind."""
    stone = rgb(188, 168, 140)
    dark = rgb(146, 126, 100)
    roof = rgb(148, 84, 58)
    width = 26
    x0 = x - width // 2
    # main crenellated range
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    for bx in range(x0 + 4, x0 + width - 3, 3):
        c.line(bx, base - 8, bx, base - 10, stone)
    # tall square norman tower at left
    c.fill_rect(x0, base - 18, x0 + 5, base, stone)
    c.line(x0 + 4, base - 18, x0 + 4, base, dark)
    for bx in range(x0, x0 + 6, 2):
        c.line(bx, base - 18, bx, base - 20, stone)
    # slit windows up the tower
    for wy in range(base - 15, base - 2, 4):
        c.set(x0 + 2, wy, INK)
    # round scottish tower with conical red cap at right
    rx = x0 + width - 6
    c.fill_rect(rx, base - 14, rx + 5, base, stone)
    c.line(rx + 4, base - 14, rx + 4, base, dark)
    for i in range(4):
        span = 3 - i
        y = base - 15 - i
        c.line(rx + 2 - span, y, rx + 2 + span, y, roof)

def draw_toronto_city_hall(c, x, base):
    """Toronto City Hall: two curved towers embracing the clam-shell council
    chamber — the east tower taller, both arcs bowing inward."""
    concrete = rgb(196, 200, 204)
    dark = rgb(150, 156, 162)
    glass = rgb(70, 96, 118)
    # curved towers — bowing slightly inward as they rise
    for tx, height, lean in ((x - 8, 22, 1), (x + 8, 18, -1)):
        top = base - height
        for i in range(height):
            y = base - i
            curve = int(lean * i / 8)
            c.fill_rect(tx + curve - 2, y, tx + curve + 2, y, concrete)
            c.line(tx + curve + 2, y, tx + curve + 2, y, dark)
        # window bands
        for wy in range(top + 2, base, 4):
            c.line(
                tx - 1 + int(lean * (base - wy) / 8),
                wy,
                tx + 1 + int(lean * (base - wy) / 8),
                wy,
                glass,
            )
    # council chamber — the low domed clam between the towers
    c.fill_rect(x - 3, base - 5, x + 3, base, concrete)
    paint_dome(c, x, base - 5, 3, rgb(150, 120, 90), rgb(116, 90, 66))
    # shared podium
    c.fill_rect(x - 11, base - 2, x + 11, base, concrete)

def draw_royal_ontario_museum(c, x, base):
    """Royal Ontario Museum: the historic stone facade with the jagged
    crystalline shards of the Michael Lee-Chin Crystal bursting out."""
    stone = rgb(204, 190, 164)
    dark = rgb(158, 144, 120)
    crystal = rgb(206, 218, 226)
    cryst_dk = rgb(160, 176, 190)
    width = 22
    x0 = x - width // 2
    # historic block
    c.fill_rect(x0, base - 8, x0 + width - 8, base, stone)
    c.fill_rect(x0 + width - 11, base - 8, x0 + width - 8, base, dark)
    # arched windows + entry
    for ax in range(x0 + 2, x0 + width - 11, 5):
        c.fill_rect(ax, base - 5, ax + 2, base - 1, INK)
    # the crystal — jagged interlocking shards slashing out of the block
    for i in range(12):
        y = base - 1 - i
        sx = x + 2 + int(i * 0.8)
        c.line(sx - 4, y, sx + 2, y, crystal)
        if i % 2 == 0:
            c.line(sx + 2, y, sx + 3, y, cryst_dk)
    # shard fracture lines
    for i in range(3, 11, 3):
        y = base - 1 - i
        c.line(x + 1 + int(i * 0.8), y, x + 5 + int(i * 0.8), y, cryst_dk)
    # crystal tip facets
    c.line(x + 8, base - 11, x + 12, base - 13, crystal)
    c.line(x + 12, base - 13, x + 13, base - 11, cryst_dk)

LANDMARKS = [
    ("cn-tower", draw_cn_tower, 20),
    ("rogers-centre", draw_rogers_centre, 56),
    ("casa-loma", draw_casa_loma, 92),
    ("toronto-city-hall", draw_toronto_city_hall, 128),
    ("royal-ontario-museum", draw_royal_ontario_museum, 160),
]
