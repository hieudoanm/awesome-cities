"""Bespoke landmark portraits for Kyoto — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, INK, rgb


CITY_ID = "kyoto"


def draw_kinkaku_ji(c, x, base):
    """Kinkaku-ji: the Golden Pavilion — three luminous gold tiers with dark
    flaring roofs, delicate balconies, phoenix finial and a mirror-still pond
    reflection below."""
    gold = rgb(214, 158, 54)
    bright = rgb(244, 196, 80)
    roof = rgb(58, 58, 52)
    dark = rgb(112, 76, 34)
    water = rgb(50, 102, 126)
    # reflecting pond and inverted gold glints
    c.fill_rect(x - 17, base - 2, x + 17, base, water)
    for wx in range(x - 8, x + 9, 4):
        c.line(wx, base - 1, wx + 1, base, bright)
    # three pavilion storeys
    tiers = [(12, base - 3, base - 9), (10, base - 9, base - 16), (7, base - 16, base - 23)]
    for half, bottom, top in tiers:
        c.fill_rect(x - half, top, x + half, bottom, gold)
        # dark lattice/windows and bright gold edges
        c.fill_rect(x - 2, top + 2, x + 2, bottom - 1, INK)
        c.line(x - half, top, x + half, top, bright)
        c.line(x - half, bottom, x + half, bottom, dark)
        # projecting roof with slightly lifted corners
        rw = half + 4
        c.fill_poly([(x - rw, top), (x, top - 4), (x + rw, top)], roof)
        c.line(x - rw, top, x, top - 4, INK)
        c.line(x, top - 4, x + rw, top, INK)
        c.set(x - rw - 1, top - 1, roof)
        c.set(x + rw + 1, top - 1, roof)
    # tiny phoenix finial
    c.line(x, base - 27, x, base - 30, GOLD)
    c.line(x - 2, base - 29, x + 2, base - 29, GOLD)


def draw_kiyomizu_dera(c, x, base):
    """Kiyomizu-dera: the great wooden stage — broad dark temple roof above a
    dramatic lattice of tall timber stilts stepping down the forested slope."""
    wood = rgb(136, 82, 48)
    darkwood = rgb(76, 48, 32)
    roof = rgb(54, 62, 58)
    green = rgb(70, 112, 66)
    # wooded hillside
    c.fill_poly([(x - 17, base), (x - 8, base - 8), (x + 4, base - 9), (x + 16, base)], green)
    # dense wooden stilt lattice beneath the stage
    for px in range(x - 12, x + 10, 4):
        top = base - 17 - max(0, (px - x) // 5)
        c.line(px, base, px, top, darkwood)
    for yy in range(base - 15, base - 3, 4):
        c.line(x - 12, yy, x + 9, yy - 2, wood)
        c.line(x - 12, yy - 2, x + 9, yy, darkwood)
    # broad stage platform projecting from the slope
    c.fill_rect(x - 13, base - 20, x + 11, base - 17, wood)
    c.line(x - 13, base - 20, x + 11, base - 20, darkwood)
    for rx in range(x - 12, x + 11, 3):
        c.line(rx, base - 20, rx, base - 17, darkwood)
    # temple hall and huge hipped roof sitting back on the platform
    c.fill_rect(x - 8, base - 27, x + 8, base - 20, wood)
    for wx in range(x - 6, x + 7, 4):
        c.fill_rect(wx, base - 25, wx + 1, base - 21, INK)
    c.fill_poly([(x - 13, base - 27), (x, base - 34), (x + 13, base - 27)], roof)
    c.line(x - 13, base - 27, x, base - 34, INK)
    c.line(x, base - 34, x + 13, base - 27, INK)
    c.set(x - 14, base - 28, roof)
    c.set(x + 14, base - 28, roof)


def draw_fushimi_inari_shrine(c, x, base):
    """Fushimi Inari Shrine: the vermilion torii tunnel — repeated gates
    receding in scale, black lintel caps, upright columns and a dark forested
    path vanishing through the middle."""
    vermilion = rgb(218, 66, 34)
    darkred = rgb(134, 34, 24)
    black = rgb(42, 38, 34)
    forest = rgb(52, 86, 52)
    # dark path/forest backing visible through the tunnel
    c.fill_rect(x - 12, base - 18, x + 12, base, forest)
    c.fill_poly([(x - 5, base), (x, base - 18), (x + 5, base)], INK)
    # four receding torii frames, largest in front
    gates = [(16, 24, 5), (13, 21, 3), (10, 18, 2), (7, 15, 1)]
    for half, height, thick in gates:
        top = base - height
        # columns
        c.fill_rect(x - half, top + 4, x - half + thick, base, vermilion)
        c.fill_rect(x + half - thick, top + 4, x + half, base, vermilion)
        # lower crossbeam
        c.fill_rect(x - half, top + 5, x + half, top + 7, vermilion)
        # long upper lintel with black cap and upturned ends
        c.fill_rect(x - half - 2, top + 1, x + half + 2, top + 3, vermilion)
        c.fill_rect(x - half - 3, top, x + half + 3, top + 1, black)
        c.set(x - half - 3, top - 1, black)
        c.set(x + half + 3, top - 1, black)
        c.line(x - half, top + 4, x - half, base, darkred)
    # central vanishing path highlight
    c.line(x, base - 13, x, base, rgb(126, 88, 52))


def draw_kyoto_tower(c, x, base):
    """Kyoto Tower: the slender white modern needle — narrow tapering shaft,
    circular observation ring near the top, red antenna and the squat station
    building anchoring its base."""
    white = rgb(224, 226, 216)
    shade = rgb(158, 164, 158)
    red = rgb(190, 54, 42)
    glass = rgb(92, 142, 166)
    # low station/tower building base
    c.fill_rect(x - 12, base - 5, x + 12, base, rgb(128, 126, 116))
    for wx in range(x - 10, x + 11, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, glass)
    # tapered candle-like shaft
    c.fill_poly([(x - 3, base - 5), (x - 1, base - 32), (x + 1, base - 32), (x + 3, base - 5)], white)
    c.line(x - 2, base - 6, x - 1, base - 32, shade)
    c.line(x + 2, base - 6, x + 1, base - 32, shade)
    # waist rings and observation crown
    c.fill_rect(x - 4, base - 22, x + 4, base - 20, white)
    c.fill_circle(x, base - 34, 5, white)
    c.fill_rect(x - 4, base - 35, x + 4, base - 32, glass)
    c.line(x - 5, base - 32, x + 5, base - 32, shade)
    # red antenna mast
    c.line(x, base - 38, x, base - 46, red)
    c.set(x, base - 47, red)


def draw_tofuku_ji(c, x, base):
    """Tofuku-ji: the Zen temple landscape — long dark timber hall and covered
    bridge crossing a gorge dense with crimson maple foliage, with a massive
    tiled hip roof as the anchor."""
    wood = rgb(116, 72, 44)
    darkwood = rgb(66, 42, 30)
    roof = rgb(54, 60, 56)
    maple = rgb(178, 52, 38)
    maple2 = rgb(216, 92, 42)
    green = rgb(58, 92, 56)
    # ravine foliage masses, predominantly autumn red
    for cx, cy, r, col in [
        (-13, -4, 5, maple), (-8, -7, 4, maple2), (9, -6, 5, maple),
        (14, -3, 4, maple2), (0, -2, 4, green),
    ]:
        c.fill_circle(x + cx, base + cy, r, col)
    # massive main hall on left with broad hip roof
    c.fill_rect(x - 16, base - 13, x - 3, base - 4, wood)
    for wx in range(x - 14, x - 4, 4):
        c.fill_rect(wx, base - 11, wx + 1, base - 6, INK)
    c.fill_poly([(x - 18, base - 13), (x - 9, base - 20), (x, base - 13)], roof)
    c.line(x - 18, base - 13, x - 9, base - 20, INK)
    c.line(x - 9, base - 20, x, base - 13, INK)
    # covered tsutenkyo bridge reaching right over the gorge
    c.fill_rect(x - 2, base - 11, x + 15, base - 8, wood)
    c.fill_poly([(x - 3, base - 11), (x + 5, base - 15), (x + 16, base - 11)], roof)
    for px in range(x, x + 15, 4):
        c.line(px, base - 8, px, base - 2, darkwood)
        c.fill_rect(px, base - 10, px + 1, base - 8, INK)
    c.line(x - 2, base - 8, x + 15, base - 8, darkwood)


LANDMARKS = [
    ("kinkaku-ji", draw_kinkaku_ji, 20),
    ("kiyomizu-dera", draw_kiyomizu_dera, 56),
    ("fushimi-inari-shrine", draw_fushimi_inari_shrine, 94),
    ("kyoto-tower", draw_kyoto_tower, 130),
    ("tofuku-ji", draw_tofuku_ji, 162),
]
