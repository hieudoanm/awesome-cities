"""Bespoke landmark portraits — registered into BESPOKE_LANDMARKS by the
loader at the end of generate_capitals.py. Draw idiom: c.fill_rect/line/
set/fill_poly/fill_circle with y growing downward, base = ground line.
"""

from generate_capitals import GOLD, INK, rgb


def draw_obelisco(c, x, base):
    """Obelisco de Buenos Aires: the plain white concrete needle on Avenida
    9 de Julio — a tall tapering shaft on a slight base, tiny window slots
    near the top, flat pyramidal cap."""
    stone = rgb(232, 230, 222)
    dark = rgb(190, 187, 176)
    height = 38
    top = base - height
    # slight two-step base
    c.fill_rect(x - 3, base - 1, x + 3, base, dark)
    c.fill_rect(x - 2, base - 3, x + 2, base - 2, stone)
    # tapering shaft: three pixels wide at the bottom narrowing to two
    for i in range(4, height - 3):
        y = base - i
        half = 2 if i < 18 else 1
        c.line(x - half, y, x + half, y, stone)
        c.set(x - half, y, dark)
    # the few small window slots high on the shaft
    for wy in range(base - 24, base - 29, -3):
        c.set(x, wy, INK)
    # pyramidal cap
    c.fill_poly([(x - 1, top + 3), (x, top), (x + 1, top + 3)], stone)
    c.set(x, top, dark)


def draw_casa_rosada(c, x, base):
    """Casa Rosada: the pink government palace — wide symmetrical facade,
    the tall central arched loggia, white window trim, balustraded roofline
    with mansard corner pavilions."""
    pink = rgb(226, 150, 152)
    dark = rgb(188, 110, 114)
    cream = rgb(240, 230, 214)
    # main block, nine bays each side of the center
    c.fill_rect(x - 14, base - 9, x + 14, base, pink)
    c.line(x - 14, base - 9, x + 14, base - 9, dark)
    c.line(x - 14, base, x + 14, base, dark)
    # mansard corner pavilions with their slate caps
    for px_ in (x - 13, x + 11):
        c.fill_rect(px_, base - 11, px_ + 3, base - 10, pink)
        c.fill_poly(
            [(px_ - 1, base - 11), (px_ + 1, base - 14), (px_ + 4, base - 11)],
            rgb(104, 108, 120),
        )
    # central tower-like section rising over the entrance
    c.fill_rect(x - 3, base - 12, x + 3, base - 9, pink)
    c.fill_poly(
        [(x - 4, base - 12), (x, base - 15), (x + 4, base - 12)],
        rgb(104, 108, 120),
    )
    # the tall central arch — the loggia the whole facade is built around
    c.fill_rect(x - 1, base - 5, x + 1, base, rgb(96, 52, 56))
    c.set(x - 1, base - 6, rgb(96, 52, 56))
    c.set(x + 1, base - 6, rgb(96, 52, 56))
    c.set(x, base - 7, rgb(96, 52, 56))
    # white-trimmed window rows, two floors, skipping the arch
    for wy in (base - 4, base - 7):
        for wx in range(x - 12, x + 13, 3):
            if abs(wx - x) < 2 and wy > base - 6:
                continue
            c.fill_rect(wx, wy - 1, wx + 1, wy, cream)
    # roofline balustrade studs
    for wx in range(x - 13, x + 14, 2):
        c.set(wx, base - 10, cream)


def draw_teatro_colon(c, x, base):
    """Teatro Colon: the Beaux-Arts opera house — rusticated stone base,
    tall columned portico with arched windows, the great hipped roof mass
    and crown of the stage house above."""
    stone = rgb(222, 208, 178)
    dark = rgb(178, 162, 132)
    slate = rgb(120, 112, 100)
    # rusticated ground floor
    c.fill_rect(x - 13, base - 3, x + 13, base, dark)
    for wx in range(x - 12, x + 13, 3):
        c.set(wx, base - 2, rgb(96, 84, 66))
    # piano nobile: tall arched windows between pilasters
    c.fill_rect(x - 13, base - 9, x + 13, base - 4, stone)
    for wx in range(x - 11, x + 12, 4):
        c.fill_rect(wx, base - 8, wx + 1, base - 5, rgb(72, 64, 54))
        c.set(wx, base - 8, rgb(150, 170, 190))
    # entablature band
    c.line(x - 13, base - 10, x + 13, base - 10, dark)
    # the great hipped roof mass of the auditorium + taller stage house
    c.fill_poly(
        [(x - 12, base - 10), (x - 9, base - 13),
         (x + 9, base - 13), (x + 12, base - 10)],
        slate,
    )
    c.fill_rect(x + 4, base - 16, x + 11, base - 13, rgb(100, 94, 84))
    c.line(x + 4, base - 16, x + 11, base - 16, slate)
    # central pediment crown over the portico
    c.fill_poly([(x - 4, base - 10), (x, base - 13), (x + 4, base - 10)], stone)
    c.set(x, base - 11, dark)


def draw_la_bombonera(c, x, base):
    """La Bombonera: Boca Juniors' steep concrete bowl — the towering flat
    grandstand wall stacked with box rows on one side, the lower curved
    stands falling away on the other, all in blue and yellow."""
    blue = rgb(36, 58, 132)
    yellow = rgb(244, 196, 48)
    concrete = rgb(168, 168, 160)
    # the famous vertical stand: a sheer wall of stacked boxes
    c.fill_rect(x - 12, base - 18, x - 4, base, blue)
    for wy in range(base - 16, base - 1, -4):
        c.line(x - 12, wy, x - 4, wy, yellow)
    c.line(x - 12, base - 18, x - 4, base - 18, yellow)
    # floodlight pylon on the rim
    c.line(x - 8, base - 18, x - 8, base - 23, concrete)
    c.fill_rect(x - 10, base - 24, x - 6, base - 23, rgb(240, 240, 236)
    )
    # lower curved stands stepping down to the right
    for i in range(4):
        step_x = x - 2 + i * 4
        step_h = 13 - i * 3
        shade_i = blue if i % 2 == 0 else rgb(48, 74, 156)
        c.fill_rect(step_x, base - step_h, step_x + 3, base, shade_i)
        c.line(step_x, base - step_h, step_x + 3, base - step_h, yellow)


def draw_puente_mujer(c, x, base):
    """Puente de la Mujer: Calatrava's white harp — a single inclined steel
    mast with cables fanning down to the pivoting pedestrian deck."""
    white = rgb(238, 240, 242)
    steel = rgb(160, 166, 174)
    water = rgb(72, 120, 160)
    # water under the span
    c.line(x - 13, base, x + 13, base, water)
    # the inclined mast: a solid two-pixel white needle leaning right,
    # clearly heavier than the cables so the harp reads
    for i in range(24):
        t = i / 23
        mx = x - 6 + round(t * 8)
        my = base - i
        c.set(mx, my, white)
        c.set(mx + 1, my, white)
    mast_top_x = x + 2
    mast_top_y = base - 23
    # deck: a low horizontal pedestrian span on small piers
    c.line(x - 12, base - 2, x + 10, base - 2, steel)
    c.set(x - 8, base - 1, steel)
    c.set(x + 6, base - 1, steel)
    # sparse cables fanning from the mast tip to the deck — air between
    # them is what makes the harp read as cables, not a sail
    for deck_x in range(x - 10, x + 9, 5):
        c.line(mast_top_x, mast_top_y, deck_x, base - 3, steel)
    # mast base hinge
    c.set(x - 6, base, steel)
    c.set(x - 5, base - 1, steel)

BESPOKE = {
    "buenos-aires": [
        ("obelisco-de-buenos-aires", draw_obelisco, 20),
        ("casa-rosada", draw_casa_rosada, 56),
        ("teatro-colon", draw_teatro_colon, 94),
        ("la-bombonera", draw_la_bombonera, 130),
        ("puente-de-la-mujer", draw_puente_mujer, 162),
    ]
}
