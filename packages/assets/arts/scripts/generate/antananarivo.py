"""Bespoke landmark portraits for Antananarivo — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "antananarivo"


def draw_rova(c, x, base):
    """Rova of Antananarivo — Manjakamiadana: the great stone palace on
    the royal hill — massive stone mass, deep veranda galleries,
    steep double-pitched roof crowning the ridge."""
    stone = rgb(204, 186, 158)
    dark = rgb(162, 146, 120)
    timber = rgb(126, 94, 62)
    width = 20
    x0 = x - width // 2
    # massive stone mass — the converted wooden palace encased in stone
    c.fill_rect(x0, base - 10, x0 + width, base, stone)
    c.line(x0, base - 10, x0 + width, base - 10, dark)
    # veranda galleries — the surrounding colonnade
    for px in range(x0 + 1, x0 + width, 2):
        c.line(px, base - 6, px, base, dark)
    # steep double-pitched timber roof — the palace crown
    c.fill_poly([(x0 - 2, base - 10), (x, base - 18), (x0 + width + 2, base - 10)], timber)
    c.fill_poly([(x0 + 2, base - 11), (x, base - 16), (x0 + width - 2, base - 11)], rgb(100, 72, 46))
    c.line(x0 - 2, base - 10, x, base - 18, INK)
    c.line(x, base - 18, x0 + width + 2, base - 10, INK)


def draw_andafiavaratra(c, x, base):
    """Andafiavaratra Palace: the prime minister's palace — brick-red
    english-style mansion, corner towers, steep slate roofs."""
    brick = rgb(168, 100, 68)
    dark = rgb(132, 76, 52)
    slate = rgb(96, 100, 108)
    width = 16
    x0 = x - width // 2
    # brick mansion mass
    c.fill_rect(x0, base - 9, x0 + width, base, brick)
    c.line(x0, base - 9, x0 + width, base - 9, dark)
    # corner towers — slightly taller end blocks
    for tx in (x0, x0 + width - 3):
        c.fill_rect(tx, base - 11, tx + 3, base, brick)
        c.fill_poly([(tx - 1, base - 11), (tx + 1, base - 14), (tx + 4, base - 11)], slate)
    # windows
    for wx in range(x0 + 4, x0 + width - 4, 3):
        c.fill_rect(wx, base - 7, wx + 1, base - 5, rgb(100, 128, 148))
    # steep main roof
    c.fill_poly([(x0 + 2, base - 9), (x, base - 13), (x0 + width - 2, base - 9)], slate)


def draw_cathedral_tana(c, x, base):
    """Cathedral of the Immaculate Conception, Antananarivo: the french
    gothic cathedral on the cliff edge — twin spired towers."""
    stone = rgb(216, 204, 182)
    dark = rgb(172, 160, 140)
    slate = rgb(100, 104, 112)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 12, tx + 3, base, stone)
        c.line(tx, base - 12, tx, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 7, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 18), (tx + 4, base - 12)], slate)
    c.fill_rect(x - 5, base - 9, x + 4, base, stone)
    c.fill_poly([(x - 5, base - 9), (x, base - 13), (x + 4, base - 9)], slate)
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(66, 54, 42))


def draw_mahamasina(c, x, base):
    """Mahamasina / Kianja Barea: the rebuilt national stadium — great metal
    ravinala traveller's-palm fronds fanning around the facade, the
    imerina hills form in the roofline."""
    sand = rgb(216, 204, 184)
    dark = rgb(150, 140, 122)
    steel = rgb(120, 128, 132)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    # the drum and pitch
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, sand)
    c.fill_rect(x - 6, base - 3, x + 6, base - 1, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # ravinala fronds — great fan-shaped metal leaves on the facade
    for cx in (x - 9, x - 3, x + 3, x + 9):
        c.line(cx, base - 5, cx - 2, base - 10, steel)
        c.line(cx, base - 5, cx, base - 11, steel)
        c.line(cx, base - 5, cx + 2, base - 10, steel)
        c.set(cx - 1, base - 9, steel)
        c.set(cx + 1, base - 9, steel)
    # perforated panel texture between the fronds
    for px in range(x0 + 3, x0 + width - 3, 3):
        c.set(px, base - 4, dark)


def draw_lake_anosy(c, x, base):
    """Lake Anosy Monument: the white angel memorial on its island —
    tall winged figure column rising above the jacaranda lake."""
    white = rgb(238, 238, 234)
    dark = rgb(192, 192, 188)
    water = rgb(96, 132, 164)
    # the lake — a pool of water at the base
    c.fill_rect(x - 9, base - 1, x + 9, base, water)
    c.fill_rect(x - 7, base - 2, x + 7, base - 1, water)
    # tall column
    c.fill_rect(x - 1, base - 12, x + 1, base - 2, white)
    c.line(x - 1, base - 12, x - 1, base - 2, dark)
    # the winged angel — outspread wings at the top
    c.fill_poly([(x - 4, base - 13), (x - 1, base - 15), (x - 1, base - 13)], white)
    c.fill_poly([(x + 1, base - 13), (x + 1, base - 15), (x + 4, base - 13)], white)
    c.line(x - 1, base - 15, x + 1, base - 15, white)
    c.set(x, base - 16, white)


LANDMARKS = [
    ("rova-of-antananarivo", draw_rova, 20),
    ("andafiavaratra-palace", draw_andafiavaratra, 56),
    ("cathedral-of-the-immaculate-conception-antananarivo", draw_cathedral_tana, 94),
    ("mahamasina-stadium", draw_mahamasina, 130),
    ("lake-anosy-monument", draw_lake_anosy, 162),
]
