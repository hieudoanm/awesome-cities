"""Bespoke landmark portraits for incheon — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    lighthouse,
    office_slab,
    rgb,
    stadium_bowl,
    tower_block,
)


def draw_incheon_bridge(c, x, base):
    """Incheon Bridge: the long cable-stayed crossing to the airport island —
    inverted-Y pylons, very low flat deck profile."""
    white = rgb(224, 224, 218)
    cable = rgb(160, 162, 168)
    water = rgb(72, 116, 150)
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    c.fill_rect(x - 14, base - 2, x + 14, base - 1, rgb(150, 146, 140))
    # inverted-Y pylons
    for tx in (x - 8, x + 8):
        c.line(tx, base - 2, tx, base - 12, white)
        c.line(tx - 1, base - 8, tx, base - 12, white)
        c.line(tx + 1, base - 8, tx, base - 12, white)
        for i in range(3):
            c.line(tx - 6 + i, base - 2, tx, base - 7 - i * 2, cable)
            c.line(tx + 6 - i, base - 2, tx, base - 7 - i * 2, cable)


def draw_jeondeungsa(c, x, base):
    """Jeondeungsa: civic slab block — regular window grid."""
    office_slab(c, x, base, 14, 8, rgb(210, 204, 194))


def draw_incheon_munhak_stadium(c, x, base):
    """Incheon Munhak Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 28, "partial")


def draw_wolmido_lighthouse(c, x, base):
    """Wolmido Lighthouse: banded lighthouse on rocks by the sea."""
    lighthouse(c, x, base, 12)


def draw_incheon_city_hall_tower(c, x, base):
    """Incheon City Hall Tower: modern high-rise — glass curtain tower with mullion
    rhythm."""
    tower_block(c, x, base, 6, 16, rgb(140, 170, 200), crown="spike")


BESPOKE = {
    "incheon": [
        ("incheon-bridge", draw_incheon_bridge, 20),
        ("jeondeungsa", draw_jeondeungsa, 56),
        ("incheon-munhak-stadium", draw_incheon_munhak_stadium, 94),
        ("wolmido-lighthouse", draw_wolmido_lighthouse, 130),
        ("incheon-city-hall-tower", draw_incheon_city_hall_tower, 162),
    ]
}
