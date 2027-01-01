"""Bespoke landmark portraits for Santo Domingo — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb, paint_dome


CITY_ID = "santo-domingo"


def draw_alcazar_colon(c, x, base):
    """Alcázar de Colón: the viceregal palace — honey-stone gothic-isabelline
    facade, double loggia of arches stacked in two tiers."""
    stone = rgb(212, 184, 138)
    dark = rgb(166, 138, 96)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0, base - 9, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # double loggia — two tiers of arches, the signature face
    for ax in range(x0 + 2, x0 + width - 3, 4):
        # lower tier
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.set(ax + 1, base - 4, stone)
        # upper tier
        c.fill_rect(ax, base - 8, ax + 2, base - 6, INK)
        c.set(ax + 1, base - 8, stone)
    # crenellated parapet
    for bx in range(x0, x0 + width + 1, 3):
        c.line(bx, base - 9, bx, base - 11, stone)

def draw_catedral_primada(c, x, base):
    """Catedral Primada de América: the first cathedral — massive limestone
    gothic bulk, twin flat-topped towers, deeply recessed portal."""
    stone = rgb(216, 196, 158)
    dark = rgb(170, 150, 114)
    width = 22
    x0 = x - width // 2
    # massive nave block
    c.fill_rect(x0 + 4, base - 10, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 10, x0 + width - 4, base, dark)
    # deeply recessed gothic portal — nested arches
    c.fill_rect(x - 2, base - 6, x + 2, base, dark)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.line(x - 2, base - 6, x + 2, base - 6, stone)
    # lancet windows
    for wx in range(x0 + 6, x0 + width - 6, 6):
        c.line(wx, base - 8, wx, base - 5, INK)
    # twin flat-topped towers — plain massive belfries
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 16, tx + 5, base, stone)
        c.line(tx + 4, base - 16, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 14, tx + 3, base - 11, INK)
        # flat cap — no spires, fortress-plain
        c.line(tx - 1, base - 16, tx + 5, base - 16, dark)

def draw_faro_colon(c, x, base):
    """Faro a Colón: the colossal cross-shaped lighthouse — massive concrete
    cross-plan monument with the horizontal beam slit windows."""
    concrete = rgb(186, 178, 166)
    dark = rgb(142, 134, 122)
    width = 30
    x0 = x - width // 2
    # long horizontal arm — the crossbeam mass
    c.fill_rect(x0, base - 6, x0 + width, base, concrete)
    c.fill_rect(x0 + width - 3, base - 6, x0 + width, base, dark)
    # vertical arm stepping higher — the upright of the cross
    c.fill_rect(x - 5, base - 12, x + 5, base - 6, concrete)
    c.line(x + 5, base - 12, x + 5, base - 6, dark)
    # slit window rows along the horizontal beam
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.set(wx, base - 3, INK)
        c.set(wx, base - 5, INK)
    # slit windows up the vertical arm
    for wy in range(base - 11, base - 7, 2):
        c.set(x, wy, INK)
    # crenellated crown edges
    for bx in range(x0, x0 + width + 1, 4):
        c.line(bx, base - 6, bx, base - 8, concrete)

def draw_fortaleza_ozama(c, x, base):
    """Fortaleza Ozama: the oldest fort in the Americas — medieval stone
    keep, the Tower of Homage with its tiny turret crown, river walls."""
    stone = rgb(196, 178, 146)
    dark = rgb(152, 134, 104)
    width = 22
    x0 = x - width // 2
    # curtain walls
    c.fill_rect(x0 + 5, base - 5, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 5, x0 + width, base, dark)
    for bx in range(x0 + 5, x0 + width + 1, 3):
        c.line(bx, base - 5, bx, base - 7, stone)
    # tower of homage — tall medieval keep
    tx = x0
    c.fill_rect(tx, base - 15, tx + 6, base, stone)
    c.line(tx + 5, base - 15, tx + 5, base, dark)
    for bx in range(tx, tx + 7, 2):
        c.line(bx, base - 15, bx, base - 17, stone)
    # tiny turret crown — the watchtower cap
    c.fill_rect(tx + 2, base - 20, tx + 4, base - 17, stone)
    c.line(tx + 4, base - 20, tx + 4, base - 17, dark)
    c.line(tx + 3, base - 20, tx + 3, base - 21, INK)
    # slit windows up the keep
    for wy in range(base - 12, base - 2, 4):
        c.set(tx + 2, wy, INK)
        c.set(tx + 4, wy, INK)

def draw_panteon_nacional_do(c, x, base):
    """Panteón Nacional: the jesuit church turned national mausoleum —
    white-and-ochre baroque facade, curved gable scrolls, small dome."""
    white = rgb(238, 232, 220)
    ochre = rgb(206, 168, 116)
    dark = rgb(164, 130, 86)
    width = 18
    x0 = x - width // 2
    # baroque facade — white with ochre pilasters
    c.fill_rect(x0, base - 10, x0 + width, base, white)
    for px in range(x0 + 2, x0 + width, 5):
        c.line(px, base - 9, px, base, ochre)
    c.fill_rect(x0 + width - 2, base - 10, x0 + width, base, dark)
    # central portal + balcony
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.fill_rect(x - 1, base - 8, x + 1, base - 6, INK)
    c.line(x - 2, base - 5, x + 2, base - 5, ochre)
    # curved baroque gable with scrolls
    for i in range(4):
        span = max(1, 5 - i * 2)
        y = base - 11 - i
        c.line(x - span, y, x + span, y, white)
    c.set(x - 5, base - 11, ochre)
    c.set(x + 5, base - 11, ochre)
    # small dome behind
    paint_dome(c, x + 5, base - 10, 2, ochre, dark)
    c.line(x, base - 15, x, base - 16, GOLD)

LANDMARKS = [
    ("alcazar-de-colon", draw_alcazar_colon, 20),
    ("catedral-primada-de-america", draw_catedral_primada, 56),
    ("faro-a-colon", draw_faro_colon, 92),
    ("fortaleza-ozama", draw_fortaleza_ozama, 128),
    ("panteon-nacional-de-la-republica-dominicana", draw_panteon_nacional_do, 160),
]
