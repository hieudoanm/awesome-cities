"""Bespoke landmark portraits for Semarang."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import stadium
from generate.southeast_asia_kit import chinese_temple, colonial_block, tiered_roof

CITY_ID = "semarang"


def draw_lawang_sewu(c, x, base):
    """Lawang Sewu: white Dutch colonial 'thousand doors' building with twin
    dark polygonal corner towers."""
    stone = rgb(218, 212, 194)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 12, base - 9, x + 12, base, stone)
    for wx in range(x - 9, x + 10, 5):
        c.fill_rect(wx, base - 6, wx + 1, base - 2, INK)
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 2, base - 15, tx + 2, base, stone)
        c.fill_poly([(tx - 3, base - 15), (tx, base - 20), (tx + 3, base - 15)], rgb(92, 84, 76))
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 12, base, x + 12, base, dark)


def draw_great_mosque_central_java(c, x, base):
    """Great Mosque of Central Java: broad pyramidal prayer hall surrounded by
    six giant courtyard umbrellas and tall minarets."""
    stone = rgb(214, 204, 178)
    dark = shade(stone, 0.56)
    c.fill_rect(x - 10, base - 7, x + 10, base, stone)
    c.fill_poly([(x - 8, base - 7), (x, base - 15), (x + 8, base - 7)], rgb(108, 94, 72))
    for ox in (-13, 13):
        c.line(x + ox, base, x + ox, base - 8, dark)
        c.fill_poly([(x + ox - 3, base - 8), (x + ox, base - 12), (x + ox + 3, base - 8)], stone)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.line(x - 10, base, x + 10, base, dark)


def draw_sam_poo_kong(c, x, base):
    """Sam Poo Kong Temple: monumental red Chinese temple gate beneath sweeping
    green tiered roofs."""
    chinese_temple(c, x, base, rgb(178, 52, 42), rgb(48, 122, 82))
    tiered_roof(c, x, base - 13, 7, rgb(48, 122, 82))


def draw_blenduk_church(c, x, base):
    """Blenduk Church: white octagonal Protestant church dominated by a broad
    copper dome."""
    stone = rgb(222, 216, 198)
    copper = rgb(118, 92, 64)
    c.fill_rect(x - 8, base - 9, x + 8, base, stone)
    c.fill_poly([(x - 8, base - 9), (x - 5, base - 12), (x + 5, base - 12), (x + 8, base - 9)], stone)
    paint_dome(c, x, base - 12, 6, copper, shade(copper, 0.56))
    c.line(x, base - 20, x, base - 22, GOLD)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 8, base, x + 8, base, shade(stone, 0.56))


def draw_jatidiri(c, x, base):
    """Jatidiri Stadium: modern concrete bowl with strong vertical fin rhythm."""
    stadium(c, x, base, rgb(172, 174, 160), fins=True)


BESPOKE = {
    CITY_ID: [
        ("lawang-sewu", draw_lawang_sewu, 20),
        ("great-mosque-of-central-java", draw_great_mosque_central_java, 56),
        ("sam-poo-kong-temple", draw_sam_poo_kong, 94),
        ("blenduk-church-semarang", draw_blenduk_church, 128),
        ("jatidiri-stadium", draw_jatidiri, 162),
    ]
}
