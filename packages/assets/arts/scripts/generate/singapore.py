"""Bespoke landmark portraits for Singapore — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb


CITY_ID = "singapore"


def draw_marina_bay_sands(c, x, base):
    """Marina Bay Sands: three sloping hotel towers carrying the SkyPark —
    the ship-in-the-sky bridging all three rooftops with its upturned
    prow."""
    glass = rgb(178, 198, 210)
    dark = rgb(138, 158, 170)
    sky = rgb(214, 224, 230)
    height = 34
    # three towers, gently curved profiles leaning inward slightly
    for ti, tx in enumerate((x - 9, x, x + 9)):
        for i in range(height - 8):
            y = base - i
            half = 3 - (1 if i > height - 16 else 0)
            c.line(tx - half, y, tx + half, y, glass)
            if i % 3 == 0:
                c.set(tx - half, y, dark)
    # floor banding
    for wy in range(base - 2, base - height + 8, -5):
        for tx in (x - 9, x, x + 9):
            c.line(tx - 3, wy, tx + 3, wy, dark)
    # the skypark boat — long hull bridging all three towers, prow tipped up
    topy = base - height + 6
    c.fill_rect(x - 14, topy, x + 13, topy + 2, sky)
    # upturned prow on the right
    c.fill_poly([(x + 13, topy), (x + 16, topy - 3), (x + 13, topy + 2)], sky)
    c.line(x - 14, topy, x + 13, topy, dark)
    # rooftop greenery hint
    for gx in range(x - 10, x + 10, 5):
        c.set(gx, topy - 1, rgb(96, 150, 88))

def draw_merlion(c, x, base):
    """Merlion: the lion-headed fish — spouting water into the bay, seated
    on its wave-scalloped tail base."""
    body = rgb(226, 224, 214)
    dark = rgb(186, 184, 174)
    water = rgb(120, 168, 208)
    # scalloped wave base
    c.fill_ellipse(x, base - 1, 7, 2, rgb(150, 190, 220))
    # fish body — upright tapering torso with scale hatching
    c.fill_rect(x - 2, base - 9, x + 2, base - 2, body)
    c.fill_poly([(x - 3, base - 2), (x + 3, base - 2), (x + 2, base - 5), (x - 2, base - 5)], body)
    for sy in range(base - 8, base - 3):
        c.set(x - 1, sy, dark)
        c.set(x + 1, sy, dark)
    # lion head — squared muzzle and mane
    c.fill_rect(x - 2, base - 13, x + 2, base - 9, body)
    c.set(x - 2, base - 12, dark)
    c.set(x + 2, base - 12, dark)
    c.set(x - 3, base - 11, dark)
    c.fill_rect(x - 1, base - 11, x + 2, base - 10, dark)  # muzzle
    # water spout — arcing jet from the mouth
    c.line(x + 2, base - 10, x + 6, base - 9, water)
    c.line(x + 6, base - 9, x + 7, base - 6, water)
    c.set(x + 7, base - 4, water)
    c.set(x + 5, base - 4, water)

def draw_sultan_mosque(c, x, base):
    """Sultan Mosque: the golden onion dome over the ochre prayer hall,
    minaret pairs at the corners — Kampong Glam's crown."""
    wall = rgb(216, 190, 140)
    dark = rgb(178, 152, 106)
    gold = rgb(212, 172, 74)
    gd = rgb(172, 134, 50)
    # prayer hall
    c.fill_rect(x - 10, base - 8, x + 10, base, wall)
    # arched windows row
    for wx in (x - 6, x - 2, x + 2, x + 6):
        c.line(wx, base - 2, wx, base - 5, INK)
        c.set(wx, base - 6, INK)
    # parapet band
    c.line(x - 10, base - 8, x + 10, base - 8, dark)
    # the great golden onion
    c.fill_rect(x - 4, base - 10, x + 4, base - 8, dark)
    c.fill_ellipse(x, base - 11, 5, 4, gold)
    c.fill_poly([(x - 2, base - 15), (x, base - 18), (x + 2, base - 15)], gold)
    c.line(x, base - 18, x, base - 20, gd)
    c.set(x, base - 21, GOLD)
    # small flanking domes
    for dx in (x - 7, x + 7):
        c.fill_ellipse(dx, base - 9, 2, 2, gold)
    # corner minarets
    for tx in (x - 12, x + 12):
        c.line(tx, base, tx, base - 14, wall)
        c.line(tx - 1, base - 9, tx + 1, base - 9, dark)
        c.fill_poly([(tx - 1, base - 14), (tx, base - 17), (tx + 1, base - 14)], gold)

def draw_thian_hock_keng(c, x, base):
    """Thian Hock Keng: Hokkien temple — swallow-tail ridge with dragon
    ornaments, heavily decorated curved tile roofs, red columns, granite
    entrance steps."""
    tile = rgb(96, 110, 96)
    dark = rgb(70, 84, 72)
    red = rgb(160, 58, 42)
    gold = rgb(210, 168, 70)
    wall = rgb(196, 170, 130)
    # main hall — red colonnade
    c.fill_rect(x - 10, base - 6, x + 10, base, red)
    for wx in range(x - 8, x + 9, 3):
        c.line(wx, base - 5, wx, base - 1, rgb(110, 40, 30))
    # entrance portico steps
    c.fill_rect(x - 3, base, x + 3, base + 1, wall)
    # sweeping main roof — deep curved profile
    c.fill_poly([(x - 12, base - 6), (x - 5, base - 12), (x + 5, base - 12), (x + 12, base - 6)], tile)
    # ridge with raised swallow-tail ends
    c.line(x - 5, base - 12, x + 5, base - 12, dark)
    c.line(x - 5, base - 12, x - 7, base - 15, gold)
    c.line(x + 5, base - 12, x + 7, base - 15, gold)
    # dragon ornaments on the ridge
    c.set(x - 2, base - 13, gold)
    c.set(x + 2, base - 13, gold)
    c.set(x, base - 13, red)
    # upturned eave corners
    c.line(x - 12, base - 6, x - 13, base - 8, tile)
    c.line(x + 12, base - 6, x + 13, base - 8, tile)

def draw_singapore_national_stadium(c, x, base):
    """Singapore National Stadium: the great dome bowl — the world's largest
    free-spanning retractable dome shell, curved lattice ribs over the
    bowl rim."""
    white = rgb(224, 226, 228)
    dark = rgb(180, 184, 190)
    steel = rgb(150, 154, 160)
    # low bowl
    c.fill_rect(x - 13, base - 4, x + 13, base, white)
    c.line(x - 13, base - 2, x + 13, base - 2, dark)
    # dome shell — shallow cap rising over the bowl
    c.fill_ellipse(x, base - 4, 13, 5, white)
    c.fill_ellipse(x, base - 4, 11, 4, rgb(70, 74, 82))
    # lattice ribs arching over the dome
    for rx in (-9, -5, 0, 5, 9):
        peak = base - 9 - (2 if rx == 0 else 0)
        c.line(x + rx, base - 4, x + rx // 2, peak, steel)
    c.line(x - 13, base - 4, x + 13, base - 4, dark)

LANDMARKS = [
    ("marina-bay-sands", draw_marina_bay_sands, 20),
    ("merlion", draw_merlion, 56),
    ("sultan-mosque-singapore", draw_sultan_mosque, 94),
    ("thian-hock-keng", draw_thian_hock_keng, 130),
    ("singapore-national-stadium", draw_singapore_national_stadium, 162),
]
