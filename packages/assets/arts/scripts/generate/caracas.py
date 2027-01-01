"""Bespoke landmark portraits for Caracas — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_caracas_cathedral(c, x, base):
    """Caracas Cathedral: the cathedral of the city on the Plaza Bolivar —
    cream baroque-neoclassical facade, twin bell towers with arched
    belfries, the gabled central nave front."""
    cream = rgb(236, 222, 192)
    dark = rgb(194, 178, 146)
    # main facade
    c.fill_rect(x - 10, base - 9, x + 10, base, cream)
    c.line(x - 10, base, x + 10, base, dark)
    # twin towers with open belfry arches and pyramidal caps
    for tx in (x - 10, x + 7):
        c.fill_rect(tx, base - 14, tx + 3, base, cream)
        c.fill_rect(tx, base - 12, tx + 1, base - 10, INK)
        c.fill_rect(tx, base - 7, tx + 1, base - 5, INK)
        c.fill_poly(
            [(tx - 1, base - 14), (tx + 1, base - 17), (tx + 4, base - 14)],
            rgb(140, 110, 80),
        )
        c.set(tx + 1, base - 18, GOLD)
    # gabled nave front between the towers
    c.fill_poly(
        [(x - 5, base - 9), (x, base - 13), (x + 5, base - 9)],
        cream,
    )
    c.line(x - 5, base - 9, x, base - 13, dark)
    c.line(x, base - 13, x + 5, base - 9, dark)
    # triple arched doorways and the choir window
    for px in (x - 4, x, x + 4):
        c.fill_rect(px - 1, base - 3, px, base, INK)
    c.fill_circle(x, base - 7, 1, INK)
    c.set(x, base - 7, rgb(150, 172, 198))


def draw_teatro_teresa_carreno(c, x, base):
    """Teatro Teresa Carreno: the great brutalist cultural complex — bold
    horizontal concrete masses stacked with deep shadow reveals and the
    projecting geometric fly-tower block."""
    concrete = rgb(178, 172, 160)
    dark = rgb(136, 130, 118)
    shadow = rgb(64, 60, 54)
    # long low horizontal base mass
    c.fill_rect(x - 13, base - 5, x + 13, base, concrete)
    c.line(x - 13, base - 5, x + 13, base - 5, dark)
    # deep shadow reveal along the base slab edge
    c.fill_rect(x - 11, base - 5, x + 9, base - 4, shadow)
    # second horizontal slab offset above
    c.fill_rect(x - 9, base - 9, x + 11, base - 5, concrete)
    c.line(x - 9, base - 9, x + 11, base - 9, dark)
    c.fill_rect(x - 7, base - 8, x + 9, base - 7, shadow)
    # the geometric fly-tower: a tall blunt block rising at the rear
    c.fill_rect(x - 4, base - 15, x + 4, base - 9, concrete)
    c.line(x - 4, base - 15, x + 4, base - 15, dark)
    c.line(x - 4, base - 15, x - 4, base - 9, dark)
    # slit windows on the fly-tower
    for fy in range(base - 14, base - 9, 2):
        c.set(x + 1, fy, INK)
    # entrance voids punched through the base
    for wx in range(x - 10, x + 11, 7):
        c.fill_rect(wx, base - 2, wx + 2, base, INK)


def draw_panteon_nacional(c, x, base):
    """Panteon Nacional de Venezuela: the national pantheon — ornate
    historicist facade with twin open-belfry towers, rich trim bands and
    the central triple-arched entrance."""
    cream = rgb(240, 224, 196)
    trim = rgb(206, 168, 120)
    dark = rgb(168, 138, 96)
    # main facade
    c.fill_rect(x - 9, base - 9, x + 9, base, cream)
    c.line(x - 9, base - 4, x + 9, base - 4, trim)
    c.line(x - 9, base, x + 9, base, dark)
    # twin ornate towers — open arched belfries, small domed caps
    for tx in (x - 9, x + 6):
        c.fill_rect(tx, base - 14, tx + 3, base, cream)
        c.line(tx, base - 11, tx + 3, base - 11, trim)
        c.fill_rect(tx, base - 13, tx + 1, base - 11, INK)
        c.fill_circle(tx + 1, base - 16, 2, trim)
        c.set(tx + 1, base - 18, GOLD)
    # central triple-arched entrance porch
    for px in (x - 3, x, x + 3):
        c.fill_rect(px - 1, base - 3, px, base, INK)
        c.set(px - 1, base - 4, INK)
    # arched windows on the upper register, keystoned
    for wx in range(x - 6, x + 7, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 5, INK)
        c.set(wx, base - 8, trim)
    # crowning pediment over the centre
    c.fill_poly(
        [(x - 4, base - 9), (x, base - 12), (x + 4, base - 9)],
        cream,
    )
    c.line(x - 4, base - 9, x, base - 12, trim)
    c.line(x, base - 12, x + 4, base - 9, trim)


def draw_estadio_olimpico_ucv(c, x, base):
    """Estadio Olimpico de la UCV: the university city's Olympic stadium —
    the great ring bowl with its rhythmic arched concrete perimeter
    arcade and light roof lip."""
    concrete = rgb(190, 184, 172)
    dark = rgb(148, 142, 130)
    # the bowl ring
    c.fill_rect(x - 15, base - 7, x + 15, base, concrete)
    c.line(x - 15, base - 7, x + 15, base - 7, dark)
    # rhythmic perimeter arcade — the signature arched concrete ring
    for ax in range(x - 14, x + 14, 4):
        c.fill_rect(ax, base - 3, ax + 1, base, INK)
        c.set(ax, base - 4, INK)
        c.set(ax + 1, base - 4, INK)
    # the light floating roof lip over the main stand
    c.fill_rect(x - 13, base - 10, x + 3, base - 8, rgb(222, 216, 204))
    c.line(x - 13, base - 10, x + 3, base - 10, dark)
    # slender support fins rising from the rim to the lip
    for sx in range(x - 12, x + 3, 5):
        c.line(sx, base - 10, sx, base - 7, dark)
    # floodlight pylons
    for fx in (x - 17, x + 17):
        c.line(fx, base, fx, base - 14, dark)
        c.fill_rect(fx - 1, base - 16, fx + 1, base - 14, rgb(242, 240, 232))


def draw_torres_de_parque_central(c, x, base):
    """Torres de Parque Central: Caracas's twin concrete residential
    towers — for years the tallest in South America; identical slabs with
    dense repetitive balcony grids and the octagonal crown caps."""
    concrete = rgb(172, 164, 152)
    dark = rgb(132, 124, 112)
    glass = rgb(120, 148, 168)
    # the twin slabs — a pair, unmistakable
    for tx in (x - 8, x + 2):
        c.fill_rect(tx, base - 22, tx + 5, base, concrete)
        # dense balcony grid — the towers' honeycomb face
        for fy in range(base - 20, base - 1, 3):
            for fx2 in range(tx, tx + 5, 2):
                c.set(fx2, fy, glass)
        c.line(tx, base - 22, tx + 5, base - 22, dark)
        c.line(tx, base, tx + 5, base, dark)
        # the octagonal crown cap with antenna
        c.fill_rect(tx + 1, base - 24, tx + 4, base - 22, dark)
        c.set(tx + 2, base - 25, dark)
    # shared low podium linking the pair
    c.fill_rect(x - 9, base - 2, x + 9, base, rgb(150, 142, 130))
    c.fill_rect(x - 6, base - 1, x + 6, base, INK)


BESPOKE = {
    "caracas": [
        ("caracas-cathedral", draw_caracas_cathedral, 20),
        ("teatro-teresa-carreno", draw_teatro_teresa_carreno, 56),
        ("panteon-nacional-de-venezuela", draw_panteon_nacional, 94),
        ("estadio-olimpico-de-la-ucv", draw_estadio_olimpico_ucv, 130),
        ("torres-de-parque-central", draw_torres_de_parque_central, 162),
    ]
}
