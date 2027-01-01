"""Bespoke landmark portraits for León — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.mexico_kit import monumental_arch, stadium_bowl

CITY_ID = "leon"


def draw_cathedral(c, x, base):
    """León Cathedral: pale twin-towered basilica with a richly tiered facade
    and small central pediment."""
    stone = rgb(206, 176, 126)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 9, base - 13, x + 9, base, stone)
    for tx in (x - 11, x + 11):
        c.fill_rect(tx - 2, base - 21, tx + 2, base, stone)
        for yy in (base - 15, base - 10):
            c.fill_rect(tx - 1, yy, tx + 1, yy + 3, INK)
        c.fill_poly([(tx - 2, base - 21), (tx, base - 26), (tx + 2, base - 21)], dark)
    c.fill_poly([(x - 7, base - 13), (x, base - 18), (x + 7, base - 13)], stone)
    c.fill_rect(x - 2, base - 6, x + 2, base, INK)
    c.set(x, base - 10, INK)
    c.line(x - 11, base, x + 13, base, dark)


def draw_arco_calzada(c, x, base):
    """Arco de la Calzada: ceremonial neoclassical triumphal arch crowned by
    León's proud bronze lion."""
    monumental_arch(c, x, base, rgb(190, 160, 116))
    # small lion silhouette standing over the attic
    bronze = rgb(72, 96, 68)
    c.fill_rect(x - 2, base - 18, x + 3, base - 16, bronze)
    c.set(x + 4, base - 17, bronze)
    c.set(x - 3, base - 17, bronze)
    c.line(x + 4, base - 18, x + 5, base - 19, bronze)


def draw_templo_expiatorio(c, x, base):
    """Templo Expiatorio: vertical neo-Gothic church — twin stone towers,
    pointed openings and clustered spires."""
    stone = rgb(188, 158, 112)
    dark = shade(stone, 0.52)
    c.fill_rect(x - 8, base - 14, x + 8, base, stone)
    for tx in (x - 7, x + 7):
        c.fill_rect(tx - 1, base - 21, tx + 1, base, stone)
        c.fill_poly([(tx - 2, base - 21), (tx, base - 31), (tx + 2, base - 21)], dark)
        for yy in (base - 17, base - 12):
            c.fill_rect(tx - 1, yy, tx + 1, yy + 2, INK)
    c.fill_poly([(x - 6, base - 14), (x, base - 23), (x + 6, base - 14)], stone)
    c.fill_rect(x - 1, base - 18, x + 1, base - 10, INK)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 8, base, x + 8, base, dark)


def draw_estadio_leon(c, x, base):
    """Estadio León: compact green-and-concrete football bowl with repeating
    external ribs."""
    concrete = rgb(168, 164, 148)
    green = rgb(62, 118, 66)
    stadium_bowl(c, x, base, concrete, fins=True)
    c.line(x - 13, base - 8, x + 13, base - 8, green)
    c.line(x - 12, base - 7, x + 12, base - 7, green)


def draw_forum_cultural(c, x, base):
    """Forum Cultural Guanajuato: low modern cultural complex — long terrace,
    geometric museum block and slim civic mast."""
    concrete = rgb(178, 170, 148)
    glass = rgb(74, 112, 132)
    dark = shade(concrete, 0.55)
    c.fill_rect(x - 14, base - 5, x + 14, base, concrete)
    c.fill_rect(x - 12, base - 10, x + 2, base - 5, glass)
    for wx in range(x - 11, x + 1, 3):
        c.line(wx, base - 10, wx, base - 5, shade(glass, 0.6))
    c.fill_rect(x + 5, base - 8, x + 12, base - 5, concrete)
    c.line(x + 8, base - 8, x + 8, base - 18, INK)
    c.fill_rect(x + 7, base - 19, x + 9, base - 18, GOLD)
    c.line(x - 14, base, x + 14, base, dark)


BESPOKE = {
    CITY_ID: [
        ("leon-cathedral", draw_cathedral, 20),
        ("arco-de-la-calzada", draw_arco_calzada, 56),
        ("templo-expiatorio", draw_templo_expiatorio, 94),
        ("estadio-leon", draw_estadio_leon, 128),
        ("forum-cultural-guanajuato", draw_forum_cultural, 162),
    ]
}
