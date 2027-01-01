"""Bespoke landmark portraits for Santiago de Querétaro — registered into
BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.mexico_kit import neoclassical_front, stadium_bowl

CITY_ID = "santiago-de-queretaro"


def draw_aqueduct(c, x, base):
    """Aqueduct of Querétaro: the city's supreme silhouette — a rhythmic chain
    of tall pink stone arches."""
    stone = rgb(188, 128, 96)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 15, base - 13, x + 15, base - 11, stone)
    c.line(x - 15, base - 13, x + 15, base - 13, dark)
    # four repeated tall round arches at sprite scale
    for px in range(x - 15, x + 15, 8):
        c.fill_rect(px, base - 11, px + 2, base, stone)
    for ax in (x - 11, x - 4, x + 3, x + 10):
        c.fill_rect(ax, base - 6, ax + 2, base, INK)
        c.set(ax, base - 7, INK)
        c.set(ax + 1, base - 8, INK)
        c.set(ax + 2, base - 7, INK)
    c.line(x - 15, base, x + 15, base, dark)


def draw_santa_rosa(c, x, base):
    """Santa Rosa de Viterbo: exuberant baroque church with ornate facade,
    single tower and tiled dome."""
    stone = rgb(198, 150, 100)
    tile = rgb(156, 84, 62)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 8, base - 11, x + 8, base, stone)
    c.fill_poly([(x - 7, base - 11), (x, base - 17), (x + 7, base - 11)], stone)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    # single richly stacked tower
    c.fill_rect(x + 7, base - 22, x + 11, base, stone)
    for yy in (base - 17, base - 13):
        c.fill_rect(x + 8, yy, x + 10, yy + 2, INK)
    c.fill_poly([(x + 7, base - 22), (x + 9, base - 27), (x + 11, base - 22)], tile)
    # small tiled dome behind facade
    c.fill_rect(x - 3, base - 17, x + 1, base - 14, stone)
    paint_dome(c, x - 1, base - 17, 3, tile, shade(tile, 0.55))
    c.line(x - 8, base, x + 11, base, dark)


def draw_teatro_republica(c, x, base):
    """Teatro de la República: formal neoclassical theater front with columned
    portico and restrained triangular pediment."""
    neoclassical_front(c, x, base, rgb(204, 178, 134), width=27, height=8)


def draw_cerro_campanas(c, x, base):
    """Cerro de las Campanas: the rounded memorial hill crowned by its small
    chapel/monument and dense trees."""
    hill = rgb(92, 122, 76)
    stone = rgb(184, 158, 116)
    dark = shade(stone, 0.58)
    # domed green hill
    c.fill_poly([(x - 14, base), (x - 9, base - 5), (x - 3, base - 7),
                 (x + 4, base - 7), (x + 10, base - 4), (x + 14, base)], hill)
    for tx in (x - 9, x - 5, x + 7):
        c.fill_circle(tx, base - 5, 2, shade(hill, 0.72))
    # tiny neoclassical memorial chapel on the crest
    c.fill_rect(x - 2, base - 12, x + 3, base - 7, stone)
    c.fill_poly([(x - 3, base - 12), (x, base - 15), (x + 4, base - 12)], stone)
    c.fill_rect(x, base - 10, x + 1, base - 7, INK)
    c.line(x - 3, base - 7, x + 4, base - 7, dark)


def draw_estadio_corregidora(c, x, base):
    """Estadio Corregidora: compact concrete football bowl with repetitive
    exterior buttresses and open dark rim."""
    stadium_bowl(c, x, base, rgb(166, 158, 142), fins=True)


BESPOKE = {
    CITY_ID: [
        ("aqueduct-of-queretaro", draw_aqueduct, 20),
        ("templo-de-santa-rosa-de-viterbo", draw_santa_rosa, 56),
        ("teatro-de-la-republica", draw_teatro_republica, 94),
        ("cerro-de-las-campanas", draw_cerro_campanas, 128),
        ("estadio-corregidora", draw_estadio_corregidora, 162),
    ]
}
