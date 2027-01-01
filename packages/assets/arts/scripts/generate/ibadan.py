"""Bespoke landmark portraits for Ibadan — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "ibadan"


def draw_cocoa_house(c, x, base):
    """Cocoa House: West Africa's first skyscraper — the 26-storey
    concrete slab with its grid of brown-tinted windows, water-tank
    crown."""
    concrete = rgb(188, 168, 140)
    dark = rgb(148, 130, 106)
    brown = rgb(110, 84, 60)
    # the slab — tall narrow grid
    c.fill_rect(x - 4, base - 22, x + 4, base, concrete)
    c.line(x - 4, base - 22, x - 4, base, dark)
    c.line(x + 4, base - 22, x + 4, base, dark)
    # brown window grid
    for wy in range(base - 2, base - 20, -2):
        for wx in range(x - 3, x + 4, 2):
            c.set(wx, wy, brown)
    # crown — the water tank + penthouse
    c.fill_rect(x - 3, base - 24, x + 3, base - 22, concrete)
    c.fill_rect(x - 1, base - 26, x + 1, base - 24, dark)


def draw_mapo_hall(c, x, base):
    """Mapo Hall: the colonial courthouse on the hill — white neoclassical
    temple with columned portico, broad gable."""
    white = rgb(238, 236, 228)
    dark = rgb(192, 190, 182)
    slate = rgb(100, 104, 112)
    width = 20
    x0 = x - width // 2
    # columned portico across the front
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    for cx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(cx, base - 6, cx + 1, base - 1, rgb(76, 66, 54))
    # entablature + broad gable
    c.fill_rect(x0 - 1, base - 10, x0 + width + 1, base - 8, white)
    c.fill_poly([(x0 - 1, base - 10), (x, base - 14), (x0 + width + 1, base - 10)], slate)
    c.line(x0 - 1, base - 10, x, base - 14, dark)
    c.line(x, base - 14, x0 + width + 1, base - 10, dark)


def draw_tower_of_hope(c, x, base):
    """Tower of Hope: the modernist concrete campanile — tapering shaft
    with the open viewing crown."""
    concrete = rgb(200, 198, 192)
    dark = rgb(160, 158, 152)
    # tapering shaft
    c.fill_poly([(x - 2, base), (x - 1, base - 16), (x + 1, base - 16), (x + 2, base)], concrete)
    c.line(x - 2, base, x - 1, base - 16, dark)
    c.line(x + 2, base, x + 1, base - 16, dark)
    # open viewing crown — the wider lantern
    c.fill_rect(x - 2, base - 19, x + 2, base - 16, concrete)
    c.fill_rect(x - 1, base - 18, x + 1, base - 17, INK)
    c.line(x, base - 19, x, base - 21, dark)


def draw_bower_tower(c, x, base):
    """Bower's Memorial Tower: the colonial watch-tower on Oke Are —
    crenellated stone cylinder, small windows up the shaft."""
    stone = rgb(208, 196, 172)
    dark = rgb(166, 154, 132)
    # stone cylinder — slightly tapered
    c.fill_poly([(x - 3, base), (x - 2, base - 14), (x + 2, base - 14), (x + 3, base)], stone)
    c.line(x - 3, base, x - 2, base - 14, dark)
    c.line(x + 3, base, x + 2, base - 14, dark)
    # crenellated crown — wider parapet
    c.fill_rect(x - 3, base - 16, x + 3, base - 14, stone)
    for cx in range(x - 3, x + 4, 2):
        c.set(cx, base - 17, stone)
    # small windows
    c.set(x, base - 6, INK)
    c.set(x, base - 10, INK)


def draw_ibadan_museum(c, x, base):
    """Ibadan National Museum: the modest modernist gallery — flat-roofed
    block, deep veranda, louvered walls."""
    cream = rgb(214, 204, 186)
    dark = rgb(172, 162, 146)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    # deep veranda — posts under the overhang
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    # louvered upper wall
    for ly in range(base - 4, base - 6, -1):
        c.line(x0 + 1, ly, x0 + width - 1, ly, dark)
    # flat overhanging roof
    c.fill_rect(x0 - 2, base - 7, x0 + width + 2, base - 6, cream)
    c.line(x0 - 2, base - 7, x0 + width + 2, base - 7, dark)


LANDMARKS = [
    ("cocoa-house", draw_cocoa_house, 20),
    ("mapo-hall", draw_mapo_hall, 56),
    ("tower-of-hope-ibadan", draw_tower_of_hope, 94),
    ("bower-memorial-tower", draw_bower_tower, 130),
    ("ibadan-national-museum", draw_ibadan_museum, 162),
]
