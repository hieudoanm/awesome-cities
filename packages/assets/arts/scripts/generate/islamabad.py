"""Bespoke landmark portraits for Islamabad — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "islamabad"


def draw_faisal_mosque(c, x, base):
    """Faisal Mosque: the great desert tent — vedat dalokay's modernist
    masterpiece: sharp triangular prayer-hall slopes like a bedouin
    tent pitched against the margalla hills, four pencil minarets —
    no dome at all."""
    white = rgb(240, 240, 236)
    dark = rgb(194, 194, 188)
    width = 22
    x0 = x - width // 2
    # the tent — great triangular marble slopes rising to the peak
    c.fill_poly([(x0, base), (x0 + 4, base - 9), (x, base - 12), (x0 + width - 4, base - 9), (x0 + width, base)], white)
    c.line(x0, base, x0 + 4, base - 9, dark)
    c.line(x0 + 4, base - 9, x, base - 12, dark)
    c.line(x, base - 12, x0 + width - 4, base - 9, dark)
    c.line(x0 + width - 4, base - 9, x0 + width, base, dark)
    # the entrance face — recessed glass gable
    c.fill_poly([(x - 2, base), (x, base - 4), (x + 2, base)], rgb(110, 146, 170))
    # four pencil minarets — tall thin towers at the corners
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 18, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 14, tx + 2, base - 13, dark)
        c.fill_poly([(tx - 1, base - 18), (tx, base - 21), (tx + 2, base - 18)], rgb(100, 104, 112))
        c.line(tx, base - 21, tx, base - 23, GOLD)


def draw_pakistan_monument(c, x, base):
    """Pakistan Monument: the granite lotus — four great petals blooming
    open toward the sky, three smaller petals between, on the shakarparian
    hill — the provinces united in flower."""
    granite = rgb(210, 190, 172)
    dark = rgb(170, 152, 136)
    # the four great petals — curved blades leaning outward from the heart
    c.fill_poly([(x - 5, base), (x - 6, base - 8), (x - 4, base - 13), (x - 2, base - 8), (x - 2, base)], granite)
    c.fill_poly([(x + 5, base), (x + 6, base - 8), (x + 4, base - 13), (x + 2, base - 8), (x + 2, base)], granite)
    c.fill_poly([(x - 2, base), (x - 2, base - 10), (x, base - 14), (x + 2, base - 10), (x + 2, base)], granite)
    c.line(x - 6, base - 8, x - 4, base - 13, dark)
    c.line(x + 6, base - 8, x + 4, base - 13, dark)
    c.line(x - 2, base - 10, x, base - 14, dark)
    c.line(x, base - 14, x + 2, base - 10, dark)
    # petal etching hints — the mural lines carved in each petal
    c.line(x - 4, base - 4, x - 4, base - 9, dark)
    c.line(x + 4, base - 4, x + 4, base - 9, dark)
    # the platform star base
    c.fill_rect(x - 6, base, x + 6, base, granite)


def draw_margalla_pavilion(c, x, base):
    """Margalla Hills Pavilion: the viewpoint shelter — stone-and-timber
    canopy on the ridge, the hills rolling behind."""
    stone = rgb(204, 190, 166)
    dark = rgb(164, 150, 128)
    wood = rgb(150, 104, 68)
    # hill footing
    c.fill_poly([(x - 8, base), (x - 4, base - 2), (x + 4, base - 2), (x + 8, base)], rgb(150, 138, 118))
    # timber posts
    for px in range(x - 4, x + 5, 3):
        c.line(px, base - 2, px, base - 6, wood)
    # sweeping canopy roof
    c.fill_poly([(x - 5, base - 6), (x, base - 9), (x + 5, base - 6)], stone)
    c.line(x - 5, base - 6, x, base - 9, dark)
    c.line(x, base - 9, x + 5, base - 6, dark)


def draw_jinnah_stadium(c, x, base):
    """Jinnah Stadium: the broad capital athletics bowl, blue seating tiers open to the Margalla sky"""
    concrete = rgb(202, 198, 188)
    seat = rgb(62, 102, 156)
    shell = rgb(232, 232, 226)
    accent = rgb(44, 120, 172)
    dark = rgb(118, 122, 126)
    width = 27
    x0 = x - width // 2
    # stepped concrete bowl and colored seat tiers
    c.fill_rect(x0 + 1, base - 5, x0 + width - 1, base, concrete)
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 5, seat)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.line(x0 + 4, base - 4, x0 + width - 4, base - 4, dark)
    # open bowl with tall corner floodlight pylons
    for fx in (x0 - 1, x0 + width + 1):
        c.line(fx, base, fx, base - 12, dark)
        c.fill_rect(fx - 1, base - 14, fx + 1, base - 12, shell)
        c.line(fx - 1, base - 13, fx + 1, base - 13, accent)
    # identity stripe in the stadium livery
    c.line(x0 + 2, base - 6, x0 + width - 2, base - 6, accent)


def draw_lok_virsa(c, x, base):
    """Lok Virsa Museum: the folk heritage museum — brick-and-plaster
    vernacular mass, wooden veranda posts, pitched tile roofs."""
    brick = rgb(190, 128, 84)
    dark = rgb(152, 96, 60)
    terra = rgb(168, 98, 66)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, brick)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # veranda posts
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 3, px, base, dark)
    # pitched tile roof
    c.fill_poly([(x0 - 1, base - 5), (x, base - 8), (x0 + width + 1, base - 5)], terra)
    c.line(x0 - 1, base - 5, x, base - 8, dark)
    c.line(x, base - 8, x0 + width + 1, base - 5, dark)


LANDMARKS = [
    ("faisal-mosque", draw_faisal_mosque, 20),
    ("pakistan-monument", draw_pakistan_monument, 56),
    ("margalla-hills-pavilion", draw_margalla_pavilion, 94),
    ("jinnah-stadium", draw_jinnah_stadium, 130),
    ("lok-virsa-museum", draw_lok_virsa, 162),
]
