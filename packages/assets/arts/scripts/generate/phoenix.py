"""Bespoke landmark portraits for Phoenix — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade

CITY_ID = "phoenix"


def draw_arizona_capitol(c, x, base):
    """Arizona State Capitol: low territorial neoclassical stone building with
    broad wings, columned center and copper dome topped by Winged Victory."""
    stone = rgb(204, 184, 148)
    dark = shade(stone, 0.64)
    copper = rgb(104, 132, 112)
    c.fill_rect(x - 14, base - 7, x + 14, base, stone)
    for wx in range(x - 11, x + 12, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)
    c.fill_rect(x - 5, base - 10, x + 5, base, stone)
    c.fill_poly([(x - 6, base - 10), (x, base - 14), (x + 6, base - 10)], stone)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - 9, wx, base, dark)
    c.fill_rect(x - 3, base - 15, x + 3, base - 10, stone)
    paint_dome(c, x, base - 15, 5, copper, shade(copper, 0.58))
    c.line(x, base - 21, x, base - 24, GOLD)
    c.set(x - 1, base - 25, GOLD)
    c.set(x + 1, base - 25, GOLD)


def draw_phoenix_art_museum(c, x, base):
    """Phoenix Art Museum: desert modernism — long horizontal concrete planes,
    deep shade beneath a cantilevered roof and sparse glass slots."""
    concrete = rgb(184, 166, 138)
    dark = shade(concrete, 0.58)
    c.fill_rect(x - 14, base - 8, x + 14, base, concrete)
    c.line(x - 15, base - 8, x + 15, base - 8, dark)
    c.line(x - 13, base - 5, x + 13, base - 5, INK)
    c.fill_rect(x - 4, base - 4, x + 2, base, INK)
    # deep overhanging roof slab and clerestory strip
    c.fill_rect(x - 15, base - 10, x + 15, base - 8, shade(concrete, 1.08))
    c.line(x - 10, base - 9, x + 10, base - 9, rgb(80, 122, 142))
    c.line(x - 14, base, x + 14, base, dark)


def draw_chase_tower(c, x, base):
    """Chase Tower Phoenix: a very tall dark glass rectangle with tightly
    spaced vertical light ribs and a simple flat crown."""
    glass = rgb(54, 86, 104)
    light = rgb(142, 172, 184)
    dark = shade(glass, 0.55)
    c.fill_rect(x - 6, base - 43, x + 6, base, glass)
    for wx in range(x - 5, x + 6, 2):
        c.line(wx, base - 42, wx, base, light)
    c.line(x - 6, base - 43, x + 6, base - 43, light)
    c.fill_rect(x - 8, base - 4, x + 8, base, dark)


def draw_phoenix_cathedral(c, x, base):
    """Phoenix cathedral: modern southwestern church mass — warm plastered
    walls, broad triangular sanctuary roof and a simple cross-topped tower."""
    plaster = rgb(204, 156, 104)
    dark = shade(plaster, 0.58)
    c.fill_rect(x - 11, base - 8, x + 11, base, plaster)
    c.fill_poly([(x - 11, base - 8), (x - 2, base - 15), (x + 11, base - 8)], plaster)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    # separate slim campanile-like tower
    c.fill_rect(x + 8, base - 18, x + 11, base, plaster)
    c.line(x + 11, base - 18, x + 11, base, dark)
    c.line(x + 9, base - 18, x + 9, base - 23, GOLD)
    c.line(x + 8, base - 21, x + 10, base - 21, GOLD)
    c.line(x - 11, base, x + 11, base, dark)


def draw_state_farm_stadium(c, x, base):
    """State Farm Stadium: the metallic desert spaceship — low faceted silver
    shell, sloping panel seams and a wide dark recessed base."""
    metal = rgb(178, 184, 182)
    dark = shade(metal, 0.56)
    light = rgb(220, 224, 218)
    c.fill_rect(x - 14, base - 5, x + 14, base, dark)
    # faceted shell roof rises gently to a flattened crown
    c.fill_poly([(x - 14, base - 5), (x - 10, base - 11), (x - 4, base - 14),
                 (x + 5, base - 14), (x + 11, base - 10), (x + 14, base - 5)], metal)
    c.line(x - 10, base - 11, x - 3, base - 5, dark)
    c.line(x, base - 14, x + 4, base - 5, dark)
    c.line(x + 7, base - 12, x + 11, base - 5, light)
    c.fill_rect(x - 3, base - 4, x + 3, base, INK)


BESPOKE = {
    CITY_ID: [
        ("arizona-state-capitol", draw_arizona_capitol, 20),
        ("phoenix-art-museum", draw_phoenix_art_museum, 56),
        ("chase-tower-phoenix", draw_chase_tower, 94),
        ("phoenix-cathedral", draw_phoenix_cathedral, 128),
        ("state-farm-stadium", draw_state_farm_stadium, 162),
    ]
}
