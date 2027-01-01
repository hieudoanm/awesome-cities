"""Bespoke landmark portraits for Zapopan — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import INK, paint_dome, rgb, shade
from generate.mexico_kit import colonial_church, monumental_arch, stadium_bowl

CITY_ID = "zapopan"


def draw_basilica(c, x, base):
    """Basílica de Zapopan: broad Franciscan basilica with twin warm-stone
    towers, tiled domes and a deep central portal."""
    stone = rgb(198, 160, 104)
    tile = rgb(150, 82, 58)
    colonial_church(c, x, base, stone, twin=True, dome_color=tile, spires=False)
    c.fill_rect(x - 2, base - 6, x + 2, base, INK)
    # distinct tiled caps on the towers
    for tx in (x - 11, x + 11):
        c.fill_poly([(tx - 2, base - 20), (tx, base - 25), (tx + 2, base - 20)], tile)


def draw_arcos_zapopan(c, x, base):
    """Arcos de Zapopan: a ceremonial run of three linked entrance arches in
    pale stone."""
    stone = rgb(200, 172, 124)
    dark = shade(stone, 0.55)
    # central main arch plus smaller side arches
    for ox, ww, hh in ((0, 13, 13), (-10, 7, 9), (10, 7, 9)):
        cx = x + ox
        hw = ww // 2
        c.fill_rect(cx - hw, base - hh, cx - hw + 1, base, stone)
        c.fill_rect(cx + hw - 1, base - hh, cx + hw, base, stone)
        c.fill_rect(cx - hw, base - hh, cx + hw, base - hh + 1, stone)
        c.fill_rect(cx - hw + 1, base - hh + 1, cx + hw - 1, base - hh + 1, dark)
    c.line(x - 14, base, x + 14, base, dark)


def draw_estadio_akron(c, x, base):
    """Estadio Akron: sleek futuristic football bowl with a continuous white
    ribbon roof and smooth sloping shell."""
    shell = rgb(168, 168, 158)
    white = rgb(228, 226, 216)
    stadium_bowl(c, x, base, shell, roof=white, fins=False)
    c.line(x - 13, base - 10, x + 13, base - 10, shade(white, 0.58))
    c.line(x - 11, base - 4, x + 11, base - 4, shade(shell, 0.55))


def draw_san_pedro(c, x, base):
    """Templo de San Pedro Apóstol: rose quarry-stone parish church with one
    prominent bell tower and small dome."""
    stone = rgb(190, 126, 92)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 7, base - 11, x + 6, base, stone)
    c.fill_poly([(x - 7, base - 11), (x, base - 15), (x + 6, base - 11)], stone)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    # tall single tower
    c.fill_rect(x + 7, base - 20, x + 11, base, stone)
    c.fill_rect(x + 8, base - 16, x + 10, base - 13, INK)
    c.fill_rect(x + 8, base - 11, x + 10, base - 8, INK)
    paint_dome(c, x + 9, base - 20, 3, rgb(134, 72, 54), shade(rgb(134, 72, 54), 0.55))
    c.line(x - 7, base, x + 11, base, dark)


def draw_centro_cultural(c, x, base):
    """Centro Cultural Zapopan: modernist civic complex — long low facade,
    vertical concrete fins and a broad entrance canopy."""
    concrete = rgb(184, 178, 158)
    glass = rgb(74, 116, 136)
    dark = shade(concrete, 0.56)
    c.fill_rect(x - 14, base - 9, x + 14, base, concrete)
    for fx in range(x - 12, x + 13, 3):
        c.line(fx, base - 9, fx, base, dark)
    c.fill_rect(x - 8, base - 6, x + 8, base - 2, glass)
    c.fill_rect(x - 3, base - 4, x + 3, base, INK)
    c.fill_rect(x - 15, base - 10, x + 15, base - 9, dark)
    c.line(x - 14, base, x + 14, base, dark)


BESPOKE = {
    CITY_ID: [
        ("basilica-de-zapopan", draw_basilica, 20),
        ("arcos-de-zapopan", draw_arcos_zapopan, 56),
        ("estadio-akron", draw_estadio_akron, 94),
        ("templo-de-san-pedro-apostol", draw_san_pedro, 128),
        ("centro-cultural-zapopan", draw_centro_cultural, 162),
    ]
}
