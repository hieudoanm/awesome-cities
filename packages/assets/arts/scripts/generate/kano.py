"""Bespoke landmark portraits for Kano — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "kano"


def draw_city_wall_gate(c, x, base):
    """Kano City Wall gate: the ancient mud ramparts — tall tapered
    mud-brick bastions flanking the deep arched entry."""
    mud = rgb(186, 142, 92)
    dark = rgb(146, 108, 66)
    # tapered bastions — the conical mud towers
    for tx in (x - 9, x + 5):
        c.fill_poly([(tx, base), (tx + 1, base - 12), (tx + 4, base - 12), (tx + 5, base)], mud)
        c.line(tx, base, tx + 1, base - 12, dark)
        c.line(tx + 5, base, tx + 4, base - 12, dark)
        # timber beam ends protruding — the toron sticks
        for by in range(base - 3, base - 11, -3):
            c.set(tx - 1, by, dark)
            c.set(tx + 5, by + 1, dark)
    # connecting wall + deep arch
    c.fill_rect(x - 4, base - 9, x + 5, base, mud)
    c.fill_rect(x - 1, base - 4, x + 2, base, rgb(62, 46, 32))
    c.fill_circle(x, base - 4, 1, rgb(62, 46, 32))
    c.line(x - 4, base - 9, x + 5, base - 9, dark)


def draw_emirs_palace(c, x, base):
    """Emir's Palace, Kano: the centuries-old seat — long mud-brick
    facade, white-washed upper galleries, deep entry arch."""
    mud = rgb(192, 150, 100)
    dark = rgb(152, 116, 72)
    white = rgb(236, 230, 216)
    width = 24
    x0 = x - width // 2
    # long palace facade
    c.fill_rect(x0, base - 7, x0 + width, base, mud)
    # whitewashed upper gallery
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base - 4, white)
    for wx in range(x0 + 3, x0 + width - 2, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 5, rgb(80, 66, 50))
    # deep entry arch with wooden door
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(64, 48, 34))
    c.fill_circle(x, base - 3, 1, rgb(64, 48, 34))
    # timber beam ends
    for bx in range(x0 + 1, x0 + width, 4):
        c.set(bx, base - 7, dark)
    c.line(x0, base - 4, x0 + width, base - 4, dark)


def draw_kano_central_mosque(c, x, base):
    """Kano Central Mosque: the rebuilt modernist mosque — great golden
    dome, four corner minarets, broad white prayer hall."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    # broad prayer hall
    c.fill_rect(x - 9, base - 5, x + 9, base, white)
    for ax in range(x - 7, x + 8, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(84, 72, 58))
    # great golden dome
    paint_dome(c, x, base - 5, 4, GOLD, rgb(190, 142, 40))
    c.line(x, base - 9, x, base - 11, GOLD)
    # corner minarets
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 12, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 8, tx + 2, base - 7, dark)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], rgb(100, 104, 112))


def draw_gidan_makama(c, x, base):
    """Gidan Makama Museum: the classic Kano mud-house — ornate mud-brick
    facade with molded geometric relief, small deep windows."""
    mud = rgb(196, 152, 102)
    dark = rgb(154, 116, 70)
    width = 20
    x0 = x - width // 2
    # facade mass
    c.fill_rect(x0, base - 8, x0 + width, base, mud)
    # molded geometric relief — diamond and zigzag patterns
    for rx in range(x0 + 1, x0 + width - 2, 4):
        c.set(rx, base - 3, dark)
        c.set(rx + 1, base - 4, dark)
        c.set(rx + 2, base - 3, dark)
    for rx in range(x0 + 1, x0 + width - 1, 3):
        c.set(rx, base - 6, dark)
    # small deep windows — high up
    for wx in range(x0 + 2, x0 + width - 1, 5):
        c.fill_rect(wx, base - 7, wx, base - 6, INK)
    # parapet horns — the mud pinnacles
    for px in range(x0, x0 + width + 1, 5):
        c.line(px, base - 8, px, base - 10, mud)
    # entry
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(62, 46, 32))


def draw_sani_abacha(c, x, base):
    """Sani Abacha Stadium, Kano: the vast open northern bowl — exposed
    concrete ring, no roof, four very tall light pylons towering over the
    terraces."""
    concrete = rgb(190, 184, 172)
    dark = rgb(148, 142, 132)
    width = 26
    x0 = x - width // 2
    # open concrete ring — no roof at all
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    # tier banding down the exposed terraces
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, dark)
    c.line(x0 + 2, base - 1, x0 + width - 2, base - 1, dark)
    # four very tall light pylons — the stadium's signature verticals
    for px in (x0 + 3, x0 + 9, x0 + width - 9, x0 + width - 3):
        c.line(px, base - 5, px, base - 14, dark)
        c.fill_rect(px - 1, base - 15, px + 1, base - 14, INK)

LANDMARKS = [
    ("kano-city-wall-gate", draw_city_wall_gate, 20),
    ("emir-palace-kano", draw_emirs_palace, 56),
    ("kano-central-mosque", draw_kano_central_mosque, 94),
    ("gidan-makama-museum", draw_gidan_makama, 130),
    ("sani-abacha-stadium", draw_sani_abacha, 162),
]
