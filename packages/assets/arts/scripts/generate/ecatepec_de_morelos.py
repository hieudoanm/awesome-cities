"""Bespoke landmark portraits for Ecatepec de Morelos — registered into
BESPOKE_LANDMARKS."""

from generate.landmark_kit import INK, rgb, shade
from generate.mexico_kit import colonial_church, stadium_bowl

CITY_ID = "ecatepec-de-morelos"


def draw_catedral_sagrado(c, x, base):
    """Catedral del Sagrado Corazón de Jesús: monumental modern sanctuary —
    sweeping concrete shell, narrow tower and deep central portal."""
    concrete = rgb(190, 176, 144)
    dark = shade(concrete, 0.55)
    # broad ascending shell made of stepped planes
    c.fill_rect(x - 10, base - 8, x + 10, base, concrete)
    c.fill_poly([(x - 10, base - 8), (x - 3, base - 17), (x + 10, base - 8),
                 (x + 10, base), (x - 10, base)], concrete)
    c.line(x - 3, base - 17, x + 10, base - 8, dark)
    # slender detached bell tower
    c.fill_rect(x + 12, base - 20, x + 14, base, concrete)
    c.fill_rect(x + 12, base - 16, x + 14, base - 12, INK)
    c.fill_rect(x - 2, base - 6, x + 2, base, INK)
    c.line(x - 10, base, x + 14, base, dark)


def draw_casa_morelos(c, x, base):
    """Casa de Morelos: low colonial museum house with plaster walls, repeated
    arches and a tiled roofline."""
    plaster = rgb(210, 170, 112)
    tile = rgb(142, 76, 54)
    dark = shade(plaster, 0.55)
    c.fill_rect(x - 13, base - 8, x + 13, base, plaster)
    c.fill_rect(x - 14, base - 10, x + 14, base - 8, tile)
    for ax in range(x - 10, x + 11, 5):
        c.fill_rect(ax, base - 6, ax + 2, base, INK)
        c.set(ax, base - 7, INK)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.line(x - 14, base, x + 14, base, dark)


def draw_estadio_neza(c, x, base):
    """Estadio Neza 86: open concrete athletics/football bowl with rhythmic
    exterior supports."""
    stadium_bowl(c, x, base, rgb(170, 162, 142), fins=True)


def draw_san_cristobal(c, x, base):
    """Templo de San Cristóbal: colonial parish church with warm stone facade,
    twin low towers and tiled caps."""
    colonial_church(c, x, base, rgb(190, 144, 96), twin=True,
                    dome_color=rgb(132, 72, 54), spires=False)


def draw_museo_cultura(c, x, base):
    """Museo Casa de la Cultura: modest modern cultural hall — flat roof,
    mural-like colored panels and a recessed entrance."""
    concrete = rgb(188, 174, 142)
    mural_red = rgb(158, 64, 54)
    mural_blue = rgb(58, 110, 132)
    dark = shade(concrete, 0.55)
    c.fill_rect(x - 13, base - 9, x + 13, base, concrete)
    c.fill_rect(x - 14, base - 10, x + 14, base - 9, dark)
    c.fill_rect(x - 10, base - 6, x - 4, base - 2, mural_red)
    c.fill_rect(x + 4, base - 6, x + 10, base - 2, mural_blue)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 13, base, x + 13, base, dark)


BESPOKE = {
    CITY_ID: [
        ("catedral-del-sagrado-corazon-de-jesus", draw_catedral_sagrado, 20),
        ("casa-de-morelos", draw_casa_morelos, 56),
        ("estadio-neza-86", draw_estadio_neza, 94),
        ("templo-de-san-cristobal", draw_san_cristobal, 128),
        ("museo-casa-de-la-cultura", draw_museo_cultura, 162),
    ]
}
