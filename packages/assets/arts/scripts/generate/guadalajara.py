"""Bespoke landmark portraits for Guadalajara — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.mexico_kit import neoclassical_front

CITY_ID = "guadalajara"


def draw_cathedral(c, x, base):
    """Guadalajara Cathedral: heavy stone facade, twin towers and the two
    unmistakable yellow-tiled neo-Gothic spires."""
    stone = rgb(184, 150, 104)
    dark = shade(stone, 0.58)
    yellow = rgb(214, 166, 60)
    c.fill_rect(x - 10, base - 11, x + 10, base, stone)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.fill_circle(x, base - 10, 2, INK)
    for tx in (x - 11, x + 11):
        c.fill_rect(tx - 2, base - 20, tx + 2, base, stone)
        c.fill_rect(tx - 1, base - 15, tx + 1, base - 11, INK)
        # tiled needle spire, the cathedral's signature
        c.fill_poly([(tx - 2, base - 20), (tx, base - 31), (tx + 2, base - 20)], yellow)
        c.line(tx, base - 31, tx, base - 20, shade(yellow, 0.60))
        c.set(tx, base - 32, GOLD)
    c.line(x - 10, base, x + 10, base, dark)


def draw_hospicio_cabanas(c, x, base):
    """Hospicio Cabañas: vast neoclassical hospice — long colonnaded front,
    low wings and the central chapel dome on a high drum."""
    stone = rgb(210, 188, 148)
    dark = shade(stone, 0.62)
    c.fill_rect(x - 15, base - 8, x + 15, base, stone)
    for wx in range(x - 12, x + 13, 3):
        c.line(wx, base - 6, wx, base - 1, dark)
    c.fill_rect(x - 5, base - 11, x + 5, base, stone)
    c.fill_poly([(x - 6, base - 11), (x, base - 15), (x + 6, base - 11)], stone)
    c.fill_rect(x - 3, base - 17, x + 3, base - 11, stone)
    paint_dome(c, x, base - 17, 5, stone, dark)
    c.line(x, base - 23, x, base - 25, GOLD)


def draw_teatro_degollado(c, x, base):
    """Teatro Degollado: neoclassical theater with Corinthian column screen
    and the sculptural Apollo pediment."""
    stone = rgb(198, 176, 136)
    neoclassical_front(c, x, base, stone, width=25, height=8)
    # sculptural crown on the pediment apex
    c.line(x, base - 15, x, base - 17, GOLD)
    c.set(x - 1, base - 18, GOLD)
    c.set(x + 1, base - 18, GOLD)


def draw_rotonda(c, x, base):
    """Rotonda de los Jaliscienses Ilustres: circular neoclassical peristyle —
    a ring of fluted columns around an open center."""
    stone = rgb(204, 184, 148)
    dark = shade(stone, 0.60)
    # stepped circular plinth
    c.fill_rect(x - 11, base - 2, x + 11, base, stone)
    c.fill_rect(x - 9, base - 3, x + 9, base - 2, dark)
    # curved entablature ring and open column screen
    c.fill_rect(x - 10, base - 12, x + 10, base - 10, stone)
    for wx in range(x - 9, x + 10, 3):
        c.line(wx, base - 10, wx, base - 3, stone)
        c.line(wx + 1, base - 10, wx + 1, base - 3, INK)
    # central funerary urn silhouette
    c.fill_rect(x - 1, base - 7, x + 1, base - 4, dark)
    c.fill_poly([(x - 2, base - 7), (x, base - 9), (x + 2, base - 7)], dark)


def draw_minerva_fountain(c, x, base):
    """Minerva Fountain: great circular traffic-circle basin with the bronze
    helmeted goddess standing on its tall central pedestal."""
    stone = rgb(178, 170, 150)
    bronze = rgb(82, 96, 78)
    water = rgb(70, 150, 188)
    # elliptical fountain rim and water
    c.fill_ellipse(x, base - 1, 14, 4, stone)
    c.fill_ellipse(x, base - 2, 11, 3, water)
    # pedestal rising from the basin
    c.fill_rect(x - 2, base - 12, x + 2, base - 3, stone)
    c.fill_rect(x - 3, base - 14, x + 3, base - 12, stone)
    # tiny Minerva figure: helmet, raised spear and shield
    c.fill_rect(x - 1, base - 20, x + 1, base - 14, bronze)
    c.set(x, base - 21, bronze)
    c.line(x + 1, base - 19, x + 5, base - 24, bronze)
    c.fill_circle(x - 2, base - 17, 2, bronze)


BESPOKE = {
    CITY_ID: [
        ("guadalajara-cathedral", draw_cathedral, 20),
        ("hospicio-cabanas", draw_hospicio_cabanas, 56),
        ("teatro-degollado", draw_teatro_degollado, 94),
        ("rotonda-de-los-jaliscienses-ilustres", draw_rotonda, 128),
        ("minerva-fountain", draw_minerva_fountain, 162),
    ]
}
