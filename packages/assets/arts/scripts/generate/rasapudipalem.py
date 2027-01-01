"""Bespoke landmark portraits for Rasapudipalem — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "rasapudipalem"


def draw_simhachalam(c, x, base):
    """Simhachalam Temple: the lion-hill shrine of varaha narasimha —
    the granite square shrine under its high tower, the great kalyana
    mandapam's black stone pillars, on the hill above the city."""
    granite = rgb(138, 128, 120)
    dark = rgb(106, 96, 90)
    cream = rgb(228, 216, 192)
    # the hill footing
    c.fill_poly([(x - 9, base), (x - 4, base - 3), (x + 4, base - 3), (x + 8, base)], rgb(140, 132, 116))
    # the granite shrine mass — dark stone block
    c.fill_rect(x - 5, base - 6, x + 5, base - 3, granite)
    c.line(x - 5, base - 6, x + 5, base - 6, dark)
    # mandapam porch — pillared front
    for px in range(x - 4, x + 5, 3):
        c.line(px, base - 4, px, base - 3, cream)
    # the high tower — square vimana rising in tiers
    c.fill_rect(x - 2, base - 9, x + 2, base - 6, granite)
    c.line(x - 2, base - 9, x + 2, base - 9, dark)
    c.fill_rect(x - 1, base - 11, x + 1, base - 9, granite)
    c.line(x - 1, base - 11, x + 1, base - 11, dark)
    # crowning kalasa
    c.fill_ellipse(x, base - 11, 1, 1, GOLD)
    c.line(x, base - 12, x, base - 13, GOLD)


def draw_kursura(c, x, base):
    """INS Kursura: the submarine museum — the great black hull beached
    on ramakrishna beach, conning tower and periscope shears, the
    navy's foxtrot veteran."""
    hull = rgb(52, 56, 60)
    dark = rgb(34, 38, 42)
    sea = rgb(70, 110, 148)
    width = 24
    x0 = x - width // 2
    # sea + sand strip
    c.fill_rect(x0, base - 1, x0 + width, base, sea)
    # the black hull — long cigar mass on the sand
    c.fill_rect(x0 + 1, base - 4, x0 + width - 1, base - 1, hull)
    c.fill_ellipse(x0 + 1, base - 2, 0, 1, hull)
    c.fill_ellipse(x0 + width - 1, base - 2, 0, 1, hull)
    c.line(x0 + 1, base - 4, x0 + width - 1, base - 4, dark)
    # the conning tower — sail rising amidships
    c.fill_rect(x - 1, base - 7, x + 1, base - 4, hull)
    c.line(x - 1, base - 7, x - 1, base - 4, dark)
    c.line(x + 1, base - 7, x + 1, base - 4, dark)
    # periscope shears — thin masts atop the sail
    c.line(x, base - 7, x, base - 10, dark)
    c.line(x + 1, base - 7, x + 1, base - 9, dark)


def draw_kailasagiri(c, x, base):
    """Kailasagiri Hill Park: the hilltop garden — the giant white
    shiva-parvati statue pair seated in blessing, overlooking the bay
    of bengal."""
    white = rgb(244, 242, 236)
    dark = rgb(198, 196, 190)
    green = rgb(104, 140, 92)
    # the green hill footing
    c.fill_poly([(x - 8, base), (x - 4, base - 3), (x + 4, base - 3), (x + 8, base)], green)
    # pedestal
    c.fill_rect(x - 4, base - 4, x + 4, base - 3, white)
    c.line(x - 4, base - 4, x + 4, base - 4, dark)
    # the seated pair — two robed figures side by side
    c.fill_poly([(x - 3, base - 4), (x - 2, base - 9), (x - 1, base - 4)], white)
    c.fill_poly([(x + 1, base - 4), (x + 2, base - 9), (x + 3, base - 4)], white)
    # heads
    c.fill_circle(x - 2, base - 10, 1, white)
    c.fill_circle(x + 2, base - 10, 1, white)
    # blessing hands — small raised accents
    c.set(x - 4, base - 6, white)
    c.set(x + 4, base - 6, white)


def draw_tu142(c, x, base):
    """TU-142 Aircraft Museum: the great naval patrol plane on static
    display — swept wings, four turboprop nacelles, twin tail fins,
    the bear of the bay."""
    grey = rgb(196, 200, 204)
    dark = rgb(158, 162, 166)
    width = 22
    x0 = x - width // 2
    # fuselage — long cigar mass
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base - 3, grey)
    c.fill_ellipse(x0 + width - 2, base - 3, 1, 1, grey)
    # swept wings — diagonal planes mid-fuselage
    c.fill_poly([(x - 4, base - 4), (x - 8, base - 2), (x - 6, base - 2), (x - 1, base - 4)], grey)
    c.fill_poly([(x - 4, base - 4), (x - 8, base - 6), (x - 6, base - 6), (x - 1, base - 4)], grey)
    c.line(x - 8, base - 2, x - 6, base - 2, dark)
    # four turboprop nacelles — small lumps on the wing line
    for nx in (x - 7, x - 3):
        c.set(nx, base - 3, dark)
    # tail fin
    c.fill_poly([(x0 + 3, base - 3), (x0 + 4, base - 7), (x0 + 5, base - 7), (x0 + 5, base - 3)], grey)
    c.line(x0 + 4, base - 7, x0 + 5, base - 7, dark)


def draw_rk_lighthouse(c, x, base):
    """Ramakrishna Beach Lighthouse: the coastal beacon — banded white
    tower rising over the beach road, lantern room and gallery."""
    white = rgb(244, 242, 236)
    red = rgb(190, 70, 58)
    dark = rgb(198, 196, 190)
    sea = rgb(70, 110, 148)
    # sea strip
    c.fill_rect(x - 6, base - 1, x + 6, base, sea)
    # banded tower — tapering striped shaft
    c.fill_poly([(x - 2, base - 1), (x - 1, base - 13), (x + 1, base - 13), (x + 2, base - 1)], white)
    c.line(x - 2, base - 3, x + 2, base - 3, red)
    c.line(x - 2, base - 6, x + 2, base - 6, red)
    c.line(x - 1, base - 9, x + 1, base - 9, red)
    # lantern room + gallery
    c.fill_rect(x - 2, base - 15, x + 2, base - 13, dark)
    c.fill_rect(x - 1, base - 16, x + 1, base - 15, rgb(240, 230, 150))
    c.fill_poly([(x - 2, base - 16), (x, base - 18), (x + 2, base - 16)], red)


LANDMARKS = [
    ("simhachalam-temple", draw_simhachalam, 20),
    ("ins-kursura-submarine-museum", draw_kursura, 56),
    ("kailasagiri-hill-park", draw_kailasagiri, 94),
    ("tu-142-aircraft-museum", draw_tu142, 130),
    ("ramakrishna-beach-lighthouse", draw_rk_lighthouse, 162),
]
