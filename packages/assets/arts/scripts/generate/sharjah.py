"""Bespoke landmark portraits for Sharjah — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "sharjah"


def draw_al_noor_mosque(c, x, base):
    """Al Noor Mosque: the ottoman-revival lagoon mosque — white domes
    cascading over the water's edge, twin slender minarets — sharjah's
    most photographed silhouette."""
    white = rgb(246, 244, 238)
    dark = rgb(198, 196, 190)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, white)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # cascading small domes
    for dx in range(x0 + 1, x0 + width - 1, 4):
        c.fill_ellipse(dx, base - 6, 1, 1, white)
    # the great central dome on its drum
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, white)
    c.fill_ellipse(x, base - 8, 3, 3, white)
    c.line(x - 2, base - 8, x - 2, base - 10, dark)
    c.line(x + 2, base - 8, x + 2, base - 10, dark)
    c.line(x, base - 11, x, base - 13, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # twin slender minarets
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 15, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 11, tx + 2, base - 10, dark)
        c.fill_rect(tx - 1, base - 7, tx + 2, base - 6, dark)
        c.fill_poly([(tx - 1, base - 15), (tx, base - 18), (tx + 2, base - 15)], rgb(100, 104, 112))
        c.line(tx, base - 18, tx, base - 20, GOLD)


def draw_sharjah_fort(c, x, base):
    """Sharjah Museum Fort — Al Hisn: the coral-stone fort — squat square
    walls, three towers of which the square cannon tower endures —
    the emirate's ruling seat."""
    coral = rgb(228, 210, 178)
    dark = rgb(182, 166, 136)
    width = 16
    x0 = x - width // 2
    # the square fort mass
    c.fill_rect(x0, base - 6, x0 + width, base, coral)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    for cx in range(x0 + 1, x0 + width, 2):
        c.set(cx, base - 7, coral)
    # corner towers — round stubs at two corners
    for tx in (x0 - 1, x0 + width - 2):
        c.fill_rect(tx, base - 9, tx + 2, base, coral)
        c.line(tx, base - 9, tx, base, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 10, coral)
    # the square cannon tower — the taller keep
    c.fill_rect(x - 1, base - 11, x + 2, base, coral)
    c.line(x - 1, base - 11, x + 2, base - 11, dark)
    for cx in range(x, x + 3, 2):
        c.set(cx - 1, base - 12, coral)
    # gate void
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def draw_king_faisal_mosque(c, x, base):
    """King Faisal Mosque: sharjah's largest mosque — broad modern
    classical mass, twin towering minarets, layered dome cascade."""
    sand = rgb(238, 228, 204)
    dark = rgb(192, 182, 160)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, sand)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    c.fill_ellipse(x - 4, base - 6, 2, 2, rgb(216, 206, 182))
    c.fill_ellipse(x + 4, base - 6, 2, 2, rgb(216, 206, 182))
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, sand)
    c.fill_ellipse(x, base - 8, 3, 2, rgb(216, 206, 182))
    c.line(x, base - 10, x, base - 12, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # towering minarets — sharjah's tallest pair
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 17, tx + 1, base, sand)
        c.fill_rect(tx - 1, base - 13, tx + 2, base - 12, dark)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 17), (tx, base - 20), (tx + 2, base - 17)], rgb(100, 104, 112))
        c.line(tx, base - 20, tx, base - 22, GOLD)


def draw_eye_wheel(c, x, base):
    """Eye of the Emirates Wheel: the great observation wheel of al
    qasba — a rim of gondolas, spokes, twin support legs over the canal."""
    rim = rgb(238, 238, 240)
    spoke = rgb(200, 202, 206)
    accent = rgb(84, 140, 190)
    cx = x
    cy = base - 11
    r = 8
    # rim — circle drawn as pixel octagon
    c.fill_circle(cx, cy, r, rim)
    c.fill_circle(cx, cy, r - 1, rgb(30, 30, 40))
    c.fill_circle(cx, cy, r - 2, rim)
    c.fill_circle(cx, cy, r - 3, rgb(30, 30, 40))
    # spokes
    c.line(cx, cy - r, cx, cy + r, spoke)
    c.line(cx - r, cy, cx + r, cy, spoke)
    c.line(cx - r + 2, cy - r + 2, cx + r - 2, cy + r - 2, spoke)
    c.line(cx - r + 2, cy + r - 2, cx + r - 2, cy - r + 2, spoke)
    # hub
    c.fill_circle(cx, cy, 1, rim)
    # gondolas — lit pods around the rim
    for gx, gy in ((cx - r, cy), (cx + r, cy), (cx, cy - r), (cx, cy + r), (cx - 5, cy - 5), (cx + 5, cy + 5), (cx - 5, cy + 5), (cx + 5, cy - 5)):
        c.set(gx, gy, accent)
    # support legs
    c.line(cx - 3, base, cx, cy, spoke)
    c.line(cx + 3, base, cx, cy, spoke)


def draw_sharjah_stadium(c, x, base):
    """Sharjah Cricket Stadium: compact Gulf cricket ground — paired white
    wing canopies over the grandstands and huge lattice floodlights."""
    concrete = rgb(208, 202, 188)
    dark = rgb(146, 142, 132)
    white = rgb(236, 234, 226)
    width = 25
    x0 = x - width // 2
    c.fill_ellipse(x, base - 3, 12, 3, concrete)
    c.fill_ellipse(x, base - 2, 8, 1, rgb(62, 132, 76))
    c.line(x0 + 1, base - 3, x0 + width - 1, base - 3, dark)
    # two wing-like canopies, the famous small-stadium silhouette
    c.fill_poly([(x - 10, base - 7), (x - 5, base - 10), (x - 1, base - 7)], white)
    c.fill_poly([(x + 1, base - 7), (x + 5, base - 10), (x + 10, base - 7)], white)
    c.line(x - 5, base - 10, x - 5, base - 5, dark)
    c.line(x + 5, base - 10, x + 5, base - 5, dark)
    for fx in (x0, x0 + width):
        c.line(fx, base, fx, base - 13, dark)
        c.fill_rect(fx - 1, base - 15, fx + 1, base - 13, white)


LANDMARKS = [
    ("al-noor-mosque", draw_al_noor_mosque, 20),
    ("sharjah-museum-fort", draw_sharjah_fort, 56),
    ("king-faisal-mosque", draw_king_faisal_mosque, 94),
    ("eye-of-the-emirates-wheel", draw_eye_wheel, 130),
    ("sharjah-stadium", draw_sharjah_stadium, 162),
]
