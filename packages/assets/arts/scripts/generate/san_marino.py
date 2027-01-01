"""Bespoke landmark portraits for San Marino — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import cathedral, palace

CITY_ID = "san-marino"


def rock_tower(c, x, base, height=19, shift=0):
    stone = rgb(174, 158, 124)
    rock = rgb(112, 104, 90)
    dark = shade(stone, 0.52)
    c.fill_poly([(x - 11, base), (x - 5, base - 5), (x + 5, base - 6),
                 (x + 11, base)], rock)
    c.fill_rect(x + shift - 3, base - height, x + shift + 3, base - 5, stone)
    for bx in range(x + shift - 2, x + shift + 3, 2):
        c.set(bx, base - height - 1, stone)
    c.fill_rect(x + shift - 1, base - height + 4, x + shift + 1, base - height + 8, INK)
    c.line(x + shift - 3, base - 5, x + shift + 3, base - 5, dark)


def draw_guaita(c, x, base):
    """Guaita: the first tower of San Marino rising sheer from Monte Titano rock."""
    rock_tower(c, x, base, height=21)


def draw_cesta(c, x, base):
    """Cesta Tower: second, taller lookout tower perched on the mountain ridge."""
    rock_tower(c, x, base, height=24)
    c.fill_poly([(x - 4, base - 24), (x, base - 28), (x + 4, base - 24)], shade(rgb(174, 158, 124), 0.52))


def draw_palazzo(c, x, base):
    """Palazzo Pubblico: neo-Gothic public palace with crenellated front and
    central clock tower."""
    stone = rgb(190, 166, 122)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 11, base - 10, x + 11, base, stone)
    for bx in range(x - 10, x + 11, 3):
        c.set(bx, base - 11, stone)
    c.fill_rect(x - 2, base - 20, x + 2, base, stone)
    c.fill_circle(x, base - 14, 2, rgb(232, 224, 190))
    c.set(x, base - 14, INK)
    c.fill_poly([(x - 2, base - 20), (x, base - 25), (x + 2, base - 20)], dark)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.line(x - 11, base, x + 11, base, dark)


def draw_basilica(c, x, base):
    """Basilica di San Marino: pale neoclassical basilica with columned portico."""
    palace(c, x, base, rgb(210, 198, 170), width=25, height=9, columns=True, pediment=True)


def draw_montale(c, x, base):
    """Montale Tower: smallest, narrowest medieval watchtower on the rocky crest."""
    rock_tower(c, x, base, height=18)


BESPOKE = {
    CITY_ID: [
        ("guaita", draw_guaita, 20),
        ("cesta-tower", draw_cesta, 56),
        ("palazzo-pubblico-san-marino", draw_palazzo, 94),
        ("basilica-di-san-marino", draw_basilica, 128),
        ("montale-tower", draw_montale, 162),
    ]
}
