"""Shared European civic, sacral, and infrastructural drawing vocabulary."""

from generate.landmark_kit import GLASS, GOLD, INK, paint_dome, paint_onion, rgb, shade


def stadium(c, x, base, concrete=rgb(168, 170, 160), accent=None, fins=True):
    """Compact modern oval stadium bowl with dark open rim."""
    dark = shade(concrete, 0.58)
    c.fill_rect(x - 14, base - 8, x + 14, base, concrete)
    c.fill_rect(x - 11, base - 10, x + 11, base - 7, INK)
    c.line(x - 13, base - 11, x + 13, base - 11, accent or dark)
    if fins:
        for fx in range(x - 12, x + 13, 4):
            c.line(fx, base - 6, fx, base - 1, dark)
    c.fill_rect(x - 2, base - 4, x + 2, base, INK)


def cathedral(c, x, base, stone, spires=2, dome=None, height=16):
    """European church/cathedral massing with central gable and towers."""
    dark = shade(stone, 0.56)
    c.fill_rect(x - 8, base - height + 4, x + 8, base, stone)
    c.fill_poly([(x - 8, base - height + 4), (x, base - height - 1),
                 (x + 8, base - height + 4)], stone)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.set(x, base - 7, INK)
    c.fill_circle(x, base - height + 5, 2, INK)
    towers = (x - 10, x + 10) if spires == 2 else ((x + 10,) if spires else ())
    for tx in towers:
        c.fill_rect(tx - 2, base - height - 3, tx + 2, base, stone)
        c.fill_rect(tx - 1, base - height + 1, tx + 1, base - height + 5, INK)
        c.fill_poly([(tx - 2, base - height - 3), (tx, base - height - 9),
                     (tx + 2, base - height - 3)], dark)
        c.set(tx, base - height - 10, GOLD)
    if dome is not None:
        c.fill_rect(x - 3, base - height - 2, x + 3, base - height + 1, stone)
        paint_dome(c, x, base - height - 2, 4, dome, shade(dome, 0.58))
        c.line(x, base - height - 7, x, base - height - 9, GOLD)
    c.line(x - 10, base, x + 12, base, dark)


def orthodox(c, x, base, stone, onion=GOLD, domes=3):
    """Orthodox cathedral/church with clustered onion domes."""
    dark = shade(stone, 0.56)
    c.fill_rect(x - 8, base - 11, x + 8, base, stone)
    c.fill_poly([(x - 8, base - 11), (x, base - 15), (x + 8, base - 11)], stone)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    positions = (0,) if domes == 1 else (-5, 0, 5) if domes == 3 else (-7, -2, 3, 8)
    for i, ox in enumerate(positions):
        drum_h = 3 if ox == 0 else 2
        c.fill_rect(x + ox - 1, base - 15 - drum_h, x + ox + 1, base - 12, stone)
        paint_onion(c, x + ox, base - 14 - drum_h, 3 if ox == 0 else 2, onion)
    c.line(x - 8, base, x + 8, base, dark)


def palace(c, x, base, stone, width=28, height=9, columns=True, pediment=True):
    """Long classical palace/parliament/theater facade."""
    dark = shade(stone, 0.60)
    half = width // 2
    c.fill_rect(x - half, base - height, x + half, base, stone)
    c.line(x - half, base - height, x + half, base - height, dark)
    if columns:
        for wx in range(x - half + 3, x + half - 1, 4):
            c.fill_rect(wx, base - height + 2, wx + 1, base - 2, INK)
    c.fill_rect(x - 3, base - height - 3, x + 3, base, stone)
    if pediment:
        c.fill_poly([(x - 4, base - height - 3), (x, base - height - 7),
                     (x + 4, base - height - 3)], stone)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.line(x - half, base, x + half, base, dark)


def fortress(c, x, base, stone, towers=3, height=10):
    """Crenellated fortress/castle walls with square towers."""
    dark = shade(stone, 0.55)
    c.fill_rect(x - 13, base - height + 3, x + 13, base, stone)
    for bx in range(x - 12, x + 13, 3):
        c.set(bx, base - height + 2, stone)
    if towers >= 2:
        xs = [x - 12, x + 12]
        if towers >= 3:
            xs.insert(1, x)
        for tx in xs[:towers]:
            c.fill_rect(tx - 2, base - height - 3, tx + 2, base, stone)
            c.fill_poly([(tx - 2, base - height - 3), (tx, base - height - 7),
                         (tx + 2, base - height - 3)], dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 13, base, x + 13, base, dark)


def tower(c, x, base, stone, height=24, width=5, clock=False, spire=True):
    """Clock/gate/communications tower with optional white dial."""
    dark = shade(stone, 0.55)
    hw = width // 2
    c.fill_rect(x - hw, base - height, x + hw, base, stone)
    c.line(x + hw, base - height, x + hw, base, dark)
    if clock:
        c.fill_circle(x, base - height + 5, 2, rgb(238, 232, 204))
        c.set(x, base - height + 5, INK)
    else:
        for yy in range(base - height + 4, base - 3, 6):
            c.fill_rect(x - 1, yy, x + 1, yy + 2, INK)
    if spire:
        c.fill_poly([(x - hw, base - height), (x, base - height - 7),
                     (x + hw, base - height)], dark)
        c.line(x, base - height - 7, x, base - height - 10, dark)
    c.line(x - hw, base, x + hw, base, dark)


def tv_tower(c, x, base, concrete=rgb(160, 168, 168), height=31):
    """Needle-like television tower with pod and antenna."""
    dark = shade(concrete, 0.56)
    c.line(x, base, x, base - height, concrete)
    c.line(x + 1, base, x + 1, base - height, dark)
    c.fill_rect(x - 3, base - height + 7, x + 3, base - height + 10, concrete)
    c.fill_rect(x - 2, base - height + 8, x + 2, base - height + 9, INK)
    c.line(x, base - height, x, base - height - 6, dark)
    c.set(x, base - height - 7, GOLD)


def bridge(c, x, base, stone, arches=3, cable=False):
    """Arched stone bridge or simple cable-stayed bridge silhouette."""
    dark = shade(stone, 0.55)
    if cable:
        c.line(x - 14, base - 4, x + 14, base - 4, stone)
        c.fill_rect(x - 1, base - 20, x + 1, base, stone)
        for cx in range(x - 12, x + 13, 4):
            c.line(x, base - 18, cx, base - 4, dark)
    else:
        c.fill_rect(x - 14, base - 7, x + 14, base - 5, stone)
        step = 28 // max(1, arches)
        for px in range(x - 14, x + 14, max(4, step)):
            c.fill_rect(px, base - 5, px + 2, base, stone)
        for ax in range(x - 10, x + 11, max(5, step)):
            c.fill_rect(ax, base - 3, ax + 2, base, INK)
            c.set(ax + 1, base - 4, INK)
    c.line(x - 14, base, x + 14, base, dark)


def modern_tower(c, x, base, glass=GLASS, width=8, height=26, taper=False):
    """Contemporary rectangular or slightly tapering tower."""
    dark = shade(glass, 0.58)
    hw = width // 2
    if taper:
        c.fill_poly([(x - hw - 2, base), (x - hw, base - height),
                     (x + hw, base - height), (x + hw + 2, base)], glass)
    else:
        c.fill_rect(x - hw, base - height, x + hw, base, glass)
    for wy in range(base - height + 3, base - 2, 5):
        c.line(x - hw + 1, wy, x + hw - 1, wy, dark)
    c.line(x + hw, base - height, x + hw, base, dark)
    c.line(x - hw, base, x + hw, base, dark)


def mosque(c, x, base, stone, minarets=2):
    """Domed mosque with pencil minarets."""
    from generate.landmark_kit import paint_minaret
    dark = shade(stone, 0.56)
    c.fill_rect(x - 8, base - 9, x + 8, base, stone)
    c.fill_rect(x - 3, base - 13, x + 3, base - 9, stone)
    paint_dome(c, x, base - 13, 4, shade(stone, 0.78), dark)
    for side in ((-1,) if minarets == 1 else (-1, 1)):
        paint_minaret(c, x + side * 11, base, 21, stone, dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 8, base, x + 8, base, dark)


def obelisk(c, x, base, stone, height=24, plinth=True):
    """Obelisk or narrow memorial column."""
    dark = shade(stone, 0.55)
    if plinth:
        c.fill_rect(x - 5, base - 3, x + 5, base, stone)
    c.fill_poly([(x - 2, base - 3), (x - 1, base - height),
                 (x + 1, base - height), (x + 2, base - 3)], stone)
    c.fill_poly([(x - 1, base - height), (x, base - height - 4),
                 (x + 1, base - height)], stone)
    c.line(x + 1, base - height, x + 2, base - 3, dark)
    c.line(x - 5, base, x + 5, base, dark)


def opera_modern(c, x, base, shell=rgb(224, 224, 214), dark=None):
    """Sloping contemporary opera-house shell."""
    dark = dark or shade(shell, 0.56)
    c.fill_poly([(x - 14, base), (x - 7, base - 11), (x + 11, base - 5),
                 (x + 14, base)], shell)
    c.line(x - 7, base - 11, x + 11, base - 5, dark)
    c.fill_rect(x - 2, base - 4, x + 3, base, INK)
    c.line(x - 14, base, x + 14, base, dark)
