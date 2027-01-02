"""Bespoke landmark portraits for Kumasi — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "kumasi"


def draw_kumasi_central_mosque(c, x, base):
    """Kumasi Central Mosque: the golden-domed landmark — vast prayer
    hall, four corner minarets, the gleaming central cupola."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    c.fill_rect(x - 9, base - 6, x + 9, base, white)
    for ax in range(x - 7, x + 8, 3):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(84, 72, 58))
    paint_dome(c, x, base - 6, 4, GOLD, rgb(190, 142, 40))
    c.line(x, base - 10, x, base - 12, GOLD)
    for tx in (x - 11, x + 10):
        c.fill_rect(tx, base - 13, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], rgb(100, 104, 112))
        c.line(tx, base - 16, tx, base - 18, GOLD)


def draw_manhyia(c, x, base):
    """Manhyia Palace: the Ashanti king's seat — long colonial-era facade,
    arcaded veranda, the ceremonial courtyard wall."""
    cream = rgb(230, 216, 188)
    dark = rgb(186, 172, 144)
    terra = rgb(170, 100, 70)
    width = 22
    x0 = x - width // 2
    # arcaded two-storey facade
    c.fill_rect(x0, base - 9, x0 + width, base, cream)
    for ax in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(ax, base - 4, ax + 1, base - 1, rgb(76, 62, 48))
        c.fill_rect(ax, base - 8, ax + 1, base - 6, rgb(76, 62, 48))
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # tiled roof
    c.fill_rect(x0 - 1, base - 10, x0 + width + 1, base - 9, terra)
    c.line(x0 - 1, base - 10, x0 + width + 1, base - 10, dark)


def draw_asafo_market(c, x, base):
    """Asafo Market gate: the kejetia edge — deep arched entry, trading
    hall roofs stretching behind."""
    ochre = rgb(202, 158, 100)
    dark = rgb(160, 122, 72)
    iron = rgb(146, 126, 98)
    width = 20
    x0 = x - width // 2
    # gatehouse
    c.fill_rect(x0, base - 7, x0 + width, base, ochre)
    for by in range(base - 2, base - 7, -2):
        c.line(x0, by, x0 + width, by, dark)
    # deep arch
    c.fill_rect(x - 1, base - 4, x + 1, base, rgb(62, 46, 32))
    c.fill_circle(x, base - 4, 1, rgb(62, 46, 32))
    # iron trading roofs behind — repetitive gable rhythm
    for gx in range(x0 + 2, x0 + width - 3, 5):
        c.fill_poly([(gx, base - 7), (gx + 2, base - 9), (gx + 4, base - 7)], iron)


def draw_baba_yara(c, x, base):
    """Baba Yara Stadium: Kumasi's great open bowl — continuous concrete tiers,
    Ghana red-yellow-green seats and the covered western grandstand."""
    concrete = rgb(190, 184, 170)
    dark = rgb(124, 120, 110)
    red = rgb(176, 50, 42)
    yellow = rgb(210, 164, 48)
    green = rgb(66, 132, 76)
    grass = rgb(62, 126, 70)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, red)
    c.fill_ellipse(x, base - 4, 9, 2, yellow)
    c.fill_ellipse(x, base - 4, 7, 1, green)
    c.fill_ellipse(x, base - 4, 5, 1, grass)
    c.fill_rect(x - 8, base - 10, x + 8, base - 8, concrete)
    c.fill_poly([(x - 8, base - 10), (x, base - 12), (x + 8, base - 10)], rgb(216, 212, 198))
    c.line(x - 8, base - 10, x + 8, base - 10, dark)
    for px in (x - 14, x + 14):
        c.line(px, base, px, base - 12, dark)
        c.fill_rect(px - 1, base - 13, px + 1, base - 12, rgb(226, 224, 202))


def draw_kumasi_cathedral(c, x, base):
    """St Peter's Cathedral, Kumasi: the red-brick basilica — twin towers,
    deep arched portal, mission mass."""
    brick = rgb(162, 94, 64)
    dark = rgb(126, 72, 48)
    slate = rgb(98, 102, 110)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 12, tx + 3, base, brick)
        c.line(tx, base - 12, tx, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 7, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 15), (tx + 4, base - 12)], slate)
    c.fill_rect(x - 5, base - 9, x + 4, base, brick)
    c.fill_poly([(x - 5, base - 9), (x, base - 12), (x + 4, base - 9)], slate)
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(64, 48, 34))


LANDMARKS = [
    ("kumasi-central-mosque", draw_kumasi_central_mosque, 20),
    ("manhyia-palace", draw_manhyia, 56),
    ("asafo-market-gate", draw_asafo_market, 94),
    ("baba-yara-stadium", draw_baba_yara, 130),
    ("kumasi-cathedral", draw_kumasi_cathedral, 162),
]
