"""Bespoke landmark portraits for Liupanshui."""

from generate.landmark_kit import INK, rgb, shade
from generate.east_asia_kit import cable_bridge, modern_museum, upturned_roof, wind_turbine

CITY_ID = "liupanshui"


def draw_duge_bridge(c, x, base):
    """Duge Bridge: immense cable-stayed deck slung across the Beipanjiang gorge."""
    cable_bridge(c, x, base, width=33, deck=rgb(108, 121, 132), pylon=rgb(182, 180, 164), towers=2)
    c.fill_poly([(x - 16, base), (x - 8, base - 5), (x, base), (x + 8, base - 5), (x + 16, base)], rgb(78, 93, 72))


def draw_guizhou_third_front_construction_museum(c, x, base):
    """Third Front Construction Museum: rust-red industrial museum block with sawtooth bays."""
    body = rgb(160, 78, 54)
    dark = shade(body, 0.55)
    c.fill_rect(x - 13, base - 8, x + 13, base, body)
    for ox in (-9, -3, 3, 9):
        c.fill_poly([(x + ox - 3, base - 8), (x + ox, base - 12), (x + ox + 3, base - 8)], dark)
    for wx in range(x - 9, x + 10, 6):
        c.fill_rect(wx, base - 6, wx + 2, base - 3, INK)
    c.line(x - 13, base, x + 13, base, dark)


def draw_minghu_rainbow_bridge(c, x, base):
    """Minghu Rainbow Bridge: bright tied arch reflected in the wetland lake."""
    cable_bridge(c, x, base, width=31, deck=rgb(122, 130, 134), pylon=rgb(204, 52, 43), arch=True)
    c.line(x - 13, base - 1, x + 13, base - 1, rgb(42, 108, 150))


def draw_wumeng_grassland(c, x, base):
    """Wumeng Grassland: rolling high plateau ridges dotted with white wind turbines."""
    green = rgb(76, 137, 78)
    c.fill_poly([(x - 15, base), (x - 8, base - 5), (x, base - 3), (x + 7, base - 8), (x + 15, base)], green)
    wind_turbine(c, x - 7, base - 4, height=14)
    wind_turbine(c, x + 7, base - 7, height=17)
    c.line(x - 15, base, x + 15, base, shade(green, 0.55))


def draw_yushe_national_forest_park(c, x, base):
    """Yushe National Forest Park: timber gate beneath a dark wall of conifers."""
    timber = rgb(112, 78, 48)
    for tx in (x - 10, x + 10):
        c.fill_poly([(tx - 4, base - 11), (tx, base - 19), (tx + 4, base - 11), (tx + 2, base), (tx - 2, base)], rgb(42, 93, 57))
    c.fill_rect(x - 6, base - 8, x + 6, base, timber)
    c.fill_poly([(x - 8, base - 8), (x, base - 14), (x + 8, base - 8)], shade(timber, 0.62))
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)


BESPOKE = {
    CITY_ID: [
        ("duge-bridge", draw_duge_bridge, 20),
        ("guizhou-third-front-construction-museum", draw_guizhou_third_front_construction_museum, 56),
        ("minghu-rainbow-bridge", draw_minghu_rainbow_bridge, 94),
        ("wumeng-grassland", draw_wumeng_grassland, 128),
        ("yushe-national-forest-park", draw_yushe_national_forest_park, 162),
    ]
}
