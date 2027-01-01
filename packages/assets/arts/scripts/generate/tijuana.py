"""Bespoke landmark portraits for Tijuana — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.mexico_kit import mission_front, stadium_bowl

CITY_ID = "tijuana"


def draw_cathedral(c, x, base):
    """Tijuana Cathedral: compact twin-towered stone cathedral with a plain
    gabled nave and tiny central dome."""
    stone = rgb(196, 166, 118)
    tile = rgb(148, 84, 60)
    dark = shade(stone, 0.56)
    c.fill_rect(x - 8, base - 11, x + 8, base, stone)
    c.fill_poly([(x - 7, base - 11), (x, base - 16), (x + 7, base - 11)], stone)
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 2, base - 19, tx + 2, base, stone)
        c.fill_rect(tx - 1, base - 14, tx + 1, base - 10, INK)
        c.fill_poly([(tx - 2, base - 19), (tx, base - 24), (tx + 2, base - 19)], tile)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 10, base, x + 12, base, dark)


def draw_cecut(c, x, base):
    """Centro Cultural Tijuana: the unmistakable spherical 'La Bola' IMAX
    theater beside a low angular cultural building."""
    concrete = rgb(190, 170, 132)
    sphere = rgb(204, 188, 148)
    dark = shade(concrete, 0.55)
    # great spherical volume
    c.fill_circle(x - 5, base - 9, 8, sphere)
    c.line(x - 11, base - 9, x + 1, base - 9, shade(sphere, 0.7))
    # wedge-like adjoining gallery
    c.fill_poly([(x + 1, base - 5), (x + 13, base - 9), (x + 13, base),
                 (x - 1, base)], concrete)
    c.line(x + 1, base - 5, x + 13, base - 9, dark)
    c.fill_rect(x + 4, base - 5, x + 8, base, INK)
    c.line(x - 13, base, x + 13, base, dark)


def draw_estadio_caliente(c, x, base):
    """Estadio Caliente: steep modern football bowl wrapped by bold diagonal
    red-grey cladding panels."""
    concrete = rgb(150, 150, 142)
    red = rgb(154, 48, 52)
    stadium_bowl(c, x, base, concrete, fins=False)
    for fx in range(x - 12, x + 13, 6):
        c.line(fx, base - 8, fx + 4, base - 1, red)
        c.line(fx + 1, base - 8, fx + 5, base - 1, shade(red, 0.62))


def draw_arco_reloj(c, x, base):
    """Arco del Reloj: downtown Tijuana's huge steel arch spanning the street,
    with a clock suspended at its center."""
    metal = rgb(104, 112, 116)
    dark = shade(metal, 0.55)
    # broad inverted-U arch
    c.line(x - 12, base, x - 12, base - 15, metal)
    c.line(x + 12, base, x + 12, base - 15, metal)
    c.line(x - 12, base - 15, x - 7, base - 20, metal)
    c.line(x + 12, base - 15, x + 7, base - 20, metal)
    c.line(x - 7, base - 20, x + 7, base - 20, metal)
    c.line(x - 12, base - 15, x - 7, base - 20, dark)
    # hanging round clock
    c.line(x, base - 20, x, base - 15, metal)
    c.fill_circle(x, base - 13, 3, GOLD)
    c.set(x, base - 13, INK)
    c.line(x - 12, base, x + 12, base, dark)


def draw_mision_guadalupe(c, x, base):
    """Misión de Guadalupe: simple borderland adobe mission facade with shaped
    parapet and small bell opening."""
    mission_front(c, x, base, rgb(198, 146, 94))
    # timber cross rising from the parapet
    adobe = rgb(198, 146, 94)
    dark = shade(adobe, 0.45)
    c.line(x, base - 15, x, base - 20, dark)
    c.line(x - 2, base - 18, x + 2, base - 18, dark)


BESPOKE = {
    CITY_ID: [
        ("tijuana-cathedral", draw_cathedral, 20),
        ("centro-cultural-tijuana", draw_cecut, 56),
        ("estadio-caliente", draw_estadio_caliente, 94),
        ("arco-del-reloj", draw_arco_reloj, 128),
        ("mision-de-guadalupe", draw_mision_guadalupe, 162),
    ]
}
