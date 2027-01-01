"""Bespoke landmark portraits for Goiania — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import INK, rgb


def draw_goiania_cathedral(c, x, base):
    """Catedral Metropolitana de Goiania: the modernist cathedral —
    parabolic-arched concrete front sweeping up to the nave, simple and
    sculptural."""
    concrete = rgb(216, 208, 194)
    dark = rgb(176, 168, 154)
    # the great parabolic arch front — stepped curve
    for dy in range(13):
        span = max(8 - dy, 1)
        c.fill_rect(x - span, base - dy, x + span, base - dy, concrete)
    c.line(x - 8, base, x + 8, base, dark)
    # dark glazed recess under the arch crown
    c.fill_poly(
        [(x - 3, base), (x, base - 9), (x + 3, base)],
        INK,
    )
    # slim cross finial
    c.line(x, base - 13, x, base - 16, dark)
    c.line(x - 1, base - 15, x + 1, base - 15, dark)


def draw_teatro_rio_vermelho(c, x, base):
    """Teatro Rio Vermelho: Goiania's playhouse — low modernist box with
    deep cantilevered canopy over the glass foyer, brick side walls."""
    brick = rgb(186, 130, 96)
    cream = rgb(228, 220, 204)
    glass = rgb(110, 142, 166)
    dark = rgb(146, 140, 130)
    # brick flank walls
    c.fill_rect(x - 9, base - 6, x - 6, base, brick)
    c.fill_rect(x + 6, base - 6, x + 9, base, brick)
    # glass foyer between
    c.fill_rect(x - 6, base - 5, x + 6, base, glass)
    for mx in range(x - 5, x + 7, 3):
        c.line(mx, base - 5, mx, base, dark)
    # deep cantilevered canopy
    c.fill_rect(x - 10, base - 8, x + 10, base - 6, cream)
    c.line(x - 10, base - 8, x + 10, base - 8, dark)


def draw_serra_dourada(c, x, base):
    """Estadio Serra Dourada: Goiania's big open bowl — continuous shallow
    concrete ring, partial roof over the west stand, tall corner pylons."""
    concrete = rgb(184, 178, 166)
    dark = rgb(142, 136, 124)
    c.fill_rect(x - 15, base - 6, x + 15, base, concrete)
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    c.line(x - 15, base - 4, x + 15, base - 4, dark)
    c.fill_rect(x - 13, base - 9, x + 2, base - 8, rgb(216, 210, 198))
    c.line(x - 13, base - 9, x + 2, base - 9, dark)
    for fx in (x - 17, x + 17):
        c.line(fx, base, fx, base - 14, dark)
        c.fill_rect(fx - 1, base - 16, fx + 1, base - 14, rgb(240, 238, 230))


def draw_palacio_das_esmeraldas(c, x, base):
    """Palacio das Esmeraldas: Goiania's art deco government palace —
    stepped geometric massing, central tower-like projection, strong
    vertical deco lines."""
    cream = rgb(228, 216, 192)
    dark = rgb(188, 174, 148)
    c.fill_rect(x - 9, base - 7, x + 9, base, cream)
    c.line(x - 9, base, x + 9, base, dark)
    # stepped deco wings — outer bays lower
    c.fill_rect(x - 9, base - 7, x - 7, base - 5, cream)
    # central tower projection rising above
    c.fill_rect(x - 2, base - 12, x + 2, base, cream)
    c.line(x - 2, base - 12, x + 2, base - 12, dark)
    # vertical deco fins on the tower
    c.line(x, base - 11, x, base - 4, dark)
    # stepped parapet edges
    for sx, sy in ((x - 5, 9), (x + 4, 9)):
        c.fill_rect(sx, base - sy, sx + 1, base - 7, cream)
    # windows in vertical strips
    for wx in range(x - 6, x + 7, 4):
        c.fill_rect(wx, base - 5, wx, base - 2, INK)
    # entrance
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def draw_museu_arte_goiania(c, x, base):
    """Museu de Arte de Goiania: the low modern art pavilion — long
    horizontal volume on a recessed base, brise-soleil grid across the
    upper floor."""
    cream = rgb(230, 224, 210)
    dark = rgb(188, 182, 168)
    # recessed dark base
    c.fill_rect(x - 9, base - 2, x + 9, base, rgb(84, 78, 70))
    # long horizontal upper volume
    c.fill_rect(x - 10, base - 7, x + 10, base - 2, cream)
    c.line(x - 10, base - 7, x + 10, base - 7, dark)
    # brise-soleil grid — the concrete sunscreen lattice
    for wx in range(x - 9, x + 10, 2):
        c.line(wx, base - 6, wx, base - 3, dark)
    c.line(x - 9, base - 4, x + 9, base - 4, dark)


BESPOKE = {
    "goiania": [
        ("catedral-metropolitana-de-goiania", draw_goiania_cathedral, 20),
        ("teatro-rio-vermelho", draw_teatro_rio_vermelho, 56),
        ("estadio-serra-dourada", draw_serra_dourada, 94),
        ("palacio-das-esmeraldas", draw_palacio_das_esmeraldas, 130),
        ("museu-de-arte-de-goiania", draw_museu_arte_goiania, 162),
    ]
}
