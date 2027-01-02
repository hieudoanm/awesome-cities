"""Bespoke landmark portraits for Aleppo — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "aleppo"


def draw_aleppo_citadel(c, x, base):
    """Aleppo Citadel: the great fortress — the monumental ayyubid gate
    bridging the moat up the conical tell, its bent entrance coiling
    through massive stone — the most imposing citadel of the east."""
    stone = rgb(216, 198, 166)
    dark = rgb(172, 156, 126)
    # the conical tell — steep man-made mound
    c.fill_poly([(x - 11, base), (x - 5, base - 6), (x + 4, base - 6), (x + 10, base)], rgb(180, 164, 136))
    # the crown walls on the crest
    c.fill_rect(x - 6, base - 8, x + 5, base - 6, stone)
    c.line(x - 6, base - 8, x + 5, base - 8, dark)
    for cx in range(x - 5, x + 5, 2):
        c.set(cx, base - 9, stone)
    # the monumental gatehouse — the great entrance block
    c.fill_rect(x - 2, base - 12, x + 1, base - 8, stone)
    c.line(x - 2, base - 12, x + 1, base - 12, dark)
    for cx in range(x - 2, x + 2, 2):
        c.set(cx, base - 13, stone)
    # the bent entrance — the coiling ramp up the tell face
    c.line(x - 1, base - 6, x - 3, base - 4, stone)
    c.line(x - 3, base - 4, x - 1, base - 2, stone)
    # twin gate towers flanking the entry
    for tx in (x - 5, x + 3):
        c.fill_rect(tx, base - 10, tx + 1, base - 6, stone)
        c.line(tx, base - 10, tx, base - 6, dark)


def draw_great_mosque_aleppo(c, x, base):
    """Great Mosque of Aleppo: the umayyad courtyard mosque — the
    ancient square-shafted seljuk minaret with its carved banding,
    domelets over the prayer hall."""
    stone = rgb(222, 208, 182)
    dark = rgb(178, 164, 140)
    lead = rgb(110, 116, 124)
    width = 16
    x0 = x - width // 2
    # prayer hall with domelets
    c.fill_rect(x0, base - 5, x0 + width, base, stone)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    for dx in range(x0 + 1, x0 + width - 1, 4):
        c.fill_ellipse(dx, base - 5, 1, 1, lead)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # the ancient seljuk minaret — square shaft, carved bands, cap
    tx = x0 - 2
    c.fill_rect(tx, base - 14, tx + 2, base, stone)
    c.line(tx, base - 14, tx, base, dark)
    # carved banding — the seljuk ornament courses
    c.line(tx, base - 5, tx + 2, base - 5, dark)
    c.line(tx, base - 8, tx + 2, base - 8, dark)
    c.line(tx, base - 11, tx + 2, base - 11, dark)
    # octagonal crown + small dome
    c.fill_ellipse(tx + 1, base - 14, 1, 1, lead)
    c.line(tx + 1, base - 15, tx + 1, base - 17, GOLD)


def draw_aleppo_souk_gate(c, x, base):
    """Aleppo Souk Gate: the portal into the covered bazaar — the arched
    stone gateway of the world's largest covered souk, its vaults
    stretching for kilometres."""
    stone = rgb(214, 200, 172)
    dark = rgb(172, 158, 132)
    width = 14
    x0 = x - width // 2
    # the vaulted souk mass — long low block
    c.fill_rect(x0 - 2, base - 5, x0 + width + 2, base, stone)
    c.line(x0 - 2, base - 5, x0 + width + 2, base - 5, dark)
    # vault ribs hint along the roof
    for rx in range(x0, x0 + width, 3):
        c.fill_ellipse(rx, base - 5, 1, 1, dark)
    # the tall gatehouse portal rising from the mass
    c.fill_rect(x - 2, base - 9, x + 2, base, stone)
    c.line(x - 2, base - 9, x + 2, base - 9, dark)
    # the great arch void
    c.fill_rect(x - 1, base - 6, x + 1, base, INK)
    c.set(x - 1, base - 7, INK)
    c.set(x + 1, base - 7, INK)


def draw_baron_hotel(c, x, base):
    """Baron Hotel: the storied terrace hotel — where lawrence and
    agatha christie slept — the balconied stone facade, arched
    windows, the rooftop sign tower."""
    stone = rgb(230, 216, 188)
    dark = rgb(184, 170, 144)
    width = 14
    x0 = x - width // 2
    # balconied facade — two-storey mass
    c.fill_rect(x0, base - 7, x0 + width, base, stone)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    # balcony railings — horizontal banding
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    for wx in range(x0 + 1, x0 + width - 1, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 5, INK)
        c.fill_rect(wx, base - 3, wx + 1, base - 1, INK)
    # rooftop sign tower — the small parapet block
    c.fill_rect(x - 1, base - 9, x + 1, base - 7, stone)
    c.line(x - 1, base - 9, x + 1, base - 9, dark)


def draw_aleppo_stadium(c, x, base):
    """Aleppo International Stadium: a colossal all-covered concrete
    bowl — three stacked tiers beneath the enormous continuous shell."""
    concrete = rgb(206, 205, 196)
    dark = rgb(154, 154, 148)
    shadow = rgb(86, 94, 104)
    width = 29
    x0 = x - width // 2
    # massive outer drum and three seating tiers
    c.fill_rect(x0 + 2, base - 7, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 6, x0 + width - 4, base - 5, shadow)
    for yy in (base - 4, base - 2):
        c.line(x0 + 2, yy, x0 + width - 2, yy, dark)
    # the vast roof slab, carried as one continuous ring
    c.fill_ellipse(x, base - 9, 14, 3, concrete)
    c.fill_ellipse(x, base - 9, 10, 1, rgb(226, 226, 220))
    c.line(x0 + 1, base - 9, x0 + width - 1, base - 9, dark)
    # radial ribs in the concrete shell
    for rx in range(x0 + 3, x0 + width - 2, 4):
        c.line(rx, base - 10, rx + 1, base - 7, dark)


LANDMARKS = [
    ("aleppo-citadel", draw_aleppo_citadel, 20),
    ("great-mosque-of-aleppo", draw_great_mosque_aleppo, 56),
    ("aleppo-souk-gate", draw_aleppo_souk_gate, 94),
    ("baron-hotel-tower", draw_baron_hotel, 130),
    ("aleppo-international-stadium", draw_aleppo_stadium, 162),
]
