"""Bespoke landmark portraits for Santiago — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_gran_torre_santiago(c, x, base):
    """Gran Torre Santiago: South America's tallest building — the glass
    needle of the Costanera Center, a smooth tapering shaft with a slight
    vertical groove and the open lattice crown."""
    glass = rgb(148, 186, 204)
    dark = rgb(108, 148, 168)
    light = rgb(188, 216, 228)
    # tapered body: stacked rectangles narrowing upward
    widths = [
        (base - 8, 3),
        (base - 15, 3),
        (base - 21, 2),
        (base - 26, 2),
        (base - 29, 1),
    ]
    prev_y = base
    for top_y, half_w in widths:
        c.fill_rect(x - half_w, top_y, x + half_w, prev_y, glass)
        prev_y = top_y
    # vertical groove highlights — the faceted glass reads in stripes
    c.line(x - 1, base - 26, x - 1, base, light)
    c.line(x + 1, base - 26, x + 1, base, dark)
    # horizontal floor bands, subtle
    for fy in range(base - 22, base - 2, 6):
        c.line(x - 2, fy, x + 2, fy, dark)
    # open lattice crown — the signature unfinished-looking top
    c.line(x - 1, base - 29, x - 1, base - 31, light)
    c.line(x + 1, base - 29, x + 1, base - 31, light)
    c.line(x - 1, base - 31, x + 1, base - 31, light)
    c.set(x, base - 30, light)
    # podium shopping base
    c.fill_rect(x - 8, base - 3, x + 8, base, rgb(170, 178, 184))
    c.fill_rect(x - 6, base - 2, x + 6, base - 1, INK)


def draw_palacio_de_la_moneda(c, x, base):
    """Palacio de La Moneda: Chile's neoclassical seat of government —
    strictly symmetric long facade, rusticated ground floor with arched
    openings, columned central portico and pediment, low wings."""
    stone = rgb(228, 214, 188)
    dark = rgb(186, 170, 144)
    # long symmetric facade, two floors
    c.fill_rect(x - 14, base - 8, x + 14, base, stone)
    c.line(x - 14, base - 8, x + 14, base - 8, dark)
    c.line(x - 14, base - 4, x + 14, base - 4, dark)
    # rusticated ground floor: arched openings along the whole front
    for wx in range(x - 12, x + 13, 4):
        if abs(wx - x) < 2:
            continue
        c.fill_rect(wx, base - 3, wx + 1, base, INK)
        c.set(wx, base - 4, INK)
    # upper floor rectangular windows
    for wx in range(x - 11, x + 12, 4):
        c.fill_rect(wx, base - 7, wx + 1, base - 5, INK)
    # the central portico: columns rising through both floors, pediment
    c.fill_rect(x - 3, base - 10, x + 3, base - 8, stone)
    for cx in (x - 2, x, x + 2):
        c.line(cx, base - 8, cx, base, rgb(244, 234, 214))
    c.fill_poly(
        [(x - 4, base - 10), (x, base - 13), (x + 4, base - 10)],
        stone,
    )
    c.line(x - 4, base - 10, x, base - 13, dark)
    c.line(x, base - 13, x + 4, base - 10, dark)
    # deep central doorway
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # low balustrade studs on the roofline
    for wx in range(x - 13, x + 14, 3):
        c.set(wx, base - 9, dark)


def draw_santiago_metropolitan_cathedral(c, x, base):
    """Santiago Metropolitan Cathedral: the great neoclassical facade on
    the Plaza de Armas — twin substantial bell towers with arched tiers
    and the columned temple front between them."""
    stone = rgb(222, 206, 178)
    dark = rgb(180, 162, 134)
    # main body with the temple-front portico
    c.fill_rect(x - 10, base - 8, x + 10, base, stone)
    c.fill_rect(x - 5, base - 8, x + 5, base, rgb(158, 138, 108))
    for cx in (x - 4, x - 1, x + 2):
        c.line(cx, base - 8, cx, base, stone)
    c.fill_poly(
        [(x - 5, base - 8), (x, base - 13), (x + 5, base - 8)],
        stone,
    )
    c.line(x - 5, base - 8, x, base - 13, dark)
    c.line(x, base - 13, x + 5, base - 8, dark)
    # twin bell towers — two arched tiers each, small cupolas
    for tx in (x - 10, x + 7):
        c.fill_rect(tx, base - 14, tx + 3, base, stone)
        c.fill_rect(tx, base - 6, tx + 1, base - 4, INK)
        c.fill_rect(tx, base - 12, tx + 1, base - 10, INK)
        c.fill_circle(tx + 1, base - 16, 2, rgb(150, 132, 106))
        c.set(tx + 1, base - 18, GOLD)
    # central door and upper windows
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_rect(x - 1, base - 7, x + 1, base - 5, INK)


def draw_estadio_nacional_santiago(c, x, base):
    """Estadio Nacional Julio Martinez Pradanos: Chile's national stadium —
    the huge shallow concrete bowl with the distinctive curving
    cantilevered cover over the main stand."""
    concrete = rgb(186, 180, 168)
    dark = rgb(144, 138, 126)
    # the broad shallow bowl
    c.fill_rect(x - 16, base - 6, x + 16, base, concrete)
    c.line(x - 16, base - 2, x + 16, base - 2, dark)
    c.line(x - 16, base - 4, x + 16, base - 4, dark)
    # the long sweeping cantilever roof over the west stand — a flat
    # wide canopy slightly curved at the lip
    c.fill_rect(x - 14, base - 10, x + 2, base - 8, rgb(220, 214, 202))
    c.line(x - 14, base - 10, x + 2, base - 10, dark)
    c.set(x - 14, base - 11, rgb(220, 214, 202))
    c.set(x + 2, base - 11, rgb(220, 214, 202))
    # roof support masts breaking the lip line
    for mx in (x - 12, x - 7, x - 2):
        c.line(mx, base - 10, mx, base - 12, dark)
    # open side low rim
    c.fill_rect(x + 6, base - 7, x + 16, base - 6, rgb(220, 214, 202))
    # corner floodlight pylons
    for fx in (x - 18, x + 18):
        c.line(fx, base, fx, base - 15, dark)
        c.fill_rect(fx - 1, base - 17, fx + 1, base - 15, rgb(242, 240, 232))


def draw_palacio_cousino(c, x, base):
    """Palacio Cousino: the great 19th-century mansion of the Cousino
    family — French-inspired with mansard roofs, ornate window bays and
    the central projecting corps de logis."""
    ochre = rgb(216, 180, 122)
    dark = rgb(176, 140, 88)
    slate = rgb(110, 104, 96)
    # main block, two floors
    c.fill_rect(x - 10, base - 8, x + 10, base, ochre)
    c.line(x - 10, base, x + 10, base, dark)
    # mansard roofs: dark sloped caps at the ends and centre
    for rx, rw in ((x - 10, 5), (x - 2, 5), (x + 6, 5)):
        c.fill_poly(
            [
                (rx, base - 8),
                (rx + 1, base - 12),
                (rx + rw - 1, base - 12),
                (rx + rw, base - 8),
            ],
            slate,
        )
        # slate crest line
        c.line(rx + 1, base - 12, rx + rw - 1, base - 12, rgb(88, 82, 74))
    # ornate window bays: paired arched windows with light surrounds
    for wx in range(x - 8, x + 9, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 3, INK)
        c.line(wx - 1, base - 7, wx + 2, base - 7, dark)
    # ground floor arcade
    for wx in range(x - 7, x + 8, 5):
        c.set(wx, base - 1, INK)
        c.set(wx + 1, base - 1, INK)
    # central entrance with small portico
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    c.line(x - 2, base - 2, x + 2, base - 2, rgb(244, 230, 200))
    # chimney studs on the mansards
    c.set(x - 7, base - 13, dark)
    c.set(x + 8, base - 13, dark)


BESPOKE = {
    "santiago": [
        ("gran-torre-santiago", draw_gran_torre_santiago, 20),
        ("palacio-de-la-moneda", draw_palacio_de_la_moneda, 56),
        (
            "santiago-metropolitan-cathedral",
            draw_santiago_metropolitan_cathedral,
            94,
        ),
        (
            "estadio-nacional-julio-martinez-pradanos",
            draw_estadio_nacional_santiago,
            130,
        ),
        ("palacio-cousino", draw_palacio_cousino, 162),
    ]
}
