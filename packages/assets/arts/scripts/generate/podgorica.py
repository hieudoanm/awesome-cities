"""Bespoke landmark portraits for Podgorica — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import bridge, fortress, stadium, tower

CITY_ID = "podgorica"


def draw_cathedral(c, x, base):
    """Cathedral of the Resurrection: ornate modern Orthodox cathedral with twin
    towers and central dome."""
    stone = rgb(206, 188, 152)
    roof = rgb(132, 86, 62)
    dark = shade(stone, 0.55)
    c.fill_rect(x - 8, base - 11, x + 8, base, stone)
    c.fill_rect(x - 3, base - 15, x + 3, base - 11, stone)
    from generate.landmark_kit import paint_dome
    paint_dome(c, x, base - 15, 4, roof, shade(roof, 0.55))
    for tx in (x - 10, x + 10):
        c.fill_rect(tx - 2, base - 19, tx + 2, base, stone)
        c.fill_rect(tx - 1, base - 15, tx + 1, base - 11, INK)
        c.fill_poly([(tx - 2, base - 19), (tx, base - 24), (tx + 2, base - 19)], roof)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 10, base, x + 12, base, dark)


def draw_millennium(c, x, base):
    """Millennium Bridge: white cable-stayed harp fanning from one tall pylon."""
    bridge(c, x, base, rgb(214, 212, 198), cable=True)


def draw_clock(c, x, base):
    """Podgorica Clock Tower: square Ottoman stone tower with small pyramid cap."""
    tower(c, x, base, rgb(174, 146, 106), height=23, width=5, clock=True, spire=True)


def draw_city_stadium(c, x, base):
    """Podgorica City Stadium: compact open bowl beneath steep light roofline."""
    stadium(c, x, base, rgb(170, 164, 148), fins=True)


def draw_ribnica(c, x, base):
    """Ribnica Fortress: fragmentary low stone walls and ruined corner bastions."""
    stone = rgb(152, 132, 102)
    dark = shade(stone, 0.52)
    c.fill_rect(x - 12, base - 5, x + 12, base, stone)
    for bx in range(x - 11, x + 12, 4):
        c.set(bx, base - 6, stone)
    c.fill_rect(x - 12, base - 10, x - 8, base, stone)
    c.fill_rect(x + 8, base - 8, x + 12, base, stone)
    c.line(x - 12, base, x + 12, base, dark)


BESPOKE = {
    CITY_ID: [
        ("cathedral-of-the-resurrection-of-christ-podgorica", draw_cathedral, 20),
        ("millennium-bridge", draw_millennium, 56),
        ("podgorica-clock-tower", draw_clock, 94),
        ("podgorica-city-stadium", draw_city_stadium, 128),
        ("ribnica-fortress", draw_ribnica, 162),
    ]
}
