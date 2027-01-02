"""Bespoke landmark portraits for Bamako — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "bamako"


def draw_grand_mosque_bamako(c, x, base):
    """Grand Mosque of Bamako: the riverside mosque — white massing with
    twin minarets, central dome, deep entry portal."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    # prayer hall
    c.fill_rect(x - 7, base - 6, x + 7, base, white)
    for ax in range(x - 5, x + 6, 3):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(84, 72, 58))
    # central dome
    paint_dome(c, x, base - 6, 3, white, dark)
    c.line(x, base - 9, x, base - 11, GOLD)
    # twin minarets — square section, malian style
    for tx in (x - 9, x + 7):
        c.fill_rect(tx, base - 13, tx + 2, base, white)
        c.line(tx, base - 13, tx, base, dark)
        c.fill_rect(tx - 1, base - 15, tx + 3, base - 13, white)
        c.fill_poly([(tx - 1, base - 15), (tx + 1, base - 18), (tx + 3, base - 15)], rgb(100, 104, 112))
        c.line(tx + 1, base - 18, tx + 1, base - 20, GOLD)


def draw_bamako_cathedral(c, x, base):
    """Bamako Cathedral — Sacred Heart: the red-brick Sahelian church —
    heavy nave, twin small towers, mission simplicity."""
    brick = rgb(164, 100, 70)
    dark = rgb(128, 76, 52)
    slate = rgb(96, 100, 108)
    # heavy nave
    c.fill_rect(x - 8, base - 8, x + 8, base, brick)
    c.fill_poly([(x - 8, base - 8), (x, base - 12), (x + 8, base - 8)], slate)
    # arched windows
    for wx in range(x - 5, x + 6, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # twin small towers flanking the west front
    for tx in (x - 8, x + 6):
        c.fill_rect(tx, base - 11, tx + 2, base - 8, brick)
        c.fill_poly([(tx - 1, base - 11), (tx + 1, base - 14), (tx + 3, base - 11)], slate)
    # rose window
    c.fill_circle(x, base - 5, 1, rgb(100, 130, 168))


def draw_mali_museum(c, x, base):
    """National Museum of Mali: the Sahelian-modernist museum — white
    concrete with the deep colonnade, malian mud-arch references."""
    white = rgb(232, 226, 214)
    dark = rgb(188, 182, 168)
    width = 20
    x0 = x - width // 2
    # main block
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    # deep colonnade — tall thin openings
    for cx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(cx, base - 5, cx + 1, base, rgb(76, 64, 50))
    # flat roof with sahelian parapet horns
    c.fill_rect(x0 - 1, base - 8, x0 + width + 1, base - 7, white)
    for px in range(x0, x0 + width + 1, 5):
        c.line(px, base - 8, px, base - 10, white)
    c.line(x0 - 1, base - 8, x0 + width + 1, base - 8, dark)


def draw_26_mars(c, x, base):
    """Stade du 26 Mars: Bamako's partly sunken Chinese-built national
    stadium — bare concrete tiers, open bowl, one modest grandstand roof."""
    concrete = rgb(190, 184, 172)
    dark = rgb(142, 136, 126)
    earth = rgb(160, 100, 62)
    width = 28
    x0 = x - width // 2
    # reddish earth berm around the sunken bowl
    c.fill_poly([(x0, base), (x0 + 3, base - 3), (x0 + width - 3, base - 3), (x0 + width, base)], earth)
    c.fill_rect(x0 + 3, base - 5, x0 + width - 3, base - 1, concrete)
    # double-tier long side, bare concrete rather than a wrapped shell
    c.line(x0 + 4, base - 3, x0 + width - 4, base - 3, dark)
    c.line(x0 + 5, base - 5, x0 + width - 5, base - 5, dark)
    c.fill_rect(x - 7, base - 7, x + 7, base - 6, rgb(214, 210, 198))
    c.line(x - 7, base - 7, x + 7, base - 7, dark)
    for px in range(x - 5, x + 6, 3):
        c.line(px, base - 6, px, base - 5, dark)


def draw_independance_bamako(c, x, base):
    """Monument de l'Indépendance: the triumphal independence arch —
    concrete arch-span over the avenue, stepped pilaster legs."""
    concrete = rgb(206, 198, 182)
    dark = rgb(164, 156, 140)
    # stepped pilaster legs
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 10, tx + 3, base, concrete)
        c.line(tx, base - 10, tx, base, dark)
        c.line(tx + 3, base - 10, tx + 3, base, dark)
        c.fill_rect(tx - 1, base - 11, tx + 4, base - 10, concrete)
    # the arch span — curved lintel joining the legs
    for t10 in range(13):
        t = t10 / 12.0
        ax = int(round(x - 6 + t * 12))
        ay = int(round(base - 12 + 2 * (2 * t - 1) ** 2))
        c.set(ax, ay, concrete)
        c.set(ax, ay - 1, concrete)
    # apex finial
    c.line(x, base - 13, x, base - 15, GOLD)


LANDMARKS = [
    ("grand-mosque-of-bamako", draw_grand_mosque_bamako, 20),
    ("bamako-cathedral", draw_bamako_cathedral, 56),
    ("national-museum-of-mali", draw_mali_museum, 94),
    ("stade-du-26-mars", draw_26_mars, 130),
    ("monument-de-l-independance-bamako", draw_independance_bamako, 162),
]
