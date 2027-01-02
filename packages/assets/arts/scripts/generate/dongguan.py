"""Bespoke landmark portraits for dongguan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,
    INK,
    GOLD,
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    ancient_town,
    city_wall,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_keyuan_garden(c, x, base):
    """Keyuan Garden: one of canton's four great gardens — white wall and
    dark tile pavilion by the pond, moon-gate in the garden wall."""
    white = rgb(244, 242, 236)
    dark = rgb(194, 192, 184)
    tile = rgb(84, 86, 92)
    water = rgb(96, 132, 164)
    # the pond — water at the foot
    c.fill_rect(x - 9, base - 1, x + 9, base, water)
    # white pavilion — hip roof over open posts
    c.fill_rect(x - 5, base - 4, x + 1, base - 1, white)
    c.fill_poly([(x - 6, base - 4), (x - 2, base - 7), (x + 2, base - 4)], tile)
    c.line(x - 6, base - 4, x - 2, base - 7, INK)
    c.line(x - 5, base - 4, x - 5, base - 1, dark)
    c.line(x + 1, base - 4, x + 1, base - 1, dark)
    # the moon-gate — round doorway in the garden wall
    c.fill_rect(x + 3, base - 4, x + 8, base - 1, white)
    c.fill_circle(x + 5, base - 2, 1, rgb(32, 34, 42))
    c.line(x + 3, base - 4, x + 8, base - 4, dark)


def draw_humen_fort(c, x, base):
    """Humen Fort: the opium war sea-battery — granite casemate ramparts
    crouched at the pearl mouth, gun embrasures facing the water."""
    granite = rgb(150, 144, 136)
    dark = rgb(110, 104, 98)
    sea = rgb(70, 110, 148)
    width = 20
    x0 = x - width // 2
    # the sea — water band before the guns
    c.fill_rect(x0, base - 1, x0 + width, base, sea)
    # granite rampart — battered sloped mass
    c.fill_poly([(x0 + 1, base - 1), (x0 + 3, base - 5), (x0 + width - 3, base - 5), (x0 + width - 1, base - 1)], granite)
    c.line(x0 + 3, base - 5, x0 + width - 3, base - 5, dark)
    # battlement teeth along the top
    for px in range(x0 + 3, x0 + width - 3, 3):
        c.fill_rect(px, base - 6, px + 1, base - 5, granite)
    # gun embrasures — dark square ports facing the water
    for px in range(x0 + 4, x0 + width - 3, 5):
        c.fill_rect(px, base - 3, px + 1, base - 2, INK)
    # one cannon muzzle hinting out
    c.line(x0 + width // 2, base - 4, x0 + width // 2 + 2, base - 3, INK)


def draw_opium_war_museum(c, x, base):
    """Opium War Museum: the memorial hall at humen — sober modern mass with
    a broken-wall fracture motif recalling the broken treaty era."""
    stone = rgb(196, 192, 184)
    dark = rgb(152, 148, 142)
    width = 16
    x0 = x - width // 2
    # sober mass — heavy stone block
    c.fill_rect(x0, base - 7, x0 + width, base, stone)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    # the fracture motif — jagged crack down the facade
    c.line(x0 + 6, base - 7, x0 + 7, base - 5, INK)
    c.line(x0 + 7, base - 5, x0 + 6, base - 3, INK)
    c.line(x0 + 6, base - 3, x0 + 8, base - 1, INK)
    # deep entry void at the crack's foot
    c.fill_rect(x0 + 7, base - 2, x0 + 9, base, INK)
    # slit windows flanking
    c.line(x0 + 2, base - 4, x0 + 4, base - 4, dark)
    c.line(x0 + width - 4, base - 4, x0 + width - 2, base - 4, dark)


def draw_dongguan_sports_centre(c, x, base):
    """Dongguan Sports Centre: the factory-city arena — blue-glass ring with
    white cantilevered canopy disc floating over the bowl."""
    glass = rgb(120, 170, 200)
    dark = rgb(84, 130, 160)
    white = rgb(236, 238, 240)
    width = 24
    x0 = x - width // 2
    # blue-glass ring — banded facade
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, glass)
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, dark)
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    # floating canopy disc — hovering ellipse separated from the ring
    c.fill_ellipse(x, base - 9, width // 2, 1, white)
    c.line(x0 + 1, base - 9, x0 + width - 1, base - 9, rgb(180, 182, 186))
    # slender pylons holding the disc
    for px in range(x0 + 5, x0 + width - 4, 6):
        c.line(px, base - 8, px, base - 5, rgb(180, 182, 186))


def draw_guanyin_temple(c, x, base):
    """Guanyin Temple: the zhangmutou guanyin mountain — white colossus of
    the compassion goddess crowning the forested hill, palms open."""
    white = rgb(244, 242, 236)
    dark = rgb(198, 196, 190)
    forest = rgb(80, 120, 80)
    # the forested hill — dark green mass
    c.fill_poly([(x - 9, base), (x - 4, base - 4), (x + 4, base - 4), (x + 9, base)], forest)
    # the white colossus — robed standing figure
    c.fill_poly([(x - 2, base - 4), (x - 1, base - 10), (x, base - 12), (x + 1, base - 10), (x + 2, base - 4)], white)
    c.line(x - 1, base - 10, x, base - 12, dark)
    # head
    c.fill_circle(x, base - 12, 0, white)
    # open palms — the blessing arms extending
    c.line(x - 2, base - 8, x - 4, base - 7, white)
    c.line(x + 2, base - 8, x + 4, base - 7, white)



BESPOKE = {
    "dongguan": [
        ("keyuan-garden", draw_keyuan_garden, 20),
        ("humen-fort", draw_humen_fort, 56),
        ("opium-war-museum", draw_opium_war_museum, 94),
        ("dongguan-sports-centre", draw_dongguan_sports_centre, 130),
        ("guanyin-temple", draw_guanyin_temple, 162),
    ]
}
