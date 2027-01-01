"""Shared Southeast Asian sacral, civic, and tropical drawing vocabulary."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import mosque, stadium


def tiered_roof(c, x, y, half, color, dark=None):
    """One flared tropical temple roof tier."""
    dark = dark or shade(color, 0.55)
    c.fill_poly([(x - half - 2, y), (x - half, y - 2), (x + half, y - 2),
                 (x + half + 2, y)], color)
    c.set(x - half - 2, y - 1, color)
    c.set(x + half + 2, y - 1, color)
    c.line(x - half, y - 2, x + half, y - 2, dark)


def tiered_temple(c, x, base, wall, roof, tiers=3):
    """Southeast Asian temple/pagoda with stacked flared roof tiers."""
    dark = shade(wall, 0.56)
    c.fill_rect(x - 8, base - 8, x + 8, base, wall)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    yy = base - 8
    for i in range(tiers):
        tiered_roof(c, x, yy, max(3, 9 - i * 2), roof)
        yy -= 4
    c.line(x, yy + 1, x, yy - 3, GOLD)
    c.line(x - 8, base, x + 8, base, dark)


def golden_stupa(c, x, base, color=GOLD, height=24, width=9):
    """Bell-shaped gilded stupa with tapering spire."""
    dark = shade(color, 0.62)
    c.fill_rect(x - width, base - 2, x + width, base, color)
    c.fill_ellipse(x, base - 5, width - 1, 4, color)
    # narrowing bell body
    c.fill_poly([(x - width + 1, base - 5), (x - 4, base - height + 7),
                 (x + 4, base - height + 7), (x + width - 1, base - 5)], color)
    # concentric spire rings and needle
    for i in range(4):
        yy = base - height + 5 - i * 2
        hw = max(1, 4 - i)
        c.line(x - hw, yy, x + hw, yy, color)
    c.line(x, base - height - 2, x, base - height - 5, color)
    c.line(x + width - 2, base - 8, x + width - 1, base - 3, dark)


def colonial_block(c, x, base, plaster, width=26, height=9, tower=False):
    """Colonial civic/museum block with repeated dark windows and central pediment."""
    dark = shade(plaster, 0.58)
    half = width // 2
    c.fill_rect(x - half, base - height, x + half, base, plaster)
    for wx in range(x - half + 3, x + half - 1, 4):
        c.fill_rect(wx, base - height + 3, wx + 1, base - 2, INK)
    c.fill_rect(x - 3, base - height - 3, x + 3, base, plaster)
    c.fill_poly([(x - 4, base - height - 3), (x, base - height - 6),
                 (x + 4, base - height - 3)], plaster)
    if tower:
        c.fill_rect(x - 1, base - height - 10, x + 1, base - height - 3, plaster)
        c.fill_poly([(x - 2, base - height - 10), (x, base - height - 13),
                     (x + 2, base - height - 10)], dark)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.line(x - half, base, x + half, base, dark)


def chinese_temple(c, x, base, wall=rgb(172, 72, 54), roof=rgb(70, 118, 92)):
    """Chinese temple with red walls, curved green roof and gate opening."""
    dark = shade(wall, 0.52)
    c.fill_rect(x - 8, base - 8, x + 8, base, wall)
    tiered_roof(c, x, base - 8, 9, roof)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    for wx in (x - 5, x + 5):
        c.fill_rect(wx - 1, base - 6, wx + 1, base - 3, INK)
    c.line(x - 8, base, x + 8, base, dark)


def government_hall(c, x, base, concrete=rgb(184, 178, 158), width=27):
    """Plain tropical city-hall block with flagpole and rhythmic fins."""
    dark = shade(concrete, 0.56)
    half = width // 2
    c.fill_rect(x - half, base - 8, x + half, base, concrete)
    for fx in range(x - half + 2, x + half, 4):
        c.line(fx, base - 8, fx, base, dark)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    c.line(x + half - 2, base - 8, x + half - 2, base - 18, INK)
    c.fill_rect(x + half - 2, base - 18, x + half + 2, base - 16, rgb(190, 48, 48))
    c.line(x - half, base, x + half, base, dark)


def stilt_houses(c, x, base, timber=rgb(126, 82, 52)):
    """Cluster of timber stilt houses over water."""
    dark = shade(timber, 0.52)
    water = rgb(48, 118, 158)
    for ox, h in ((-8, 8), (0, 10), (8, 7)):
        hx = x + ox
        c.fill_rect(hx - 4, base - h, hx + 4, base - 4, timber)
        c.fill_poly([(hx - 5, base - h), (hx, base - h - 4), (hx + 5, base - h)], dark)
        for sx in (hx - 3, hx + 3):
            c.line(sx, base - 4, sx, base, dark)
    c.line(x - 14, base, x + 14, base, water)


def lighthouse(c, x, base, white=rgb(220, 216, 198), band=rgb(170, 54, 48), height=23):
    """Small harbor lighthouse with banded tapered shaft."""
    dark = shade(white, 0.56)
    c.fill_poly([(x - 4, base), (x - 2, base - height), (x + 2, base - height),
                 (x + 4, base)], white)
    for yy in range(base - height + 5, base, 7):
        c.line(x - 3, yy, x + 3, yy, band)
    c.fill_rect(x - 2, base - height - 4, x + 2, base - height, INK)
    c.line(x, base - height - 5, x, base - height - 7, GOLD)
    c.line(x - 4, base, x + 4, base, dark)
