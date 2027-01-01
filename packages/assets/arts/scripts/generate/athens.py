"""Bespoke landmark portraits for Athens — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import GOLD, INK, rgb


CITY_ID = "athens"


def draw_acropolis_of_athens(c, x, base):
    """Acropolis of Athens: the flat-topped sacred rock — steep ochre cliffs
    crowned by the Parthenon's columned rectangle and shallow pediment."""
    marble = rgb(226, 210, 174)
    dark = rgb(170, 150, 112)
    rock = rgb(150, 112, 76)
    rock_dark = rgb(100, 74, 52)
    # stepped limestone citadel rock
    c.fill_poly(
        [(x - 18, base), (x - 14, base - 7), (x - 8, base - 11), (x + 11, base - 11), (x + 17, base)],
        rock,
    )
    c.line(x - 14, base - 7, x - 8, base - 11, rock_dark)
    c.line(x - 8, base - 11, x + 11, base - 11, rock_dark)
    for rx in range(x - 13, x + 14, 6):
        c.line(rx, base - 2, rx + 3, base - 6, rock_dark)
    # parthenon stylobate on the flat crown
    c.fill_rect(x - 14, base - 13, x + 14, base - 11, marble)
    c.line(x - 14, base - 13, x + 14, base - 13, dark)
    # colonnade: many close verticals with shadow gaps
    for cx in range(x - 12, x + 13, 3):
        c.fill_rect(cx, base - 19, cx, base - 13, marble)
        c.line(cx + 1, base - 19, cx + 1, base - 13, dark)
    # entablature and shallow pediment
    c.fill_rect(x - 14, base - 21, x + 14, base - 19, marble)
    c.line(x - 14, base - 21, x + 14, base - 21, dark)
    c.fill_poly([(x - 12, base - 21), (x, base - 26), (x + 12, base - 21)], marble)
    c.line(x - 12, base - 21, x, base - 26, dark)
    c.line(x, base - 26, x + 12, base - 21, dark)


def draw_panathenaic_stadium(c, x, base):
    """Panathenaic Stadium: the white marble horseshoe — nested U-shaped tiers
    sweeping around a narrow track, all in bright stone with tight curved
    seating rows."""
    marble = rgb(232, 226, 210)
    dark = rgb(184, 176, 158)
    track = rgb(154, 102, 70)
    shadow = rgb(116, 108, 96)
    # outer marble bowl as stacked ellipses
    c.fill_ellipse(x, base - 6, 17, 7, marble)
    c.fill_ellipse(x, base - 6, 14, 5, dark)
    c.fill_ellipse(x, base - 6, 12, 4, marble)
    # central track strip and field opening
    c.fill_ellipse(x, base - 6, 9, 3, track)
    c.fill_rect(x - 10, base - 4, x + 10, base - 1, track)
    # seating row arcs carved as alternating pale/shade lines
    for rx, ry in ((16, 6), (13, 4), (10, 3)):
        for i in range(-rx, rx + 1):
            yy = base - 6 + int((i * i / (rx * rx)) * ry)
            c.set(x + i, yy, marble if (i + rx) % 2 else shadow)
    # tunnel mouth at the open end of the horseshoe
    c.fill_rect(x + 13, base - 5, x + 16, base - 2, INK)
    c.fill_circle(x + 14, base - 5, 2, INK)
    # marble rim highlights
    c.line(x - 15, base - 8, x + 15, base - 8, rgb(248, 244, 230))
    c.line(x - 12, base - 10, x + 12, base - 10, dark)


def draw_temple_of_olympian_zeus(c, x, base):
    """Temple of Olympian Zeus: colossal Corinthian columns standing almost
    alone — uneven survivors, two carrying a fragment of architrave, with a
    fallen drum lying at their feet."""
    marble = rgb(220, 204, 170)
    dark = rgb(164, 146, 112)
    # ground platform and a fallen column drum in the foreground
    c.fill_rect(x - 15, base - 1, x + 15, base, dark)
    c.fill_rect(x - 12, base - 3, x - 5, base - 1, marble)
    c.line(x - 11, base - 3, x - 11, base - 1, dark)
    c.line(x - 8, base - 3, x - 8, base - 1, dark)
    # six enormous columns; broken heights make the ruin read immediately
    columns = [
        (x - 10, 24),
        (x - 5, 28),
        (x, 28),
        (x + 5, 28),
        (x + 10, 18),
        (x + 14, 13),
    ]
    for cx, height in columns:
        top = base - height
        c.fill_rect(cx - 1, top + 2, cx + 1, base - 2, marble)
        c.line(cx - 1, top + 2, cx - 1, base - 2, dark)
        c.line(cx + 1, top + 2, cx + 1, base - 2, dark)
        # fluting
        c.line(cx, top + 4, cx, base - 4, dark)
        # base and Corinthian capital flare
        c.fill_rect(cx - 2, base - 3, cx + 2, base - 2, marble)
        c.fill_rect(cx - 2, top, cx + 2, top + 2, marble)
        c.set(cx - 2, top - 1, marble)
        c.set(cx + 2, top - 1, marble)
    # surviving architrave fragment carried by the central trio
    c.fill_rect(x - 6, base - 31, x + 6, base - 28, marble)
    c.line(x - 6, base - 31, x + 6, base - 31, dark)
    c.line(x - 6, base - 28, x + 6, base - 28, dark)
    # cracked end of the fragment
    c.set(x + 5, base - 30, INK)
    c.set(x + 4, base - 29, INK)


def draw_acropolis_museum(c, x, base):
    """Acropolis Museum: the modern glass-and-concrete museum — a broad
    overhanging rectangular upper level lifted on slanted pilotis, glass
    banding above and the archaeological excavation glowing below."""
    concrete = rgb(174, 178, 174)
    dark = rgb(112, 118, 118)
    glass = rgb(94, 150, 176)
    glass_light = rgb(158, 206, 220)
    amber = rgb(188, 128, 64)
    # excavation layer under the building
    c.fill_rect(x - 14, base - 3, x + 14, base, amber)
    for wx in range(x - 12, x + 13, 5):
        c.line(wx, base - 2, wx + 2, base, rgb(120, 82, 48))
    # slanted pilotis holding the museum clear of the ruins
    for px in range(x - 11, x + 12, 6):
        c.line(px, base - 3, px + 2, base - 10, dark)
    # broad floating lower slab and glass middle band
    c.fill_rect(x - 16, base - 12, x + 16, base - 10, concrete)
    c.line(x - 16, base - 12, x + 16, base - 12, dark)
    c.fill_rect(x - 15, base - 16, x + 15, base - 12, glass)
    for wx in range(x - 13, x + 14, 4):
        c.line(wx, base - 16, wx, base - 12, glass_light)
    c.line(x - 15, base - 14, x + 15, base - 14, rgb(54, 94, 118))
    # overhanging top gallery slab with a slightly sloped roofline
    c.fill_poly(
        [(x - 17, base - 21), (x + 13, base - 21), (x + 17, base - 18), (x - 15, base - 16)],
        concrete,
    )
    c.line(x - 17, base - 21, x + 13, base - 21, dark)
    c.line(x + 13, base - 21, x + 17, base - 18, dark)
    # top glazing strip
    c.fill_rect(x - 12, base - 20, x + 10, base - 19, glass_light)


def draw_arch_of_hadrian(c, x, base):
    """Arch of Hadrian: the slender Roman marble gateway — one tall round
    arch framed by Corinthian pilasters, heavy inscribed entablature and a
    slightly projecting central attic."""
    marble = rgb(228, 214, 184)
    dark = rgb(172, 156, 124)
    width = 22
    x0 = x - width // 2
    # flanking pylons and plinths
    c.fill_rect(x0, base - 15, x0 + 6, base, marble)
    c.fill_rect(x0 + width - 6, base - 15, x0 + width, base, marble)
    c.fill_rect(x0 - 1, base - 1, x0 + 7, base, dark)
    c.fill_rect(x0 + width - 7, base - 1, x0 + width + 1, base, dark)
    # central opening: dark void rising into a semicircular arch
    c.fill_rect(x - 3, base - 8, x + 3, base, INK)
    c.fill_circle(x, base - 8, 3, INK)
    # arch ring and keystone emphasis
    c.line(x - 4, base - 8, x - 4, base, dark)
    c.line(x + 4, base - 8, x + 4, base, dark)
    c.set(x, base - 12, dark)
    # pilaster strips with small capitals
    for px in (x0 + 2, x0 + width - 3):
        c.line(px, base - 14, px, base, dark)
        c.fill_rect(px - 1, base - 15, px + 1, base - 14, marble)
    # double entablature and central attic projection
    c.fill_rect(x0 - 1, base - 18, x0 + width + 1, base - 15, marble)
    c.line(x0 - 1, base - 16, x0 + width + 1, base - 16, dark)
    c.fill_rect(x - 5, base - 21, x + 5, base - 18, marble)
    c.line(x - 5, base - 21, x + 5, base - 21, dark)
    # inscription ticks on the upper band
    for wx in range(x - 3, x + 4, 2):
        c.set(wx, base - 20, INK)


LANDMARKS = [
    ("acropolis-of-athens", draw_acropolis_of_athens, 20),
    ("panathenaic-stadium", draw_panathenaic_stadium, 56),
    ("temple-of-olympian-zeus", draw_temple_of_olympian_zeus, 94),
    ("acropolis-museum", draw_acropolis_museum, 130),
    ("arch-of-hadrian", draw_arch_of_hadrian, 162),
]
