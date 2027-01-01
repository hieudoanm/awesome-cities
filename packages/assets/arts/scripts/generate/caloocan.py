"""Bespoke landmark portraits for Caloocan."""

from generate.landmark_kit import rgb, shade
from generate.europe_kit import cathedral, mosque, stadium
from generate.southeast_asia_kit import government_hall

CITY_ID = "caloocan"


def draw_bonifacio(c, x, base):
    """Bonifacio Monument: memorial obelisk ringed by revolutionary figures."""
    stone = rgb(188, 178, 154)
    bronze = rgb(92, 88, 68)
    c.fill_rect(x - 7, base - 3, x + 7, base, stone)
    c.fill_poly([(x - 3, base - 3), (x - 1, base - 24), (x + 1, base - 24), (x + 3, base - 3)], stone)
    for ox in (-5, 0, 5):
        c.fill_rect(x + ox - 1, base - 6, x + ox + 1, base, bronze)
        c.set(x + ox, base - 7, bronze)
    c.line(x - 7, base, x + 7, base, shade(stone, 0.55))


def draw_san_roque(c, x, base):
    """San Roque Cathedral: pale contemporary cathedral with steep spire."""
    cathedral(c, x, base, rgb(210, 200, 176), spires=1, height=15)


def draw_sports_complex(c, x, base):
    """Caloocan Sports Complex: low municipal stadium bowl."""
    stadium(c, x, base, rgb(170, 172, 156), fins=False)


def draw_city_hall(c, x, base):
    """Caloocan City Hall: horizontal civic block with flagpole."""
    government_hall(c, x, base, rgb(188, 178, 150), width=28)


def draw_central_mosque(c, x, base):
    """Caloocan Central Mosque: cream domed mosque with paired minarets."""
    mosque(c, x, base, rgb(208, 194, 156), minarets=2)


BESPOKE = {
    CITY_ID: [
        ("bonifacio-monument", draw_bonifacio, 20),
        ("san-roque-cathedral", draw_san_roque, 56),
        ("caloocan-sports-complex", draw_sports_complex, 94),
        ("caloocan-city-hall", draw_city_hall, 128),
        ("caloocan-central-mosque", draw_central_mosque, 162),
    ]
}
