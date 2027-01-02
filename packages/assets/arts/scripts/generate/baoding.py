"""Bespoke landmark portraits for baoding — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, INK, hip_roof, rgb


def draw_ancient_lotus_pond(c, x, base):
    """Ancient Lotus Pond: the yuan-dynasty classical garden — lotus leaves
    scattered on still water, the waterside pavilion on its zigzag bridge."""
    water = rgb(96, 146, 158)
    leaf = rgb(84, 140, 96)
    timber = rgb(150, 92, 58)
    roof = rgb(96, 96, 92)
    # the still pond
    c.fill_rect(x - 13, base - 1, x + 13, base, water)
    c.set(x - 7, base - 1, rgb(120, 168, 178))
    c.set(x + 4, base - 1, rgb(120, 168, 178))
    # lotus leaves and blooms scattered on the water
    for lx, ly in ((x - 9, base - 1), (x - 4, base), (x + 2, base - 1), (x + 8, base)):
        c.set(lx, ly, leaf)
        c.set(lx + 1, ly, leaf)
    c.set(x - 4, base - 1, rgb(232, 160, 170))
    # zigzag bridge crossing to the pavilion
    c.line(x - 8, base - 2, x - 5, base - 3, timber)
    c.line(x - 5, base - 3, x - 2, base - 2, timber)
    c.line(x - 2, base - 2, x + 1, base - 3, timber)
    # the waterside pavilion — slim columns, curved roof, upturned corners
    for px in (x + 2, x + 6):
        c.line(px, base - 2, px, base - 6, timber)
    hip_roof(c, x + 1, x + 7, base - 6, 2, roof)
    c.set(x + 4, base - 8, GOLD)


def draw_zhili_governor_office(c, x, base):
    """Zhili Governor Office: the qing viceroy's yamen — grey brick gatehouse
    with central doorway, the pair of towering ceremonial flagpoles that
    marked the highest provincial authority in the empire."""
    grey = rgb(158, 156, 150)
    dark = rgb(112, 110, 104)
    roof = rgb(96, 96, 92)
    width = 18
    x0 = x - width // 2
    # grey brick wall and gatehouse mass
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, grey)
    for wy in range(base - 4, base, 2):
        c.line(x0 + 2, wy, x0 + width - 2, wy, dark)
    # the central doorway with heavy timber frame
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.line(x - 2, base - 3, x + 2, base - 3, dark)
    # grey tiled hip roof over the gatehouse
    hip_roof(c, x0 + 1, x0 + width - 1, base - 5, 2, roof)
    c.line(x0 + 3, base - 7, x0 + width - 3, base - 7, rgb(70, 70, 66))
    # the two towering flagpoles — the yamen's unique silhouette
    for fx in (x - 8, x + 8):
        c.line(fx, base, fx, base - 14, rgb(120, 84, 52))
        c.set(fx, base - 15, GOLD)
        # small square dou bucket cap partway up
        c.set(fx, base - 10, rgb(150, 108, 66))
        c.set(fx + 1, base - 10, rgb(150, 108, 66))


def draw_baoding_people_s_stadium(c, x, base):
    """Baoding People's Stadium: the old municipal athletics ground — worn
    concrete ring, rust-red track, the low covered grandstand of a
    mid-century chinese stadium."""
    concrete = rgb(198, 194, 186)
    dark = rgb(146, 144, 138)
    rust = rgb(188, 106, 62)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # rust track and pitch
    c.fill_rect(x - 8, base - 4, x + 8, base - 1, rust)
    c.fill_rect(x - 5, base - 3, x + 5, base - 1, green)
    # low covered grandstand — flat slab roof on columns
    c.fill_rect(x - 7, base - 7, x + 7, base - 6, concrete)
    c.line(x - 7, base - 7, x + 7, base - 7, dark)
    for cx in range(x - 6, x + 7, 4):
        c.line(cx, base - 6, cx, base - 4, dark)
    # pair of tall lattice floodlight towers
    for fx in (x - 12, x + 12):
        c.line(fx, base - 4, fx, base - 11, dark)
        c.line(fx - 1, base - 6, fx + 1, base - 9, dark)
        c.fill_rect(fx - 1, base - 12, fx + 1, base - 11, rgb(226, 226, 220))


def draw_daci_temple(c, x, base):
    """Daci Pavilion: baoding's foremost pavilion — the great three-storey
    tower rising sheer above the old city, triple eaves climbing to the
    golden finial, high arched base."""
    red = rgb(178, 60, 42)
    dark = rgb(120, 42, 30)
    roof = rgb(96, 96, 92)
    stone = rgb(196, 190, 178)
    # high stone base with arched passage
    c.fill_rect(x - 5, base - 2, x + 5, base, stone)
    c.fill_rect(x - 1, base - 1, x + 1, base, INK)
    # three receding storeys of red balustrades and dark roofs
    for i, (half, h0) in enumerate(((4, 2), (3, 7), (2, 11))):
        c.fill_rect(x - half, base - h0 - 3, x + half, base - h0, red)
        for wx in range(x - half + 1, x + half, 2):
            c.fill_rect(wx - 1, base - h0 - 2, wx, base - h0, dark)
        hip_roof(c, x - half - 1, x + half + 1, base - h0 - 3, 2, roof)
    c.line(x, base - 17, x, base - 19, GOLD)
    c.set(x, base - 18, GOLD)


def draw_baoding_museum(c, x, base):
    """Baoding Museum: the new civic museum — long horizontal galleries
    behind a deep cantilevered entry canopy, bronze-toned upper band."""
    stone = rgb(208, 202, 190)
    dark = rgb(150, 144, 132)
    bronze = rgb(170, 128, 78)
    glass = rgb(108, 142, 160)
    width = 20
    x0 = x - width // 2
    # horizontal gallery block
    c.fill_rect(x0 + 1, base - 4, x0 + width - 1, base, stone)
    c.line(x0 + 1, base - 4, x0 + width - 1, base - 4, dark)
    # bronze upper band wrapping the gallery level
    c.fill_rect(x0 + 1, base - 6, x0 + width - 1, base - 4, bronze)
    for bx in range(x0 + 2, x0 + width - 1, 3):
        c.line(bx, base - 6, bx, base - 4, rgb(140, 104, 62))
    # deep cantilevered entry canopy
    c.fill_rect(x - 5, base - 7, x + 5, base - 6, rgb(120, 122, 118))
    c.line(x - 5, base - 7, x + 5, base - 7, dark)
    # glass entry void
    c.fill_rect(x - 2, base - 3, x + 2, base, glass)
    c.line(x, base - 3, x, base, dark)


BESPOKE = {
    "baoding": [
        ("ancient-lotus-pond", draw_ancient_lotus_pond, 20),
        ("zhili-governor-office", draw_zhili_governor_office, 56),
        ("baoding-people-s-stadium", draw_baoding_people_s_stadium, 94),
        ("daci-temple", draw_daci_temple, 130),
        ("baoding-museum", draw_baoding_museum, 162),
    ]
}
