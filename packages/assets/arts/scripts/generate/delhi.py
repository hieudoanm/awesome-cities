"""Bespoke landmark portraits for Delhi — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, CONCRETE_DARK, rgb, paint_dome, paint_onion


CITY_ID = "delhi"


def draw_india_gate(c, x, base):
    """India Gate: the great sandstone triumphal arch — massive tapering
    piers, tall arched void, chhatri canopy resting on top."""
    sand = rgb(216, 172, 116)
    dark = rgb(172, 130, 80)
    width = 18
    x0 = x - width // 2
    height = 20
    top = base - height
    # massive piers with the tall arch void between
    c.fill_rect(x0, top + 5, x0 + 5, base, sand)
    c.fill_rect(x0 + width - 5, top + 5, x0 + width, base, sand)
    c.line(x0 + 4, top + 5, x0 + 4, base, dark)
    c.line(x0 + width - 1, top + 5, x0 + width - 1, base, dark)
    # entablature over the arch
    c.fill_rect(x0 - 1, top + 2, x0 + width + 1, top + 5, sand)
    c.line(x0 - 1, top + 5, x0 + width + 1, top + 5, dark)
    # arch curve biting the corners of the void
    c.set(x0 + 5, top + 6, sand)
    c.set(x0 + 5, top + 7, sand)
    c.set(x0 + width - 5, top + 6, sand)
    c.set(x0 + width - 5, top + 7, sand)
    c.set(x0 + 6, top + 6, sand)
    c.set(x0 + width - 6, top + 6, sand)
    # attic band + cornice
    c.fill_rect(x0 - 1, top, x0 + width + 1, top + 1, dark)
    # chhatri canopy on top — little domed kiosk
    c.fill_rect(x - 2, top - 3, x + 2, top - 1, sand)
    c.line(x - 2, top - 3, x - 2, top - 1, dark)
    paint_dome(c, x, top - 3, 2, sand, dark)

def draw_lotus_temple(c, x, base):
    """Lotus Temple: white marble petals in two ranks — tall inner petals
    cupped by the outer opening leaves."""
    white = rgb(244, 244, 240)
    grey = rgb(206, 208, 206)
    # outer rank of petals — wide, leaning outward
    for dx in (-7, -4, 4, 7):
        lean = -1 if dx < 0 else 1
        h = 8 - abs(dx) // 3
        for i in range(h):
            y = base - i
            c.set(x + dx + lean * i // 4, y, white)
            c.set(x + dx + lean * i // 4 + lean, y, white)
    # inner rank — tall petals converging
    for dx in (-3, 0, 3):
        h = 14 - abs(dx)
        for i in range(h):
            y = base - i
            spread = max(0, 2 - i // 5)
            lx = x + dx - (spread if dx <= 0 else 0)
            rx = x + dx + (spread if dx >= 0 else 0)
            c.line(lx, y, rx, y, white)
    # petal-edge shading
    for i in range(2, 12, 3):
        c.set(x - 2 + i // 5, base - i, grey)
    # pool-step base
    c.fill_rect(x - 10, base - 1, x + 10, base, rgb(150, 190, 210))

def draw_humayuns_tomb(c, x, base):
    """Humayun's Tomb: red sandstone with white marble inlay — grand arched
    pishtaq portal, white bulbous double dome, chhatri kiosks at corners."""
    red = rgb(168, 84, 60)
    dark = rgb(128, 60, 44)
    white = rgb(238, 234, 224)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0, base - 9, x0 + width, base, red)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    # grand central pishtaq — tall recessed arch
    c.fill_rect(x - 3, base - 9, x + 3, base, white)
    c.fill_rect(x - 2, base - 8, x + 2, base, INK)
    c.set(x - 2, base - 5, red)
    c.set(x + 2, base - 5, red)
    # smaller flanking arches
    for ax in (x0 + 2, x0 + width - 5):
        c.fill_rect(ax, base - 5, ax + 2, base, INK)
        c.set(ax + 1, base - 5, red)
    # white inlay band
    c.line(x0, base - 9, x0 + width, base - 9, white)
    # bulbous white double dome on drum
    c.fill_rect(x - 3, base - 12, x + 3, base - 9, red)
    paint_onion(c, x, base - 12, 3, white)
    # corner chhatris
    for dx in (-9, 9):
        c.fill_rect(x + dx - 1, base - 11, x + dx + 1, base - 9, red)
        paint_dome(c, x + dx, base - 11, 1, white)

def draw_qutub_minar(c, x, base):
    """Qutub Minar: the tapering fluted sandstone tower — five storeys with
    projecting balconies, alternating angular and rounded flutes."""
    sand = rgb(204, 148, 96)
    dark = rgb(160, 108, 66)
    height = 30
    top = base - height
    # tapering storeys with balcony rings
    storeys = [(0, 8, 3), (8, 15, 2), (15, 21, 2), (21, 26, 1), (26, 29, 1)]
    for y0d, y1d, half in storeys:
        for y in range(base - y1d, base - y0d + 1):
            c.line(x - half, y, x + half, y, sand)
            c.set(x + half, y, dark)
    # balcony rings at the storey joints
    for by in (base - 8, base - 15, base - 21, base - 26):
        c.line(x - 4, by, x + 4, by, dark)
        c.line(x - 4, by - 1, x + 4, by - 1, sand)
    # vertical flute shading on the lowest storey
    for dx in (-2, 0):
        c.line(x + dx, base, x + dx, base - 7, dark)
    # cap balcony + domelet hint
    c.line(x, top, x, top - 1, sand)

def draw_red_fort(c, x, base):
    """Red Fort: the mighty red curtain wall — crenellated ramparts, octagonal
    corner towers with domed chhatris, the Lahore gate in the middle."""
    red = rgb(172, 78, 56)
    dark = rgb(130, 54, 40)
    width = 30
    x0 = x - width // 2
    # curtain wall
    c.fill_rect(x0, base - 7, x0 + width, base, red)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # crenellations
    for bx in range(x0, x0 + width + 1, 3):
        c.line(bx, base - 7, bx, base - 9, red)
    # octagonal corner towers rising proud, chhatri crowns
    for tx in (x0, x0 + width - 4):
        c.fill_rect(tx, base - 12, tx + 4, base, red)
        c.line(tx + 3, base - 12, tx + 3, base, dark)
        # marble chhatri canopy
        c.fill_rect(tx - 1, base - 14, tx + 5, base - 12, rgb(232, 226, 214))
        paint_dome(c, tx + 2, base - 14, 2, rgb(232, 226, 214), CONCRETE_DARK)
    # lahore gate — recessed portal centre
    c.fill_rect(x - 2, base - 6, x + 2, base, dark)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)

LANDMARKS = [
    ("india-gate", draw_india_gate, 20),
    ("lotus-temple", draw_lotus_temple, 56),
    ("humayun-s-tomb", draw_humayuns_tomb, 94),
    ("qutub-minar", draw_qutub_minar, 130),
    ("red-fort", draw_red_fort, 162),
]
