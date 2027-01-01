"""Bespoke landmark portraits for Puebla — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.mexico_kit import colonial_church, stadium_bowl

CITY_ID = "puebla"


def draw_cathedral(c, x, base):
    """Puebla Cathedral: austere grey stone basilica, twin tall bell towers
    and a broad tiled central dome."""
    colonial_church(c, x, base, rgb(166, 146, 116), twin=True,
                    dome_color=rgb(128, 96, 72), spires=False)
    # Puebla's towers are exceptionally tall and slender
    for tx in (x - 11, x + 11):
        c.fill_rect(tx - 1, base - 25, tx + 1, base - 17, rgb(166, 146, 116))
        c.fill_rect(tx - 1, base - 23, tx + 1, base - 20, INK)


def draw_capilla_rosario(c, x, base):
    """Capilla del Rosario: gilded baroque domed chapel — tiled dome, ornate
    curved facade and dense gold interior glow."""
    stone = rgb(196, 158, 102)
    tile = rgb(158, 94, 62)
    dark = shade(stone, 0.58)
    c.fill_rect(x - 10, base - 9, x + 10, base, stone)
    # baroque curved/segmented gable
    c.fill_poly([(x - 8, base - 9), (x - 5, base - 13), (x - 2, base - 12),
                 (x, base - 16), (x + 2, base - 12), (x + 5, base - 13),
                 (x + 8, base - 9)], stone)
    c.fill_rect(x - 2, base - 5, x + 2, base, GOLD)
    c.set(x, base - 6, GOLD)
    c.fill_rect(x - 3, base - 16, x + 3, base - 13, stone)
    paint_dome(c, x, base - 16, 5, tile, shade(tile, 0.56))
    c.line(x, base - 22, x, base - 24, GOLD)
    c.line(x - 10, base, x + 10, base, dark)


def draw_biblioteca(c, x, base):
    """Biblioteca Palafoxiana: long colonial stone library front with rhythmic
    arched windows and a quiet central pediment."""
    stone = rgb(204, 174, 124)
    dark = shade(stone, 0.58)
    c.fill_rect(x - 14, base - 9, x + 14, base, stone)
    for wx in range(x - 11, x + 12, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 2, INK)
        c.set(wx, base - 7, INK)
    c.fill_rect(x - 4, base - 12, x + 4, base, stone)
    c.fill_poly([(x - 5, base - 12), (x, base - 15), (x + 5, base - 12)], stone)
    c.line(x - 14, base, x + 14, base, dark)


def draw_fort_loreto(c, x, base):
    """Fort of Loreto: hilltop stone fort — thick crenellated ramparts,
    bastioned corners and a small chapel-like central block."""
    stone = rgb(156, 128, 92)
    dark = shade(stone, 0.54)
    c.fill_poly([(x - 14, base), (x - 10, base - 5), (x + 10, base - 5),
                 (x + 14, base)], dark)
    c.fill_rect(x - 12, base - 10, x + 12, base - 4, stone)
    for bx in range(x - 11, x + 12, 3):
        c.set(bx, base - 11, stone)
    for tx in (x - 12, x + 12):
        c.fill_rect(tx - 1, base - 13, tx + 2, base - 4, stone)
    c.fill_rect(x - 3, base - 15, x + 3, base - 10, stone)
    c.fill_poly([(x - 3, base - 15), (x, base - 18), (x + 3, base - 15)], dark)


def draw_estadio_cuauhtemoc(c, x, base):
    """Estadio Cuauhtémoc: modernized bowl wrapped in a dramatic white tensile
    shell with sweeping sloped panels."""
    concrete = rgb(154, 154, 146)
    white = rgb(226, 224, 212)
    stadium_bowl(c, x, base, concrete, roof=white, fins=False)
    # angular fabric petals sweeping down over the facade
    for fx in range(x - 13, x + 13, 5):
        c.line(fx, base - 12, fx + 4, base - 2, white)
        c.line(fx + 4, base - 12, fx + 1, base - 2, shade(white, 0.65))


BESPOKE = {
    CITY_ID: [
        ("puebla-cathedral", draw_cathedral, 20),
        ("capilla-del-rosario", draw_capilla_rosario, 56),
        ("biblioteca-palafoxiana", draw_biblioteca, 94),
        ("fort-of-loreto", draw_fort_loreto, 128),
        ("estadio-cuauhtemoc", draw_estadio_cuauhtemoc, 162),
    ]
}
