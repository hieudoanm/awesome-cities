"""Bespoke landmark portraits for Beirut — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "beirut"


def draw_pigeons_rock(c, x, base):
    """Pigeons' Rock — Raouche: the twin limestone sea-stacks offshore —
    two towering pale arches rising from the mediterranean, the city's
    beloved natural icon."""
    stone = rgb(216, 202, 174)
    dark = rgb(172, 158, 132)
    sea = rgb(70, 110, 148)
    # the sea
    c.fill_rect(x - 10, base - 1, x + 10, base, sea)
    # the great arched stack — the taller rock with its sea-arch
    c.fill_poly([(x - 6, base - 1), (x - 7, base - 9), (x - 4, base - 12), (x - 1, base - 9), (x - 1, base - 1)], stone)
    c.line(x - 7, base - 9, x - 4, base - 12, dark)
    c.line(x - 4, base - 12, x - 1, base - 9, dark)
    # the arch void — sea piercing the rock
    c.fill_poly([(x - 5, base - 1), (x - 5, base - 3), (x - 3, base - 3), (x - 3, base - 1)], sea)
    # the lesser stack — the slender companion
    c.fill_poly([(x + 3, base - 1), (x + 3, base - 8), (x + 5, base - 10), (x + 6, base - 8), (x + 6, base - 1)], stone)
    c.line(x + 3, base - 8, x + 5, base - 10, dark)
    c.line(x + 5, base - 10, x + 6, base - 8, dark)


def draw_mohammad_al_amin(c, x, base):
    """Mohammad Al-Amin Mosque: the blue-domed mosque of martyrs'
    square — the vast azure dome, four towering ottoman minarets,
    amber stone — the city's post-war skyline anchor."""
    amber = rgb(232, 208, 168)
    dark = rgb(186, 164, 128)
    blue = rgb(72, 116, 180)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, amber)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # cascading half-domes + the vast blue dome
    c.fill_ellipse(x - 4, base - 6, 2, 2, blue)
    c.fill_ellipse(x + 4, base - 6, 2, 2, blue)
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, amber)
    c.fill_ellipse(x, base - 8, 4, 3, blue)
    c.line(x, base - 11, x, base - 13, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    # four towering ottoman minarets
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 16, tx + 1, base, amber)
        c.fill_rect(tx - 1, base - 12, tx + 2, base - 11, dark)
        c.fill_rect(tx - 1, base - 8, tx + 2, base - 7, dark)
        c.fill_poly([(tx - 1, base - 16), (tx, base - 19), (tx + 2, base - 16)], rgb(100, 104, 112))
        c.line(tx, base - 19, tx, base - 21, GOLD)


def draw_st_george_cathedral(c, x, base):
    """St George Cathedral: the neoclassical orthodox cathedral —
    columned portico, pediment, the separated campanile — greek
    orthodox heart of downtown."""
    cream = rgb(238, 232, 216)
    dark = rgb(192, 186, 170)
    # columned portico
    c.fill_rect(x - 6, base - 6, x + 4, base, cream)
    for px in range(x - 5, x + 4, 2):
        c.line(px, base - 5, px, base, dark)
    # pediment
    c.fill_poly([(x - 6, base - 6), (x - 1, base - 9), (x + 4, base - 6)], cream)
    c.line(x - 6, base - 6, x - 1, base - 9, dark)
    c.line(x - 1, base - 9, x + 4, base - 6, dark)
    # detached campanile — the slender bell tower
    tx = x + 6
    c.fill_rect(tx, base - 12, tx + 2, base, cream)
    c.line(tx, base - 12, tx, base, dark)
    c.fill_rect(tx - 1, base - 10, tx + 3, base - 9, dark)
    c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 14), (tx + 3, base - 12)], rgb(100, 104, 112))
    c.line(tx + 1, base - 14, tx + 1, base - 16, GOLD)


def draw_beirut_clock_tower(c, x, base):
    """Beirut Clock Tower — Nejmeh Square: the art-deco clock tower of
    the parliament square — stepped shaft, glowing clock face, star
    finial — the downtown timekeeper."""
    stone = rgb(232, 216, 186)
    dark = rgb(186, 172, 144)
    # stepped art-deco shaft
    c.fill_rect(x - 2, base - 4, x + 2, base, stone)
    c.fill_rect(x - 1, base - 9, x + 1, base - 4, stone)
    c.line(x - 2, base - 4, x - 2, base, dark)
    c.line(x - 1, base - 9, x - 1, base - 4, dark)
    c.line(x + 1, base - 9, x + 1, base - 4, dark)
    # clock face — glowing dial
    c.fill_circle(x, base - 7, 1, INK)
    c.set(x, base - 7, stone)
    # stepped crown + star finial
    c.fill_rect(x - 1, base - 11, x + 1, base - 9, stone)
    c.line(x, base - 11, x, base - 14, GOLD)
    c.set(x, base - 14, GOLD)


def draw_camille_chamoun(c, x, base):
    """Camille Chamoun Stadium: the great concrete sports-city bowl — open
    asphalt-grey ring, single sweeping roof over the west stand only, weathered
    and immense."""
    concrete = rgb(168, 164, 156)
    dark = rgb(128, 124, 118)
    width = 26
    x0 = x - width // 2
    # weathered open bowl — low continuous ring
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    # tier lines — weathering streaks down the concrete
    for px in range(x0 + 4, x0 + width - 2, 5):
        c.line(px, base - 4, px, base - 1, dark)
    # single sweeping roof over the west (left) stand only
    c.fill_poly([(x0 + 1, base - 5), (x0 + 2, base - 10), (x0 + 10, base - 10), (x0 + 9, base - 5)], rgb(200, 196, 188))
    c.line(x0 + 2, base - 10, x0 + 10, base - 10, dark)
    # slim roof edge supports
    for px in (x0 + 3, x0 + 6, x0 + 9):
        c.line(px, base - 10, px, base - 5, dark)

LANDMARKS = [
    ("pigeons-rock-monument", draw_pigeons_rock, 20),
    ("mohammad-al-amin-mosque", draw_mohammad_al_amin, 56),
    ("st-george-cathedral-beirut", draw_st_george_cathedral, 94),
    ("beirut-clock-tower", draw_beirut_clock_tower, 130),
    ("camille-chamoun-stadium", draw_camille_chamoun, 162),
]
