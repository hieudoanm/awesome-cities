"""Bespoke landmark portraits for Medellin — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_medellin_cathedral(c, x, base):
    """Medellin Cathedral: the vast brick romanesque basilica on the
    Parque Bolivar — one of the largest brick churches on earth, twin
    heavy towers, round-arched arcading everywhere."""
    brick = rgb(170, 116, 82)
    dark = rgb(132, 84, 56)
    c.fill_rect(x - 10, base - 10, x + 10, base, brick)
    c.line(x - 10, base - 10, x + 10, base - 10, dark)
    c.line(x - 10, base, x + 10, base, dark)
    # twin heavy romanesque towers
    for tx in (x - 10, x + 7):
        c.fill_rect(tx, base - 15, tx + 3, base, brick)
        c.fill_rect(tx, base - 13, tx + 1, base - 10, INK)
        c.set(tx + 1, base - 16, dark)
        c.line(tx - 1, base - 15, tx + 4, base - 15, dark)
    # round-arched arcading across the facade
    for wx in range(x - 6, x + 7, 3):
        if abs(wx - x) < 1:
            continue
        c.fill_rect(wx, base - 5, wx + 1, base - 3, INK)
        c.set(wx, base - 6, INK)
    # great central arch portal
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 1, base - 5, INK)
    c.set(x + 1, base - 5, INK)
    # rose window
    c.fill_circle(x, base - 8, 1, INK)


def draw_estadio_atanasio(c, x, base):
    """Estadio Atanasio Girardot: Medellin's big football bowl — steep
    continuous ring, roofed main stand, valley-light pylons."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 15, base - 7, x + 15, base, concrete)
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    c.line(x - 15, base - 4, x + 15, base - 4, dark)
    c.fill_rect(x - 13, base - 10, x + 3, base - 8, rgb(218, 212, 200))
    c.line(x - 13, base - 10, x + 3, base - 10, dark)
    for fx in (x - 17, x + 17):
        c.line(fx, base, fx, base - 15, dark)
        c.fill_rect(fx - 1, base - 17, fx + 1, base - 15, rgb(240, 238, 230))


def draw_teatro_pablo_tobon(c, x, base):
    """Teatro Pablo Tobon Uribe: Medellin's modernist theatre — tall
    blank brick fly-tower over the columned stone base, vertical fin
    strips."""
    brick = rgb(178, 128, 94)
    stone = rgb(220, 210, 192)
    dark = rgb(140, 96, 68)
    # stone base with columns
    c.fill_rect(x - 8, base - 4, x + 8, base, stone)
    for cx in range(x - 7, x + 8, 2):
        c.line(cx, base - 3, cx, base, dark)
    # tall brick fly-tower with vertical fins
    c.fill_rect(x - 5, base - 13, x + 5, base - 4, brick)
    for fx in range(x - 4, x + 6, 2):
        c.line(fx, base - 13, fx, base - 4, dark)
    c.line(x - 5, base - 13, x + 5, base - 13, dark)


def draw_museo_de_antioquia(c, x, base):
    """Museo de Antioquia: the art deco museum on the Plaza Botero —
    stepped geometric facade, central tower-like stair hall, tall narrow
    deco windows."""
    cream = rgb(224, 210, 188)
    dark = rgb(184, 168, 144)
    c.fill_rect(x - 9, base - 8, x + 9, base, cream)
    c.line(x - 9, base, x + 9, base, dark)
    # stepped deco massing — outer wings step down
    c.fill_rect(x - 9, base - 8, x - 6, base - 6, cream)
    c.fill_rect(x + 6, base - 8, x + 9, base - 6, cream)
    # tall narrow deco windows in vertical strips
    for wx in range(x - 7, x + 8, 4):
        c.fill_rect(wx, base - 6, wx, base - 2, INK)
    # central tower projection
    c.fill_rect(x - 2, base - 12, x + 2, base, cream)
    c.line(x - 2, base - 12, x + 2, base - 12, dark)
    c.fill_rect(x - 1, base - 10, x + 1, base - 6, INK)
    # entrance
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def draw_palacio_de_la_cultura(c, x, base):
    """Palacio de la Cultura Rafael Uribe Uribe: Medellin's most
    distinctive silhouette — the black-and-white striped gothic-eclectic
    facade, pointed arches, corner dome."""
    white = rgb(232, 228, 220)
    black = rgb(60, 58, 56)
    dark = rgb(150, 146, 138)
    c.fill_rect(x - 9, base - 9, x + 9, base, white)
    c.line(x - 9, base, x + 9, base, dark)
    # the famous horizontal black-and-white striping
    for fy in range(base - 8, base - 1, 3):
        c.line(x - 9, fy, x + 9, fy, black)
    # pointed gothic window arcading
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)
        c.set(wx, base - 6, INK)
    # corner dome on its little tower — the landmark topknot
    c.fill_rect(x - 9, base - 11, x - 6, base - 9, white)
    c.fill_circle(x - 7, base - 13, 2, black)
    c.set(x - 7, base - 15, GOLD)
    # central arched portal
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.set(x, base - 4, INK)


BESPOKE = {
    "medellin": [
        ("medellin-cathedral", draw_medellin_cathedral, 20),
        ("estadio-atanasio-girardot", draw_estadio_atanasio, 56),
        ("teatro-pablo-tobon-uribe", draw_teatro_pablo_tobon, 94),
        ("museo-de-antioquia", draw_museo_de_antioquia, 130),
        ("palacio-de-la-cultura", draw_palacio_de_la_cultura, 162),
    ]
}
