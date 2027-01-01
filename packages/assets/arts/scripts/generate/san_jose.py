"""Bespoke landmark portraits for San Jose — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb, paint_dome


CITY_ID = "san-jose"


def draw_teatro_nacional_cr(c, x, base):
    """Teatro Nacional de Costa Rica: sandstone belle-époque jewel — arched
    loggia facade, twin allegorical statue niches, mansard crest."""
    stone = rgb(214, 192, 156)
    dark = rgb(168, 146, 112)
    width = 22
    x0 = x - width // 2
    c.fill_rect(x0, base - 9, x0 + width, base, stone)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # arched loggia — three tall entry arches
    for ax in range(x0 + 2, x0 + width - 4, 5):
        c.fill_rect(ax, base - 5, ax + 2, base, INK)
        c.set(ax + 1, base - 5, stone)
    # upper statue niches
    for nx in (x0 + 3, x0 + width - 5):
        c.fill_rect(nx, base - 8, nx + 1, base - 6, INK)
        c.set(nx, base - 7, dark)
    # mansard crest with finials
    c.line(x0, base - 9, x0 + width, base - 9, rgb(240, 234, 220))
    for i in range(2):
        span = width // 2 - 1 - i * 2
        y = base - 10 - i
        c.line(x - span, y, x + span, y, rgb(120, 96, 70))
    for fx in range(x0 + 2, x0 + width, 6):
        c.set(fx, base - 10, dark)

def draw_catedral_san_jose_cr(c, x, base):
    """Catedral Metropolitana de San José: gothic-baroque hybrid — tall twin
    towers with open belfries, crenellated nave parapet, blue domes behind."""
    stone = rgb(224, 212, 190)
    dark = rgb(178, 166, 144)
    width = 22
    x0 = x - width // 2
    # nave with crenellated parapet
    c.fill_rect(x0 + 4, base - 8, x0 + width - 4, base, stone)
    c.fill_rect(x0 + width - 7, base - 8, x0 + width - 4, base, dark)
    for bx in range(x0 + 4, x0 + width - 3, 3):
        c.line(bx, base - 8, bx, base - 10, stone)
    # central pediment + blue dome behind
    paint_dome(c, x, base - 10, 3, rgb(110, 158, 196), rgb(78, 120, 158))
    c.line(x, base - 13, x, base - 14, GOLD)
    # tall twin towers with open belfry arches
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 16, tx + 5, base, stone)
        c.line(tx + 4, base - 16, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 14, tx + 3, base - 11, INK)
        c.line(tx + 2, base - 14, tx + 2, base - 11, stone)
        # small cap dome
        paint_dome(c, tx + 2, base - 16, 2, stone, dark)
        c.line(tx + 2, base - 18, tx + 2, base - 19, INK)

def draw_museo_nacional_cr(c, x, base):
    """Museo Nacional de Costa Rica: the Bellavista fortress — ochre crenellated
    barracks walls with corner bastions and the central entry arch."""
    ochre = rgb(206, 166, 106)
    dark = rgb(162, 124, 72)
    width = 26
    x0 = x - width // 2
    # fortress walls
    c.fill_rect(x0, base - 6, x0 + width, base, ochre)
    c.fill_rect(x0 + width - 3, base - 6, x0 + width, base, dark)
    # crenellations
    for bx in range(x0, x0 + width + 1, 3):
        c.line(bx, base - 6, bx, base - 8, ochre)
    # corner bastions — squat towers slightly higher
    for tx in (x0, x0 + width - 4):
        c.fill_rect(tx, base - 9, tx + 4, base, ochre)
        c.line(tx + 3, base - 9, tx + 3, base, dark)
        c.line(tx, base - 9, tx + 4, base - 9, dark)
    # rifle slits
    for sx in range(x0 + 2, x0 + width - 2, 5):
        c.set(sx, base - 4, INK)
    # central entry arch
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)

def draw_edificio_metalico(c, x, base):
    """Edificio Metálico: the prefabricated iron schoolhouse shipped from
    Belgium — corrugated metal facade, tall narrow windows, pedimented gable."""
    metal = rgb(196, 204, 208)
    dark = rgb(152, 162, 168)
    rust = rgb(180, 120, 80)
    width = 18
    x0 = x - width // 2
    # corrugated metal facade — fine horizontal sheet lines over pale iron
    c.fill_rect(x0, base - 8, x0 + width, base, metal)
    c.fill_rect(x0 + width - 3, base - 8, x0 + width, base, dark)
    for wy in range(base - 7, base, 2):
        c.line(x0, wy, x0 + width - 3, wy, dark)
    # tall narrow windows breaking the corrugation
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 2, rgb(58, 74, 92))
    # pedimented gable
    for i in range(3):
        span = width // 2 - i * 2
        y = base - 9 - i
        c.line(x - span, y, x + span, y, metal)
    # rusted ridge crest — the iron betraying its age
    c.line(x0, base - 9, x0 + width, base - 9, rust)

def draw_estadio_nacional_cr(c, x, base):
    """Estadio Nacional de Costa Rica: the contemporary lattice bowl — white
    exoskeleton of diagonal braces wrapping the dark oval ring."""
    white = rgb(232, 234, 236)
    dark = rgb(120, 128, 136)
    glass = rgb(60, 84, 106)
    width = 30
    x0 = x - width // 2
    # oval bowl mass — dark band
    spans = [(0, 15), (2, 14), (4, 12), (5, 9)]
    for yd, half in spans:
        y = base - yd
        c.line(x - half, y, x + half, y, rgb(176, 180, 186))
        c.line(x + half - 2, y, x + half, y, dark)
    # dark window band
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, glass)
    # white exoskeleton lattice — diagonal braces crossing the skin
    for bx in range(x0, x0 + width, 4):
        c.line(bx, base - 1, bx + 4, base - 6, white)
        c.line(bx + 4, base - 1, bx, base - 6, white)
    # rim line
    c.line(x0, base - 5, x0 + width, base - 5, white)

LANDMARKS = [
    ("teatro-nacional-de-costa-rica", draw_teatro_nacional_cr, 20),
    ("catedral-metropolitana-de-san-jose", draw_catedral_san_jose_cr, 56),
    ("museo-nacional-de-costa-rica", draw_museo_nacional_cr, 92),
    ("edificio-metalico", draw_edificio_metalico, 128),
    ("estadio-nacional-de-costa-rica", draw_estadio_nacional_cr, 160),
]
