"""Bespoke landmark portraits for Jakarta — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, INK, rgb


CITY_ID = "jakarta"


def draw_national_monument_indonesia(c, x, base):
    """National Monument Indonesia: Monas — the stark white tapering obelisk
    rising from a broad plaza base and crowned by the unmistakable gilded
    flame."""
    stone = rgb(218, 214, 198)
    shade = rgb(150, 146, 132)
    dark = rgb(96, 94, 84)
    # wide stepped plaza and goblet-like lower base
    c.fill_rect(x - 10, base - 1, x + 10, base, shade)
    c.fill_rect(x - 6, base - 4, x + 6, base - 1, stone)
    c.fill_poly([(x - 5, base - 4), (x - 3, base - 10), (x + 3, base - 10), (x + 5, base - 4)], stone)
    c.line(x - 3, base - 10, x + 3, base - 10, dark)
    # tall gently tapering obelisk shaft
    c.fill_poly([(x - 3, base - 10), (x - 1, base - 41), (x + 1, base - 41), (x + 3, base - 10)], stone)
    c.line(x - 2, base - 11, x - 1, base - 41, shade)
    c.line(x + 2, base - 11, x + 1, base - 41, shade)
    # square observation collar
    c.fill_rect(x - 3, base - 43, x + 3, base - 40, stone)
    c.line(x - 3, base - 43, x + 3, base - 43, dark)
    # layered golden flame, wider at the base and flickering upward
    c.fill_poly([(x - 3, base - 43), (x - 1, base - 49), (x, base - 47), (x + 2, base - 52), (x + 3, base - 43)], GOLD)
    c.set(x, base - 50, rgb(255, 220, 88))


def draw_istiqlal_mosque(c, x, base):
    """Istiqlal Mosque: the vast modernist national mosque — broad rectangular
    prayer hall wrapped in geometric lattice screens, huge shallow aluminum
    dome and one very tall cylindrical minaret."""
    white = rgb(218, 218, 204)
    gray = rgb(142, 150, 146)
    dark = rgb(72, 84, 84)
    dome = rgb(164, 174, 168)
    # broad rectangular hall
    c.fill_rect(x - 14, base - 13, x + 6, base, white)
    c.line(x - 14, base - 13, x + 6, base - 13, gray)
    # repeated geometric lattice facade
    for wx in range(x - 12, x + 5, 4):
        for wy in (base - 10, base - 5):
            c.fill_rect(wx, wy, wx + 1, wy + 2, dark)
    for bx in range(x - 13, x + 6, 5):
        c.line(bx, base - 12, bx, base, gray)
    # very broad shallow dome behind the rectangular block
    c.fill_circle(x - 4, base - 14, 10, dome)
    c.fill_rect(x - 14, base - 14, x + 6, base - 12, dome)
    c.line(x - 12, base - 17, x + 4, base - 17, gray)
    c.set(x - 4, base - 25, GOLD)
    # tall free-standing cylindrical minaret at right
    mx = x + 12
    c.fill_rect(mx - 2, base - 34, mx + 2, base, white)
    c.line(mx - 2, base - 34, mx - 2, base, gray)
    c.line(mx + 2, base - 34, mx + 2, base, gray)
    # lattice band and cap
    for yy in range(base - 30, base - 16, 4):
        c.line(mx - 2, yy, mx + 2, yy, gray)
    c.fill_circle(mx, base - 35, 3, white)
    c.line(mx, base - 38, mx, base - 43, gray)
    c.set(mx, base - 44, GOLD)


def draw_jakarta_cathedral(c, x, base):
    """Jakarta Cathedral: neo-Gothic cathedral with twin sharply pointed white
    spires, rose window, tall lancets and a dark steep central roof."""
    white = rgb(220, 216, 198)
    shade = rgb(150, 146, 128)
    roof = rgb(70, 78, 78)
    # nave body and steep roof
    c.fill_rect(x - 12, base - 13, x + 12, base, white)
    c.fill_poly([(x - 9, base - 13), (x, base - 21), (x + 9, base - 13)], roof)
    # front gable and rose window
    c.fill_poly([(x - 5, base - 13), (x, base - 19), (x + 5, base - 13)], white)
    c.fill_circle(x, base - 11, 2, INK)
    c.set(x, base - 11, rgb(120, 160, 178))
    # twin towers flanking the front
    for tx in (x - 9, x + 9):
        c.fill_rect(tx - 3, base - 22, tx + 3, base, white)
        c.line(tx - 3, base - 22, tx - 3, base, shade)
        c.line(tx + 3, base - 22, tx + 3, base, shade)
        # lancet openings
        c.fill_rect(tx - 1, base - 17, tx + 1, base - 10, INK)
        c.fill_rect(tx - 1, base - 7, tx + 1, base, INK)
        # sharply pointed spire with small cross
        c.fill_poly([(tx - 4, base - 22), (tx, base - 36), (tx + 4, base - 22)], roof)
        c.line(tx, base - 36, tx, base - 39, GOLD)
        c.line(tx - 1, base - 38, tx + 1, base - 38, GOLD)


def draw_gelora_bung_karno_stadium(c, x, base):
    """Gelora Bung Karno Stadium: Jakarta's colossal oval bowl — sweeping white
    roof ring, dense red-and-blue seating tiers and open dark field at the
    center."""
    white = rgb(218, 218, 204)
    dark = rgb(92, 96, 92)
    red = rgb(178, 58, 44)
    blue = rgb(64, 102, 150)
    green = rgb(66, 134, 76)
    # outer oval concrete shell
    c.fill_ellipse(x, base - 7, 17, 8, white)
    c.fill_ellipse(x, base - 7, 15, 6, dark)
    # alternating seating bands around the bowl
    c.fill_ellipse(x, base - 7, 13, 5, red)
    c.fill_ellipse(x, base - 7, 11, 4, blue)
    c.fill_ellipse(x, base - 7, 8, 3, green)
    # flattened central pitch
    c.fill_rect(x - 8, base - 7, x + 8, base - 4, green)
    # pale cantilevered roof rim and support ticks
    for rx in range(-15, 16, 3):
        y = base - 12 + int(abs(rx) / 5)
        c.line(x + rx, y, x + rx, base - 8, white)
    c.line(x - 15, base - 12, x + 15, base - 12, white)
    # small scoreboard block
    c.fill_rect(x - 3, base - 15, x + 3, base - 12, INK)


def draw_fatahillah_museum(c, x, base):
    """Fatahillah Museum: the Dutch colonial stadthuis — long cream facade,
    regular sash windows, red-brown hipped roof, central stepped gable and
    small cupola."""
    cream = rgb(220, 204, 166)
    dark = rgb(134, 104, 72)
    roof = rgb(132, 62, 44)
    glass = rgb(66, 104, 124)
    width = 34
    x0 = x - width // 2
    # long two-storey colonial body
    c.fill_rect(x0, base - 13, x0 + width, base, cream)
    # broad hipped tiled roof
    c.fill_poly([(x0 - 1, base - 13), (x0 + 5, base - 19), (x0 + width - 5, base - 19), (x0 + width + 1, base - 13)], roof)
    c.line(x0 - 1, base - 13, x0 + width + 1, base - 13, dark)
    # central stepped gable and little cupola
    c.fill_rect(x - 3, base - 20, x + 3, base - 13, cream)
    c.fill_poly([(x - 4, base - 20), (x, base - 24), (x + 4, base - 20)], cream)
    c.fill_rect(x - 1, base - 27, x + 1, base - 24, roof)
    c.fill_circle(x, base - 27, 2, roof)
    c.set(x, base - 30, GOLD)
    # regular sash windows across two floors
    for wy in (base - 11, base - 5):
        for wx in range(x0 + 2, x0 + width - 1, 4):
            c.fill_rect(wx, wy, wx + 1, wy + 3, glass)
            c.line(wx, wy + 1, wx + 1, wy + 1, rgb(158, 196, 206))
    # central arched door
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.fill_circle(x, base - 4, 1, INK)


LANDMARKS = [
    ("national-monument-indonesia", draw_national_monument_indonesia, 20),
    ("istiqlal-mosque", draw_istiqlal_mosque, 56),
    ("jakarta-cathedral", draw_jakarta_cathedral, 94),
    ("gelora-bung-karno-stadium", draw_gelora_bung_karno_stadium, 130),
    ("fatahillah-museum", draw_fatahillah_museum, 162),
]
