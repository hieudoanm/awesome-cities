"""Bespoke landmark portraits for Doha — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_aspire_tower(c, x, base):
    """Aspire Tower: Doha's 300m Torch — a steel mesh shell swelling at its
    base, pinching through the hotel shaft, then flaring again into the open
    lattice torch and flame-like crown."""
    steel = rgb(166, 174, 184)
    dark = rgb(102, 110, 122)
    glow = rgb(202, 82, 70)
    # tapered body drawn as a continuous waist: broad podium, narrow stem,
    # pronounced flare beneath the torch basket
    widths = [7, 7, 6, 6, 5, 5, 4, 4, 3, 3, 3, 2, 2, 2, 2, 2,
              2, 2, 2, 2, 2, 3, 3, 3, 4, 4, 5, 5, 6, 6, 7]
    for i, half in enumerate(widths):
        y = base - i
        c.line(x - half, y, x + half, y, steel)
        c.set(x - half, y, dark)
        c.set(x + half, y, dark)
    # central red spine and diagonal mesh flashes — the lit lattice is the
    # tower's signature rather than a conventional glazed curtain wall
    c.line(x, base - 2, x, base - 29, glow)
    for i in range(3, 29, 5):
        y = base - i
        half = widths[i]
        c.set(x - half + 2, y, INK)
        c.set(x + half - 2, y, INK)
        c.line(x - max(1, half // 2), y, x + max(1, half // 2), y - 2, dark)
    # open torch basket and flame-like upper lattice
    c.fill_poly([(x - 8, base - 30), (x + 8, base - 30),
                 (x + 5, base - 38), (x - 5, base - 38)], steel)
    for xx in range(x - 7, x + 8, 3):
        c.line(xx, base - 31, x + (xx - x) // 2, base - 37, dark)
    c.line(x - 4, base - 38, x + 4, base - 38, dark)
    c.fill_poly([(x - 2, base - 38), (x, base - 45), (x + 2, base - 38)], glow)
    c.set(x, base - 46, GOLD)


def draw_museum_of_islamic_art(c, x, base):
    """Museum of Islamic Art: I.M. Pei's severe limestone geometry — cubic
    masses stepping inward to the high central tower, with a faceted cap and
    one tall shadowed portal."""
    lime = rgb(224, 211, 178)
    dark = rgb(172, 154, 120)
    light = rgb(242, 231, 198)
    # broad low plinth and asymmetric cubic side masses
    c.fill_rect(x - 14, base - 7, x + 14, base, lime)
    c.fill_rect(x - 12, base - 10, x - 6, base - 7, lime)
    c.fill_rect(x + 6, base - 10, x + 12, base - 7, lime)
    c.line(x - 14, base - 7, x + 14, base - 7, dark)
    # stepped central cube stack: square, octagonal suggestion, then crown
    c.fill_rect(x - 6, base - 14, x + 6, base, lime)
    c.fill_rect(x - 4, base - 18, x + 4, base - 14, lime)
    c.fill_poly([(x - 4, base - 18), (x - 2, base - 21),
                 (x + 2, base - 21), (x + 4, base - 18)], light)
    c.line(x - 6, base - 14, x + 6, base - 14, dark)
    c.line(x - 4, base - 18, x + 4, base - 18, dark)
    # recessed monumental north-facing slit and tiny cubic windows
    c.fill_rect(x - 1, base - 15, x + 1, base, INK)
    c.line(x, base - 14, x, base - 1, dark)
    for wx in (x - 10, x + 10):
        c.fill_rect(wx - 1, base - 5, wx, base - 3, INK)
    # crisp sun/shadow edges emphasize the austere geometric silhouette
    c.line(x - 14, base, x + 14, base, dark)
    c.line(x + 6, base - 14, x + 6, base, dark)
    c.line(x + 4, base - 18, x + 4, base - 14, dark)


def draw_souq_waqif_gate(c, x, base):
    """Souq Waqif Gate: restored traditional market architecture — thick
    mud-plastered walls, a deep arched entrance, small timber balcony and
    exposed dangeal roof beams."""
    mud = rgb(190, 150, 98)
    dark = rgb(132, 96, 62)
    cream = rgb(218, 178, 126)
    wood = rgb(92, 58, 38)
    # low irregular market masses on either side
    c.fill_rect(x - 13, base - 8, x - 5, base, mud)
    c.fill_rect(x + 5, base - 8, x + 13, base, mud)
    c.fill_rect(x - 5, base - 10, x + 5, base, cream)
    # uneven parapet rather than modern crenellation
    for bx, h in ((x - 12, 1), (x - 9, 0), (x - 6, 1),
                  (x + 7, 1), (x + 10, 0), (x + 12, 1)):
        c.set(bx, base - 9 - h, mud)
    # deep central souq arch, slightly pointed at the crown
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.set(x - 1, base - 6, INK)
    c.set(x + 1, base - 6, INK)
    c.set(x, base - 7, INK)
    c.line(x - 3, base - 6, x - 3, base, dark)
    c.line(x + 3, base - 6, x + 3, base, dark)
    # tiny upper balcony and paired shutters
    c.fill_rect(x - 2, base - 9, x + 2, base - 8, wood)
    c.line(x - 2, base - 7, x + 2, base - 7, wood)
    c.set(x, base - 9, INK)
    # projecting timber beam ends under the roofline — a defining souq detail
    for bx in range(x - 12, x + 13, 4):
        c.line(bx, base - 10, bx + 1, base - 10, wood)
    # arched side openings receding into the market streets
    for wx in (x - 10, x + 10):
        c.fill_rect(wx - 1, base - 4, wx, base, INK)
        c.set(wx - 1, base - 5, dark)


def draw_national_museum_qatar(c, x, base):
    """National Museum of Qatar: Jean Nouvel's desert rose — a low spreading
    cluster of thin sand-colored discs colliding at different diameters and
    angles, abstracted here as interlocking ellipses."""
    sand = rgb(190, 154, 108)
    light = rgb(218, 180, 132)
    dark = rgb(126, 94, 66)
    shadow = rgb(74, 60, 48)
    # low horizontal heart of the building
    c.fill_rect(x - 13, base - 4, x + 13, base, sand)
    c.line(x - 13, base - 4, x + 13, base - 4, dark)
    # overlapping vertical and horizontal disc petals. Drawn back-to-front,
    # their intersecting hard edges read as the desert-rose cluster.
    discs = [
        (x - 8, base - 8, 6, 5, sand),
        (x + 7, base - 8, 6, 5, light),
        (x, base - 10, 5, 7, sand),
        (x - 2, base - 6, 8, 3, light),
        (x + 4, base - 5, 9, 3, sand),
    ]
    for cx, cy, rx, ry, col in discs:
        c.fill_ellipse(cx, cy, rx, ry, col)
        # dark lower rim gives each wafer-thin disc its separating edge
        for dx in range(-rx + 1, rx):
            yy = cy + int(ry * (1 - (dx * dx) / float(rx * rx)) ** 0.5)
            c.set(cx + dx, yy, dark)
    # slice-like seams where the discs interlock
    c.line(x - 11, base - 9, x - 3, base - 4, shadow)
    c.line(x + 2, base - 13, x + 9, base - 5, shadow)
    c.line(x - 5, base - 6, x + 8, base - 6, dark)
    # dark entrance notches beneath the floating petals
    c.fill_rect(x - 5, base - 3, x - 3, base, shadow)
    c.fill_rect(x + 4, base - 3, x + 6, base, shadow)


def draw_khalifa_stadium(c, x, base):
    """Khalifa International Stadium: Qatar's national arena — a broad oval
    bowl with a continuous modern canopy and the two soaring steel arches
    sweeping over opposite stands."""
    concrete = rgb(178, 174, 162)
    dark = rgb(116, 114, 106)
    canopy = rgb(218, 218, 206)
    seat = rgb(50, 94, 132)
    arch = rgb(224, 224, 216)
    # low oval bowl and dark interior mouth
    c.fill_rect(x - 14, base - 8, x + 14, base, concrete)
    c.fill_rect(x - 12, base - 10, x + 12, base - 8, concrete)
    c.fill_rect(x - 11, base - 8, x + 11, base - 6, INK)
    c.line(x - 10, base - 6, x + 10, base - 6, seat)
    # continuous pale canopy lip
    c.line(x - 13, base - 10, x + 13, base - 10, canopy)
    c.line(x - 12, base - 11, x + 12, base - 11, canopy)
    # facade seams and entrance shadow
    for fx in range(x - 12, x + 13, 4):
        c.line(fx, base - 5, fx, base - 1, dark)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)
    # twin parabolic arches, nested rather than overlapping in elevation.
    # They rise well above the roof: the unmistakable Khalifa silhouette.
    for halfspan, rise in ((13, 14), (9, 11)):
        pts = []
        for i in range(21):
            t = i / 20.0
            xx = int(round(x - halfspan + 2 * halfspan * t))
            yy = int(round(base - 11 - rise * (1 - (2 * t - 1) ** 2)))
            pts.append((xx, yy))
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            c.line(x0, y0, x1, y1, arch)
        # short cable drops from each arch to the canopy
        for xx, yy in pts[4::5]:
            c.line(xx, yy, xx, base - 10, dark)


BESPOKE = {
    "doha": [
        ("aspire-tower", draw_aspire_tower, 20),
        ("museum-of-islamic-art-doha", draw_museum_of_islamic_art, 56),
        ("souq-waqif-gate", draw_souq_waqif_gate, 94),
        ("national-museum-of-qatar", draw_national_museum_qatar, 128),
        ("khalifa-international-stadium", draw_khalifa_stadium, 162),
    ]
}
