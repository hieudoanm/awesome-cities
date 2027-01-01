"""Bespoke landmark portraits for Budapest — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, INK, paint_dome, rgb


CITY_ID = "budapest"


def draw_hungarian_parliament(c, x, base):
    """Hungarian Parliament: the Danube Gothic Revival palace — long lace-like
    stone facade crowded with pinnacles, arched windows, red roof planes and
    the great ribbed red central dome."""
    stone = rgb(224, 204, 166)
    dark = rgb(172, 150, 112)
    red = rgb(170, 70, 52)
    red_dark = rgb(126, 48, 40)
    width = 36
    x0 = x - width // 2
    # long riverside facade
    c.fill_rect(x0, base - 8, x0 + width, base, stone)
    c.fill_rect(x0 + width - 4, base - 8, x0 + width, base, dark)
    # repetitive pointed windows
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 3, INK)
        c.set(wx, base - 6, stone)
    # red roof strip behind a forest of pinnacles
    c.fill_rect(x0 + 1, base - 11, x0 + width - 1, base - 8, red)
    c.line(x0 + 1, base - 11, x0 + width - 1, base - 11, red_dark)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 11, px, base - 14, stone)
        c.set(px, base - 15, GOLD)
    # central projecting Gothic bay
    c.fill_rect(x - 5, base - 13, x + 5, base, stone)
    for wx in (x - 3, x, x + 3):
        c.fill_rect(wx - 1, base - 10, wx, base - 5, INK)
        c.set(wx - 1, base - 10, stone)
    c.fill_poly([(x - 6, base - 13), (x, base - 17), (x + 6, base - 13)], stone)
    c.line(x - 6, base - 13, x, base - 17, dark)
    c.line(x, base - 17, x + 6, base - 13, dark)
    # high drum and the red ribbed dome
    c.fill_rect(x - 4, base - 21, x + 4, base - 16, stone)
    c.line(x + 4, base - 21, x + 4, base - 16, dark)
    paint_dome(c, x, base - 21, 5, red, red_dark)
    for dx in (-3, 0, 3):
        c.line(x + dx, base - 22, x + dx // 2, base - 25, red_dark)
    c.fill_rect(x - 1, base - 28, x + 1, base - 26, stone)
    c.line(x, base - 28, x, base - 31, GOLD)
    # flanking miniature spires completing the parliament silhouette
    for tx in (x - 9, x + 9):
        c.fill_rect(tx - 1, base - 16, tx + 1, base - 8, stone)
        c.fill_poly([(tx - 2, base - 16), (tx, base - 21), (tx + 2, base - 16)], red)


def draw_buda_castle(c, x, base):
    """Buda Castle: the long baroque palace above Castle Hill — pale wings,
    stone terrace walls beneath, and the large green central dome with smaller
    roof pavilions stepping away."""
    stone = rgb(220, 202, 164)
    dark = rgb(170, 150, 112)
    copper = rgb(78, 138, 100)
    copper_dark = rgb(54, 104, 76)
    roof = rgb(142, 76, 50)
    width = 34
    x0 = x - width // 2
    # terraced castle hill walls
    c.fill_rect(x0 - 1, base - 2, x0 + width + 1, base, dark)
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base - 2, stone)
    # long palace facade and end pavilions
    c.fill_rect(x0, base - 10, x0 + width, base - 4, stone)
    for px in (x0, x0 + width - 4):
        c.fill_rect(px, base - 13, px + 4, base - 4, stone)
        c.fill_rect(px, base - 15, px + 4, base - 13, roof)
    # regular baroque windows and central gate
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 8, wx + 1, base - 6, INK)
    c.fill_rect(x - 1, base - 7, x + 1, base - 4, INK)
    c.fill_circle(x, base - 7, 1, INK)
    # roofline with ornamental balustrade
    c.line(x0, base - 10, x0 + width, base - 10, dark)
    for wx in range(x0 + 1, x0 + width, 2):
        c.set(wx, base - 11, stone)
    # tall central drum and verdigris dome
    c.fill_rect(x - 4, base - 15, x + 4, base - 10, stone)
    c.line(x + 4, base - 15, x + 4, base - 10, dark)
    paint_dome(c, x, base - 15, 5, copper, copper_dark)
    c.fill_rect(x - 1, base - 22, x + 1, base - 20, stone)
    c.line(x, base - 22, x, base - 25, GOLD)
    # lesser copper caps over the end pavilions
    for dx in (-13, 13):
        paint_dome(c, x + dx, base - 13, 2, copper, copper_dark)


def draw_szechenyi_chain_bridge(c, x, base):
    """Széchenyi Chain Bridge: twin stone triumphal-arch towers joined by
    swooping iron chains, vertical suspenders, a low road deck and the blue
    Danube flashing through the piers."""
    stone = rgb(198, 182, 150)
    dark = rgb(148, 132, 102)
    iron = rgb(62, 70, 76)
    water = rgb(38, 96, 148)
    # Danube and the low bridge deck
    c.fill_rect(x - 18, base - 1, x + 18, base, water)
    c.line(x - 18, base - 5, x + 18, base - 5, iron)
    c.line(x - 18, base - 4, x + 18, base - 4, dark)
    # two monumental stone towers with large arched openings
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 3, base - 17, tx + 3, base - 4, stone)
        c.line(tx - 3, base - 17, tx - 3, base - 4, dark)
        c.line(tx + 3, base - 17, tx + 3, base - 4, dark)
        # arch void through the tower
        c.fill_rect(tx - 1, base - 9, tx + 1, base - 4, water)
        c.fill_circle(tx, base - 9, 2, water)
        c.fill_rect(tx - 1, base - 8, tx + 1, base - 4, water)
        # cornice and cap stones
        c.fill_rect(tx - 4, base - 19, tx + 4, base - 17, stone)
        c.line(tx - 4, base - 19, tx + 4, base - 19, dark)
    # swooping chains: high at the towers, dipping to mid-span
    for dx in range(-10, 11):
        y = base - 17 + int((abs(dx) / 10) ** 2 * 7)
        c.set(x + dx, y, iron)
        if dx % 2 == 0:
            c.line(x + dx, y, x + dx, base - 5, iron)
    # outer chain anchor drops beyond the towers
    for sign in (-1, 1):
        for i in range(7):
            cx = x + sign * (10 + i)
            cy = base - 17 + i // 2
            c.set(cx, cy, iron)


def draw_st_stephens_basilica(c, x, base):
    """St Stephen's Basilica: the neoclassical basilica — columned portico and
    triangular pediment framed by twin bell towers, with the huge central dome
    rising behind on a tall drum."""
    stone = rgb(220, 204, 172)
    dark = rgb(170, 152, 118)
    copper = rgb(86, 132, 104)
    copper_dark = rgb(62, 100, 80)
    # broad lower church body
    c.fill_rect(x - 15, base - 8, x + 15, base, stone)
    c.fill_rect(x + 11, base - 8, x + 15, base, dark)
    # twin towers with belfry openings and small copper caps
    for tx in (x - 12, x + 12):
        c.fill_rect(tx - 2, base - 20, tx + 2, base, stone)
        c.line(tx - 2, base - 20, tx - 2, base, dark)
        c.line(tx + 2, base - 20, tx + 2, base, dark)
        c.fill_rect(tx - 1, base - 16, tx + 1, base - 13, INK)
        c.fill_rect(tx - 2, base - 22, tx + 2, base - 20, stone)
        paint_dome(c, tx, base - 22, 2, copper, copper_dark)
        c.set(tx, base - 26, GOLD)
    # columned portico and pediment
    c.fill_rect(x - 6, base - 12, x + 6, base, stone)
    for cx in range(x - 5, x + 6, 2):
        c.line(cx, base - 10, cx, base - 1, dark)
    c.fill_poly([(x - 7, base - 12), (x, base - 17), (x + 7, base - 12)], stone)
    c.line(x - 7, base - 12, x, base - 17, dark)
    c.line(x, base - 17, x + 7, base - 12, dark)
    # tall drum, arcaded lantern ring and the great central dome
    c.fill_rect(x - 4, base - 23, x + 4, base - 16, stone)
    for wx in range(x - 3, x + 4, 2):
        c.line(wx, base - 22, wx, base - 19, dark)
    paint_dome(c, x, base - 23, 5, copper, copper_dark)
    c.fill_rect(x - 1, base - 30, x + 1, base - 28, stone)
    c.line(x, base - 30, x, base - 33, GOLD)
    # dark doorway beneath the portico
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.fill_circle(x, base - 5, 1, INK)


def draw_fishermans_bastion(c, x, base):
    """Fisherman's Bastion: the white fairytale lookout terrace — open arches,
    crenellated parapets and a cluster of conical stone turrets recalling the
    seven Magyar tribes."""
    white = rgb(236, 232, 218)
    dark = rgb(190, 184, 166)
    roof = rgb(174, 90, 58)
    roof_dark = rgb(132, 62, 44)
    width = 34
    x0 = x - width // 2
    # terrace base with a row of open round arches
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    for ax in range(x0 + 2, x0 + width - 3, 6):
        c.fill_rect(ax, base - 4, ax + 2, base, INK)
        c.fill_circle(ax + 1, base - 4, 1, INK)
    # crenellated parapet walkway
    c.fill_rect(x0 - 1, base - 9, x0 + width + 1, base - 7, white)
    for bx in range(x0 - 1, x0 + width + 2, 3):
        c.set(bx, base - 10, white)
    # cluster of conical towers, deliberately varied like the bastion skyline
    towers = [
        (x - 14, 17, 3),
        (x - 8, 22, 3),
        (x - 1, 27, 4),
        (x + 7, 21, 3),
        (x + 13, 16, 3),
    ]
    for tx, height, half in towers:
        c.fill_rect(tx - half, base - height, tx + half, base - 8, white)
        c.line(tx - half, base - height, tx - half, base - 8, dark)
        c.line(tx + half, base - height, tx + half, base - 8, dark)
        # narrow slit windows
        for wy in range(base - height + 4, base - 10, 5):
            c.set(tx, wy, INK)
        # broad conical cap with a finial
        c.fill_poly(
            [(tx - half - 1, base - height), (tx, base - height - 6), (tx + half + 1, base - height)],
            roof,
        )
        c.line(tx, base - height - 6, tx, base - height - 8, roof_dark)
        c.set(tx, base - height - 9, GOLD)
    # small arched openings in the tall central tower
    c.fill_rect(x - 1, base - 15, x + 1, base - 12, INK)
    c.set(x, base - 15, white)


LANDMARKS = [
    ("hungarian-parliament", draw_hungarian_parliament, 20),
    ("buda-castle", draw_buda_castle, 56),
    ("szechenyi-chain-bridge", draw_szechenyi_chain_bridge, 94),
    ("st-stephen-s-basilica", draw_st_stephens_basilica, 130),
    ("fisherman-s-bastion", draw_fishermans_bastion, 162),
]
