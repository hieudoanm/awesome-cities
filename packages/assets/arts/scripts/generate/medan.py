"""Bespoke landmark portraits for Medan."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import mosque, stadium
from generate.southeast_asia_kit import colonial_block, tiered_roof

CITY_ID = "medan"


def draw_maimun_palace(c, x, base):
    """Maimun Palace: yellow Malay royal facade with green roof, pointed
    arches and small central gable."""
    yellow = rgb(214, 170, 56)
    green = rgb(58, 126, 78)
    c.fill_rect(x - 12, base - 8, x + 12, base, yellow)
    for wx in range(x - 9, x + 10, 5):
        c.fill_rect(wx, base - 6, wx + 2, base - 2, INK)
        c.set(wx + 1, base - 7, INK)
    c.fill_rect(x - 4, base - 11, x + 4, base - 8, yellow)
    c.fill_poly([(x - 13, base - 8), (x, base - 13), (x + 13, base - 8)], green)
    c.line(x, base - 13, x, base - 16, GOLD)
    c.line(x - 12, base, x + 12, base, shade(yellow, 0.55))


def draw_grand_mosque(c, x, base):
    """Grand Mosque of Medan: Moorish octagonal mosque with dark domes and
    arcaded white walls."""
    mosque(c, x, base, rgb(216, 204, 172), minarets=2)
    for wx in (x - 5, x, x + 5):
        c.fill_rect(wx - 1, base - 6, wx + 1, base - 2, INK)


def draw_tjong_a_fie(c, x, base):
    """Tjong A Fie Mansion: pale green colonial-Chinese merchant mansion with
    shuttered windows and central pediment."""
    colonial_block(c, x, base, rgb(166, 184, 132), width=27, height=9, tower=True)


def draw_graha_maria(c, x, base):
    """Graha Maria Annai Velangkanni: colorful Indo-Mughal shrine tower with
    stacked balcony tiers and tiny domed crowns."""
    wall = rgb(198, 126, 72)
    trim = rgb(230, 205, 132)
    c.fill_rect(x - 5, base - 18, x + 5, base, wall)
    for yy, hw in ((base - 6, 6), (base - 11, 5), (base - 16, 4)):
        c.line(x - hw, yy, x + hw, yy, trim)
        tiered_roof(c, x, yy - 1, hw, rgb(132, 64, 52))
    paint_dome(c, x, base - 19, 3, rgb(116, 92, 148), shade(rgb(116, 92, 148), 0.58))
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)


def draw_teladan(c, x, base):
    """Teladan Stadium: aging open concrete football bowl."""
    stadium(c, x, base, rgb(166, 168, 150), fins=True)


BESPOKE = {
    CITY_ID: [
        ("maimun-palace", draw_maimun_palace, 20),
        ("grand-mosque-of-medan", draw_grand_mosque, 56),
        ("tjong-a-fie-mansion", draw_tjong_a_fie, 94),
        ("graha-maria-annai-velangkanni", draw_graha_maria, 128),
        ("teladan-stadium", draw_teladan, 162),
    ]
}
