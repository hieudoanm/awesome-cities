"""Bespoke landmark portraits for shenyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    hip_roof,
    monument_column,
    rgb,
    stadium_bowl,
    tower_block,
    tv_tower,
)


def draw_mukden_palace(c, x, base):
    """Mukden Palace: the qing dynasty's manchu palace — red walls, the octagonal
    Dazheng hall with golden finial among yellow roofs."""
    # octagonal dazheng hall — flared skirt roof
    y = base - 3
    c.fill_rect(x - 4, y - 3, x + 4, y, RED_WALL)
    c.fill_rect(x - 1, y - 2, x + 1, y, INK)
    hip_roof(c, x - 6, x + 6, y - 3, 3, IMPERIAL_YELLOW)
    hip_roof(c, x - 4, x + 4, y - 5, 2, IMPERIAL_YELLOW)
    c.set(x, y - 7, GOLD)
    # flanking palace roofs
    for ox in (-8, 6):
        c.fill_rect(x + ox, base - 3, x + ox + 2, base, RED_WALL)
        hip_roof(c, x + ox - 1, x + ox + 3, base - 3, 2, IMPERIAL_YELLOW, ridge=False)
    c.fill_rect(x - 9, base - 1, x + 9, base, rgb(160, 62, 46))


def draw_zhao_mausoleum(c, x, base):
    """Zhao Mausoleum: memorial tumulus — stepped stone monument."""
    monument_column(c, x, base, 8, star=False)


def draw_shenyang_tv_tower(c, x, base):
    """Shenyang TV Tower: lattice tv tower — tapering shaft, observation pod,
    antenna."""
    tv_tower(c, x, base, 16, GREY_TILE)


def draw_shenyang_olympic_stadium(c, x, base):
    """Shenyang Olympic Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 26, "full")


def draw_south_tower_shenyang(c, x, base):
    """South Tower Shenyang: modern high-rise — glass curtain tower with mullion
    rhythm."""
    tower_block(c, x, base, 4, 14, rgb(140, 170, 200), crown="spike")


BESPOKE = {
    "shenyang": [
        ("mukden-palace", draw_mukden_palace, 20),
        ("zhao-mausoleum", draw_zhao_mausoleum, 56),
        ("shenyang-tv-tower", draw_shenyang_tv_tower, 94),
        ("shenyang-olympic-stadium", draw_shenyang_olympic_stadium, 130),
        ("south-tower-shenyang", draw_south_tower_shenyang, 162),
    ]
}
