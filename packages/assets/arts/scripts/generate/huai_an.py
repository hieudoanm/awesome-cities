"""Bespoke landmark portraits for huai-an — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,
    INK,
    GOLD,
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    ancient_town,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_ciyun_temple_huai_an(c, x, base):
    """Ciyun Temple: the grand-canal monastery — ochre halls by the water,
    slender brick pagoda rising over the wharf roofs."""
    ochre = rgb(200, 150, 90)
    dark = rgb(156, 110, 62)
    roof = rgb(88, 90, 96)
    brick = rgb(172, 120, 84)
    water = rgb(96, 132, 164)
    # canal water strip
    c.fill_rect(x - 8, base - 1, x + 8, base, water)
    # the canal-side hall
    c.fill_rect(x - 6, base - 4, x - 1, base - 1, ochre)
    c.fill_poly([(x - 7, base - 4), (x - 4, base - 6), (x, base - 4)], roof)
    c.line(x - 7, base - 4, x - 4, base - 6, INK)
    # the slender brick pagoda — four tapering tiers
    for tier in range(4):
        tw = 2 - tier // 2
        ty = base - 4 - tier * 3
        c.fill_rect(x + 3 - tw, ty - 2, x + 3 + tw, ty, brick)
        c.fill_poly([(x + 2 - tw, ty - 2), (x + 3, ty - 3), (x + 4 + tw, ty - 2)], roof)
    c.line(x + 3, base - 15, x + 3, base - 16, GOLD)


def draw_qing_yan_garden(c, x, base):
    """Qing Yan Garden: the qianlong-era riverside garden — zigzag gallery
    roofs in white and grey tile, lotus pond, scholar-rock pinnacle."""
    white = rgb(244, 242, 236)
    dark = rgb(194, 192, 184)
    tile = rgb(84, 86, 92)
    water = rgb(96, 132, 164)
    rock = rgb(140, 136, 130)
    # lotus pond strip
    c.fill_rect(x - 9, base - 1, x + 9, base, water)
    # zigzag gallery — stepped white walls with tile caps turning twice
    c.fill_rect(x - 7, base - 3, x - 3, base - 1, white)
    c.fill_poly([(x - 8, base - 3), (x - 5, base - 5), (x - 2, base - 3)], tile)
    c.fill_rect(x - 1, base - 3, x + 3, base - 1, white)
    c.fill_poly([(x - 2, base - 3), (x + 1, base - 5), (x + 4, base - 3)], tile)
    c.line(x - 2, base - 3, x + 1, base - 5, INK)
    # scholar-rock pinnacle — the gnarled vertical stone
    c.fill_poly([(x + 6, base - 1), (x + 5, base - 7), (x + 7, base - 8), (x + 8, base - 4), (x + 8, base - 1)], rock)
    c.line(x + 5, base - 7, x + 7, base - 8, dark)


def draw_huai_an_museum(c, x, base):
    """Huai'an Museum: the canal-city museum — bronze-toned ding-vessel mass,
    four squat legs of a ritual cauldron made building."""
    bronze = rgb(150, 110, 70)
    dark = rgb(112, 80, 48)
    width = 14
    x0 = x - width // 2
    # the ding body — cauldron mass tapering slightly upward
    c.fill_poly([(x0, base - 3), (x0 + 1, base - 8), (x0 + width - 1, base - 8), (x0 + width, base - 3)], bronze)
    c.line(x0 + 1, base - 8, x0 + width - 1, base - 8, dark)
    # banded frieze — the archaic register lines
    c.line(x0 + 1, base - 6, x0 + width - 1, base - 6, dark)
    c.line(x0 + 1, base - 4, x0 + width - 1, base - 4, dark)
    # four squat legs — the ritual cauldron stance
    for px in (x0 + 1, x0 + 4, x0 + width - 4, x0 + width - 1):
        c.fill_rect(px, base - 3, px + 1, base, bronze)
    # twin ear handles on the rim
    c.fill_rect(x0 + 2, base - 10, x0 + 3, base - 8, bronze)
    c.fill_rect(x0 + width - 3, base - 10, x0 + width - 2, base - 8, bronze)


def draw_huai_an_stadium(c, x, base):
    """Huai'an Stadium: the canal-city arena — ring with twin crescent shell
    roofs meeting over the side stands, open end gaps."""
    white = rgb(232, 234, 236)
    dark = rgb(176, 178, 182)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, rgb(130, 136, 142))
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    # twin crescents — meeting in the middle over each side
    c.fill_poly([(x0 + 2, base - 4), (x0 + 5, base - 9), (x0 + 12, base - 6), (x0 + 12, base - 4)], white)
    c.fill_poly([(x0 + width - 2, base - 4), (x0 + width - 5, base - 9), (x0 + width - 12, base - 6), (x0 + width - 12, base - 4)], white)
    c.line(x0 + 5, base - 9, x0 + 12, base - 6, dark)
    c.line(x0 + width - 5, base - 9, x0 + width - 12, base - 6, dark)
    # open end gap — the dark notch mid-ring
    c.fill_rect(x0 + width // 2 - 1, base - 4, x0 + width // 2 + 1, base - 3, rgb(32, 34, 42))


def draw_zhou_enlai_memorial_hall(c, x, base):
    """Zhou Enlai Memorial Hall: the statesman's birthplace memorial — solemn
    symmetrical hall behind a still reflecting pool, white marble dignity."""
    white = rgb(238, 236, 230)
    dark = rgb(188, 186, 180)
    water = rgb(110, 140, 168)
    width = 18
    x0 = x - width // 2
    # the reflecting pool — still water foreground
    c.fill_rect(x0 - 1, base - 1, x0 + width + 1, base, water)
    # solemn symmetrical hall — central block with flanking lower wings
    c.fill_rect(x - 3, base - 7, x + 3, base - 1, white)
    c.fill_rect(x0, base - 4, x - 3, base - 1, white)
    c.fill_rect(x + 3, base - 4, x0 + width, base - 1, white)
    c.line(x - 3, base - 7, x + 3, base - 7, dark)
    # shallow roof slabs — restrained horizontal lines
    c.fill_rect(x - 4, base - 8, x + 4, base - 7, white)
    c.line(x - 4, base - 8, x + 4, base - 8, dark)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    # tall central entry void
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, INK)



BESPOKE = {
    "huai-an": [
        ("ciyun-temple", draw_ciyun_temple_huai_an, 20),
        ("qing-yan-garden", draw_qing_yan_garden, 56),
        ("huai-an-museum", draw_huai_an_museum, 94),
        ("huai-an-stadium", draw_huai_an_stadium, 130),
        ("zhou-enlai-memorial-hall", draw_zhou_enlai_memorial_hall, 162),
    ]
}
