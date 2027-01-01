"""Bespoke landmark portraits for Paramaribo — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_st_peter_paul_cathedral(c, x, base):
    """Saint Peter and Paul Cathedral: one of the largest WOODEN
    cathedrals in the Americas — tall cedar-timber gothic body, the
    needle spire over the entrance tower, pointed windows throughout."""
    cedar = rgb(188, 142, 96)
    dark = rgb(148, 106, 66)
    slate = rgb(120, 112, 102)
    # tall timber nave
    c.fill_rect(x - 6, base - 10, x + 6, base, cedar)
    c.line(x - 6, base, x + 6, base, dark)
    # vertical board seams — the timber reads
    for fx in range(x - 5, x + 6, 2):
        c.line(fx, base - 9, fx, base, dark)
    # steep roof
    c.fill_poly(
        [(x - 7, base - 10), (x, base - 14), (x + 7, base - 10)],
        slate,
    )
    # pointed windows
    for wx in range(x - 4, x + 5, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 3, INK)
        c.set(wx, base - 7, INK)
    # entrance tower with the needle spire
    c.fill_rect(x - 1, base - 16, x + 1, base - 10, cedar)
    c.fill_rect(x, base - 14, x, base - 12, INK)
    c.fill_poly(
        [(x - 2, base - 16), (x, base - 23), (x + 2, base - 16)],
        slate,
    )
    c.set(x, base - 24, GOLD)


def draw_fort_zeelandia(c, x, base):
    """Fort Zeelandia: the riverside fort of Paramaribo — low brick
    ramparts with the angled bastion, white colonial officers' house
    inside, cannons toward the Suriname river."""
    brick = rgb(176, 116, 84)
    white = rgb(236, 232, 222)
    dark = rgb(136, 86, 58)
    green = rgb(88, 120, 74)
    # grass strip then low ramparts
    c.fill_rect(x - 12, base - 1, x + 12, base, green)
    c.fill_rect(x - 10, base - 4, x + 10, base - 1, brick)
    # angled bastion at the river corner
    c.fill_poly(
        [(x - 12, base - 2), (x - 10, base - 5), (x - 8, base - 2)],
        brick,
    )
    c.line(x - 10, base - 4, x + 10, base - 4, dark)
    # crenellation studs
    for wx in range(x - 8, x + 10, 3):
        c.set(wx, base - 5, brick)
    # white officers' house with dark pitched roof inside
    c.fill_rect(x - 1, base - 9, x + 6, base - 4, white)
    c.fill_poly(
        [(x - 2, base - 9), (x + 2, base - 12), (x + 7, base - 9)],
        rgb(96, 88, 78),
    )
    c.set(x + 2, base - 7, INK)
    c.set(x + 4, base - 7, INK)


def draw_neveh_shalom(c, x, base):
    """Neveh Shalom Synagogue: the white sand-floored synagogue beside
    the mosque — arched windows, small pedimented front, the Star of
    David crest, colonial restraint."""
    white = rgb(238, 234, 224)
    dark = rgb(196, 190, 178)
    c.fill_rect(x - 7, base - 8, x + 7, base, white)
    c.line(x - 7, base, x + 7, base, dark)
    # pedimented front
    c.fill_poly(
        [(x - 7, base - 8), (x, base - 12), (x + 7, base - 8)],
        white,
    )
    c.line(x - 7, base - 8, x, base - 12, dark)
    c.line(x, base - 12, x + 7, base - 8, dark)
    # the Star of David crest in the pediment — two tiny triangles
    c.fill_poly([(x - 1, base - 9), (x, base - 11), (x + 1, base - 9)], INK)
    # tall arched windows
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)
        c.set(wx, base - 6, INK)
    # central door
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_mosque_keizerstraat(c, x, base):
    """Mosque Keizerstraat: the white mosque opposite the synagogue —
    twin slender minarets, small central dome, arched colonnade,
    crescent finials."""
    white = rgb(240, 238, 230)
    dark = rgb(198, 194, 184)
    c.fill_rect(x - 7, base - 7, x + 7, base, white)
    c.line(x - 7, base, x + 7, base, dark)
    # arched colonnade across the front
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 1, INK)
        c.set(wx, base - 5, INK)
    # small central dome
    c.fill_circle(x, base - 9, 2, white)
    c.line(x, base - 11, x, base - 12, dark)
    c.set(x, base - 12, GOLD)
    # twin slender minarets with balconies
    for mx in (x - 9, x + 8):
        c.line(mx, base, mx, base - 14, white)
        c.line(mx + 1, base, mx + 1, base - 14, white)
        c.fill_rect(mx - 1, base - 9, mx + 2, base - 8, white)
        c.fill_poly(
            [(mx - 1, base - 14), (mx, base - 17), (mx + 2, base - 14)],
            dark,
        )
        c.set(mx, base - 18, GOLD)


def draw_presidential_palace_suriname(c, x, base):
    """Presidential Palace of Suriname: the white wooden colonial palace
    on the Onafhankelijkheidsplein — columned two-story verandas, dark
    hipped roof, symmetric Georgian calm."""
    white = rgb(238, 236, 228)
    dark = rgb(196, 192, 182)
    roof = rgb(108, 100, 90)
    c.fill_rect(x - 9, base - 8, x + 9, base, white)
    # hipped roof
    c.fill_poly(
        [
            (x - 10, base - 8),
            (x - 6, base - 11),
            (x + 6, base - 11),
            (x + 10, base - 8),
        ],
        roof,
    )
    # two-story veranda columns across the whole facade
    for cx in range(x - 8, x + 9, 2):
        c.line(cx, base - 7, cx, base - 4, white)
        c.line(cx, base - 3, cx, base, white)
    # veranda rail lines and the shadows behind
    c.fill_rect(x - 8, base - 6, x + 8, base - 4, rgb(160, 152, 138))
    c.fill_rect(x - 8, base - 2, x + 8, base, rgb(160, 152, 138))
    for cx in range(x - 8, x + 9, 2):
        c.line(cx, base - 6, cx, base - 4, white)
        c.line(cx, base - 2, cx, base, white)
    c.line(x - 9, base - 3, x + 9, base - 3, dark)
    # central door + gable tab
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    c.fill_poly(
        [(x - 2, base - 11), (x, base - 13), (x + 2, base - 11)],
        white,
    )


BESPOKE = {
    "paramaribo": [
        ("saint-peter-and-paul-cathedral", draw_st_peter_paul_cathedral, 20),
        ("fort-zeelandia", draw_fort_zeelandia, 56),
        ("neveh-shalom-synagogue", draw_neveh_shalom, 94),
        ("mosque-keizerstraat", draw_mosque_keizerstraat, 130),
        ("presidential-palace-of-suriname", draw_presidential_palace_suriname, 162),
    ]
}
