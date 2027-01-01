"""Bespoke landmark portraits for Port Au Prince — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, WHITE, rgb, paint_dome


CITY_ID = "port-au-prince"


def draw_marche_en_fer(c, x, base):
    """Marché en Fer: the iron market — deep red prefabricated iron halls,
    arched bays repeating, central clock pediment between the two naves."""
    red = rgb(168, 68, 52)
    dark = rgb(128, 46, 36)
    width = 28
    x0 = x - width // 2
    # twin iron halls — long arched sheds
    c.fill_rect(x0, base - 7, x0 + width, base, red)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # repeating arched bays — the iron lattice work
    for ax in range(x0 + 1, x0 + width - 3, 4):
        c.fill_rect(ax, base - 5, ax + 2, base, INK)
        c.set(ax, base - 5, dark)
        c.set(ax + 2, base - 5, dark)
    # curved iron rooflines — two barrel vaults
    for cx0 in (x0 + 6, x0 + width - 15):
        for i, span in enumerate((5, 4, 2)):
            y = base - 8 - i
            c.line(cx0 + 1 - span + 5, y, cx0 + 5 + span, y, dark)
    # central clock pediment joining the halls
    c.fill_rect(x - 2, base - 10, x + 2, base - 7, red)
    c.fill_rect(x - 1, base - 9, x + 1, base - 8, WHITE)
    c.set(x, base - 9, INK)
    # green shutters accent at entries
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(96, 150, 90))

def draw_cathedrale_pap(c, x, base):
    """Cathédrale Notre-Dame de Port-au-Prince: the pink-and-white cathedral
    as she stood — twin square towers, rose window, central pediment."""
    pink = rgb(226, 190, 182)
    white = rgb(244, 240, 234)
    dark = rgb(184, 150, 142)
    width = 22
    x0 = x - width // 2
    # facade mass
    c.fill_rect(x0 + 4, base - 9, x0 + width - 4, base, pink)
    c.fill_rect(x0 + width - 7, base - 9, x0 + width - 4, base, dark)
    # rose window + white trim portal
    c.fill_circle(x, base - 11, 1, INK)
    c.set(x, base - 11, rgb(160, 110, 130))
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.line(x - 2, base - 4, x - 2, base, white)
    # central pediment
    for i in range(3):
        span = 4 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)
    # twin square towers with small spires
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 15, tx + 5, base, pink)
        c.line(tx + 4, base - 15, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 13, tx + 3, base - 10, INK)
        # slim pyramid spire
        for i in range(4):
            span = max(0, 1 - i // 2)
            y = base - 16 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, white)
        c.line(tx + 2, base - 20, tx + 2, base - 21, INK)

def draw_palais_national_ht(c, x, base):
    """Palais National: Haiti's white palace as it stood — long colonnaded
    facade with the pair of low domes and central portico."""
    white = rgb(244, 242, 238)
    dark = rgb(204, 202, 196)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # colonnade
    for cxn in range(x0 + 2, x0 + width - 2, 3):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # twin low domes — the palace's pair
    for dx in (-8, 8):
        c.fill_rect(x + dx - 2, base - 9, x + dx + 2, base - 7, white)
        paint_dome(c, x + dx, base - 9, 2, white, dark)
    # central portico + pediment
    c.fill_rect(x - 4, base - 9, x + 4, base - 7, white)
    for i in range(3):
        span = 4 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)
    c.line(x, base - 12, x, base - 13, INK)

def draw_mupanah(c, x, base):
    """MUPANAH (Musée du Panthéon National): the concrete pyramid-roofed
    pantheon — angular faceted concrete crown rising over the sunken hall."""
    concrete = rgb(188, 182, 172)
    dark = rgb(146, 140, 130)
    width = 18
    x0 = x - width // 2
    # sunken hall — low dark band
    c.fill_rect(x0, base - 2, x0 + width, base, rgb(160, 156, 148))
    c.line(x0 + 2, base - 1, x0 + width - 2, base - 1, INK)
    # faceted concrete pyramid crown — angular fan of peaks
    peaks = [(x - 6, 5), (x - 2, 9), (x + 2, 7), (x + 6, 4)]
    for px, h in peaks:
        for i in range(h):
            y = base - 3 - i
            span = max(1, 3 - i // 3)
            c.line(px - span, y, px + span, y, concrete)
            c.set(px + span, y, dark)
    # flag mast from the tallest peak
    c.line(x - 2, base - 12, x - 2, base - 15, INK)
    c.line(x - 2, base - 15, x, base - 14, rgb(60, 80, 160))

def draw_monument_vertieres(c, x, base):
    """Monument aux Vertières: the independence memorial — tall tapering
    obelisk with the dark bronze figure group at its foot."""
    stone = rgb(208, 202, 190)
    dark = rgb(162, 156, 144)
    bronze = rgb(96, 84, 70)
    # stepped base
    c.fill_rect(x - 5, base - 1, x + 5, base, dark)
    c.fill_rect(x - 4, base - 2, x + 4, base - 1, stone)
    # tapering obelisk shaft
    height = 14
    for i in range(height):
        y = base - 3 - i
        half = max(0, 2 - i // 6)
        c.line(x - half, y, x + half, y, stone)
        c.set(x + half, y, dark)
    # bronze figures at the foot — soldiers in silhouette
    c.line(x - 3, base - 2, x - 3, base - 5, bronze)
    c.set(x - 3, base - 6, bronze)
    c.line(x + 3, base - 2, x + 3, base - 4, bronze)
    c.set(x + 3, base - 5, bronze)

LANDMARKS = [
    ("marche-en-fer", draw_marche_en_fer, 20),
    ("cathedrale-notre-dame-de-port-au-prince", draw_cathedrale_pap, 56),
    ("palais-national", draw_palais_national_ht, 92),
    ("mupanah", draw_mupanah, 128),
    ("monument-aux-vertieres", draw_monument_vertieres, 160),
]
