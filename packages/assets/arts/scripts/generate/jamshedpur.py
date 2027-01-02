"""Bespoke landmark portraits for Jamshedpur — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "jamshedpur"


def draw_jubilee_fountain(c, x, base):
    """Jubilee Park Musical Fountain: the tata centenary gift — the
    tiered fountain basin, jets dancing over colored lights, the steel
    city's green heart."""
    stone = rgb(214, 202, 180)
    dark = rgb(172, 160, 140)
    water = rgb(150, 200, 228)
    accent = rgb(200, 90, 130)
    # tiered basin
    c.fill_rect(x - 6, base - 1, x + 6, base, stone)
    c.fill_rect(x - 4, base - 2, x + 4, base - 1, stone)
    c.fill_rect(x - 2, base - 3, x + 2, base - 2, stone)
    c.line(x - 6, base - 1, x + 6, base - 1, dark)
    # the dancing jets — staggered water columns
    for jx, jh in ((x - 3, 6), (x, 10), (x + 3, 7)):
        c.line(jx, base - 3, jx, base - jh, water)
        c.set(jx - 1, base - jh, water)
        c.set(jx + 1, base - jh + 1, water)
    # colored light accents at the basin rim
    c.set(x - 5, base, accent)
    c.set(x + 5, base, accent)
    c.set(x, base - 1, accent)


def draw_keenan_stadium(c, x, base):
    """Keenan Stadium: the steel city's cricket ground — low open terraces,
    green outfield, and four black lattice floodlight towers."""
    concrete = rgb(202, 198, 188)
    dark = rgb(110, 112, 108)
    green = rgb(58, 126, 72)
    width = 27
    x0 = x - width // 2
    c.fill_ellipse(x, base - 3, 13, 4, concrete)
    c.fill_ellipse(x, base - 2, 9, 2, green)
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, rgb(148, 144, 134))
    # modest pavilion roof on one side
    c.fill_rect(x - 4, base - 7, x + 5, base - 6, rgb(224, 220, 208))
    c.line(x - 4, base - 7, x + 5, base - 7, dark)
    # Tata-steel black lattice masts
    for fx in (x0 + 1, x0 + width - 1):
        c.line(fx, base, fx, base - 13, INK)
        c.line(fx - 1, base - 4, fx + 1, base - 8, INK)
        c.line(fx + 1, base - 4, fx - 1, base - 8, INK)
        c.fill_rect(fx - 2, base - 15, fx + 2, base - 13, rgb(232, 232, 222))


def draw_dimna_dam(c, x, base):
    """Dimna Lake Dam: the steel city's water source — the long dam
    wall across the dalma foothills, spillway gates, still water above."""
    concrete = rgb(200, 196, 188)
    dark = rgb(158, 154, 146)
    water = rgb(96, 132, 164)
    width = 22
    x0 = x - width // 2
    # still water behind the dam — upper line
    c.line(x0, base - 6, x0 + width, base - 6, water)
    c.line(x0, base - 5, x0 + width, base - 5, water)
    # the dam wall — long curved gravity mass
    c.fill_rect(x0, base - 4, x0 + width, base, concrete)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    # spillway gates — recessed piers along the crest
    for px in range(x0 + 2, x0 + width - 1, 4):
        c.line(px, base - 4, px, base, dark)
    # roadway crest
    c.line(x0, base - 4, x0 + width, base - 4, rgb(120, 116, 110))
    # spill water hint below the gates
    for px in range(x0 + 3, x0 + width - 1, 8):
        c.set(px, base - 1, water)


def draw_bhuvaneshwari(c, x, base):
    """Bhuvaneshwari Temple: the hilltop shakti shrine — the tiered
    dravidian-style vimana tower, saffron accents, over the temple
    town quarter."""
    cream = rgb(236, 224, 198)
    dark = rgb(190, 178, 154)
    saffron = rgb(228, 138, 50)
    # temple base mass
    c.fill_rect(x - 5, base - 4, x + 5, base, cream)
    c.line(x - 5, base - 4, x + 5, base - 4, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # the vimana — tapering tiered tower over the sanctum
    for tier in range(3):
        ty = base - 4 - tier * 3
        w = 3 - tier
        c.fill_rect(x - w, ty - 2, x + w, ty, cream)
        c.line(x - w, ty - 2, x + w, ty - 2, dark)
        # carved tier accents
        for dx in range(x - w + 1, x + w, 2):
            c.set(dx, ty - 1, saffron)
    # gold finial + saffron flag
    c.line(x, base - 10, x, base - 12, GOLD)
    c.fill_rect(x, base - 13, x + 2, base - 12, saffron)


def draw_russi_mody(c, x, base):
    """Russi Mody Centre for Excellence: the round training centre —
    the cylindrical drum with its conical cap, modernist steel city
    institutional pride."""
    concrete = rgb(208, 204, 196)
    dark = rgb(166, 162, 154)
    terra = rgb(168, 98, 66)
    # cylindrical drum
    c.fill_rect(x - 5, base - 6, x + 5, base, concrete)
    c.fill_ellipse(x, base - 6, 5, 1, concrete)
    c.line(x - 5, base - 6, x - 5, base, dark)
    c.line(x + 5, base - 6, x + 5, base, dark)
    # conical cap — the centre's roofline
    c.fill_poly([(x - 6, base - 6), (x, base - 10), (x + 6, base - 6)], terra)
    c.line(x - 6, base - 6, x, base - 10, dark)
    c.line(x, base - 10, x + 6, base - 6, dark)
    # window band
    c.line(x - 5, base - 3, x + 5, base - 3, rgb(100, 128, 148))


LANDMARKS = [
    ("jubilee-park-musical-fountain", draw_jubilee_fountain, 20),
    ("keenan-stadium", draw_keenan_stadium, 56),
    ("dimna-lake-dam", draw_dimna_dam, 94),
    ("bhuvaneshwari-temple", draw_bhuvaneshwari, 130),
    ("russi-mody-centre", draw_russi_mody, 162),
]
