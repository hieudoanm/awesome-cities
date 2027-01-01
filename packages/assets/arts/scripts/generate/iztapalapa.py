"""Bespoke landmark portraits for Iztapalapa — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.mexico_kit import colonial_church, mission_front, stadium_bowl

CITY_ID = "iztapalapa"


def draw_ermita_santa_cruz(c, x, base):
    """Ermita de la Santa Cruz: tiny hilltop mission chapel with shaped parapet
    and a simple cross."""
    mission_front(c, x, base, rgb(196, 152, 100))
    dark = shade(rgb(196, 152, 100), 0.45)
    c.line(x, base - 15, x, base - 20, dark)
    c.line(x - 2, base - 18, x + 2, base - 18, dark)


def draw_cabeza_juarez(c, x, base):
    """Museo Cabeza de Juárez: monumental stone head of Benito Juárez rising
    from a low museum plinth."""
    stone = rgb(176, 154, 118)
    dark = shade(stone, 0.5)
    # museum plinth
    c.fill_rect(x - 13, base - 5, x + 13, base, shade(stone, 0.78))
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    # stylized monumental head: hair mass, brow, nose and severe jaw
    c.fill_rect(x - 4, base - 16, x + 4, base - 6, stone)
    c.fill_rect(x - 5, base - 17, x + 5, base - 13, dark)
    c.set(x - 2, base - 12, INK)
    c.set(x + 2, base - 12, INK)
    c.line(x, base - 12, x + 1, base - 9, dark)
    c.fill_rect(x - 3, base - 8, x + 3, base - 6, stone)
    c.line(x - 3, base - 6, x + 3, base - 6, dark)
    c.line(x - 13, base, x + 13, base, dark)


def draw_san_lucas(c, x, base):
    """Templo de San Lucas: colonial parish church with twin warm-stone bell
    towers and a small central dome."""
    colonial_church(c, x, base, rgb(192, 148, 98), twin=True,
                    dome_color=rgb(142, 78, 56), spires=False)


def draw_estadio_neza(c, x, base):
    """Estadio Neza 86: familiar open concrete stadium bowl serving the eastern
    metropolitan area."""
    stadium_bowl(c, x, base, rgb(172, 164, 142), fins=True)


def draw_museo_culturas(c, x, base):
    """Museo de Culturas Populares: low modern folk museum with broad canopy,
    glass strip and bright geometric mural wall."""
    concrete = rgb(190, 176, 146)
    glass = rgb(66, 112, 132)
    ochre = rgb(204, 130, 56)
    dark = shade(concrete, 0.55)
    c.fill_rect(x - 14, base - 8, x + 14, base, concrete)
    c.fill_rect(x - 15, base - 10, x + 15, base - 8, dark)
    c.fill_rect(x - 11, base - 6, x + 2, base - 3, glass)
    c.fill_rect(x + 5, base - 7, x + 11, base - 2, ochre)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 14, base, x + 14, base, dark)


BESPOKE = {
    CITY_ID: [
        ("ermita-de-la-santa-cruz", draw_ermita_santa_cruz, 20),
        ("museo-cabeza-de-juarez", draw_cabeza_juarez, 56),
        ("templo-de-san-lucas", draw_san_lucas, 94),
        ("estadio-neza-86", draw_estadio_neza, 128),
        ("museo-de-culturas-populares", draw_museo_culturas, 162),
    ]
}
