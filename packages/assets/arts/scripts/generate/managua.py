"""Bespoke landmark portraits for Managua — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, CONCRETE_DARK, GLASS_DARK, rgb, paint_dome


CITY_ID = "managua"


def draw_vieja_catedral_ni(c, x, base):
    """Antigua Catedral de Managua: the quake-hollowed shell — ornate twin-towered
    facade standing empty, dark gaping unglazed openings, no roof behind."""
    stone = rgb(214, 196, 162)
    dark = rgb(168, 150, 118)
    width = 22
    x0 = x - width // 2
    # facade wall only — visibly hollow
    c.fill_rect(x0 + 4, base - 10, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 10, x0 + width - 4, base, dark)
    # gaping dark unglazed arches — the ruin's hollow stare
    for ax in range(x0 + 6, x0 + width - 7, 5):
        c.fill_rect(ax, base - 6, ax + 2, base, INK)
        c.fill_rect(ax, base - 9, ax + 2, base - 7, INK)
    # jagged broken skyline behind the facade — collapsed roofline
    for bx in range(x0 + 5, x0 + width - 5, 3):
        c.set(bx, base - 11, stone)
    c.set(x - 2, base - 12, stone)
    c.set(x + 3, base - 11, stone)
    # twin towers — still standing, cupolas intact
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 16, tx + 5, base, stone)
        c.line(tx + 4, base - 16, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 14, tx + 3, base - 11, INK)
        paint_dome(c, tx + 2, base - 16, 2, rgb(150, 172, 188), CONCRETE_DARK)
        c.line(tx + 2, base - 18, tx + 2, base - 19, GOLD)

def draw_nueva_catedral_ni(c, x, base):
    """Catedral Metropolitana de Managua: brutalist concrete — the flat slab
    roof carrying a field of small dome cupolas like eggs in a carton."""
    concrete = rgb(196, 190, 178)
    dark = rgb(152, 146, 134)
    width = 24
    x0 = x - width // 2
    # great rectangular volume
    c.fill_rect(x0, base - 10, x0 + width, base, concrete)
    c.fill_rect(x0 + width - 4, base - 10, x0 + width, base, dark)
    # tall slit openings in the walls
    for wx in range(x0 + 2, x0 + width - 3, 4):
        c.line(wx, base - 8, wx, base - 3, INK)
    # the egg-carton roof — rows of small cupola domes
    for cxn in range(x0 + 2, x0 + width - 1, 4):
        paint_dome(c, cxn, base - 10, 2, rgb(172, 168, 158), dark)
    # second rank behind
    for cxn in range(x0 + 4, x0 + width - 2, 6):
        paint_dome(c, cxn, base - 12, 1, rgb(172, 168, 158), dark)
    # corner bell tower — plain modern slab
    bx = x0 - 2
    c.fill_rect(bx - 1, base - 16, bx + 1, base, concrete)
    c.fill_rect(bx - 1, base - 15, bx + 1, base - 12, INK)

def draw_palacio_cultura_ni(c, x, base):
    """Palacio de la Cultura, Managua: the surviving neoclassical palace —
    long white colonnaded facade with the central pediment, pre-quake soul."""
    white = rgb(240, 236, 226)
    dark = rgb(198, 194, 184)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # long colonnade
    for cxn in range(x0 + 2, x0 + width - 2, 3):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # central pediment
    c.fill_rect(x - 4, base - 9, x + 4, base - 7, white)
    for i in range(3):
        span = 4 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)
    # low tiled roof edge
    c.line(x0, base - 8, x0 + width, base - 8, rgb(172, 96, 62))

def draw_teatro_ruben_dario(c, x, base):
    """Teatro Nacional Rubén Darío: white modernist riverfront theatre —
    sweeping curved lobby glass, tall fly tower rising sheer behind."""
    white = rgb(236, 238, 240)
    dark = rgb(192, 194, 198)
    width = 24
    x0 = x - width // 2
    # curved glass lobby band
    c.fill_rect(x0, base - 4, x0 + width - 6, base, white)
    c.line(x0 + 1, base - 2, x0 + width - 7, base - 2, GLASS_DARK)
    # canopy swooping over the entry
    c.line(x0 - 1, base - 5, x0 + 10, base - 6, white)
    c.line(x0 - 1, base - 5, x0 - 1, base - 4, dark)
    # sheer fly tower — the tall blank stage house
    c.fill_rect(x0 + width - 8, base - 15, x0 + width, base, white)
    c.fill_rect(x0 + width - 2, base - 15, x0 + width, base, dark)
    c.line(x0 + width - 8, base - 15, x0 + width, base - 15, dark)
    # stair-stepped side mass
    c.fill_rect(x0 + width - 10, base - 9, x0 + width - 8, base - 4, white)

def draw_monumento_dario(c, x, base):
    """Monumento a Rubén Darío: the white marble poet — winged figure group
    on a tall fluted column drum over the cascade basin."""
    white = rgb(242, 240, 236)
    dark = rgb(202, 200, 194)
    # stepped cascade basin
    c.fill_rect(x - 6, base - 1, x + 6, base, rgb(150, 190, 214))
    c.fill_rect(x - 5, base - 2, x + 5, base - 1, white)
    # tall drum pedestal
    c.fill_rect(x - 2, base - 8, x + 2, base - 2, white)
    c.line(x + 2, base - 8, x + 2, base - 2, dark)
    # fluting
    c.line(x - 1, base - 7, x - 1, base - 3, dark)
    # cap
    c.fill_rect(x - 3, base - 9, x + 3, base - 8, white)
    # winged figure — spread wings in silhouette
    sy = base - 10
    c.line(x, sy, x, sy - 3, white)
    c.line(x - 1, sy - 2, x - 3, sy - 4, white)
    c.line(x + 1, sy - 2, x + 3, sy - 4, white)
    c.set(x - 3, sy - 5, white)
    c.set(x + 3, sy - 5, white)

LANDMARKS = [
    ("antigua-catedral-de-managua", draw_vieja_catedral_ni, 20),
    ("catedral-metropolitana-de-managua", draw_nueva_catedral_ni, 56),
    ("palacio-de-la-cultura-managua", draw_palacio_cultura_ni, 92),
    ("teatro-nacional-ruben-dario", draw_teatro_ruben_dario, 128),
    ("monumento-a-ruben-dario", draw_monumento_dario, 160),
]
