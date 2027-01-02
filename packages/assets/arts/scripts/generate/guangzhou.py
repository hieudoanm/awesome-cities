"""Bespoke landmark portraits for guangzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    INK,
    hip_roof,
    rgb,
    stadium_bowl,
)


def draw_canton_tower(c, x, base):
    """Canton Tower: the twisted lattice hyperboloid — tight waist, flaring base
    and crown, diagrid cross-bracing, antenna mast."""
    # hyperboloid silhouette: wide base, tight waist, elliptical crown
    twist = rgb(188, 196, 210)
    dark = rgb(140, 150, 168)
    widths = [5, 4, 4, 3, 3, 2, 2, 2, 3, 3, 4, 4]
    y = base
    for i, w in enumerate(widths):
        c.fill_rect(x - w, y - 1, x + w, y - 1, twist)
        # diagrid cross-brace hints
        if i % 2 == 0:
            c.set(x - w + 1, y - 1, dark)
            c.set(x + w - 1, y - 1, dark)
        else:
            c.set(x, y - 1, dark)
        y -= 1
    # elliptical crown ring
    c.fill_rect(x - 4, y, x + 4, y, dark)
    c.fill_rect(x - 3, y - 1, x + 3, y - 1, twist)
    # antenna mast
    c.line(x, y - 1, x, y - 4, INK)
    c.set(x, y - 5, GOLD)


def draw_five_rams_statue(c, x, base):
    """Five Rams Statue: guangzhou's emblem — the cluster of stone goats on the
    yuexiu hill outcrop, the great ram rearing highest."""
    stone = rgb(206, 198, 182)
    dark = rgb(160, 152, 138)
    rock = rgb(150, 142, 128)
    c.fill_rect(x - 5, base - 1, x + 5, base, rock)
    # five little ram bodies at different heights
    poses = [(-3, -3), (-1, -2), (0, -5), (2, -2), (4, -3)]
    for dx, dy in poses:
        c.fill_rect(x + dx - 1, base + dy - 1, x + dx, base + dy, stone)
        c.set(x + dx, base + dy - 2, stone)
    c.set(x, base - 7, dark)


def draw_chen_clan_ancestral_temple(c, x, base):
    """Chen Clan Ancestral Temple: guangzhou's cantonese craft masterpiece — grey-
    brick courtyard halls, wildly ornate ridge sculpture rows."""
    brick = rgb(170, 164, 152)
    c.fill_rect(x - 8, base - 5, x + 8, base, brick)
    for cx in range(x - 7, x + 8, 4):
        c.set(cx, base - 3, INK)
    hip_roof(c, x - 9, x + 9, base - 5, 3, GREY_TILE)
    # ridge sculpture row — colorful studs
    for dx in range(-5, 6, 2):
        c.set(x + dx, base - 8, GOLD)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def draw_sacred_heart_cathedral_guangzhou(c, x, base):
    """Sacred Heart Cathedral Guangzhou: the granite gothic twin-spired cathedral —
    the 'stone house' rose window front."""
    granite = rgb(196, 186, 168)
    dark = rgb(150, 140, 124)
    c.fill_rect(x - 6, base - 7, x + 6, base, granite)
    for tx in (x - 6, x + 4):
        c.fill_rect(tx, base - 11, tx + 2, base, granite)
        c.fill_poly(
            [(tx - 1, base - 11), (tx + 1, base - 15), (tx + 3, base - 11)],
            dark,
        )
        c.set(tx + 1, base - 16, GOLD)
    c.fill_circle(x, base - 5, 1, INK)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def draw_tianhe_stadium(c, x, base):
    """Tianhe Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 26, "full", shell=rgb(234, 199, 196), band=rgb(226, 174, 54))


BESPOKE = {
    "guangzhou": [
        ("canton-tower", draw_canton_tower, 20),
        ("five-rams-statue", draw_five_rams_statue, 56),
        ("chen-clan-ancestral-temple", draw_chen_clan_ancestral_temple, 94),
        (
            "sacred-heart-cathedral-guangzhou",
            draw_sacred_heart_cathedral_guangzhou,
            130,
        ),
        ("tianhe-stadium", draw_tianhe_stadium, 162),
    ]
}
