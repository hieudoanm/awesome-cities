"""Bespoke landmark portraits for Linyi."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.east_asia_kit import courtyard_house, memorial_column, modern_museum

CITY_ID = "linyi"


def draw_linyi_radio_and_television_tower(c, x, base):
    """Linyi Radio and Television Tower: soaring lattice dragon-like shaft and circular pod."""
    steel = rgb(168, 176, 172)
    dark = shade(steel, 0.55)
    c.fill_poly([(x - 4, base), (x - 1, base - 29), (x + 1, base - 29), (x + 4, base)], steel)
    for yy in range(base - 4, base - 25, -5):
        c.line(x - 3, yy, x + 3, yy - 4, dark)
        c.line(x + 3, yy, x - 3, yy - 4, dark)
    c.fill_ellipse(x, base - 25, 6, 3, steel)
    c.fill_ellipse(x, base - 25, 4, 2, INK)
    c.line(x, base - 29, x, base - 37, dark)
    c.set(x, base - 38, GOLD)


def draw_wang_xizhi_former_residence(c, x, base):
    """Wang Xizhi Former Residence: white-walled calligraphy courtyard beside an ink pond."""
    courtyard_house(c, x, base, width=25, wall=rgb(207, 201, 180), roof=rgb(72, 86, 82), hall=True)
    c.fill_ellipse(x - 9, base - 1, 4, 1, rgb(42, 105, 148))
    c.line(x + 7, base - 8, x + 11, base - 12, INK)


def draw_yinqueshan_han_tombs_bamboo_slips_museum(c, x, base):
    """Yinqueshan museum: long facade striped like unearthed bamboo writing slips."""
    body = rgb(164, 139, 94)
    c.fill_rect(x - 13, base - 9, x + 13, base, body)
    for sx in range(x - 11, x + 12, 3):
        c.line(sx, base - 9, sx, base, shade(body, 0.58))
    c.fill_rect(x - 14, base - 11, x + 14, base - 9, rgb(90, 79, 57))
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.line(x - 13, base, x + 13, base, shade(body, 0.55))


def draw_linyi_museum(c, x, base):
    """Linyi Museum: four stacked-book volumes forming the city's cultural landmark."""
    modern_museum(c, x, base, width=27, body=rgb(177, 174, 158), accent=rgb(75, 106, 120), mode="books")


def draw_menglianggu_battle_memorial_hall(c, x, base):
    """Menglianggu memorial: steep triangular shaft rising above stepped terraces."""
    memorial_column(c, x, base, stone=rgb(172, 168, 150), height=23, star=True)
    for side in (-1, 1):
        c.line(x + side * 5, base - 5, x + side * 12, base, rgb(172, 168, 150))


BESPOKE = {
    CITY_ID: [
        ("linyi-radio-and-television-tower", draw_linyi_radio_and_television_tower, 20),
        ("wang-xizhi-former-residence", draw_wang_xizhi_former_residence, 56),
        ("yinqueshan-han-tombs-bamboo-slips-museum", draw_yinqueshan_han_tombs_bamboo_slips_museum, 94),
        ("linyi-museum", draw_linyi_museum, 128),
        ("menglianggu-battle-memorial-hall", draw_menglianggu_battle_memorial_hall, 162),
    ]
}
