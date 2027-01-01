"""Bespoke landmark portraits for Rio De Janeiro — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GLASS_DARK, rgb


CITY_ID = "rio-de-janeiro"


def draw_christ_redeemer(c, x, base):
    """Christ the Redeemer: the outstretched-arm statue on its pedestal —
    a small but unmistakable T-shape in pale soapstone."""
    stone = rgb(232, 232, 228)
    dark = rgb(196, 198, 196)
    # pedestal — tapering chapel base
    c.fill_rect(x - 2, base - 4, x + 2, base, stone)
    c.fill_rect(x - 1, base - 6, x + 1, base - 4, stone)
    c.line(x + 2, base - 4, x + 2, base, dark)
    # the figure — vertical robe body
    c.fill_rect(x - 1, base - 12, x + 1, base - 6, stone)
    c.line(x + 1, base - 12, x + 1, base - 6, dark)
    # outstretched arms — the long horizontal crossbar
    c.line(x - 6, base - 11, x + 6, base - 11, stone)
    c.line(x - 6, base - 10, x - 5, base - 10, stone)
    c.line(x + 5, base - 10, x + 6, base - 10, stone)
    # head
    c.set(x, base - 13, stone)
    # robe flow lines
    c.line(x - 1, base - 9, x - 2, base - 7, dark)
    c.line(x + 1, base - 9, x + 2, base - 7, dark)

def draw_sugarloaf(c, x, base):
    """Sugarloaf Mountain: the smooth granite dome rising sheer from the
    sea — rounded monolith with the cable-car line tracing down."""
    granite = rgb(148, 138, 126)
    dark = rgb(110, 100, 90)
    veg = rgb(72, 118, 78)
    height = 16
    # rounded monolith profile
    spans = [(0, 9), (3, 9), (6, 8), (9, 7), (11, 5), (13, 4), (15, 2)]
    for yd, half in spans:
        y = base - yd
        c.line(x - half, y, x + half, y, granite)
        c.line(x + half - 2, y, x + half, y, dark)
    # vegetation fringe at the base
    c.line(x - 8, base, x + 8, base, veg)
    # cable-car line ascending to the summit
    c.line(x + 10, base + 0, x - 1, base - height, INK)
    c.set(x + 5, base - 7, rgb(200, 50, 40))

def draw_rio_cathedral(c, x, base):
    """Rio de Janeiro Cathedral: the great concrete cone — modernist tapering
    cylinder with four soaring vertical stained-glass strips."""
    concrete = rgb(188, 184, 174)
    dark = rgb(146, 142, 132)
    height = 18
    # conical profile — wide at base narrowing upward
    for i in range(height):
        y = base - i
        half = 8 - int(i * 5 / height)
        c.line(x - half, y, x + half, y, concrete)
        c.line(x + half - 1, y, x + half, y, dark)
    # four vertical stained-glass strips running full height
    for dx in (-4, -1, 2, 5):
        for i in range(2, height - 2):
            y = base - i
            half = 8 - int(i * 5 / height)
            if abs(dx) < half:
                c.set(x + dx, y, rgb(64, 132, 152))
    # flat crown ring
    c.line(x - 2, base - height, x + 2, base - height, dark)

def draw_maracana(c, x, base):
    """Maracanã: the immense oval ring — low sweeping white bowl with the
    roof ring cantilevering over the open dark mouth."""
    white = rgb(232, 232, 226)
    dark = rgb(190, 190, 182)
    # solid shallow bowl — stepped ellipse
    spans = [17, 17, 16, 15, 13]
    for i, half in enumerate(spans):
        y = base - i
        c.line(x - half, y, x + half, y, white)
        c.line(x + half - 2, y, x + half, y, dark)
    # open dark mouth — the pitch void
    rim = base - len(spans) + 1
    c.fill_rect(x - 9, rim, x + 9, rim + 1, INK)
    c.fill_rect(x - 9, rim + 2, x + 9, rim + 2, white)
    # floating roof ring hovering above the rim — the signature canopy
    c.line(x - 16, rim - 2, x + 16, rim - 2, white)
    c.line(x - 16, rim - 1, x + 16, rim - 1, dark)
    # entry gates
    for rx in (x - 13, x - 1, x + 11):
        c.fill_rect(rx, base - 1, rx + 1, base, INK)

def draw_museum_of_tomorrow(c, x, base):
    """Museum of Tomorrow: the impossibly long cantilevered white spine with
    the spiky solar-fin roof — Calatrava's skeletal ship-like museum."""
    white = rgb(240, 240, 236)
    dark = rgb(198, 198, 192)
    width = 34
    x0 = x - width // 2
    # long low body — one sweeping horizontal gallery
    c.fill_rect(x0, base - 3, x0 + width, base - 1, white)
    c.line(x0, base - 3, x0 + width, base - 3, dark)
    # continuous glazing band
    c.line(x0 + 1, base - 1, x0 + width - 1, base - 1, GLASS_DARK)
    # the spiky skeletal roof fins — a rhythm of leaning spikes
    for fx in range(x0 + 2, x0 + width - 1, 3):
        h = 4 + (fx % 2)
        c.line(fx, base - 4, fx + 1, base - 4 - h, white)
    # cantilever beak jutting left over the pier
    c.fill_rect(x0 - 4, base - 3, x0, base - 2, white)
    c.line(x0 - 4, base - 4, x0 - 4, base - 5, white)

LANDMARKS = [
    ("christ-the-redeemer", draw_christ_redeemer, 22),
    ("sugarloaf-mountain", draw_sugarloaf, 58),
    ("rio-de-janeiro-cathedral", draw_rio_cathedral, 95),
    ("maracana-stadium", draw_maracana, 130),
    ("museum-of-tomorrow", draw_museum_of_tomorrow, 162),
]
