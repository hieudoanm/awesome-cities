"""Bespoke landmark portraits for Luanda — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "luanda"


def draw_sao_miguel(c, x, base):
    """Fortress of Sao Miguel, Luanda: the portuguese star fort of 1576 —
    white ramparts, corner bastions, commanding the bay."""
    white = rgb(238, 234, 224)
    dark = rgb(192, 188, 178)
    # star-fort ramparts
    c.fill_rect(x - 9, base - 5, x + 9, base, white)
    c.line(x - 9, base - 5, x + 9, base - 5, dark)
    # corner bastions
    for bx in (x - 9, x + 9):
        c.fill_poly([(bx - 1, base - 5), (bx, base - 7), (bx + 1, base - 5)], white)
        c.line(bx - 1, base - 5, bx, base - 7, dark)
    # crenellation
    for cx in range(x - 8, x + 9, 2):
        c.set(cx, base - 6, white)
    # inner keep + flag
    c.fill_rect(x - 1, base - 8, x + 1, base - 5, white)
    c.line(x, base - 8, x, base - 12, rgb(110, 110, 110))
    c.fill_rect(x, base - 12, x + 2, base - 11, rgb(200, 60, 50))


def draw_iron_palace(c, x, base):
    """Iron Palace — Palacio de Ferro: the eiffel-workshop iron building —
    prefabricated iron lattice mass, ornate brackets, veranda balconies,
    legend says eiffel designed it."""
    iron = rgb(136, 118, 96)
    dark = rgb(104, 88, 70)
    cream = rgb(226, 218, 200)
    width = 18
    x0 = x - width // 2
    # iron-lattice mass — two storeys with veranda balconies
    c.fill_rect(x0, base - 8, x0 + width, base, cream)
    # iron lattice bands — the eiffel-workshop structure
    for px in range(x0 + 1, x0 + width, 2):
        c.line(px, base - 8, px, base, iron)
    # veranda balcony band
    c.fill_rect(x0 - 1, base - 5, x0 + width + 1, base - 4, iron)
    c.line(x0 - 1, base - 4, x0 + width + 1, base - 4, dark)
    # ornate iron roof crest
    c.fill_rect(x0 - 1, base - 9, x0 + width + 1, base - 8, iron)
    for cx in range(x0, x0 + width + 1, 2):
        c.set(cx, base - 10, iron)


def draw_luanda_cathedral(c, x, base):
    """Luanda Cathedral — Se de Luanda: the jesuit cathedral of 1628 —
    white mannerist facade, twin small towers."""
    white = rgb(238, 234, 224)
    dark = rgb(192, 188, 178)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 10, tx + 3, base, white)
        c.line(tx, base - 10, tx, base, dark)
        c.fill_rect(tx + 1, base - 7, tx + 2, base - 5, INK)
        c.fill_poly([(tx - 1, base - 10), (tx + 1, base - 13), (tx + 4, base - 10)], rgb(120, 116, 110))
    c.fill_rect(x - 5, base - 8, x + 4, base, white)
    c.fill_poly([(x - 5, base - 8), (x, base - 11), (x + 4, base - 8)], white)
    c.line(x - 5, base - 8, x, base - 11, dark)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(64, 48, 34))


def draw_11_novembro(c, x, base):
    """Estadio 11 de Novembro: angola's welwitschia stadium — the fully
    covered two-tier ring whose roof petals radiate like the desert
    plant's strap leaves, elegant facade fins wrapping the drum."""
    shell = rgb(232, 230, 224)
    dark = rgb(170, 170, 164)
    green = rgb(90, 148, 88)
    width = 28
    x0 = x - width // 2
    # facade drum — vertical fin rhythm wrapping the two tiers
    c.fill_rect(x0 + 2, base - 6, x0 + width - 2, base, rgb(214, 210, 200))
    for fx in range(x0 + 3, x0 + width - 2, 2):
        c.line(fx, base - 6, fx, base, dark)
    # pitch glimpse
    c.fill_rect(x - 5, base - 3, x + 5, base - 1, green)
    # the welwitschia roof — radiating strap-leaf petals over the rim
    for px in range(x0 + 2, x0 + width - 2, 3):
        c.line(px, base - 6, px - 1, base - 10, shell)
        c.line(px, base - 6, px + 1, base - 10, shell)
        c.set(px, base - 10, dark)
    # continuous crown ring binding the petals
    c.line(x0 + 1, base - 8, x0 + width - 1, base - 8, dark)


def draw_neto_mausoleum(c, x, base):
    """Agostinho Neto Mausoleum: the towering brutalist obelisk — the
    angular concrete spear over the first president's tomb, one of
    africa's most striking monuments."""
    concrete = rgb(210, 206, 200)
    dark = rgb(166, 162, 156)
    # wide angular base — the flared footing
    c.fill_poly([(x - 6, base), (x - 3, base - 6), (x + 3, base - 6), (x + 6, base)], concrete)
    c.line(x - 6, base, x - 3, base - 6, dark)
    c.line(x + 3, base - 6, x + 6, base, dark)
    # the towering tapering spear — rising far above the city
    c.fill_poly([(x - 2, base - 6), (x - 1, base - 20), (x + 1, base - 20), (x + 2, base - 6)], concrete)
    c.line(x - 2, base - 6, x - 1, base - 20, dark)
    c.line(x + 2, base - 6, x + 1, base - 20, dark)
    # pointed crown
    c.fill_poly([(x - 1, base - 20), (x, base - 23), (x + 1, base - 20)], concrete)


LANDMARKS = [
    ("fortress-of-sao-miguel-luanda", draw_sao_miguel, 20),
    ("iron-palace-luanda", draw_iron_palace, 56),
    ("luanda-cathedral", draw_luanda_cathedral, 94),
    ("estadio-11-de-novembro", draw_11_novembro, 130),
    ("agostinho-neto-mausoleum", draw_neto_mausoleum, 162),
]
