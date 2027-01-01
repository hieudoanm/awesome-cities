"""Bespoke landmark portraits for Brussels — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import cathedral, palace, tower

CITY_ID = "brussels"


def draw_atomium(c, x, base):
    """Atomium: nine gleaming spheres connected by diagonal tubes in a giant
    iron-crystal lattice."""
    metal = rgb(176, 184, 184)
    dark = shade(metal, 0.52)
    nodes = [(x - 8, base - 3), (x + 8, base - 3), (x - 5, base - 13),
             (x + 5, base - 13), (x, base - 23)]
    for ax, ay in nodes[:2]:
        c.line(ax, ay, x, base - 23, dark)
    c.line(x - 5, base - 13, x + 5, base - 13, dark)
    for nx, ny in nodes:
        c.fill_circle(nx, ny, 3, metal)
        c.set(nx + 1, ny + 1, dark)


def draw_town_hall(c, x, base):
    """Brussels Town Hall: ornate Gothic facade with a very tall openwork spire."""
    stone = rgb(188, 158, 110)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 10, base - 10, x + 10, base, stone)
    for wx in range(x - 8, x + 9, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 3, INK)
    c.fill_rect(x - 2, base - 24, x + 2, base - 10, stone)
    c.fill_poly([(x - 3, base - 24), (x, base - 33), (x + 3, base - 24)], dark)
    c.line(x, base - 33, x, base - 35, GOLD)
    c.line(x - 10, base, x + 10, base, dark)


def draw_cathedral(c, x, base):
    """St Michael and St Gudula: broad twin-towered Brabantine Gothic cathedral."""
    cathedral(c, x, base, rgb(190, 164, 120), spires=2, height=17)
    # strong square bell openings
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 1, base - 18, tx + 1, base - 13, INK)


def draw_royal_palace(c, x, base):
    """Royal Palace of Brussels: long white classical facade with columned center."""
    palace(c, x, base, rgb(214, 202, 174), width=29, height=8, columns=True)


def draw_cinquantenaire(c, x, base):
    """Cinquantenaire: grand triple triumphal arch with extended curved wings."""
    stone = rgb(196, 170, 120)
    dark = shade(stone, 0.56)
    # wings
    c.fill_rect(x - 14, base - 7, x - 6, base, stone)
    c.fill_rect(x + 6, base - 7, x + 14, base, stone)
    # central arch mass
    c.fill_rect(x - 6, base - 15, x + 6, base, stone)
    c.fill_rect(x - 2, base - 9, x + 2, base, INK)
    c.set(x - 3, base - 10, INK)
    c.set(x + 3, base - 10, INK)
    c.fill_rect(x - 5, base - 18, x + 5, base - 15, stone)
    # tiny quadriga silhouette
    c.line(x - 2, base - 18, x + 2, base - 20, dark)
    c.line(x - 14, base, x + 14, base, dark)


BESPOKE = {
    CITY_ID: [
        ("atomium", draw_atomium, 20),
        ("brussels-town-hall", draw_town_hall, 56),
        ("st-michael-and-st-gudula-cathedral", draw_cathedral, 94),
        ("royal-palace-of-brussels", draw_royal_palace, 128),
        ("cinquantenaire", draw_cinquantenaire, 162),
    ]
}
