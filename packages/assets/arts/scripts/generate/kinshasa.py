"""Bespoke landmark portraits for Kinshasa — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, CONCRETE_DARK, GLASS_DARK, rgb, paint_dome


CITY_ID = "kinshasa"


def draw_palais_nation(c, x, base):
    """Palais de la Nation: long colonnaded white facade with the central
    pedimented portico — the presidential palace on the Congo river."""
    white = rgb(238, 236, 226)
    dark = rgb(198, 196, 186)
    width = 30
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 7, x0 + width, base, dark)
    # colonnade across the whole front
    for cxn in range(x0 + 1, x0 + width - 1, 3):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # central portico with pediment
    c.fill_rect(x - 5, base - 9, x + 5, base - 7, white)
    for i in range(4):
        span = 5 - i
        c.line(x - span, base - 10 - i, x + span, base - 10 - i, white)
    c.line(x + 4, base - 10, x, base - 13, dark)
    # domelet over the portico
    paint_dome(c, x, base - 13, 2, rgb(150, 158, 164), CONCRETE_DARK)

def draw_sainte_anne(c, x, base):
    """Basilique Sainte-Anne du Congo: brick modernist basilica — tall gabled
    nave with slit windows and a slim detached-looking campanile."""
    brick = rgb(168, 96, 72)
    dark = rgb(126, 68, 50)
    width = 16
    x0 = x - width // 2
    # gabled nave
    c.fill_rect(x0, base - 9, x0 + width, base, brick)
    c.fill_rect(x0 + width - 3, base - 9, x0 + width, base, dark)
    for i in range(5):
        span = width // 2 - 1 - i
        c.line(x - span, base - 10 - i, x + span, base - 10 - i, brick)
    # vertical slit windows — the modernist rhythm
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.line(wx, base - 7, wx, base - 3, INK)
    # rose slit
    c.line(x, base - 12, x, base - 10, INK)
    # slim campanile
    cx0 = x0 + width + 3
    c.fill_rect(cx0 - 1, base - 18, cx0 + 1, base, brick)
    c.line(cx0 + 1, base - 18, cx0 + 1, base, dark)
    c.fill_rect(cx0 - 1, base - 17, cx0 + 1, base - 15, INK)
    c.line(cx0, base - 18, cx0, base - 21, INK)
    c.line(cx0 - 1, base - 20, cx0 + 1, base - 20, INK)

def draw_stade_martyrs(c, x, base):
    """Stade des Martyrs: huge oval concrete bowl — sweeping curved stands
    with the open rim, floodlight pylons at the shoulders."""
    concrete = rgb(196, 190, 176)
    dark = rgb(150, 144, 130)
    # solid stepped ellipse bowl
    spans = [15, 16, 15, 14, 12, 9]
    for i, half in enumerate(spans):
        y = base - i
        c.line(x - half, y, x + half, y, concrete)
        c.line(x + half - 2, y, x + half, y, dark)
    # open dark mouth — the pitch void at the rim
    rim = base - len(spans) + 1
    c.fill_rect(x - 8, rim, x + 8, rim + 1, INK)
    # rim lip
    c.line(x - 15, rim - 1, x + 15, rim - 1, dark)
    # gate arches at the base
    for ax in (x - 10, x - 1, x + 8):
        c.fill_rect(ax, base - 1, ax + 2, base, INK)
    # floodlight pylons
    for px in (x - 13, x + 13):
        c.line(px, base - 5, px, base - 15, CONCRETE_DARK)
        c.fill_rect(px - 1, base - 17, px + 1, base - 15, rgb(224, 228, 232))
        c.line(px - 1, base - 17, px + 1, base - 17, INK)

def draw_kinshasa_temple(c, x, base):
    """Kinshasa DR Congo Temple: brilliant white LDS temple — compact block
    with the single slender spire carrying the angel statue."""
    white = rgb(248, 248, 244)
    dark = rgb(204, 204, 194)
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    c.fill_rect(x0 + width - 2, base - 8, x0 + width, base, dark)
    # recessed vertical window slits
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.line(wx, base - 6, wx, base - 2, rgb(120, 150, 170))
    # parapet band
    c.line(x0, base - 9, x0 + width, base - 9, dark)
    # single slender spire
    sx = x - 2
    c.fill_rect(sx - 1, base - 14, sx + 1, base - 9, white)
    for i in range(5):
        span = max(0, 1 - i // 3)
        c.line(sx - span, base - 15 - i, sx + span, base - 15 - i, white)
    c.line(sx, base - 20, sx, base - 22, white)
    # angel Moroni glint
    c.set(sx, base - 23, GOLD)

def draw_echangeur_tower(c, x, base):
    """Tour de l'Échangeur (Limete): four X-braced legs converging into a
    slender core with the stacked observation pods — Kinshasa's icon."""
    concrete = rgb(198, 188, 170)
    dark = rgb(150, 140, 122)
    height = 30
    top = base - height
    # four splayed legs converging
    for i in range(12):
        y = base - i
        spread = 7 - i // 2
        c.set(x - spread, y, concrete)
        c.set(x + spread, y, concrete)
        c.set(x - spread + 1, y, dark)
        c.set(x + spread - 1, y, dark)
    # X bracing between the legs
    for yy in range(base - 11, base, 3):
        c.line(x - (7 - (base - yy) // 2) + 1, yy, x - 3, yy - 2, dark)
        c.line(x + (7 - (base - yy) // 2) - 1, yy, x + 3, yy - 2, dark)
    # core shaft continuing upward
    c.fill_rect(x - 2, top + 6, x + 2, base - 10, concrete)
    c.line(x + 2, top + 6, x + 2, base - 10, dark)
    # stacked observation pods — two bulging drums
    for py, half in ((top + 4, 4), (top + 1, 3)):
        c.fill_rect(x - half, py, x + half, py + 1, concrete)
        c.line(x - half, py + 1, x + half, py + 1, dark)
        c.line(x - half + 1, py, x + half - 1, py, GLASS_DARK)
    # antenna mast
    c.line(x, top, x, top - 3, INK)

LANDMARKS = [
    ("palais-de-la-nation", draw_palais_nation, 24),
    ("basilique-sainte-anne-du-congo", draw_sainte_anne, 60),
    ("stade-des-martyrs", draw_stade_martyrs, 100),
    ("kinshasa-democratic-republic-of-the-congo-temple", draw_kinshasa_temple, 134),
    ("tour-de-l-echangeur", draw_echangeur_tower, 166),
]
