"""Bespoke landmark portraits for Houston — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade


CITY_ID = "houston"


def draw_jpmorgan_chase_tower(c, x, base):
    """JPMorgan Chase Tower: Houston's tallest slab — pale glass, strong
    vertical fins, broad base and a crisp flat roofline."""
    glass = rgb(96, 142, 164)
    light = rgb(154, 192, 204)
    dark = shade(glass, 0.58)
    c.fill_rect(x - 7, base - 44, x + 7, base, glass)
    c.line(x - 7, base - 44, x + 7, base - 44, light)
    for wx in range(x - 5, x + 6, 2):
        c.line(wx, base - 42, wx, base - 1, dark)
    for yy in range(base - 8, base - 42, -7):
        c.line(x - 6, yy, x + 6, yy, light)
    c.fill_rect(x - 10, base - 5, x + 10, base, dark)


def draw_mfah(c, x, base):
    """Museum of Fine Arts Houston: original neoclassical limestone pavilion —
    columned central portico, triangular pediment and quiet symmetrical wings."""
    stone = rgb(216, 202, 170)
    dark = shade(stone, 0.66)
    c.fill_rect(x - 14, base - 8, x + 14, base, stone)
    c.line(x - 14, base - 8, x + 14, base - 8, dark)
    c.fill_rect(x - 6, base - 11, x + 6, base, stone)
    c.fill_poly([(x - 7, base - 11), (x, base - 16), (x + 7, base - 11)], stone)
    c.fill_rect(x - 4, base - 9, x + 4, base, INK)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - 9, wx, base, stone)
    for wx in (x - 11, x + 10):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)


def draw_williams_tower(c, x, base):
    """Williams Tower: bronze-glass vertical shaft with dense ribs, setback
    art-deco crown and rooftop beacon."""
    bronze = rgb(112, 88, 72)
    dark = shade(bronze, 0.56)
    light = rgb(176, 138, 98)
    c.fill_rect(x - 5, base - 39, x + 5, base, bronze)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - 38, wx, base, light)
    # stepped crown
    c.fill_rect(x - 4, base - 43, x + 4, base - 39, bronze)
    c.fill_rect(x - 2, base - 46, x + 2, base - 43, bronze)
    c.line(x, base - 46, x, base - 50, dark)
    c.set(x, base - 51, GOLD)
    c.line(x + 5, base - 39, x + 5, base, dark)


def draw_astrodome(c, x, base):
    """Astrodome: the first domed stadium — a perfectly low circular shell,
    repetitive perimeter wall and shallow central roof crown."""
    concrete = rgb(184, 178, 164)
    dark = shade(concrete, 0.62)
    roof = rgb(218, 214, 198)
    # circular perimeter wall
    c.fill_rect(x - 14, base - 7, x + 14, base, concrete)
    c.line(x - 14, base - 7, x + 14, base - 7, dark)
    # very shallow dome, wide and low rather than hemispherical
    for dy in range(1, 6):
        span = int((15 * 15 - dy * dy * 8) ** 0.5)
        c.line(x - span, base - 7 - dy, x + span, base - 7 - dy, roof)
    c.line(x - 13, base - 12, x + 13, base - 12, dark)
    for fx in range(x - 12, x + 13, 4):
        c.line(fx, base - 6, fx, base - 1, dark)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)


def draw_city_hall(c, x, base):
    """Houston City Hall: Depression-era limestone art-deco civic block —
    long symmetrical wings, vertical central mass and shallow setback crown."""
    stone = rgb(204, 190, 158)
    dark = shade(stone, 0.64)
    c.fill_rect(x - 13, base - 9, x + 13, base, stone)
    c.line(x - 13, base - 9, x + 13, base - 9, dark)
    # strong central vertical bay and setback top
    c.fill_rect(x - 4, base - 15, x + 4, base, stone)
    c.fill_rect(x - 2, base - 19, x + 2, base - 15, stone)
    c.line(x, base - 19, x, base - 22, dark)
    for wx in range(x - 10, x + 11, 5):
        c.fill_rect(wx, base - 6, wx + 1, base - 3, INK)
    for wx in (x - 2, x, x + 2):
        c.line(wx, base - 14, wx, base - 2, dark)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)


BESPOKE = {
    CITY_ID: [
        ("jpmorgan-chase-tower", draw_jpmorgan_chase_tower, 20),
        ("houston-museum-of-fine-arts", draw_mfah, 56),
        ("williams-tower", draw_williams_tower, 94),
        ("astrodome-stadium", draw_astrodome, 128),
        ("houston-city-hall", draw_city_hall, 162),
    ]
}
