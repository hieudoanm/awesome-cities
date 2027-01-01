"""Bespoke landmark portraits for Brisbane — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "brisbane"


def draw_story_bridge(c, x, base):
    """Story Bridge: the rust-red cantilever truss — deep steel trusswork
    with the inverted-V towers, spanning the river in one heroic leap."""
    rust = rgb(150, 74, 52)
    dark = rgb(116, 56, 40)
    # deck
    c.fill_rect(x - 19, base - 4, x + 19, base - 2, rgb(80, 84, 92))
    # cantilever truss — deep lattice rising to the tower points
    c.line(x - 19, base - 5, x - 8, base - 12, rust)
    c.line(x - 8, base - 12, x + 8, base - 12, rust)
    c.line(x + 8, base - 12, x + 19, base - 5, rust)
    # truss diagonals — the dense zigzag lattice
    for i in range(9):
        dx = x - 16 + i * 4
        top_y = base - 12 if abs(dx - x) < 8 else base - 8
        c.line(dx, base - 4, dx + 2, top_y, rust)
        c.line(dx + 2, top_y, dx + 4, base - 4, rust)
    # bottom chord
    c.line(x - 19, base - 4, x + 19, base - 4, dark)
    # inverted-V tower struts at the truss peaks
    for tx in (x - 8, x + 8):
        c.line(tx, base - 12, tx - 2, base - 4, rust)
        c.line(tx, base - 12, tx + 2, base - 4, rust)


def draw_brisbane_city_hall(c, x, base):
    """Brisbane City Hall: the sandstone civic palace — columned frontage
    and the tall Italianate clock tower dominating King George Square."""
    stone = rgb(214, 196, 160)
    dark = rgb(174, 156, 124)
    # columned frontage with pediment
    c.fill_rect(x - 10, base - 8, x + 6, base, stone)
    for cx in range(x - 8, x + 5, 2):
        c.line(cx, base - 6, cx, base - 1, dark)
    c.fill_poly([(x - 10, base - 8), (x - 2, base - 12), (x + 6, base - 8)], stone)
    c.line(x - 10, base - 8, x - 2, base - 12, dark)
    # the clock tower — tall slim campanile
    tx = x + 9
    c.fill_rect(tx - 2, base - 22, tx + 2, base, stone)
    c.line(tx - 2, base - 22, tx - 2, base, dark)
    c.line(tx + 2, base - 22, tx + 2, base, dark)
    # clock face
    c.fill_circle(tx, base - 17, 2, rgb(240, 238, 228))
    c.line(tx, base - 17, tx, base - 19, INK)
    # open belfry + cupola
    c.fill_rect(tx - 2, base - 26, tx + 2, base - 22, stone)
    c.fill_rect(tx - 1, base - 25, tx + 1, base - 23, INK)
    c.fill_poly([(tx - 3, base - 26), (tx, base - 31), (tx + 3, base - 26)], rgb(100, 104, 112))
    c.set(tx, base - 32, GOLD)


def draw_wheel_of_brisbane(c, x, base):
    """Wheel of Brisbane: the great white observation wheel — rim, spokes
    and the A-frame support legs on the South Bank."""
    white = rgb(232, 232, 230)
    dark = rgb(170, 170, 166)
    cy = base - 12
    r = 10
    # rim — circle of pixels
    import math
    for deg in range(0, 360, 8):
        rad = math.radians(deg)
        rx = int(round(x + r * math.cos(rad)))
        ry = int(round(cy + r * math.sin(rad)))
        c.set(rx, ry, white)
    # spokes
    for deg in range(0, 360, 45):
        rad = math.radians(deg)
        rx = int(round(x + r * math.cos(rad)))
        ry = int(round(cy + r * math.sin(rad)))
        c.line(x, cy, rx, ry, dark)
    # hub
    c.fill_circle(x, cy, 1, white)
    # A-frame legs
    c.line(x, cy, x - 5, base, white)
    c.line(x, cy, x + 5, base, white)
    # gondola hints — dots around the rim
    for deg in range(0, 360, 45):
        rad = math.radians(deg)
        rx = int(round(x + r * math.cos(rad)))
        ry = int(round(cy + r * math.sin(rad)))
        c.set(rx, ry + 1, INK)


def draw_suncorp(c, x, base):
    """Suncorp Stadium: the tight rectangular bowl — steep continuous
    grandstand ring, prominent white roof shell on cantilever arms."""
    white = rgb(226, 228, 230)
    dark = rgb(182, 186, 192)
    width = 30
    x0 = x - width // 2
    # steep rectangular bowl
    c.fill_rect(x0 + 1, base - 6, x0 + width - 1, base, white)
    c.fill_rect(x0 + 3, base - 8, x0 + width - 3, base - 6, rgb(90, 96, 106))
    c.line(x0 + 1, base - 2, x0 + width - 1, base - 2, dark)
    # floating roof shell — flat canopy with rounded lip
    c.fill_rect(x0, base - 10, x0 + width, base - 9, white)
    c.line(x0, base - 10, x0 + width, base - 10, dark)
    # cantilever arm hints
    for ax in (x0 + 4, x0 + width - 4):
        c.line(ax, base - 9, ax, base - 6, dark)


def draw_st_johns_brisbane(c, x, base):
    """St John's Cathedral, Brisbane: the sandstone neo-gothic pile —
    twin western towers still stumpish from the long construction, great
    central spire over the crossing."""
    stone = rgb(204, 178, 138)
    dark = rgb(164, 140, 104)
    slate = rgb(98, 102, 110)
    # nave
    c.fill_rect(x - 10, base - 9, x + 10, base, stone)
    c.fill_poly([(x - 10, base - 9), (x, base - 14), (x + 10, base - 9)], slate)
    # lancets
    for wx in (x - 6, x + 6):
        c.line(wx, base - 2, wx, base - 6, INK)
    # twin western towers — flat capped, still awaiting their spires
    for tx in (x - 9, x + 6):
        c.fill_rect(tx, base - 15, tx + 3, base, stone)
        c.line(tx, base - 15, tx + 3, base - 15, dark)
        c.set(tx + 1, base - 8, INK)
    # central crossing spire
    c.fill_rect(x - 2, base - 17, x + 2, base - 9, stone)
    c.fill_poly([(x - 2, base - 17), (x, base - 26), (x + 2, base - 17)], slate)
    c.line(x, base - 26, x, base - 28, GOLD)


LANDMARKS = [
    ("story-bridge", draw_story_bridge, 20),
    ("brisbane-city-hall", draw_brisbane_city_hall, 56),
    ("wheel-of-brisbane", draw_wheel_of_brisbane, 94),
    ("suncorp-stadium", draw_suncorp, 130),
    ("st-john-s-cathedral-brisbane", draw_st_johns_brisbane, 162),
]
