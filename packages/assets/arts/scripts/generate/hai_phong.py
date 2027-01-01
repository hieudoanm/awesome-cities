"""Bespoke landmark portraits for Hai Phong."""

from generate.landmark_kit import rgb
from generate.europe_kit import stadium
from generate.southeast_asia_kit import colonial_block, tiered_temple

CITY_ID = "hai-phong"


def draw_opera(c, x, base):
    """Hai Phong Opera House: yellow French colonial theater facade."""
    colonial_block(c, x, base, rgb(216, 174, 82), width=29, height=9, tower=True)


def draw_binh_bridge(c, x, base):
    """Binh Bridge: cable-stayed harbor bridge with twin H-shaped pylons."""
    concrete = rgb(202, 200, 184)
    c.line(x - 15, base - 3, x + 15, base - 3, concrete)
    for tx in (x - 5, x + 5):
        c.fill_rect(tx - 2, base - 19, tx - 1, base - 3, concrete)
        c.fill_rect(tx + 1, base - 19, tx + 2, base - 3, concrete)
        c.line(tx - 2, base - 17, tx + 2, base - 17, concrete)
        for dx in (-9, -5, 5, 9):
            c.line(tx, base - 17, tx + dx, base - 3, concrete)
    c.line(x - 15, base, x + 15, base, rgb(52, 112, 154))


def draw_lach_tray(c, x, base):
    """Lach Tray Stadium: compact aging concrete football bowl."""
    stadium(c, x, base, rgb(170, 172, 156), fins=True)


def draw_du_hang(c, x, base):
    """Du Hang Pagoda: Vietnamese temple under stacked curved roofs."""
    tiered_temple(c, x, base, rgb(196, 142, 78), rgb(138, 58, 44), tiers=3)


def draw_museum(c, x, base):
    """Hai Phong Museum: ochre colonial museum facade."""
    colonial_block(c, x, base, rgb(204, 162, 82), width=28, height=9, tower=False)


BESPOKE = {
    CITY_ID: [
        ("hai-phong-opera-house", draw_opera, 20),
        ("binh-bridge", draw_binh_bridge, 56),
        ("lach-tray-stadium", draw_lach_tray, 94),
        ("du-hang-pagoda", draw_du_hang, 128),
        ("hai-phong-museum", draw_museum, 162),
    ]
}
