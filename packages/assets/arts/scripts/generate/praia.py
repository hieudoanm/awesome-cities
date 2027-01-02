"""Bespoke landmark portraits for Praia — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "praia"


def draw_graca_cathedral(c, x, base):
    """Nossa Senhora da Graça Cathedral, Praia: the white baroque
    cathedral — twin towers, curved pediment, plateau landmark."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    slate = rgb(100, 104, 112)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 12, tx + 3, base, white)
        c.line(tx, base - 12, tx, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 7, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 15), (tx + 4, base - 12)], slate)
    c.fill_rect(x - 5, base - 9, x + 4, base, white)
    # curved baroque pediment
    c.fill_poly([(x - 4, base - 9), (x, base - 13), (x + 4, base - 9)], white)
    c.set(x - 5, base - 10, white)
    c.set(x + 5, base - 10, white)
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(70, 58, 44))


def draw_sao_filipe(c, x, base):
    """Fort Real de São Filipe: the cliff citadel — ochre star-fort walls,
    crenellated ramparts, the white governor's house inside."""
    ochre = rgb(200, 152, 96)
    dark = rgb(158, 116, 70)
    white = rgb(238, 236, 230)
    width = 26
    x0 = x - width // 2
    # star-fort ramparts — angular bastion points
    c.fill_rect(x0, base - 6, x0 + width, base, ochre)
    for cx in range(x0, x0 + width + 1, 2):
        c.set(cx, base - 7, ochre)
    # angular bastion hints — stepped corners
    c.fill_poly([(x0 - 2, base), (x0, base - 3), (x0, base)], ochre)
    c.fill_poly([(x0 + width + 2, base), (x0 + width, base - 3), (x0 + width, base)], ochre)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # the white governor's house rising inside
    c.fill_rect(x - 3, base - 10, x + 3, base - 6, white)
    c.fill_poly([(x - 3, base - 10), (x, base - 13), (x + 3, base - 10)], rgb(168, 98, 66))
    c.fill_rect(x - 1, base - 8, x + 1, base - 6, INK)


def draw_praia_palace(c, x, base):
    """Presidential Palace, Praia: the colonial palace — pink-and-white
    facade, arched loggia, mansard roofline."""
    pink = rgb(222, 172, 152)
    cream = rgb(240, 234, 222)
    dark = rgb(180, 138, 118)
    slate = rgb(96, 100, 108)
    width = 20
    x0 = x - width // 2
    # pink facade with white trim
    c.fill_rect(x0, base - 8, x0 + width, base, pink)
    for ax in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(ax, base - 5, ax + 1, base - 2, cream)
    c.line(x0, base - 8, x0 + width, base - 8, cream)
    # central pediment
    c.fill_poly([(x - 3, base - 8), (x, base - 11), (x + 3, base - 8)], cream)
    c.line(x - 3, base - 8, x, base - 11, dark)
    # mansard roofline
    c.fill_rect(x0 + 1, base - 10, x0 + width - 1, base - 8, slate)


def draw_varzea(c, x, base):
    """Estadio da Varzea: praia's old municipal ground on avenida cidade de
    lisboa — single low west grandstand with its simple cover, open terracing
    elsewhere, the plateau skyline behind."""
    concrete = rgb(204, 200, 192)
    dark = rgb(150, 148, 142)
    green = rgb(90, 148, 88)
    width = 24
    x0 = x - width // 2
    # low open terracing ring
    c.fill_rect(x0 + 2, base - 3, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, dark)
    # the pitch
    c.fill_rect(x - 7, base - 2, x + 7, base - 1, green)
    # the small west grandstand — stepped seats under a flat cover
    c.fill_rect(x - 5, base - 6, x + 5, base - 4, concrete)
    for sy in range(base - 6, base - 3):
        c.line(x - 5, sy, x + 5, sy, dark)
    c.fill_rect(x - 6, base - 8, x + 6, base - 7, concrete)
    c.line(x - 6, base - 8, x + 6, base - 8, dark)
    c.line(x - 6, base - 7, x - 5, base - 6, dark)
    c.line(x + 6, base - 7, x + 5, base - 6, dark)
    # modest floodlight poles
    for fx in (x - 10, x + 10):
        c.line(fx, base - 3, fx, base - 9, dark)
        c.set(fx, base - 9, rgb(255, 240, 180))


def draw_donga_maria(c, x, base):
    """Farol de Dona Maria Pia: the clifftop lighthouse — white octagonal
    tower, red lantern roof, keeper's annex."""
    white = rgb(240, 240, 236)
    dark = rgb(194, 194, 190)
    red = rgb(190, 70, 52)
    black = rgb(50, 54, 60)
    # octagonal shaft — stepped sides
    c.fill_rect(x - 2, base - 12, x + 2, base, white)
    c.line(x - 2, base - 12, x - 2, base, dark)
    c.line(x + 2, base - 12, x + 2, base, dark)
    # gallery + red lantern cap
    c.fill_rect(x - 2, base - 14, x + 2, base - 12, white)
    c.fill_rect(x - 1, base - 16, x + 1, base - 14, black)
    c.fill_poly([(x - 2, base - 16), (x, base - 18), (x + 2, base - 16)], red)
    # keeper's annex
    c.fill_rect(x + 4, base - 3, x + 9, base, white)
    c.fill_poly([(x + 4, base - 3), (x + 6, base - 5), (x + 9, base - 3)], red)


LANDMARKS = [
    ("nossa-senhora-da-graca-cathedral-praia", draw_graca_cathedral, 20),
    ("fort-real-de-sao-filipe", draw_sao_filipe, 56),
    ("presidential-palace-praia", draw_praia_palace, 94),
    ("estadio-da-varzea", draw_varzea, 130),
    ("farol-de-donga-maria", draw_donga_maria, 162),
]
