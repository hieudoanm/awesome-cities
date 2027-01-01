"""Bespoke landmark portraits for Kharkiv — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import orthodox, palace, stadium

CITY_ID = "kharkiv"


def draw_derzhprom(c, x, base):
    """Derzhprom: pioneering constructivist complex of interlocking concrete
    slabs and bridge links."""
    concrete = rgb(164, 158, 144)
    dark = shade(concrete, 0.55)
    c.fill_rect(x - 13, base - 17, x - 5, base, concrete)
    c.fill_rect(x - 3, base - 23, x + 5, base, concrete)
    c.fill_rect(x + 7, base - 15, x + 13, base, concrete)
    # aerial connecting bridges
    c.fill_rect(x - 6, base - 15, x - 3, base - 13, concrete)
    c.fill_rect(x + 5, base - 13, x + 7, base - 11, concrete)
    for yy in range(base - 20, base - 2, 5):
        c.line(x - 2, yy, x + 4, yy, dark)
    c.line(x - 13, base, x + 13, base, dark)


def draw_annunciation(c, x, base):
    """Annunciation Cathedral: striped Byzantine revival cathedral with tall
    central tower and bright domes."""
    stone = rgb(190, 126, 76)
    cream = rgb(218, 190, 132)
    orthodox(c, x, base, stone, GOLD, domes=3)
    for wx in (-5, 0, 5):
        c.line(x + wx, base - 10, x + wx, base, cream)
    c.fill_rect(x + 10, base - 22, x + 12, base, stone)


def draw_metalist(c, x, base):
    """Metalist Stadium: sweeping oval football bowl with layered pale roofline."""
    stadium(c, x, base, rgb(168, 168, 154), accent=rgb(216, 214, 200), fins=False)


def draw_pokrovsky(c, x, base):
    """Pokrovsky Monastery: pale Orthodox monastery church with clustered golden
    domes."""
    orthodox(c, x, base, rgb(210, 196, 164), GOLD, domes=4)


def draw_opera(c, x, base):
    """Kharkiv Opera Theatre: heavy modern-classical theater block with columned
    entry."""
    palace(c, x, base, rgb(190, 170, 130), width=28, height=9, columns=True, pediment=False)


BESPOKE = {
    CITY_ID: [
        ("derzhprom", draw_derzhprom, 20),
        ("annunciation-cathedral-kharkiv", draw_annunciation, 56),
        ("metalist-stadium", draw_metalist, 94),
        ("pokrovsky-monastery-kharkiv", draw_pokrovsky, 128),
        ("kharkiv-opera-theatre", draw_opera, 162),
    ]
}
