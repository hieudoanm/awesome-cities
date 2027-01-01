"""Bespoke landmark portraits for La Paz — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_san_francisco_la_paz(c, x, base):
    """Iglesia de San Francisco de La Paz: the great mestizo-baroque
    stone church — richly carved dark stone facade, twin towers, deep
    portal, all in warm basalt tones."""
    stone = rgb(160, 134, 100)
    dark = rgb(122, 98, 70)
    c.fill_rect(x - 9, base - 10, x + 9, base, stone)
    c.line(x - 9, base - 10, x + 9, base - 10, dark)
    c.line(x - 9, base, x + 9, base, dark)
    # twin plain towers with small belfries
    for tx in (x - 9, x + 7):
        c.fill_rect(tx, base - 14, tx + 2, base, stone)
        c.fill_rect(tx, base - 13, tx + 1, base - 11, INK)
        c.fill_poly(
            [(tx - 1, base - 14), (tx + 1, base - 16), (tx + 3, base - 14)],
            dark,
        )
    # the carved facade center: dense ornamental studs around the portal
    for fy in range(base - 9, base - 3, 2):
        for fx in range(x - 4, x + 5, 2):
            c.set(fx, fy, dark)
    # deep portal
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 1, base - 5, INK)
    c.set(x + 1, base - 5, INK)
    # choir window
    c.fill_circle(x, base - 8, 1, INK)


def draw_la_paz_cathedral(c, x, base):
    """La Paz Cathedral: the neoclassical metropolitan cathedral on the
    Plaza Murillo — columned portico, high central dome on its drum,
    restrained stone facade."""
    stone = rgb(198, 182, 152)
    dark = rgb(160, 144, 116)
    c.fill_rect(x - 9, base - 8, x + 9, base, stone)
    c.line(x - 9, base, x + 9, base, dark)
    # columned portico
    c.fill_rect(x - 5, base - 7, x + 5, base, rgb(140, 124, 96))
    for cx in range(x - 4, x + 5, 2):
        c.line(cx, base - 7, cx, base, stone)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # pediment over the portico
    c.fill_poly(
        [(x - 6, base - 8), (x, base - 11), (x + 6, base - 8)],
        stone,
    )
    c.line(x - 6, base - 8, x, base - 11, dark)
    c.line(x, base - 11, x + 6, base - 8, dark)
    # the high central dome on its drum
    c.fill_rect(x - 2, base - 13, x + 2, base - 11, stone)
    c.fill_circle(x, base - 15, 3, rgb(146, 128, 100))
    c.line(x - 1, base - 13, x - 1, base - 11, dark)
    c.line(x + 1, base - 13, x + 1, base - 11, dark)
    c.set(x, base - 18, GOLD)


def draw_estadio_hernando_siles(c, x, base):
    """Estadio Hernando Siles: the highest national stadium in world
    football — vast open concrete ring in the Miraflores bowl, swept
    roof over the west stand."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 16, base - 7, x + 16, base, concrete)
    c.line(x - 16, base - 2, x + 16, base - 2, dark)
    c.line(x - 16, base - 4, x + 16, base - 4, dark)
    # sweeping cover over the preferencia stand
    c.fill_rect(x - 14, base - 10, x + 4, base - 8, rgb(218, 212, 200))
    c.line(x - 14, base - 10, x + 4, base - 10, dark)
    for mx in range(x - 12, x + 4, 4):
        c.line(mx, base - 10, mx, base - 12, dark)
    c.fill_rect(x + 8, base - 8, x + 16, base - 7, rgb(218, 212, 200))
    for fx in (x - 18, x + 18):
        c.line(fx, base, fx, base - 13, dark)
        c.fill_rect(fx - 1, base - 15, fx + 1, base - 13, rgb(240, 238, 230))


def draw_palacio_quemado(c, x, base):
    """Palacio Quemado: Bolivia's burnt palace — the historic government
    house on the Plaza Murillo, ochre render, arched ground-floor
    openings, small central pediment."""
    ochre = rgb(216, 172, 110)
    dark = rgb(178, 134, 78)
    c.fill_rect(x - 10, base - 8, x + 10, base, ochre)
    c.line(x - 10, base - 8, x + 10, base - 8, dark)
    c.line(x - 10, base, x + 10, base, dark)
    # upper windows with light surrounds
    for wx in range(x - 8, x + 9, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, INK)
    # arched ground-floor openings
    for wx in range(x - 8, x + 9, 4):
        c.fill_rect(wx, base - 2, wx + 1, base, INK)
        c.set(wx, base - 3, INK)
    # central pediment with the state balcony
    c.fill_rect(x - 2, base - 10, x + 2, base - 8, ochre)
    c.fill_poly(
        [(x - 3, base - 10), (x, base - 13), (x + 3, base - 10)],
        ochre,
    )
    c.line(x - 3, base - 10, x, base - 13, dark)
    c.line(x, base - 13, x + 3, base - 10, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_teatro_municipal_la_paz(c, x, base):
    """Teatro Municipal de La Paz: the oldest theatre in Bolivia —
    intimate neoclassical front, columned entrance loggia, balustraded
    attic."""
    cream = rgb(232, 220, 196)
    dark = rgb(192, 178, 152)
    c.fill_rect(x - 8, base - 9, x + 8, base, cream)
    c.line(x - 8, base - 9, x + 8, base - 9, dark)
    c.line(x - 8, base, x + 8, base, dark)
    # upper arched windows
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 7, wx + 1, base - 5, INK)
    # entrance loggia columns
    c.fill_rect(x - 4, base - 4, x + 4, base, rgb(164, 150, 124))
    for cx in range(x - 3, x + 4, 2):
        c.line(cx, base - 4, cx, base, cream)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # balustrade studs
    for wx in range(x - 7, x + 8, 3):
        c.set(wx, base - 10, dark)


BESPOKE = {
    "la-paz": [
        ("iglesia-de-san-francisco-de-la-paz", draw_san_francisco_la_paz, 20),
        ("la-paz-cathedral", draw_la_paz_cathedral, 56),
        ("estadio-hernando-siles", draw_estadio_hernando_siles, 94),
        ("palacio-quemado", draw_palacio_quemado, 130),
        ("teatro-municipal-de-la-paz", draw_teatro_municipal_la_paz, 162),
    ]
}
