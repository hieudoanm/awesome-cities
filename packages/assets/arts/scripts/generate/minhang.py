"""Bespoke landmark portraits for minhang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, INK, hip_roof, rgb


def draw_qibao_ancient_town(c, x, base):
    """Qibao Ancient Town: shanghai's canal-fed old street — black-tiled
    waterfront houses, the three-arched stone bridge humping over the
    pu-hui river."""
    water = rgb(96, 146, 158)
    white = rgb(232, 228, 218)
    dark = rgb(150, 146, 136)
    roof = rgb(80, 80, 78)
    stone = rgb(196, 190, 178)
    # the canal
    c.fill_rect(x - 13, base - 1, x + 13, base, water)
    c.set(x - 6, base - 1, rgb(120, 168, 178))
    # waterfront white-washed houses with black tile roofs — left bank
    for hx in (x - 12, x - 8):
        c.fill_rect(hx, base - 4, hx + 3, base - 1, white)
        c.fill_poly([(hx - 1, base - 4), (hx + 1, base - 6), (hx + 4, base - 4)], roof)
        c.set(hx + 1, base - 3, dark)
    # right bank house
    c.fill_rect(x + 8, base - 4, x + 11, base - 1, white)
    c.fill_poly([(x + 7, base - 4), (x + 9, base - 6), (x + 12, base - 4)], roof)
    c.set(x + 9, base - 3, dark)
    # the hump-backed stone bridge — high arch over the canal
    c.fill_poly([
        (x - 5, base - 1), (x - 3, base - 5), (x + 3, base - 5), (x + 5, base - 1), (x + 3, base - 1),
        (x + 2, base - 3), (x - 2, base - 3), (x - 3, base - 1),
    ], stone)
    c.line(x - 3, base - 5, x + 3, base - 5, dark)
    # balustrade posts along the hump
    for bx in range(x - 3, x + 4, 2):
        c.set(bx, base - 6, stone)


def draw_minhang_museum(c, x, base):
    """Minhang Museum: the district museum — sweeping wave-form roof,
    bronze hall of the horse-bridge culture relics, glass entry."""
    stone = rgb(210, 204, 192)
    dark = rgb(152, 146, 134)
    glass = rgb(108, 142, 160)
    roof = rgb(120, 122, 118)
    width = 18
    x0 = x - width // 2
    # gallery block with glass centre
    c.fill_rect(x0 + 1, base - 4, x0 + width - 1, base, stone)
    c.fill_rect(x - 3, base - 3, x + 3, base, glass)
    c.line(x0 + 1, base - 4, x0 + width - 1, base - 4, dark)
    # the sweeping wave roof — dipping curve across the whole block
    c.fill_poly([
        (x0 - 1, base - 6), (x0 + 4, base - 8), (x0 + 9, base - 7), (x0 + 14, base - 9), (x0 + width + 1, base - 6), (x0 + width - 1, base - 5), (x0 + 1, base - 5),
    ], roof)
    c.line(x0 - 1, base - 6, x0 + 4, base - 8, dark)
    c.line(x0 + 14, base - 9, x0 + width + 1, base - 6, dark)


def draw_minhang_sports_center_stadium(c, x, base):
    """Minhang Sports Center Stadium: the district arena — orange-red seat
    bowl, white cable-stayed canopy ring held by rim pylons."""
    concrete = rgb(200, 196, 188)
    dark = rgb(140, 140, 136)
    orange = rgb(214, 122, 52)
    shell = rgb(238, 238, 232)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    # orange seats band
    c.fill_rect(x0 + 3, base - 5, x0 + width - 3, base - 4, orange)
    c.fill_rect(x - 6, base - 3, x + 6, base - 1, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # cable-stayed canopy ring — flat membrane held by four rim pylons
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 6, shell)
    c.line(x0 + 3, base - 7, x0 + width - 3, base - 7, dark)
    for fx in (x - 12, x - 4, x + 4, x + 12):
        c.line(fx, base - 4, fx, base - 11, dark)
        c.line(fx, base - 11, fx + (2 if fx < x else -2), base - 7, dark)


def draw_longhua_temple_minhang(c, x, base):
    """Longhua Temple Pagoda: shanghai's ancient seven-storey octagonal
    pagoda — timber balconies ringing every brick storey, upturned eaves,
    the temple axis in front."""
    brick = rgb(172, 118, 84)
    dark = rgb(122, 84, 58)
    roof = rgb(80, 80, 78)
    # seven receding storeys with balcony eaves at every level
    y = base
    half = 5
    for storey in range(7):
        # brick core storey
        c.fill_rect(x - half + 1, y - 2, x + half - 1, y, brick)
        if storey == 0:
            c.fill_rect(x - 1, y - 1, x + 1, y, INK)
        else:
            c.set(x, y - 1, dark)
        # wide timber balcony eave with upturned corners
        c.fill_rect(x - half - 1, y - 3, x + half + 1, y - 2, roof)
        c.set(x - half - 1, y - 4, roof)
        c.set(x + half + 1, y - 4, roof)
        y -= 3
        if storey % 2 == 1:
            half -= 1 if half > 2 else 0
    # iron finial mast with rings
    c.line(x, y - 2, x, y - 5, dark)
    c.set(x, y - 6, GOLD)


def draw_minhang_cultural_square_tower(c, x, base):
    """Minhang Cultural Square Tower: the civic tower of the new district —
    slim slab rising off a two-storey podium, vertical fin strips, crown
    lighting."""
    glass = rgb(120, 152, 172)
    dark = rgb(84, 112, 130)
    concrete = rgb(206, 202, 194)
    # two-storey podium
    c.fill_rect(x - 8, base - 2, x + 8, base, concrete)
    c.line(x - 8, base - 2, x + 8, base - 2, rgb(150, 148, 142))
    # slim glass tower slab
    c.fill_rect(x - 3, base - 15, x + 3, base - 2, glass)
    # vertical fin strips
    for fx in range(x - 3, x + 4, 2):
        c.line(fx, base - 15, fx, base - 2, dark)
    # crown band + light
    c.fill_rect(x - 3, base - 16, x + 3, base - 15, rgb(226, 226, 220))
    c.set(x, base - 17, GOLD)


BESPOKE = {
    "minhang": [
        ("qibao-ancient-town", draw_qibao_ancient_town, 20),
        ("minhang-museum", draw_minhang_museum, 56),
        ("minhang-sports-center-stadium", draw_minhang_sports_center_stadium, 94),
        ("longhua-temple-minhang", draw_longhua_temple_minhang, 130),
        ("minhang-cultural-square-tower", draw_minhang_cultural_square_tower, 162),
    ]
}
