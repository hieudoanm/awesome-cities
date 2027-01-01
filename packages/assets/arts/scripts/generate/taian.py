"""Bespoke landmark portraits for taian — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    museum_box,
    paifang,
    stadium_bowl,
    temple_hall,
)


def draw_dai_temple(c, x, base):
    """Dai Temple: the taoist palace of mount tai — walled imperial-courtyard
    complex, yellow roofs, the heaven's blessing hall."""
    temple_hall(c, x, base, 14, RED_WALL, IMPERIAL_YELLOW, roof_rise=4)


def draw_taishan_red_gate_temple(c, x, base):
    """Taishan Red Gate: the mountain ascent gateway — red gatehouse spanning the
    pilgrim path, wall and arch."""
    paifang(c, x, base, 9)


def draw_taian_museum(c, x, base):
    """Taian Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


def draw_taian_stadium(c, x, base):
    """Taian Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 28, "partial")


def draw_taishan_azure_clouds_temple(c, x, base):
    """Taishan Azure Clouds Temple: chinese temple hall — columned body under a
    heavy hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "taian": [
        ("dai-temple", draw_dai_temple, 20),
        ("taishan-red-gate-temple", draw_taishan_red_gate_temple, 56),
        ("taian-museum", draw_taian_museum, 94),
        ("taian-stadium", draw_taian_stadium, 130),
        ("taishan-azure-clouds-temple", draw_taishan_azure_clouds_temple, 162),
    ]
}
