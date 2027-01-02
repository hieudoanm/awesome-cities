"""Bespoke landmark portraits for guiyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    INK,
    GOLD,
    GREY_TILE,
    RED_WALL,
    TEMPLE_GREEN,
    cable_bridge,
    church,
    hip_roof,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_jiaxiu_tower(c, x, base):
    """Jiaxiu Tower: guiyang's riverside pavilion — the triple-eaved tower on its
    stone base astride the nanming river."""
    stone = rgb(200, 192, 176)
    water = rgb(72, 116, 150)
    c.fill_rect(x - 8, base - 1, x + 8, base, water)
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, stone)
    y = base - 2
    for w in (7, 5, 3):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, RED_WALL)
        hip_roof(c, x - w // 2 - 1, x + w // 2 + 1, y - 2, 2, GREY_TILE, ridge=False)
        y -= 4
    c.set(x, y - 1, GOLD)


def draw_qianling_temple(c, x, base):
    """Hongfu Temple on Qianling Mountain: the gate hall under great curved
    eaves at the head of the stone pilgrim steps climbing the forested hill."""
    wall = rgb(200, 150, 90)
    dark = rgb(156, 110, 62)
    roof = rgb(88, 90, 96)
    stone = rgb(150, 152, 150)
    # climbing stone steps — diagonal bands up the hill
    c.fill_poly([(x - 8, base), (x - 4, base - 2), (x, base), (x - 4, base)], stone)
    c.line(x - 8, base, x - 4, base - 2, dark)
    # the gate hall — ochre walls, great curved roof
    c.fill_rect(x - 3, base - 5, x + 3, base - 2, wall)
    c.fill_rect(x - 1, base - 4, x + 1, base - 2, INK)
    c.fill_poly([(x - 5, base - 5), (x - 3, base - 8), (x + 3, base - 8), (x + 5, base - 5)], roof)
    c.line(x - 5, base - 5, x - 3, base - 8, INK)
    c.line(x + 3, base - 8, x + 5, base - 5, INK)
    # upturned eave corners
    c.set(x - 5, base - 6, INK)
    c.set(x + 5, base - 6, INK)
    # forest tufts flanking
    c.fill_circle(x - 7, base - 3, 1, rgb(80, 120, 80))
    c.fill_circle(x + 7, base - 3, 1, rgb(80, 120, 80))


def draw_guiyang_cathedral(c, x, base):
    """Guiyang Cathedral: the chinese-western hybrid — basilica nave crowned by
    a blue chinese-style pagoda roof tower, upturned eaves over the front."""
    cream = rgb(238, 230, 212)
    dark = rgb(190, 182, 164)
    blue = rgb(90, 130, 170)
    # the nave — western basilica mass
    c.fill_rect(x - 5, base - 4, x + 5, base, cream)
    c.line(x - 5, base - 4, x + 5, base - 4, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # the hybrid tower — pagoda-roofed bell tower over the front
    c.fill_rect(x - 2, base - 8, x + 2, base - 4, cream)
    c.line(x - 2, base - 8, x + 2, base - 8, dark)
    # blue chinese roof — upturned eaves over the tower
    c.fill_poly([(x - 4, base - 8), (x - 2, base - 11), (x + 2, base - 11), (x + 4, base - 8)], blue)
    c.line(x - 4, base - 8, x - 2, base - 11, rgb(64, 96, 130))
    c.line(x + 2, base - 11, x + 4, base - 8, rgb(64, 96, 130))
    # eave corners flick up
    c.set(x - 4, base - 9, rgb(64, 96, 130))
    c.set(x + 4, base - 9, rgb(64, 96, 130))
    # small cross atop the chinese roof
    c.line(x, base - 11, x, base - 13, GOLD)
    c.line(x - 1, base - 12, x + 1, base - 12, GOLD)


def draw_guiyang_olympic_stadium(c, x, base):
    """Guiyang Olympic Stadium: the mountain-city arena — asymmetric sweeping
    silver canopy rising over the west stand, open low east side."""
    silver = rgb(214, 218, 222)
    dark = rgb(168, 172, 178)
    width = 24
    x0 = x - width // 2
    # low open ring
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, rgb(130, 136, 142))
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    # asymmetric sweeping canopy — high over the west, diving to the east
    c.fill_poly([(x0 + 2, base - 5), (x0 + 5, base - 11), (x0 + width - 4, base - 6), (x0 + width - 2, base - 4)], silver)
    c.line(x0 + 5, base - 11, x0 + width - 4, base - 6, dark)
    c.line(x0 + 2, base - 5, x0 + 5, base - 11, dark)
    # exposed rib supports under the canopy
    for px in range(x0 + 4, x0 + width - 4, 4):
        c.line(px, base - 4, px + 1, base - 7, dark)


def draw_nanming_river_bridge(c, x, base):
    """Nanming River Bridge: the stone arch span beside jiaxiu tower — three
    low arches over the emerald river, small viewing pavilion mid-span."""
    stone = rgb(204, 198, 188)
    dark = rgb(160, 154, 146)
    water = rgb(80, 140, 150)
    roof = rgb(88, 90, 96)
    width = 22
    x0 = x - width // 2
    # emerald river
    c.fill_rect(x0, base - 1, x0 + width, base, water)
    # deck line
    c.fill_rect(x0, base - 4, x0 + width, base - 3, stone)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    # three low arches — scallops below the deck
    for ax in (x0 + 3, x, x0 + width - 3):
        c.fill_circle(ax, base - 2, 2, water)
        c.fill_ellipse(ax, base - 3, 2, 1, water)
    # small viewing pavilion mid-span — tiny hip roof on posts
    c.line(x - 2, base - 4, x - 2, base - 6, dark)
    c.line(x + 2, base - 4, x + 2, base - 6, dark)
    c.fill_poly([(x - 3, base - 6), (x, base - 8), (x + 3, base - 6)], roof)
    c.line(x - 3, base - 6, x, base - 8, INK)



BESPOKE = {
    "guiyang": [
        ("jiaxiu-tower", draw_jiaxiu_tower, 20),
        ("qianling-temple", draw_qianling_temple, 56),
        ("guiyang-cathedral", draw_guiyang_cathedral, 94),
        ("guiyang-olympic-stadium", draw_guiyang_olympic_stadium, 130),
        ("nanming-river-bridge", draw_nanming_river_bridge, 162),
    ]
}
