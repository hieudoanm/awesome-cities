"""Bespoke landmark portraits for Ciudad Juárez — registered into
BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.mexico_kit import mission_front, stadium_bowl

CITY_ID = "ciudad-juarez"


def draw_cathedral(c, x, base):
    """Cathedral of Ciudad Juárez: pale twin-towered frontier cathedral with
    a broad neoclassical pediment."""
    stone = rgb(206, 176, 122)
    tile = rgb(148, 82, 58)
    dark = shade(stone, 0.56)
    c.fill_rect(x - 8, base - 11, x + 8, base, stone)
    c.fill_poly([(x - 8, base - 11), (x, base - 16), (x + 8, base - 11)], stone)
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 2, base - 18, tx + 2, base, stone)
        c.fill_rect(tx - 1, base - 14, tx + 1, base - 10, INK)
        c.fill_poly([(tx - 2, base - 18), (tx, base - 23), (tx + 2, base - 18)], tile)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 10, base, x + 12, base, dark)


def draw_mision_guadalupe(c, x, base):
    """Misión de Guadalupe: old adobe mission church — simple shaped parapet,
    bell niche and thick desert walls."""
    mission_front(c, x, base, rgb(192, 138, 88))


def draw_museo_revolucion(c, x, base):
    """Museo de la Revolución en la Frontera: long horizontal modern museum
    with a dark glass band and angular entry block."""
    concrete = rgb(176, 162, 132)
    glass = rgb(62, 104, 124)
    dark = shade(concrete, 0.55)
    c.fill_rect(x - 14, base - 7, x + 14, base, concrete)
    c.fill_rect(x - 13, base - 7, x + 13, base - 4, glass)
    for wx in range(x - 11, x + 12, 4):
        c.line(wx, base - 7, wx, base - 4, shade(glass, 0.55))
    c.fill_poly([(x - 4, base - 7), (x + 2, base - 12), (x + 8, base - 7)], concrete)
    c.fill_rect(x - 1, base - 4, x + 2, base, INK)
    c.line(x - 14, base, x + 14, base, dark)


def draw_monumento_mexicanidad(c, x, base):
    """Monumento a la Mexicanidad: Juárez's giant ochre-red 'X' sculpture —
    two monumental crossing beams on a plaza base."""
    red = rgb(174, 68, 48)
    dark = shade(red, 0.55)
    # giant X made from paired strokes at pixel scale
    for off in (0, 1):
        c.line(x - 8 + off, base - 18, x + 8 + off, base - 1, red)
        c.line(x + 8 - off, base - 18, x - 8 - off, base - 1, red)
        c.line(x - 8 + off, base - 17, x + 8 + off, base, dark)
    c.fill_rect(x - 11, base - 2, x + 11, base, rgb(154, 132, 98))
    c.line(x - 11, base, x + 11, base, shade(rgb(154, 132, 98), 0.55))


def draw_estadio_olimpico(c, x, base):
    """Estadio Olímpico Benito Juárez: open concrete multi-use stadium bowl
    with repetitive exterior buttresses."""
    stadium_bowl(c, x, base, rgb(174, 164, 142), fins=True)


BESPOKE = {
    CITY_ID: [
        ("cathedral-of-ciudad-juarez", draw_cathedral, 20),
        ("mision-de-guadalupe", draw_mision_guadalupe, 56),
        ("museo-de-la-revolucion-en-la-frontera", draw_museo_revolucion, 94),
        ("monumento-a-la-mexicanidad", draw_monumento_mexicanidad, 128),
        ("estadio-olimpico-benito-juarez", draw_estadio_olimpico, 162),
    ]
}
