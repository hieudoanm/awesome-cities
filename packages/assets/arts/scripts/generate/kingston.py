"""Bespoke landmark portraits for Kingston — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb, paint_dome


CITY_ID = "kingston"


def draw_devon_house(c, x, base):
    """Devon House: the great jamaican great house — white two-storey colonial
    mansion, deep shuttered verandas on both levels, hipped roof."""
    white = rgb(240, 238, 232)
    dark = rgb(198, 196, 190)
    roof = rgb(138, 98, 66)
    green = rgb(86, 128, 84)
    width = 22
    x0 = x - width // 2
    # two-storey mass
    c.fill_rect(x0, base - 9, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # deep full-width verandas on both storeys — shadowed recess behind posts
    c.fill_rect(x0 + 1, base - 3, x0 + width - 1, base, dark)
    c.fill_rect(x0 + 1, base - 6, x0 + width - 1, base - 4, dark)
    # veranda posts in white — the colonnaded double gallery
    for vx in range(x0 + 1, x0 + width, 4):
        c.line(vx, base - 3, vx, base, white)
        c.line(vx, base - 6, vx, base - 4, white)
    # green louvred jalousies only in the upper wall — sparse accents
    for vx in range(x0 + 3, x0 + width - 1, 6):
        c.line(vx, base - 8, vx, base - 7, green)
    # hipped roof
    for i in range(4):
        span = width // 2 + 1 - i * 3
        y = base - 10 - i
        c.line(x - span, y, x + span, y, roof)
    # central gablet
    c.line(x - 1, base - 13, x + 1, base - 13, white)

def draw_holy_trinity_jm(c, x, base):
    """Holy Trinity Cathedral, Kingston: romanesque red-brick cathedral —
    twin towers with copper-green domes, round-arched entry trio."""
    brick = rgb(164, 92, 66)
    dark = rgb(126, 66, 46)
    width = 22
    x0 = x - width // 2
    # nave
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, brick)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    # round arched entry trio
    for ax in range(x0 + 5, x0 + width - 6, 5):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax + 1, base - 4, brick)
    # rose window
    c.fill_circle(x, base - 7, 1, INK)
    # twin towers with green copper domes
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 14, tx + 5, base, brick)
        c.line(tx + 4, base - 14, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 12, tx + 3, base - 9, INK)
        paint_dome(c, tx + 2, base - 14, 2, rgb(102, 152, 128), rgb(72, 114, 96))
        c.line(tx + 2, base - 16, tx + 2, base - 17, GOLD)

def draw_ward_theatre(c, x, base):
    """Ward Theatre: Kingston's classical playhouse — pale blue-and-white
    facade with the columned portico and arched entrance loggia."""
    blue = rgb(168, 196, 216)
    white = rgb(244, 244, 240)
    dark = rgb(132, 158, 178)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, blue)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # columned portico centre
    for cxn in range(x - 4, x + 5, 2):
        c.line(cxn, base - 6, cxn, base - 1, white)
    # triple arches
    for ax in range(x0 + 2, x0 + width - 4, 6):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax + 1, base - 4, white)
    # entablature + pediment
    c.line(x0, base - 8, x0 + width, base - 8, white)
    for i in range(3):
        span = 5 - i
        y = base - 9 - i
        c.line(x - span, y, x + span, y, white)

def draw_heroes_monument_jm(c, x, base):
    """National Heroes Park cenotaph: the pale stone mass — stacked horizontal
    slabs rising to the sculpted soldier figures, eternal flame bowl in front."""
    stone = rgb(210, 204, 190)
    dark = rgb(164, 158, 144)
    # stacked horizontal slabs — the monument's layered mass
    c.fill_rect(x - 6, base - 2, x + 6, base, stone)
    c.fill_rect(x - 5, base - 4, x + 5, base - 2, stone)
    c.fill_rect(x - 4, base - 6, x + 4, base - 4, stone)
    c.line(x - 6, base - 2, x + 6, base - 2, dark)
    c.line(x - 5, base - 4, x + 5, base - 4, dark)
    # figure silhouettes atop — two soldiers flanking the wreath
    c.line(x - 2, base - 6, x - 2, base - 9, stone)
    c.line(x + 2, base - 6, x + 2, base - 9, stone)
    c.set(x - 2, base - 10, stone)
    c.set(x + 2, base - 10, stone)
    c.line(x - 1, base - 7, x + 1, base - 7, dark)
    # eternal flame bowl in front
    c.fill_rect(x - 1, base, x + 1, base, dark)
    c.set(x, base - 1, rgb(240, 150, 50))

def draw_bob_marley_museum(c, x, base):
    """Bob Marley Museum: the timber colonial house on Hope Road — white
    gingerbread veranda, green shutters, painted with rasta color accents."""
    white = rgb(240, 238, 230)
    dark = rgb(196, 194, 186)
    green = rgb(86, 128, 84)
    roof = rgb(148, 90, 58)
    width = 18
    x0 = x - width // 2
    # timber house
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    # green shuttered windows in pairs
    for wx in range(x0 + 2, x0 + width - 2, 5):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, green)
        c.fill_rect(wx, base - 3, wx + 1, base - 1, green)
    # gingerbread veranda trim
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    # pitched roof
    for i in range(4):
        span = width // 2 - i * 2
        y = base - 9 - i
        c.line(x - span, y, x + span, y, roof)
    # rasta accent — painted gate stripes at the entrance
    c.set(x - 1, base, rgb(210, 52, 44))
    c.set(x, base, rgb(240, 200, 60))
    c.set(x + 1, base, rgb(70, 150, 90))

LANDMARKS = [
    ("devon-house", draw_devon_house, 20),
    ("holy-trinity-cathedral-kingston", draw_holy_trinity_jm, 56),
    ("ward-theatre", draw_ward_theatre, 92),
    ("national-heroes-park-monument", draw_heroes_monument_jm, 128),
    ("bob-marley-museum", draw_bob_marley_museum, 160),
]
