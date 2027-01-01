"""Bespoke landmark portraits for Tegucigalpa — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb, paint_dome


CITY_ID = "tegucigalpa"


def draw_basilica_suyapa(c, x, base):
    """Basílica de Suyapa: Honduras' pilgrimage basilica — red-roofed white
    nave with the pair of ornate towers framing the tiny dark virgin's shrine."""
    white = rgb(240, 238, 232)
    dark = rgb(198, 196, 190)
    red = rgb(172, 72, 52)
    width = 22
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, white)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    # red gable roof
    for i in range(4):
        span = 6 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, red)
    # ornate twin towers — white with red caps
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 15, tx + 5, base, white)
        c.line(tx + 4, base - 15, tx + 4, base, dark)
        # arched belfry openings
        c.fill_rect(tx + 1, base - 13, tx + 3, base - 10, INK)
        c.line(tx + 2, base - 13, tx + 2, base - 10, white)
        # red pyramid cap
        for i in range(4):
            span = max(0, 2 - i)
            y = base - 16 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, red)
        c.line(tx + 2, base - 20, tx + 2, base - 21, GOLD)
    # the tiny shrine niche — home of the virgin
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x, base - 4, GOLD)

def draw_catedral_tegucigalpa(c, x, base):
    """Catedral de San Miguel Arcángel: ochre colonial baroque — heavy ornate
    facade with the single tall tower and gilded retablo hint."""
    ochre = rgb(216, 186, 134)
    dark = rgb(170, 140, 94)
    width = 20
    x0 = x - width // 2
    # facade mass — heavy colonial proportions
    c.fill_rect(x0 + 3, base - 10, x0 + width, base, ochre)
    c.fill_rect(x0 + width - 3, base - 10, x0 + width, base, dark)
    # ornate portal tiers — stacked columns + scrolls hint
    c.fill_rect(x - 2, base - 8, x + 2, base, dark)
    c.fill_rect(x - 1, base - 7, x + 1, base, INK)
    c.line(x - 3, base - 5, x + 3, base - 5, dark)
    # gable with scrolls
    for i in range(3):
        span = 4 - i
        y = base - 11 - i
        c.line(x - span, y, x + span, y, ochre)
    c.set(x - 4, base - 11, dark)
    c.set(x + 4, base - 11, dark)
    # single tall bell tower at the left corner
    tx = x0
    c.fill_rect(tx, base - 17, tx + 4, base, ochre)
    c.line(tx + 3, base - 17, tx + 3, base, dark)
    c.fill_rect(tx + 1, base - 15, tx + 2, base - 11, INK)
    # white cap + cross
    c.fill_rect(tx, base - 19, tx + 4, base - 17, rgb(240, 236, 226))
    c.line(tx + 2, base - 20, tx + 2, base - 22, GOLD)

def draw_palacio_legislativo_hn(c, x, base):
    """Palacio Legislativo de Honduras: modernist concrete civic block —
    horizontal louvred bands, raised pilotis, the curved chamber shell."""
    concrete = rgb(198, 194, 184)
    dark = rgb(152, 148, 138)
    width = 24
    x0 = x - width // 2
    # main louvred slab raised on pilotis
    c.fill_rect(x0 + 2, base - 9, x0 + width - 2, base - 2, concrete)
    c.fill_rect(x0 + width - 5, base - 9, x0 + width - 2, base - 2, dark)
    # horizontal louvre bands
    for wy in range(base - 8, base - 3, 2):
        c.line(x0 + 3, wy, x0 + width - 3, wy, dark)
    # pilotis — the raised ground floor
    for px in range(x0 + 3, x0 + width - 3, 4):
        c.line(px, base - 2, px, base, concrete)
    # curved assembly chamber shell at one end
    paint_dome(c, x0 + width - 6, base - 9, 3, concrete, dark)

def draw_cristo_picacho(c, x, base):
    """Cristo de El Picacho: the white Christ statue on its hilltop pedestal
    overlooking Tegucigalpa — outstretched arms in the corcovado manner."""
    white = rgb(238, 238, 234)
    dark = rgb(198, 198, 192)
    stone = rgb(170, 158, 140)
    # squared stone pedestal with arch niches
    c.fill_rect(x - 3, base - 5, x + 3, base, stone)
    c.line(x + 3, base - 5, x + 3, base, rgb(132, 120, 104))
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, INK)
    c.line(x - 3, base - 5, x + 3, base - 5, dark)
    # white christ — vertical body, horizontal outstretched arms
    c.fill_rect(x - 1, base - 10, x + 1, base - 5, white)
    c.line(x + 1, base - 10, x + 1, base - 5, dark)
    c.line(x - 4, base - 9, x + 4, base - 9, white)
    c.line(x - 4, base - 8, x - 3, base - 8, white)
    c.line(x + 3, base - 8, x + 4, base - 8, white)
    # head
    c.set(x, base - 11, white)

def draw_teatro_bonilla(c, x, base):
    """Teatro Nacional Manuel Bonilla: compact neoclassical playhouse —
    columned portico, arched entries, pale pink-and-white facade."""
    pink = rgb(226, 196, 186)
    dark = rgb(184, 154, 144)
    white = rgb(244, 240, 234)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, pink)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # triple arched entries
    for ax in range(x0 + 2, x0 + width - 3, 5):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax, base - 4, white)
        c.set(ax + 2, base - 4, white)
    # upper columned loggia
    for cxn in range(x0 + 2, x0 + width - 2, 4):
        c.line(cxn, base - 7, cxn, base - 5, white)
    # entablature + parapet statues hint
    c.line(x0, base - 8, x0 + width, base - 8, white)
    c.set(x - 3, base - 9, dark)
    c.set(x + 3, base - 9, dark)

LANDMARKS = [
    ("basilica-de-suyapa", draw_basilica_suyapa, 20),
    ("catedral-de-san-miguel-arcangel", draw_catedral_tegucigalpa, 56),
    ("palacio-legislativo-de-honduras", draw_palacio_legislativo_hn, 92),
    ("cristo-de-el-picacho", draw_cristo_picacho, 128),
    ("teatro-nacional-manuel-bonilla", draw_teatro_bonilla, 160),
]
