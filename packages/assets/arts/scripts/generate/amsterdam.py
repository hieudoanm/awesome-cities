"""Bespoke landmark portraits for Amsterdam — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, rgb


CITY_ID = "amsterdam"


def draw_rijksmuseum(c, x, base):
    """Rijksmuseum: Cuypers' red-brick gothic-renaissance pile — twin
    stepped-gable towers, the great arched passage tunneling straight
    through the center, ornate dormered roofline."""
    brick = rgb(158, 84, 64)
    dark = rgb(124, 64, 50)
    stone = rgb(206, 190, 160)
    width = 28
    x0 = x - width // 2
    # long brick facade
    c.fill_rect(x0, base - 9, x0 + width, base, brick)
    # the passage — archway straight through the middle
    c.fill_rect(x - 2, base - 6, x + 2, base, rgb(48, 40, 36))
    c.set(x - 1, base - 7, rgb(48, 40, 36))
    c.set(x + 1, base - 7, rgb(48, 40, 36))
    # stone-dressed windows
    for wx in (x0 + 4, x0 + 8, x + 5, x + 9):
        c.fill_rect(wx, base - 7, wx + 1, base - 4, rgb(60, 52, 46))
        c.line(wx, base - 7, wx + 1, base - 7, stone)
    # twin towers with stepped gables + spirelets
    for tx in (x0 + 2, x0 + width - 5):
        c.fill_rect(tx, base - 14, tx + 3, base - 9, brick)
        # stepped gable
        c.set(tx + 1, base - 15, brick)
        c.set(tx, base - 14, stone)
        c.set(tx + 3, base - 14, stone)
        c.fill_poly([(tx - 1, base - 15), (tx + 1, base - 19), (tx + 4, base - 15)], rgb(88, 82, 92))
        c.set(tx + 1, base - 20, GOLD)
    # dormered roofline between the towers
    c.fill_poly([(x0 + 5, base - 9), (x0 + width - 5, base - 9), (x0 + width - 7, base - 12), (x0 + 7, base - 12)], rgb(88, 82, 92))
    for dx in range(x0 + 8, x0 + width - 7, 4):
        c.set(dx, base - 13, rgb(88, 82, 92))

def draw_westerkerk(c, x, base):
    """Westerkerk Westertoren: the tallest church tower in Amsterdam —
    red-brick shaft, the blue imperial crown of Maximilian near the top,
    white stone lanterns beneath it."""
    brick = rgb(168, 96, 70)
    dark = rgb(132, 72, 54)
    blue = rgb(88, 108, 168)
    stone = rgb(226, 222, 208)
    # nave hint at the base
    c.fill_rect(x - 8, base - 6, x - 3, base, brick)
    c.fill_poly([(x - 8, base - 6), (x - 5, base - 10), (x - 3, base - 6)], rgb(96, 92, 100))
    # tower shaft — brick with stone banding
    c.fill_rect(x - 2, base - 28, x + 2, base, brick)
    for wy in range(base - 4, base - 27, -6):
        c.line(x - 2, wy, x + 2, wy, stone)
    c.set(x, base - 10, INK)
    c.set(x, base - 18, INK)
    # stone lantern stages
    c.fill_rect(x - 3, base - 32, x + 3, base - 28, stone)
    c.fill_rect(x - 1, base - 31, x + 1, base - 29, rgb(60, 58, 66))
    c.fill_rect(x - 2, base - 36, x + 2, base - 32, stone)
    # the blue imperial crown — the tower's identity
    c.fill_poly([(x - 3, base - 36), (x - 2, base - 40), (x + 2, base - 40), (x + 3, base - 36)], blue)
    c.set(x - 2, base - 41, blue)
    c.set(x, base - 42, GOLD)
    c.set(x + 2, base - 41, blue)

def draw_royal_palace_amsterdam(c, x, base):
    """Royal Palace of Amsterdam: the Dutch classicist sandstone block on
    Dam Square — giant pilaster order, deep pediment crowded with
    sculpture, the small domed tower of the Atlas statue behind."""
    stone = rgb(212, 198, 168)
    dark = rgb(172, 158, 130)
    width = 28
    x0 = x - width // 2
    # rusticated base arcading
    c.fill_rect(x0, base - 3, x0 + width, base, stone)
    for ax in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(ax, base - 2, ax + 1, base, rgb(66, 60, 54))
    # pilaster upper order
    c.fill_rect(x0 + 1, base - 9, x0 + width - 1, base - 3, stone)
    for wx in range(x0 + 3, x0 + width - 2, 3):
        c.line(wx, base - 8, wx, base - 4, dark)
    # deep central pediment
    c.fill_rect(x0, base - 11, x0 + width, base - 9, stone)
    c.fill_poly([(x - 6, base - 11), (x, base - 15), (x + 6, base - 11)], stone)
    # sculptural crowd in the pediment
    c.set(x - 2, base - 12, dark)
    c.set(x + 1, base - 12, dark)
    c.set(x - 1, base - 13, dark)
    # the little domed cupola — Atlas carrying the globe
    c.fill_rect(x - 2, base - 17, x + 2, base - 15, stone)
    c.fill_ellipse(x, base - 17, 2, 2, rgb(110, 116, 124))
    c.line(x, base - 19, x, base - 21, GOLD)

def draw_magere_brug(c, x, base):
    """Magere Brug: the skinny white wooden drawbridge over the Amstel —
    two red-painted counterweight frames lifting the central leaf, arched
    railings, lamps lining the deck."""
    white = rgb(236, 234, 226)
    dark = rgb(150, 148, 140)
    red = rgb(178, 64, 52)
    # low deck across the water
    c.line(x - 15, base - 2, x + 15, base - 2, white)
    # arched railing dips
    for rx in range(x - 15, x + 16, 2):
        lift = 1 if abs(rx - x) % 8 < 4 else 0
        c.set(rx, base - 3 - lift, white)
    # the two draw frames — angled white beams with red accent beams
    for fx in (x - 5, x + 5):
        c.line(fx, base - 2, fx - (2 if fx < x else -2), base - 10, white)
        c.line(fx + (1 if fx < x else -1), base - 2, fx - (1 if fx < x else -1), base - 10, white)
        c.line(fx - (2 if fx < x else -2), base - 10, fx - (1 if fx < x else -1), base - 10, white)
        # counterweight box
        c.fill_rect(fx - (3 if fx < x else -1), base - 12, fx, base - 10, red)
    # lamps along the deck
    for lx in (x - 12, x - 2, x + 8, x + 13):
        c.line(lx, base - 2, lx, base - 5, dark)
        c.set(lx, base - 6, GOLD)

def draw_johan_cruyff_arena(c, x, base):
    """Johan Cruyff Arena: the flattened UFO bowl — smooth white ring
    facade, the retractable roof's circular center panel visible as a
    lens cap, red Ajax accent band."""
    white = rgb(228, 230, 232)
    dark = rgb(184, 188, 194)
    red = rgb(196, 46, 46)
    width = 32
    x0 = x - width // 2
    # rounded shell
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base, white)
    c.fill_ellipse(x, base - 4, width // 2, 3, white)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # the ajax red band wrapping the shell
    c.line(x0 + 3, base - 5, x0 + width - 3, base - 5, red)
    # roof lens — the retractable center panel ring
    c.fill_ellipse(x, base - 6, 10, 2, dark)
    c.fill_ellipse(x, base - 6, 8, 2, rgb(88, 94, 104))
    # corner pylons
    for px in (x0, x0 + width):
        c.line(px, base, px, base - 6, white)

LANDMARKS = [
    ("rijksmuseum", draw_rijksmuseum, 20),
    ("westerkerk", draw_westerkerk, 56),
    ("royal-palace-of-amsterdam", draw_royal_palace_amsterdam, 94),
    ("magere-brug", draw_magere_brug, 130),
    ("johan-cruyff-arena", draw_johan_cruyff_arena, 162),
]
