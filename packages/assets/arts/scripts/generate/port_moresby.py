"""Bespoke landmark portraits for Port Moresby — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GLASS_DARK, rgb


CITY_ID = "port-moresby"


def draw_png_parliament(c, x, base):
    """PNG Parliament House: the great haus tambaran — steeply pitched
    highland longhouse roof sweeping low, carved facade panel beneath."""
    timber = rgb(150, 104, 66)
    dark = rgb(112, 74, 44)
    ochre = rgb(196, 148, 92)
    width = 26
    height = 12
    # steep sweeping roof — tall apex, eaves almost to the ground
    for i in range(height):
        y = base - height + i + 3
        span = int((width // 2) * (i + 2) / (height + 2))
        c.line(x - span, y, x + span, y, timber)
        c.line(x + span - 2, y, x + span, y, dark)
    # roof ridge cap and finial horns
    c.line(x, base - height + 2, x, base - height - 1, dark)
    c.line(x - 1, base - height, x - 3, base - height + 2, ochre)
    c.line(x + 1, base - height, x + 3, base - height + 2, ochre)
    # carved facade panel — zigzag pattern in ochre under the gable
    c.fill_rect(x - 4, base - 6, x + 4, base, ochre)
    for i in range(6):
        c.set(x - 3 + i, base - 5 + (i % 2), dark)
    # dark entry slit
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)

def draw_national_museum_png(c, x, base):
    """PNG National Museum: low pavilion complex — white walls under wide
    hipped roofs with exposed timber gable screens."""
    white = rgb(232, 228, 218)
    dark = rgb(150, 104, 66)
    roof = rgb(120, 84, 52)
    width = 26
    x0 = x - width // 2
    # white wall band
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, white)
    # wide hipped roof — low pyramid slices
    for i in range(4):
        span = width // 2 - i * 3
        y = base - 5 - i
        c.line(x - span, y, x + span, y, roof)
    # exposed timber gable screen at centre
    c.fill_rect(x - 2, base - 8, x + 2, base - 5, dark)
    for dx in (-1, 0, 1):
        c.line(x + dx, base - 8, x + dx, base - 5, rgb(200, 160, 110))
    # entry + window slots
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in (x0 + 4, x0 + width - 5):
        c.set(wx, base - 2, GLASS_DARK)

def draw_port_moresby_tower(c, x, base):
    """Steamships/Brian Bell Plaza tower: Port Moresby's modest high-rise —
    concrete slab with tropical screen blockwork and rooftop plant."""
    concrete = rgb(200, 194, 182)
    dark = rgb(154, 148, 136)
    height = 18
    top = base - height
    c.fill_rect(x - 5, top, x + 5, base, concrete)
    c.fill_rect(x + 3, top, x + 5, base, dark)
    # breeze-block screen texture
    for wy in range(top + 2, base, 3):
        for wx in range(x - 3, x + 3, 3):
            c.set(wx, wy, dark)
    # rooftop plant room + mast
    c.fill_rect(x - 2, top - 2, x + 2, top, dark)
    c.line(x, top - 2, x, top - 4, INK)
    # ground awning
    c.line(x - 6, base - 3, x + 6, base - 3, concrete)

def draw_elo_beach_pec(c, x, base):
    """Port Moresby aquatic centre / sports complex: sweeping white tensile
    canopy roof on thin masts over the low pavilion."""
    white = rgb(238, 240, 242)
    dark = rgb(170, 176, 184)
    width = 24
    x0 = x - width // 2
    # low pavilion base
    c.fill_rect(x0 + 2, base - 2, x0 + width - 2, base, rgb(210, 204, 194))
    c.fill_rect(x0 + 4, base - 3, x0 + width - 4, base - 2, GLASS_DARK)
    # thin masts
    for mx in (x0 + 4, x - 1, x0 + width - 4):
        c.line(mx, base - 3, mx, base - 10, dark)
    # sweeping tensile canopy — scalloped catenary curves between masts
    pts = [(x0 + 4, 10), (x - 1, 10), (x0 + width - 4, 10)]
    for i in range(len(pts) - 1):
        x1, h1 = pts[i]
        x2, h2 = pts[i + 1]
        for xx in range(x1, x2):
            t = (xx - x1) / max(1, x2 - x1)
            sag = int(2.5 * 4 * t * (1 - t))
            y = base - 10 + sag - abs(2 * t - 1).__int__()
            y = base - 10 + int(3 * 4 * t * (1 - t)) // 2
            c.line(xx, y, xx, y + 1, white)
    # canopy edge cable
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, white)

def draw_koki_stilt_village(c, x, base):
    """Koki/Hanuabada stilt village: timber houses on thin piles over the
    water — gabled huts in a row, legs of uneven length."""
    timber = rgb(152, 108, 70)
    dark = rgb(112, 76, 46)
    rust = rgb(168, 96, 64)
    width = 30
    x0 = x - width // 2
    # row of three gabled huts
    for hx in (x0 + 1, x0 + 11, x0 + 21):
        c.fill_rect(hx, base - 6, hx + 7, base - 3, timber)
        c.line(hx + 6, base - 6, hx + 6, base - 3, dark)
        # gable roof — rusted tin
        for i in range(3):
            span = 4 - i
            y = base - 7 - i
            c.line(hx + 3 - span + 1, y, hx + 3 + span, y, rust)
        # doorway
        c.fill_rect(hx + 3, base - 5, hx + 4, base - 3, INK)
        # stilts — uneven thin legs reaching the waterline
        for sx in (hx + 1, hx + 5):
            c.line(sx, base - 3, sx, base, dark)

LANDMARKS = [
    ("national-parliament-house-papua-new-guinea", draw_png_parliament, 22),
    ("national-museum-and-art-gallery-papua-new-guinea", draw_national_museum_png, 58),
    ("brian-bell-plaza", draw_port_moresby_tower, 95),
    ("bisini-parade-sports-complex", draw_elo_beach_pec, 130),
    ("koki-fish-market", draw_koki_stilt_village, 162),
]
