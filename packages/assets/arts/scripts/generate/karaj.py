"""Bespoke landmark portraits for Karaj — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "karaj"


def draw_municipality_tower(c, x, base):
    """Karaj Municipality Tower: the modern civic tower — tapered
    concrete shaft, observatory cap, the alborz foothills backdrop."""
    concrete = rgb(206, 204, 198)
    dark = rgb(164, 162, 156)
    # tapering shaft
    c.fill_poly([(x - 2, base), (x - 1, base - 12), (x + 1, base - 12), (x + 2, base)], concrete)
    c.line(x - 2, base, x - 1, base - 12, dark)
    c.line(x + 2, base, x + 1, base - 12, dark)
    # observatory cap — widening crown drum
    c.fill_rect(x - 2, base - 15, x + 2, base - 12, concrete)
    c.line(x - 2, base - 15, x + 2, base - 15, dark)
    c.line(x - 2, base - 13, x + 2, base - 13, rgb(110, 146, 170))
    # roof disc + antenna
    c.fill_ellipse(x, base - 15, 2, 1, concrete)
    c.line(x, base - 16, x, base - 19, dark)


def draw_golestan_mosque(c, x, base):
    """Golestan Mosque Karaj: the city congregational mosque — domed
    prayer hall, twin slim minarets."""
    cream = rgb(238, 232, 216)
    dark = rgb(192, 186, 172)
    lead = rgb(110, 116, 124)
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    c.fill_rect(x - 2, base - 7, x + 2, base - 5, cream)
    c.fill_ellipse(x, base - 7, 3, 2, lead)
    c.line(x, base - 9, x, base - 11, GOLD)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    for tx in (x0 - 1, x0 + width):
        c.fill_rect(tx, base - 12, tx + 1, base, cream)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], lead)


def draw_karaj_stadium(c, x, base):
    """Enghelab Stadium Karaj: the modest alborz-football ground — low open
    concrete ring with exposed corner floodlight lattice masts and the running
    track's ochre sweep."""
    concrete = rgb(188, 184, 176)
    dark = rgb(146, 142, 136)
    track = rgb(196, 120, 70)
    width = 22
    x0 = x - width // 2
    # ochre running-track apron around a low bowl
    c.fill_rect(x0, base - 1, x0 + width, base, track)
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base - 1, concrete)
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    # open corners — gaps broken into the ring line
    c.fill_rect(x0 + width // 2 - 1, base - 4, x0 + width // 2 + 1, base - 3, rgb(32, 34, 42))
    # four corner lattice floodlight masts — tall and thin
    for px in (x0 + 2, x0 + width - 2):
        c.line(px, base - 4, px, base - 11, dark)
        c.line(px - 1, base - 11, px + 1, base - 11, INK)
        c.line(px - 1, base - 12, px + 1, base - 12, INK)

def draw_shah_abbasi_palace(c, x, base):
    """Shah Abbasi Palace Karaj: the safavid-era caravanserai palace —
    brick mass, corner domelets, arched persian bays."""
    brick = rgb(200, 136, 86)
    dark = rgb(160, 102, 60)
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, brick)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # arched persian bays
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
        c.set(wx, base - 5, INK)
    # corner domelets
    for tx in (x0, x0 + width - 2):
        c.fill_rect(tx, base - 8, tx + 1, base - 6, brick)
        c.fill_ellipse(tx, base - 8, 1, 1, rgb(110, 116, 124))
    # central shallow dome
    c.fill_ellipse(x, base - 6, 2, 1, rgb(110, 116, 124))


def draw_karaj_clock(c, x, base):
    """Karaj Clock Tower: the civic timekeeper — square brick shaft,
    clock crown, small pyramid cap."""
    brick = rgb(186, 114, 68)
    dark = rgb(148, 86, 48)
    cream = rgb(232, 222, 200)
    c.fill_rect(x - 2, base - 4, x + 2, base, brick)
    c.fill_rect(x - 1, base - 10, x + 1, base - 4, brick)
    c.line(x - 2, base - 4, x - 2, base, dark)
    c.line(x - 1, base - 10, x - 1, base - 4, dark)
    c.line(x + 1, base - 10, x + 1, base - 4, dark)
    c.line(x - 1, base - 6, x + 1, base - 6, cream)
    c.fill_circle(x, base - 9, 1, INK)
    c.set(x, base - 9, cream)
    c.fill_poly([(x - 2, base - 11), (x, base - 14), (x + 2, base - 11)], rgb(100, 104, 112))


LANDMARKS = [
    ("karaj-municipality-tower", draw_municipality_tower, 20),
    ("golestan-mosque-karaj", draw_golestan_mosque, 56),
    ("karaj-stadium", draw_karaj_stadium, 94),
    ("shah-abbasi-palace-karaj", draw_shah_abbasi_palace, 130),
    ("karaj-clock-tower", draw_karaj_clock, 162),
]
