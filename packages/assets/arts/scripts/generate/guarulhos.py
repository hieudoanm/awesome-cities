"""Bespoke landmark portraits for Guarulhos — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import INK, rgb


def draw_catedral_sao_miguel(c, x, base):
    """Catedral Sao Miguel Arcanjo: Guarulhos's modern cathedral —
    striking hyperbolic concrete shell rising to a glazed crown, deep
    entrance recess."""
    concrete = rgb(214, 206, 192)
    dark = rgb(174, 166, 152)
    glass = rgb(120, 150, 172)
    # the sweeping shell — stepped concave curve widening at the base
    for dy in range(15):
        spread = max(9 - dy + (dy * dy) // 30, 2)
        spread = min(spread, 9)
        c.fill_rect(x - spread, base - dy, x + spread, base - dy, concrete)
    c.line(x - 9, base, x + 9, base, dark)
    # glazed crown seam at the top
    c.fill_rect(x - 2, base - 15, x + 2, base - 13, glass)
    # deep dark entrance slit
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)


def draw_estadio_guarulhos(c, x, base):
    """Estadio Antonio Soares de Oliveira: Guarulhos's municipal stadium —
    compact single-tier bowl, small covered grandstand, pylons."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 13, base - 6, x + 13, base, concrete)
    c.line(x - 13, base - 2, x + 13, base - 2, dark)
    c.line(x - 13, base - 4, x + 13, base - 4, dark)
    # small cover over the main grandstand
    c.fill_rect(x - 10, base - 9, x - 1, base - 7, rgb(216, 210, 198))
    c.line(x - 10, base - 9, x - 1, base - 9, dark)
    for fx in (x - 15, x + 15):
        c.line(fx, base, fx, base - 12, dark)
        c.fill_rect(fx - 1, base - 14, fx + 1, base - 12, rgb(240, 238, 230))


def draw_teatro_guarulhos(c, x, base):
    """Teatro Guarulhos: the municipal playhouse — low modern box with
    the fly-tower block rising behind the glazed foyer."""
    cream = rgb(226, 218, 202)
    dark = rgb(186, 178, 162)
    glass = rgb(112, 144, 168)
    # glazed foyer
    c.fill_rect(x - 8, base - 4, x + 8, base, glass)
    for mx in range(x - 7, x + 9, 3):
        c.line(mx, base - 4, mx, base, dark)
    # solid fly-tower rising behind the foyer
    c.fill_rect(x - 5, base - 10, x + 5, base - 4, cream)
    c.line(x - 5, base - 10, x + 5, base - 10, dark)
    # canopy lip over the entrance
    c.fill_rect(x - 9, base - 5, x + 9, base - 4, cream)


def draw_ponte_presidente_dutra(c, x, base):
    """Ponte Presidente Dutra: the highway bridge carrying the Dutra
    corridor — repeated concrete portal piers marching across the valley,
    continuous deck."""
    concrete = rgb(196, 190, 178)
    dark = rgb(154, 148, 136)
    green = rgb(96, 126, 80)
    # valley floor hint
    c.fill_poly(
        [(x - 14, base), (x - 6, base - 1), (x + 6, base - 1), (x + 14, base)],
        green,
    )
    # portal piers
    for px in (x - 10, x - 2, x + 6):
        c.line(px, base - 6, px, base - 1, concrete)
        c.line(px + 2, base - 6, px + 2, base - 1, concrete)
        c.line(px, base - 6, px + 2, base - 6, dark)
    # continuous deck with parapets
    c.fill_rect(x - 14, base - 8, x + 14, base - 6, concrete)
    c.line(x - 14, base - 8, x + 14, base - 8, dark)
    c.line(x - 14, base - 6, x + 14, base - 6, dark)


def draw_parque_maia(c, x, base):
    """Parque Maia: Guarulhos's urban park — drawn as its lake-edge
    entrance: the sign wall, palms, and the small white amphitheatre
    shell."""
    green = rgb(88, 122, 74)
    white = rgb(236, 232, 222)
    trunk = rgb(122, 96, 64)
    dark = rgb(190, 186, 174)
    # lawn base
    c.fill_rect(x - 12, base - 1, x + 12, base, green)
    # twin palms framing the scene
    for tx in (x - 9, x + 8):
        c.line(tx, base - 1, tx, base - 7, trunk)
        for ang in (-2, -1, 1, 2):
            c.line(tx, base - 7, tx + ang, base - 9, green)
        c.line(tx, base - 7, tx, base - 9, green)
    # small white amphitheatre shell — the half-dome bandshell
    c.fill_circle(x, base - 4, 4, white)
    c.fill_rect(x - 5, base - 4, x + 5, base, white)
    c.fill_rect(x - 3, base - 3, x + 3, base, INK)
    c.line(x - 4, base - 4, x + 4, base - 4, dark)


BESPOKE = {
    "guarulhos": [
        ("catedral-sao-miguel-arcanjo", draw_catedral_sao_miguel, 20),
        ("estadio-antonio-soares-de-oliveira", draw_estadio_guarulhos, 56),
        ("teatro-guarulhos", draw_teatro_guarulhos, 94),
        ("ponte-presidente-dutra", draw_ponte_presidente_dutra, 130),
        ("parque-maia", draw_parque_maia, 162),
    ]
}
