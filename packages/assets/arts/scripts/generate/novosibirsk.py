"""Bespoke landmark portraits for Novosibirsk — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import bridge, cathedral, orthodox

CITY_ID = "novosibirsk"


def draw_opera(c, x, base):
    """Novosibirsk Opera and Ballet Theatre: enormous silver dome ringed by a
    columned circular colonnade."""
    stone = rgb(190, 188, 174)
    domec = rgb(154, 164, 164)
    dark = shade(stone, 0.56)
    c.fill_rect(x - 12, base - 8, x + 12, base, stone)
    for wx in range(x - 10, x + 11, 3):
        c.line(wx, base - 8, wx, base, dark)
    c.fill_rect(x - 5, base - 13, x + 5, base - 8, stone)
    paint_dome(c, x, base - 13, 8, domec, shade(domec, 0.58))
    c.line(x - 12, base, x + 12, base, dark)


def draw_nevsky(c, x, base):
    """Alexander Nevsky Cathedral: compact red-brick Orthodox church with golden
    onion domes."""
    orthodox(c, x, base, rgb(154, 74, 54), GOLD, domes=3)


def draw_metro_bridge(c, x, base):
    """Novosibirsk Metro Bridge: long low concrete box span crossing the Ob on
    repeated piers."""
    concrete = rgb(168, 168, 158)
    dark = shade(concrete, 0.55)
    c.fill_rect(x - 14, base - 7, x + 14, base - 4, concrete)
    for px in range(x - 11, x + 12, 6):
        c.fill_rect(px, base - 4, px + 2, base, concrete)
    c.line(x - 14, base - 7, x + 14, base - 7, dark)
    c.line(x - 14, base, x + 14, base, rgb(48, 112, 156))


def draw_st_nicholas(c, x, base):
    """St Nicholas Chapel: tiny red-brick chapel marking the geographic center
    of Russia."""
    brick = rgb(152, 72, 54)
    cathedral(c, x, base, brick, spires=0, dome=GOLD, height=11)


def draw_bugrinsky(c, x, base):
    """Bugrinsky Bridge: huge red steel arch leaping over the roadway."""
    red = rgb(168, 54, 48)
    concrete = rgb(168, 168, 158)
    dark = shade(red, 0.52)
    c.line(x - 14, base - 4, x + 14, base - 4, concrete)
    # parabolic arch approximation
    pts = []
    for i in range(13):
        t = i / 12
        px = x - 12 + round(24 * t)
        py = base - 5 - round(15 * (1 - (2 * t - 1) ** 2))
        pts.append((px, py))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        c.line(x0, y0, x1, y1, red)
        c.line(x0, y0 + 1, x1, y1 + 1, dark)
    for px in range(x - 10, x + 11, 5):
        c.line(px, base - 4, px, base - 10, red)
    c.line(x - 14, base, x + 14, base, shade(concrete, 0.55))


BESPOKE = {
    CITY_ID: [
        ("novosibirsk-opera-and-ballet-theatre", draw_opera, 20),
        ("alexander-nevsky-cathedral-novosibirsk", draw_nevsky, 56),
        ("novosibirsk-metro-bridge", draw_metro_bridge, 94),
        ("st-nicholas-chapel-novosibirsk", draw_st_nicholas, 128),
        ("bugrinsky-bridge", draw_bugrinsky, 162),
    ]
}
