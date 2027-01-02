"""Bespoke landmark portraits for pudong — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD, GREY_TILE, INK, STONE,
    museum_box, rgb, stadium_bowl, WHITE_WALL,
)


def draw_shanghai_tower(c, x, base):
    """Shanghai Tower: the twisting glass spiral — tapering body with the helical
    twist line, flattened crown."""
    glass = rgb(150, 180, 205)
    dark = rgb(110, 140, 168)
    widths = [5, 5, 4, 4, 4, 3, 3, 3, 3, 2, 2, 2, 2]
    y = base
    for i, w in enumerate(widths):
        c.fill_rect(x - w, y - 1, x + w, y - 1, glass)
        # helical twist stripe drifting leftward with height
        off = (i // 3) - 1
        c.set(x + off, y - 1, dark)
        if i % 4 == 0:
            c.line(x - w, y - 1, x + w, y - 1, dark)
        y -= 1
    c.fill_rect(x - 2, y, x + 2, y, dark)
    c.set(x, y - 1, INK)


def draw_jin_mao_tower(c, x, base):
    """Jin Mao Tower: the pagoda-inspired supertall — cascading setback tiers like
    a bamboo stalk, spire crown."""
    glass = rgb(170, 190, 200)
    dark = rgb(128, 150, 162)
    widths = [5, 5, 4, 4, 4, 3, 3, 3, 2, 2, 2, 1]
    y = base
    for i, w in enumerate(widths):
        c.fill_rect(x - w, y - 1, x + w, y - 1, glass)
        if i in (1, 4, 7):
            c.line(x - w - 1, y - 1, x + w + 1, y - 1, dark)
        y -= 1
    c.line(x, y, x, y - 3, dark)
    c.set(x, y - 4, GOLD)


def draw_shanghai_world_financial_center(c, x, base):
    """Shanghai World Financial Center: the bottle-opener — tapering blade with the
    trapezoid aperture near the crown."""
    glass = rgb(160, 175, 195)
    dark = rgb(118, 134, 156)
    widths = [4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5]
    y = base
    for w in widths:
        c.fill_rect(x - w, y - 1, x + w, y - 1, glass)
        y -= 1
    # the trapezoid opening
    c.fill_rect(x - 2, base - 8, x + 2, base - 5, INK)
    c.set(x - 1, base - 9, INK)
    c.set(x + 1, base - 9, INK)
    # sloped crown
    for dx in range(-5, 6):
        c.set(x + dx, y + abs(dx) // 2, dark)


def draw_oriental_sports_center(c, x, base):
    """Shanghai Oriental Sports Center: the water-world arena — three
    fluid white wave-shell roofs rising and falling like a wake."""
    white = rgb(230, 232, 230)
    blue = rgb(70, 142, 180)
    dark = rgb(142, 148, 152)
    # linked aquatic/stadium volumes under wave-like shells
    for cx, amp, w in ((x - 8, 5, 8), (x, 7, 9), (x + 8, 4, 7)):
        c.fill_poly([(cx - w // 2, base), (cx - 2, base - amp), (cx + w // 2, base)], white)
        c.line(cx - w // 2, base, cx - 2, base - amp, dark)
    # water-blue glass base tying the volumes together
    c.fill_rect(x - 12, base - 2, x + 12, base, blue)
    c.line(x - 12, base - 2, x + 12, base - 2, dark)


def draw_shanghai_science_and_technology_museum(c, x, base):
    """Shanghai Science and Technology Museum: broad exhibition wings
    pierced by the great glass sphere of its central rotunda."""
    stone = rgb(190, 190, 182)
    glass = rgb(78, 152, 186)
    dark = rgb(128, 130, 128)
    width = 19
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, stone)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 3, wx + 1, base - 1, INK)
    # central transparent hemisphere/sphere bulging through the facade
    c.fill_circle(x, base - 5, 4, glass)
    c.fill_rect(x - 4, base - 5, x + 4, base, stone)
    c.circle(x, base - 5, 4, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.line(x0, base - 5, x0 + width, base - 5, dark)


BESPOKE = {
    "pudong": [
        ("shanghai-tower", draw_shanghai_tower, 20),
        ("jin-mao-tower", draw_jin_mao_tower, 56),
        ("shanghai-world-financial-center", draw_shanghai_world_financial_center, 94),
        ("oriental-sports-center", draw_oriental_sports_center, 130),
        (
            "shanghai-science-and-technology-museum",
            draw_shanghai_science_and_technology_museum,
            162,
        ),
    ]
}
