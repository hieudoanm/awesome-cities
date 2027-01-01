"""Bespoke landmark portraits for Belmopan — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, GLASS_DARK, rgb, shade


CITY_ID = "belmopan"


def draw_belize_assembly(c, x, base):
    """National Assembly of Belize: the Maya-inspired concrete complex —
    broad stepped pyramid mass flanked by low office wings."""
    concrete = rgb(208, 198, 178)
    dark = rgb(162, 152, 134)
    width = 28
    x0 = x - width // 2
    # low flanking wings
    c.fill_rect(x0, base - 4, x0 + 9, base, concrete)
    c.fill_rect(x0 + width - 9, base - 4, x0 + width, base, concrete)
    c.fill_rect(x0 + width - 4, base - 4, x0 + width, base, dark)
    # central stepped pyramid mass — the maya echo
    tiers = [(0, 8), (4, 6), (7, 4), (9, 3)]
    for yd, half in tiers:
        y = base - yd
        c.line(x - half, y, x + half, y, concrete)
        c.line(x + half - 1, y, x + half, y, dark)
    # recessed vertical slit in the pyramid face
    c.line(x, base - 2, x, base - 8, INK)
    # wing window rhythm
    for wx in range(x0 + 2, x0 + 8, 3):
        c.set(wx, base - 2, GLASS_DARK)
    for wx in range(x0 + width - 7, x0 + width - 2, 3):
        c.set(wx, base - 2, GLASS_DARK)

def draw_independence_plaza_bz(c, x, base):
    """Belmopan Independence Plaza: the open circular plaza pavilion — slim
    columns carrying a wide flat canopy ring over the monument."""
    concrete = rgb(216, 210, 196)
    dark = rgb(168, 162, 148)
    width = 18
    x0 = x - width // 2
    # central monument stele
    c.fill_rect(x - 1, base - 8, x + 1, base, concrete)
    c.line(x + 1, base - 8, x + 1, base, dark)
    c.set(x, base - 9, GOLD)
    # ring of slim columns
    for cxn in range(x0, x0 + width + 1, 4):
        c.line(cxn, base - 6, cxn, base, concrete)
    # wide flat canopy
    c.fill_rect(x0 - 1, base - 7, x0 + width + 1, base - 6, concrete)
    c.line(x0 - 1, base - 7, x0 + width + 1, base - 7, dark)

def draw_st_pauls_belmopan(c, x, base):
    """St Paul's Anglican Cathedral, Belmopan: simple white tropical gothic —
    steeply pitched roof, small bellcote with cross at the gable end."""
    white = rgb(240, 238, 232)
    dark = rgb(198, 196, 190)
    roof = rgb(150, 88, 58)
    width = 14
    x0 = x - width // 2
    # nave with steep pitch
    c.fill_rect(x0, base - 5, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 5, x0 + width, base, dark)
    for i in range(5):
        span = width // 2 - i
        y = base - 6 - i
        c.line(x - span, y, x + span, y, roof)
    # lancet windows
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.line(wx, base - 4, wx, base - 2, INK)
    # bellcote at the gable end
    c.fill_rect(x - 1, base - 12, x + 1, base - 10, white)
    c.fill_rect(x, base - 12, x, base - 11, INK)
    c.line(x, base - 13, x, base - 15, INK)
    c.line(x - 1, base - 14, x + 1, base - 14, INK)

def draw_civic_center_bz(c, x, base):
    """Belmopan Civic Center: wide-span white arena — shallow arched roof
    shell over the glassed drum, apron plaza in front."""
    white = rgb(234, 234, 228)
    dark = rgb(190, 190, 182)
    width = 24
    x0 = x - width // 2
    # drum base with glazing band
    c.fill_rect(x0 + 2, base - 3, x0 + width - 2, base, white)
    c.line(x0 + 3, base - 1, x0 + width - 3, base - 1, GLASS_DARK)
    # shallow arched roof shell
    spans = [(4, 11), (5, 9), (6, 6), (7, 3)]
    for yd, half in spans:
        y = base - yd
        c.line(x - half, y, x + half, y, white)
        c.line(x + half - 1, y, x + half, y, dark)
    # shell seam lines
    for dx in (-5, 0, 5):
        c.line(x + dx, base - 4, x + dx // 2, base - 7, dark)

def draw_guanacaste_park(c, x, base):
    """Guanacaste Park, Belmopan: the spreading guanacaste tree — broad
    layered canopy on the thick trunk, a green monument of shade."""
    trunk = rgb(122, 88, 58)
    leaf = rgb(66, 128, 74)
    leaf_dk = rgb(44, 96, 54)
    # thick trunk flaring at the base
    c.fill_rect(x - 1, base - 4, x + 1, base, trunk)
    c.line(x - 2, base - 1, x + 2, base, trunk)
    # broad layered canopy — the wide umbrella
    rows = [(5, 10), (7, 12), (9, 11), (11, 8), (12, 5)]
    for yd, half in rows:
        y = base - yd
        c.line(x - half, y, x + half, y, leaf)
        c.line(x - half, y, x - half + 3, y, leaf_dk)
        c.line(x + half - 2, y, x + half, y, leaf_dk)
    # canopy texture dabs
    for dx in (-7, -2, 4, 8):
        c.set(x + dx, base - 8, leaf_dk)
    c.set(x - 4, base - 6, leaf_dk)
    c.set(x + 3, base - 10, leaf_dk)

LANDMARKS = [
    ("national-assembly-of-belize", draw_belize_assembly, 20),
    ("independence-plaza", draw_independence_plaza_bz, 56),
    ("st-paul-s-anglican-cathedral-belmopan", draw_st_pauls_belmopan, 92),
    ("belmopan-civic-center", draw_civic_center_bz, 128),
    ("guanacaste-park-monument-tree", draw_guanacaste_park, 160),
]
