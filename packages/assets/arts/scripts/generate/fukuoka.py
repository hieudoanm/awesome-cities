"""Bespoke landmark portraits for fukuoka — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    DARK_TILE,
    GOLD,
    INK,
    RED_WALL,
    TEMPLE_GREEN,
    city_wall,
    hip_roof,
    rgb,
    temple_hall,
    torii,
)


def draw_fukuoka_tower(c, x, base):
    """Fukuoka Tower: the mirrored sea-front needle — triangular cross-section
    half-mirrored shaft, sky lounge band near the top."""
    mirror = rgb(150, 180, 205)
    dark = rgb(110, 140, 168)
    for dy in range(15):
        spread = 3 - dy // 6
        c.fill_rect(x - spread, base - dy, x + spread, base - dy, mirror)
        c.set(x, base - dy, dark)
    # observation band
    c.fill_rect(x - 2, base - 13, x + 2, base - 12, dark)
    c.line(x - 2, base - 12, x + 2, base - 12, GOLD)
    c.line(x, base - 15, x, base - 18, dark)


def draw_fukuoka_castle_ruins(c, x, base):
    """Fukuoka Castle Ruins: maizuru's stone ramparts — high battered walls
    of conglomerate and granite, the white tamon yagura turret with black
    tile roof keeping its edo-era corner."""
    stone = rgb(172, 166, 156)
    dark = rgb(128, 122, 112)
    white = rgb(236, 234, 226)
    roof = rgb(70, 70, 68)
    width = 24
    x0 = x - width // 2
    # battered stone wall — sloping courses of rough masonry
    c.fill_poly([(x0, base), (x0 + 2, base - 6), (x0 + width - 2, base - 6), (x0 + width, base)], stone)
    for wy in range(base - 5, base, 2):
        c.line(x0 + 1, wy, x0 + width - 1, wy, dark)
    # scattered large kagami-ishi boulders in the courses
    for bx, by in ((x - 7, base - 2), (x - 2, base - 4), (x + 4, base - 2), (x + 8, base - 3)):
        c.set(bx, by, dark)
        c.set(bx + 1, by, dark)
    # the white tamon yagura on the wall top — plaster walls, black roof
    c.fill_rect(x - 1, base - 10, x + 5, base - 6, white)
    c.fill_rect(x + 1, base - 8, x + 2, base - 6, INK)
    hip_roof(c, x - 2, x + 6, base - 10, 2, roof)
    # cherry tree softening the rampart — maizuru park
    c.line(x - 9, base - 6, x - 9, base - 8, rgb(120, 84, 52))
    c.fill_ellipse(x - 9, base - 9, 2, 1, rgb(232, 170, 180))


def draw_kushida_shrine(c, x, base):
    """Kushida Shrine: hakata's tutelary shrine — cypress-bark roof hall behind the
    shrine gate, ginkgo by the yard."""
    torii(c, x - 4, base, width=5)
    temple_hall(c, x + 4, base, 7, rgb(150, 110, 74), DARK_TILE, steps=False)


def draw_fukuoka_paypay_dome(c, x, base):
    """Fukuoka PayPay Dome: japan's first retractable-roof ballpark — the geodesic
    white panels of the hawks' seaside dome."""
    shell = rgb(226, 226, 228)
    dark = rgb(178, 178, 184)
    half = 11
    for dx in range(-half, half + 1):
        rise = 7 - (dx * dx) * 7 // (half * half)
        c.line(x + dx, base, x + dx, base - rise, shell)
    # geodesic panel seams
    for dx in range(-half + 2, half, 4):
        rise = 7 - (dx * dx) * 7 // (half * half)
        c.line(x + dx, base, x + dx, base - rise + 1, dark)


def draw_hakozaki_shrine(c, x, base):
    """Hakozaki Shrine: the vermillion romon tower gate — its cypress-bark
    roof seven times wider than the storey beneath, irimoya gables, the
    tekikoku-kofuku plaque, hakozaki-style stone torii before it."""
    vermillion = rgb(206, 74, 40)
    dark = rgb(140, 48, 26)
    bark = rgb(122, 96, 66)
    bark_dark = rgb(88, 70, 48)
    stone = rgb(172, 168, 160)
    # the great cypress-bark roof — vast overhang, hip-and-gable form
    c.fill_poly([(x - 9, base - 7), (x - 5, base - 10), (x + 5, base - 10), (x + 9, base - 7)], bark)
    c.line(x - 9, base - 7, x - 5, base - 10, bark_dark)
    c.line(x + 5, base - 10, x + 9, base - 7, bark_dark)
    # the upper storey under the roof — small, dark timber
    c.fill_rect(x - 4, base - 7, x + 4, base - 5, vermillion)
    for wx in range(x - 3, x + 4, 2):
        c.set(wx, base - 6, dark)
    # railing band of the upper chamber
    c.line(x - 5, base - 5, x + 5, base - 5, dark)
    # lower storey — three bays of vermillion columns
    c.fill_rect(x - 5, base - 4, x + 5, base, vermillion)
    for px in (x - 4, x, x + 4):
        c.fill_rect(px - 1, base - 3, px + 1, base, INK) if px == x else None
    for cx in range(x - 5, x + 6, 2):
        c.line(cx, base - 4, cx, base, dark)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    # the stone hakozaki torii beside — warped top beam
    c.line(x - 10, base, x - 10, base - 5, stone)
    c.line(x - 7, base, x - 7, base - 5, stone)
    c.line(x - 11, base - 5, x - 6, base - 5, stone)
    c.line(x - 11, base - 6, x - 6, base - 6, stone)
    c.set(x - 11, base - 7, stone)
    c.set(x - 6, base - 7, stone)


BESPOKE = {
    "fukuoka": [
        ("fukuoka-tower", draw_fukuoka_tower, 20),
        ("fukuoka-castle-ruins", draw_fukuoka_castle_ruins, 56),
        ("kushida-shrine", draw_kushida_shrine, 94),
        ("fukuoka-paypay-dome", draw_fukuoka_paypay_dome, 130),
        ("hakozaki-shrine", draw_hakozaki_shrine, 162),
    ]
}
