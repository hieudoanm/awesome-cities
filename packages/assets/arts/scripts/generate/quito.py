"""Bespoke landmark portraits for Quito — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_virgen_del_panecillo(c, x, base):
    """Virgen del Panecillo: the great aluminium winged Virgin standing
    on her globe atop the bread-loaf hill — the tallest aluminium statue
    in the world, wings spread behind."""
    silver = rgb(200, 208, 214)
    dark = rgb(160, 168, 176)
    green = rgb(88, 120, 76)
    # the panecillo hill mound
    c.fill_poly(
        [(x - 9, base), (x - 4, base - 3), (x + 4, base - 2), (x + 9, base)],
        green,
    )
    # the globe she stands on
    c.fill_circle(x, base - 5, 2, dark)
    # winged figure: slim body with the great swept wings behind
    c.fill_rect(x, base - 11, x, base - 7, silver)
    # wings — diagonal fans behind the figure
    c.line(x - 1, base - 10, x - 3, base - 12, silver)
    c.line(x + 1, base - 10, x + 3, base - 12, silver)
    c.line(x - 1, base - 9, x - 3, base - 10, silver)
    c.line(x + 1, base - 9, x + 3, base - 10, silver)
    # head with crown
    c.set(x, base - 12, silver)
    c.set(x, base - 13, GOLD)


def draw_basilica_del_voto(c, x, base):
    """Basilica del Voto Nacional: the great neo-gothic basilica of the
    Andes — twin tall openwork spires, pointed nave gable, gargoyled
    with iguanas and condors."""
    stone = rgb(196, 188, 172)
    dark = rgb(156, 148, 132)
    c.fill_rect(x - 8, base - 9, x + 8, base, stone)
    c.fill_poly(
        [(x - 8, base - 9), (x, base - 14), (x + 8, base - 9)],
        stone,
    )
    c.line(x - 8, base - 9, x, base - 14, dark)
    c.line(x, base - 14, x + 8, base - 9, dark)
    # twin tall openwork spires — the tallest neo-gothic in the Americas
    for tx in (x - 8, x + 6):
        c.fill_rect(tx, base - 15, tx + 2, base, stone)
        c.fill_rect(tx, base - 13, tx + 1, base - 11, INK)
        c.fill_rect(tx, base - 9, tx + 1, base - 7, INK)
        c.fill_poly(
            [(tx - 1, base - 15), (tx + 1, base - 22), (tx + 3, base - 15)],
            dark,
        )
        c.set(tx + 1, base - 23, GOLD)
    # pointed portal and rose window
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x, base - 5, INK)
    c.fill_circle(x, base - 10, 1, INK)


def draw_la_compania(c, x, base):
    """Iglesia de la Compania de Jesus: the golden jesuit — outside, the
    carved volcanic-stone baroque facade with its twisted columns and
    deep sculptured portal."""
    stone = rgb(208, 190, 160)
    dark = rgb(168, 148, 118)
    c.fill_rect(x - 8, base - 9, x + 8, base, stone)
    c.line(x - 8, base - 9, x + 8, base - 9, dark)
    c.line(x - 8, base, x + 8, base, dark)
    # dense carved ornament — baroque profusion around the portal
    for fy in range(base - 8, base - 3, 2):
        for fx in (x - 5, x - 3, x + 3, x + 5):
            c.set(fx, fy, dark)
    # the deep sculptured portal with column pairs
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 3, base - 5, x - 3, base, rgb(228, 212, 186))
    c.line(x + 3, base - 5, x + 3, base, rgb(228, 212, 186))
    # upper niche and crest
    c.fill_rect(x - 1, base - 8, x + 1, base - 7, INK)
    c.fill_poly(
        [(x - 3, base - 9), (x, base - 12), (x + 3, base - 9)],
        stone,
    )
    c.set(x, base - 13, GOLD)


def draw_estadio_atahualpa(c, x, base):
    """Estadio Olimpico Atahualpa: Quito's high-altitude national
    stadium — open concrete ring, partial cover, light pylons against
    the Andes."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 15, base - 6, x + 15, base, concrete)
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    c.line(x - 15, base - 4, x + 15, base - 4, dark)
    c.fill_rect(x - 13, base - 9, x + 1, base - 8, rgb(218, 212, 200))
    c.line(x - 13, base - 9, x + 1, base - 9, dark)
    for fx in (x - 17, x + 17):
        c.line(fx, base, fx, base - 13, dark)
        c.fill_rect(fx - 1, base - 15, fx + 1, base - 13, rgb(240, 238, 230))


def draw_cathedral_of_quito(c, x, base):
    """Cathedral of Quito: the old cathedral on the Plaza de la
    Independencia — white facade with the domed crossing and the small
    clock tower, arched portico."""
    white = rgb(238, 234, 224)
    dark = rgb(196, 190, 178)
    c.fill_rect(x - 9, base - 8, x + 9, base, white)
    c.line(x - 9, base, x + 9, base, dark)
    # arched portico across the front
    for wx in range(x - 8, x + 9, 3):
        c.fill_rect(wx, base - 3, wx + 1, base, INK)
        c.set(wx, base - 4, INK)
    # the greenish dome over the crossing — quite the landmark
    c.fill_circle(x + 3, base - 10, 3, rgb(110, 140, 100))
    c.set(x + 3, base - 13, GOLD)
    # small clock tower at the corner
    c.fill_rect(x - 9, base - 12, x - 6, base, white)
    c.fill_circle(x - 7, base - 10, 1, INK)
    c.fill_poly(
        [(x - 10, base - 12), (x - 7, base - 15), (x - 5, base - 12)],
        rgb(130, 108, 82),
    )
    c.set(x - 7, base - 16, GOLD)


BESPOKE = {
    "quito": [
        ("virgen-del-panecillo", draw_virgen_del_panecillo, 20),
        ("basilica-del-voto-nacional", draw_basilica_del_voto, 56),
        ("iglesia-de-la-compania-de-jesus", draw_la_compania, 94),
        ("estadio-olimpico-atahualpa", draw_estadio_atahualpa, 130),
        ("cathedral-of-quito", draw_cathedral_of_quito, 162),
    ]
}
