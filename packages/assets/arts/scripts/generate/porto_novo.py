"""Bespoke landmark portraits for Porto-Novo — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "porto-novo"


def draw_porto_novo_cathedral(c, x, base):
    """Porto-Novo Cathedral — Notre-Dame de l'Immaculée Conception: the
    cream colonial cathedral — twin towers, deep arched portal."""
    cream = rgb(236, 226, 204)
    dark = rgb(190, 180, 158)
    slate = rgb(100, 104, 112)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 12, tx + 3, base, cream)
        c.line(tx, base - 12, tx, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 7, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 15), (tx + 4, base - 12)], slate)
    c.fill_rect(x - 5, base - 9, x + 4, base, cream)
    c.fill_poly([(x - 5, base - 9), (x, base - 12), (x + 4, base - 9)], slate)
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(70, 58, 44))


def draw_grande_mosquee(c, x, base):
    """Grande Mosquée of Porto-Novo: the Afro-Brazilian marvel — a mosque
    dressed as a baroque colonial church, ochre and white, scrolled
    gable, twin tower look."""
    ochre = rgb(206, 150, 84)
    cream = rgb(238, 230, 210)
    dark = rgb(164, 116, 62)
    # baroque facade — the church-that-is-a-mosque
    c.fill_rect(x - 7, base - 10, x + 7, base, ochre)
    # white trim pilasters
    c.line(x - 6, base - 10, x - 6, base, cream)
    c.line(x + 6, base - 10, x + 6, base, cream)
    c.line(x - 7, base - 5, x + 7, base - 5, cream)
    # scrolled baroque gable — curved steps up to the pediment
    c.fill_poly([(x - 4, base - 10), (x, base - 14), (x + 4, base - 10)], cream)
    c.set(x - 5, base - 11, cream)
    c.set(x + 5, base - 11, cream)
    c.line(x - 4, base - 10, x, base - 14, dark)
    # arched openings — triple
    for ax in range(x - 4, x + 5, 3):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(72, 56, 40))
    # tiny crescent finial — the telltale
    c.line(x, base - 14, x, base - 16, GOLD)
    c.set(x - 1, base - 16, GOLD)
    c.set(x + 1, base - 16, GOLD)


def draw_royal_palace_museum(c, x, base):
    """Royal Palace Museum — Honmé: the Dahomey kings' compound —
    long ochre walls, the ornate audience hall with carved posts."""
    ochre = rgb(198, 148, 92)
    dark = rgb(156, 112, 66)
    terra = rgb(168, 96, 66)
    width = 22
    x0 = x - width // 2
    # compound wall mass
    c.fill_rect(x0, base - 6, x0 + width, base, ochre)
    # carved post rhythm — the audience hall colonnade
    for px in range(x0 + 1, x0 + width, 2):
        c.line(px, base - 4, px, base, dark)
    # pitched thatch-and-tile roofs — traditional pitch
    c.fill_poly([(x0 - 1, base - 6), (x0 + 5, base - 10), (x0 + width - 5, base - 10), (x0 + width + 1, base - 6)], terra)
    c.line(x0 - 1, base - 6, x0 + 5, base - 10, dark)
    # carved door frame
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(62, 46, 32))


def draw_palais_congres(c, x, base):
    """Palais des Congrès: the modern convention hall — angular white
    concrete, sloped glass front, deep eaves."""
    white = rgb(230, 230, 226)
    dark = rgb(184, 184, 180)
    glass = rgb(110, 146, 170)
    width = 22
    x0 = x - width // 2
    # angular mass — sloped front face
    c.fill_poly([(x0, base), (x0 + 2, base - 8), (x0 + width, base - 8), (x0 + width, base)], white)
    # sloped glazing
    for i in range(6):
        fx = x0 + 1 + i
        fy = base - 1 - i
        c.set(fx, fy, glass)
        c.set(fx, fy - 1, glass)
    # deep eaves
    c.fill_rect(x0, base - 9, x0 + width + 1, base - 8, white)
    c.line(x0, base - 9, x0 + width + 1, base - 9, dark)


def draw_charles_de_gaulle(c, x, base):
    """Stade Charles de Gaulle: Porto-Novo's municipal stadium — simple open
    oval, pale concrete tiers and a small covered central grandstand."""
    concrete = rgb(184, 178, 160)
    rust = rgb(166, 88, 52)
    green = rgb(58, 132, 72)
    white = rgb(232, 232, 220)
    c.fill_ellipse(x, base - 4, 13, 5, concrete)
    c.fill_ellipse(x, base - 4, 10, 4, rust)
    c.fill_ellipse(x, base - 4, 7, 2, green)
    c.fill_rect(x - 7, base - 4, x + 7, base - 2, green)
    c.fill_rect(x - 5, base - 11, x + 5, base - 7, white)
    c.fill_poly([(x - 6, base - 11), (x, base - 14), (x + 6, base - 11)], white)
    for px in (x - 4, x, x + 4):
        c.line(px, base - 7, px, base - 4, concrete)

LANDMARKS = [
    ("porto-novo-cathedral", draw_porto_novo_cathedral, 20),
    ("grande-mosquee-porto-novo", draw_grande_mosquee, 56),
    ("royal-palace-museum", draw_royal_palace_museum, 94),
    ("palais-des-congres", draw_palais_congres, 130),
    ("stade-charles-de-gaulle", draw_charles_de_gaulle, 162),
]
