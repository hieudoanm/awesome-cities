"""Bespoke landmark portraits for Bogota — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_primatial_cathedral_bogota(c, x, base):
    """Primatial Cathedral of Bogota: the vast neoclassical facade on the
    Plaza Bolivar — columned portico, triangular pediment, twin small
    bell turrets, warm ochre plaster over stone."""
    ochre = rgb(226, 190, 128)
    dark = rgb(184, 148, 92)
    cream = rgb(244, 232, 204)
    # broad facade
    c.fill_rect(x - 12, base - 9, x + 12, base, ochre)
    c.line(x - 12, base, x + 12, base, dark)
    # six-column portico in cream, recessed shadow behind
    c.fill_rect(x - 8, base - 8, x + 8, base, rgb(154, 122, 74))
    for col in range(x - 7, x + 8, 3):
        c.line(col, base - 8, col, base, cream)
    # the great triangular pediment spanning the portico
    c.fill_poly(
        [(x - 9, base - 9), (x, base - 15), (x + 9, base - 9)],
        ochre,
    )
    c.line(x - 9, base - 9, x, base - 15, dark)
    c.line(x, base - 15, x + 9, base - 9, dark)
    # pediment relief studs
    c.set(x - 2, base - 10, dark)
    c.set(x, base - 11, dark)
    c.set(x + 2, base - 10, dark)
    # twin low bell turrets at the facade corners
    for tx in (x - 12, x + 9):
        c.fill_rect(tx, base - 12, tx + 3, base - 9, ochre)
        c.fill_rect(tx + 1, base - 11, tx + 1, base - 10, INK)
        c.fill_poly(
            [(tx - 1, base - 12), (tx + 1, base - 15), (tx + 4, base - 12)],
            rgb(120, 96, 64),
        )
        c.set(tx + 1, base - 16, GOLD)
    # central doorway and flanking doors
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    for dx in (x - 6, x + 5):
        c.fill_rect(dx, base - 3, dx + 1, base, INK)


def draw_torre_colpatria(c, x, base):
    """Torre Colpatria: Bogota's slender 50-story concrete slab — a tall
    grey blade of continuous vertical fins, the small crown band that
    carries the coloured night lighting."""
    concrete = rgb(168, 166, 158)
    dark = rgb(128, 126, 118)
    lit = rgb(214, 208, 192)
    # the blade — narrow for its height, which is the point
    c.fill_rect(x - 2, base - 26, x + 2, base, concrete)
    # continuous vertical fins: alternating light/shadow stripes
    c.line(x - 2, base - 26, x - 2, base, lit)
    c.line(x, base - 26, x, base, dark)
    c.line(x + 2, base - 26, x + 2, base, lit)
    # faint floor rhythms between the fins
    for fy in range(base - 22, base - 2, 5):
        c.set(x - 1, fy, lit)
        c.set(x + 1, fy, lit)
    # setback mechanical crown with the lighting band
    c.fill_rect(x - 2, base - 29, x + 2, base - 26, dark)
    c.fill_rect(x - 2, base - 28, x + 2, base - 27, rgb(196, 80, 90))
    c.set(x, base - 30, dark)
    # open ground floor on pilotis
    c.fill_rect(x - 2, base - 1, x + 2, base, INK)
    c.line(x - 1, base - 1, x - 1, base, concrete)
    c.line(x + 1, base - 1, x + 1, base, concrete)


def draw_museo_del_oro(c, x, base):
    """Museo del Oro: the Banco de la Republica's gold museum — a sober
    modernist box on a heavy base, dark horizontal ribbon windows, the
    strong cantilevered upper slab."""
    stone = rgb(172, 158, 134)
    dark = rgb(132, 120, 100)
    slab = rgb(146, 132, 110)
    # heavy rusticated base
    c.fill_rect(x - 10, base - 4, x + 10, base, stone)
    c.line(x - 10, base - 4, x + 10, base - 4, dark)
    # recessed dark entrance slit
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # the cantilevered upper slab, wider than the base
    c.fill_rect(x - 12, base - 11, x + 12, base - 4, slab)
    c.line(x - 12, base - 11, x + 12, base - 11, dark)
    c.line(x - 12, base - 5, x + 12, base - 5, rgb(110, 98, 78))
    # horizontal ribbon windows — long dark bands
    c.fill_rect(x - 11, base - 8, x + 11, base - 7, rgb(52, 50, 46))
    c.fill_rect(x - 11, base - 10, x + 3, base - 9, rgb(52, 50, 46))
    # occasional mullion breaks
    for mx in range(x - 8, x + 12, 5):
        c.set(mx, base - 8, slab)
        c.set(mx, base - 7, slab)


def draw_estadio_el_campin(c, x, base):
    """Estadio El Campin: Bogota's great football bowl — the sweeping
    concrete grandstand with its long curved cover, open opposite side,
    clustered floodlight masts."""
    concrete = rgb(184, 178, 166)
    dark = rgb(142, 136, 124)
    # the bowl ring
    c.fill_rect(x - 15, base - 6, x + 15, base, concrete)
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    c.line(x - 15, base - 4, x + 15, base - 4, dark)
    # the famous curved grandstand cover: a gentle shell arc stepping
    # down toward the ends — drawn as a shallow stepped arc
    shell = rgb(216, 210, 198)
    for i, (sx, sw, sy) in enumerate(
        [
            (x - 13, 6, 9),
            (x - 7, 8, 11),
            (x + 1, 8, 11),
            (x + 9, 4, 9),
        ]
    ):
        c.fill_rect(sx, base - sy, sx + sw, base - sy + 2, shell)
    c.line(x - 13, base - 9, x + 13, base - 9, dark)
    # open east side kept low
    c.fill_rect(x + 10, base - 7, x + 15, base - 6, shell)
    # floodlight clusters at the corners
    for fx in (x - 17, x + 17):
        c.line(fx, base, fx, base - 14, dark)
        c.fill_rect(fx - 1, base - 15, fx + 1, base - 14, rgb(240, 238, 230))


def draw_monserrate_sanctuary(c, x, base):
    """Monserrate Sanctuary: the white basilica high on the mountain above
    Bogota — arched central facade, small bell tower, sitting on its
    green ridge perch."""
    white = rgb(240, 238, 228)
    dark = rgb(196, 192, 180)
    green = rgb(82, 116, 68)
    # the mountain perch first — a green shoulder under the church
    c.fill_poly(
        [(x - 12, base), (x - 4, base - 4), (x + 6, base - 3), (x + 12, base)],
        green,
    )
    # basilica body
    c.fill_rect(x - 6, base - 10, x + 6, base - 3, white)
    c.line(x - 6, base - 10, x + 6, base - 10, dark)
    # the arched central facade rising over the entrance
    c.fill_poly(
        [(x - 3, base - 10), (x, base - 14), (x + 3, base - 10)],
        white,
    )
    c.line(x - 3, base - 10, x, base - 14, dark)
    c.line(x, base - 14, x + 3, base - 10, dark)
    # small rose window and entrance arch
    c.set(x, base - 11, INK)
    c.fill_rect(x - 1, base - 5, x + 1, base - 3, INK)
    # the slim bell tower at the right flank
    c.fill_rect(x + 6, base - 13, x + 8, base - 3, white)
    c.fill_rect(x + 6, base - 11, x + 7, base - 9, INK)
    c.fill_poly(
        [(x + 5, base - 13), (x + 7, base - 16), (x + 9, base - 13)],
        rgb(110, 90, 66),
    )
    c.set(x + 7, base - 17, GOLD)


BESPOKE = {
    "bogota": [
        ("primatial-cathedral-of-bogota", draw_primatial_cathedral_bogota, 20),
        ("torre-colpatria", draw_torre_colpatria, 56),
        ("museo-del-oro", draw_museo_del_oro, 94),
        ("estadio-el-campin", draw_estadio_el_campin, 130),
        ("monserrate-sanctuary", draw_monserrate_sanctuary, 162),
    ]
}
