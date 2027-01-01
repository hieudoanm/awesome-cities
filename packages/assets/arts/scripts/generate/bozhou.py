"""Bespoke landmark portraits for Bozhou."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.east_asia_kit import courtyard_house, modern_museum, temple_hall, upturned_roof

CITY_ID = "bozhou"


def draw_huaxilou_flower_theatre(c, x, base):
    """Huaxilou Flower Theatre: ornate opera stage framed by two tall iron flagpoles."""
    wall = rgb(154, 66, 48)
    roof = rgb(55, 96, 78)
    temple_hall(c, x, base, width=19, height=10, wall=wall, roof=roof, tiers=2)
    for fx in (x - 13, x + 13):
        c.line(fx, base, fx, base - 27, INK)
        for yy in (base - 20, base - 16, base - 12):
            c.fill_rect(fx - 1, yy, fx + 1, yy + 1, GOLD)
        c.set(fx, base - 28, GOLD)
    for ox in (-6, 0, 6):
        c.set(x + ox, base - 11, GOLD)


def draw_cao_cao_underground_troop_passage(c, x, base):
    """Cao Cao's underground passage: brick portal with descending tunnel perspective."""
    brick = rgb(145, 91, 61)
    dark = shade(brick, 0.52)
    c.fill_rect(x - 12, base - 9, x + 12, base, brick)
    for yy in range(base - 7, base, 3):
        c.line(x - 12, yy, x + 12, yy, dark)
    c.fill_poly([(x - 6, base), (x - 4, base - 8), (x + 4, base - 8), (x + 6, base)], INK)
    for step in range(4):
        yy = base - 1 - step
        hw = 5 - step
        c.line(x - hw, yy, x + hw, yy, rgb(78, 62, 50))
    upturned_roof(c, x, base - 9, 13, rgb(78, 91, 75))
    c.line(x - 12, base, x + 12, base, dark)


def draw_huazu_temple(c, x, base):
    """Huazu Temple: quiet medicine-master shrine with red halls and green court."""
    temple_hall(c, x, base, width=20, height=10, wall=rgb(172, 72, 50), roof=rgb(71, 104, 83), tiers=1)
    c.fill_rect(x - 11, base - 3, x - 8, base, rgb(58, 122, 74))
    c.fill_rect(x + 8, base - 3, x + 11, base, rgb(58, 122, 74))
    c.set(x, base - 7, GOLD)


def draw_nanjing_lane_money_house(c, x, base):
    """Nanjing Lane Money House: secure Qing bank courtyard in grey brick."""
    wall = rgb(155, 151, 134)
    courtyard_house(c, x, base, width=25, wall=wall, roof=rgb(70, 82, 82), hall=False)
    c.fill_rect(x - 6, base - 7, x + 6, base - 5, shade(wall, 0.7))
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.set(x - 8, base - 3, INK)
    c.set(x + 8, base - 3, INK)


def draw_bozhou_museum(c, x, base):
    """Bozhou Museum: low modern gallery crowned by a broad Han-style hipped roof."""
    body = rgb(177, 169, 149)
    half = 14
    c.fill_rect(x - half, base - 8, x + half, base, body)
    for wx in range(x - 10, x + 11, 5):
        c.fill_rect(wx, base - 6, wx + 2, base - 2, INK)
    c.fill_poly([(x - half - 3, base - 8), (x - 7, base - 14), (x + 7, base - 14),
                 (x + half + 3, base - 8)], rgb(76, 89, 78))
    c.line(x - 7, base - 14, x + 7, base - 14, shade(body, 0.55))
    c.line(x - half, base, x + half, base, shade(body, 0.55))


BESPOKE = {
    CITY_ID: [
        ("huaxilou-flower-theatre", draw_huaxilou_flower_theatre, 20),
        ("cao-cao-underground-troop-passage", draw_cao_cao_underground_troop_passage, 56),
        ("huazu-temple", draw_huazu_temple, 94),
        ("nanjing-lane-money-house", draw_nanjing_lane_money_house, 128),
        ("bozhou-museum", draw_bozhou_museum, 162),
    ]
}
