"""Bespoke landmark portraits for Palembang."""

from generate.landmark_kit import GOLD, INK, rgb, shade
from generate.europe_kit import fortress, mosque, stadium
from generate.southeast_asia_kit import tiered_roof

CITY_ID = "palembang"


def draw_ampera_bridge(c, x, base):
    """Ampera Bridge: Palembang's red twin A-frame cable-stayed bridge over
    the Musi River."""
    red = rgb(178, 48, 44)
    dark = shade(red, 0.52)
    c.line(x - 15, base - 3, x + 15, base - 3, rgb(80, 82, 82))
    for tx in (x - 5, x + 5):
        c.fill_poly([(tx - 2, base - 3), (tx, base - 20), (tx + 2, base - 3)], red)
        c.line(tx, base - 20, tx, base - 3, dark)
        for dx in range(-12, 13, 4):
            if dx:
                c.line(tx, base - 17, tx + dx, base - 3, red)
    c.line(x - 15, base, x + 15, base, rgb(52, 112, 154))


def draw_great_mosque(c, x, base):
    """Great Mosque of Palembang: layered Javanese roof mass with slender
    paired minarets."""
    mosque(c, x, base, rgb(204, 188, 150), minarets=2)
    tiered_roof(c, x, base - 13, 6, rgb(104, 82, 58))


def draw_sriwijaya_stadium(c, x, base):
    """Sriwijaya Stadium: broad low football bowl with pale structural rim."""
    stadium(c, x, base, rgb(172, 172, 156), accent=rgb(210, 158, 48))


def draw_kuto_besak(c, x, base):
    """Kuto Besak Fortress: long pale riverfront fortress walls with square
    corner bastions."""
    fortress(c, x, base, rgb(210, 198, 170), towers=3, height=9)


def draw_al_munawwar(c, x, base):
    """Al Munawwar Mosque: compact neighborhood mosque with bright dome and
    tall minarets."""
    mosque(c, x, base, rgb(210, 184, 132), minarets=2)


BESPOKE = {
    CITY_ID: [
        ("ampera-bridge", draw_ampera_bridge, 20),
        ("great-mosque-of-palembang", draw_great_mosque, 56),
        ("sriwijaya-stadium", draw_sriwijaya_stadium, 94),
        ("kuto-besak-fortress", draw_kuto_besak, 128),
        ("al-munawwar-mosque", draw_al_munawwar, 162),
    ]
}
