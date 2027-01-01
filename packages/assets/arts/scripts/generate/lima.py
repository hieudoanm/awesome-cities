"""Bespoke landmark portraits for Lima — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_huaca_pucllana(c, x, base):
    """Huaca Pucllana: the great adobe pyramid of the Lima culture — wide
    terraced platforms of small handmade mud bricks stepping upward, all
    in ochre earth tones, flat-topped."""
    adobe = rgb(196, 148, 94)
    dark = rgb(160, 116, 70)
    light = rgb(214, 168, 112)
    # five receding terraces, widest at the ground
    for i in range(5):
        tier_w = 15 - i * 3
        tier_y = base - i * 3
        c.fill_rect(x - tier_w, tier_y - 2, x + tier_w, tier_y, adobe)
        c.line(x - tier_w, tier_y - 2, x + tier_w, tier_y - 2, light)
        c.line(x - tier_w, tier_y, x + tier_w, tier_y, dark)
        # the adobe brick texture: small verticals in a running bond
        for bx in range(x - tier_w + 1 + (i % 2), x + tier_w, 3):
            c.set(bx, tier_y - 1, dark)
    # flat summit platform with a low wall
    c.fill_rect(x - 3, base - 16, x + 3, base - 14, adobe)
    c.line(x - 3, base - 16, x + 3, base - 16, light)


def draw_lima_cathedral(c, x, base):
    """Lima Cathedral: the baroque facade on the Plaza Mayor — twin
    substantial bell towers with arched openings and small domelets,
    triple-arched portico, all in warm cream stone."""
    cream = rgb(232, 216, 182)
    dark = rgb(188, 170, 136)
    slate = rgb(128, 116, 100)
    # main facade
    c.fill_rect(x - 10, base - 9, x + 10, base, cream)
    c.line(x - 10, base, x + 10, base, dark)
    # twin bell towers — substantial, with two tiers of arched openings
    for tx in (x - 10, x + 7):
        c.fill_rect(tx, base - 15, tx + 3, base, cream)
        c.line(tx, base - 15, tx, base, dark)
        c.fill_rect(tx, base - 8, tx + 1, base - 6, INK)
        c.fill_rect(tx, base - 13, tx + 1, base - 11, INK)
        # small domelet with lantern
        c.fill_circle(tx + 1, base - 17, 2, slate)
        c.set(tx + 1, base - 19, dark)
    # triple-arched portico and the choir window
    for px_ in (x - 4, x, x + 4):
        c.fill_rect(px_ - 1, base - 3, px_, base, INK)
        c.set(px_ - 1, base - 4, INK)
    c.fill_circle(x, base - 7, 1, INK)
    c.set(x, base - 7, rgb(150, 170, 196))
    # balustrade with statue studs along the roofline
    for wx in range(x - 9, x + 10, 2):
        c.set(wx, base - 10, dark)


def draw_san_francisco_lima(c, x, base):
    """Monasterio de San Francisco: Lima's yellow baroque landmark — the
    ornate carved portal, twin towers, and the deep ochre-lime wash the
    whole monastery complex wears."""
    yellow = rgb(226, 178, 96)
    dark = rgb(184, 138, 64)
    cream = rgb(240, 226, 200)
    # main facade in the signature yellow wash
    c.fill_rect(x - 9, base - 10, x + 9, base, yellow)
    c.line(x - 9, base - 10, x + 9, base - 10, dark)
    c.line(x - 9, base, x + 9, base, dark)
    # twin towers with open belfry arches and small spires
    for tx in (x - 9, x + 6):
        c.fill_rect(tx, base - 15, tx + 3, base, yellow)
        c.fill_rect(tx, base - 13, tx + 1, base - 11, INK)
        c.fill_poly(
            [(tx - 1, base - 15), (tx + 1, base - 19), (tx + 4, base - 15)],
            dark,
        )
        c.set(tx + 1, base - 20, GOLD)
    # the ornate stone portal: cream surround framing a deep arch,
    # flanked by solomonic-looking column stripes
    c.fill_rect(x - 2, base - 6, x + 2, base, cream)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 1, base - 5, INK)
    c.set(x + 1, base - 5, INK)
    c.set(x, base - 6, INK)
    c.line(x - 3, base - 1, x - 3, base - 6, dark)
    c.line(x + 3, base - 1, x + 3, base - 6, dark)
    # upper choir window and curved gable
    c.fill_rect(x - 1, base - 9, x + 1, base - 8, INK)
    c.fill_poly(
        [(x - 4, base - 10), (x, base - 13), (x + 4, base - 10)],
        yellow,
    )
    c.line(x - 4, base - 10, x, base - 13, dark)
    c.line(x, base - 13, x + 4, base - 10, dark)


def draw_estadio_nacional_peru(c, x, base):
    """Estadio Nacional del Peru: the great bowl of Peruvian football —
    continuous tier ring, the long cantilevered grandstand roof, tall
    corner floodlight pylons."""
    concrete = rgb(188, 184, 174)
    dark = rgb(148, 144, 134)
    # tier ring
    c.fill_rect(x - 15, base - 7, x + 15, base, concrete)
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    c.line(x - 15, base - 4, x + 15, base - 4, dark)
    # long flat grandstand roof cantilevered over the west side
    c.fill_rect(x - 15, base - 10, x + 5, base - 8, rgb(220, 218, 210))
    c.line(x - 15, base - 10, x + 5, base - 10, dark)
    # open east side stays low — the bowl reads through the asymmetry
    c.fill_rect(x + 8, base - 8, x + 15, base - 7, rgb(220, 218, 210))
    # corner floodlight pylons with their lamp frames
    for fx in (x - 17, x + 17):
        c.line(fx, base, fx, base - 16, dark)
        c.fill_rect(fx - 1, base - 18, fx + 1, base - 16, rgb(240, 240, 236))


def draw_palacio_gobierno(c, x, base):
    """Palacio de Gobierno of Peru: the baroque-revival government palace
    on the Plaza Mayor — long yellow facade, elaborate wooden balcony
    boxes, central pediment with the national shield."""
    yellow = rgb(230, 190, 110)
    dark = rgb(188, 148, 74)
    wood = rgb(120, 82, 46)
    # long symmetric facade, two floors
    c.fill_rect(x - 14, base - 9, x + 14, base, yellow)
    c.line(x - 14, base - 9, x + 14, base - 9, dark)
    c.line(x - 14, base, x + 14, base, dark)
    c.line(x - 14, base - 4, x + 14, base - 4, dark)
    # the famous boxed wooden balconies projecting over the first floor
    for wx in range(x - 11, x + 12, 5):
        c.fill_rect(wx, base - 8, wx + 2, base - 5, wood)
        c.fill_rect(wx, base - 7, wx + 2, base - 6, rgb(58, 42, 26))
        c.line(wx - 1, base - 5, wx + 3, base - 5, dark)
    # ground floor arched doorways
    for wx in range(x - 12, x + 13, 4):
        if abs(wx - x) < 2:
            continue
        c.set(wx, base - 2, INK)
        c.set(wx + 1, base - 2, INK)
    # central pediment rising over the middle bays
    c.fill_rect(x - 3, base - 11, x + 3, base - 9, yellow)
    c.fill_poly(
        [(x - 4, base - 11), (x, base - 14), (x + 4, base - 11)],
        yellow,
    )
    c.line(x - 4, base - 11, x, base - 14, dark)
    c.line(x, base - 14, x + 4, base - 11, dark)
    c.set(x, base - 12, GOLD)
    # the great central portal with the balcony of state above it
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.set(x, base - 4, INK)


BESPOKE = {
    "lima": [
        ("huaca-pucllana", draw_huaca_pucllana, 20),
        ("lima-cathedral", draw_lima_cathedral, 56),
        ("monasterio-de-san-francisco", draw_san_francisco_lima, 94),
        ("estadio-nacional-del-peru", draw_estadio_nacional_peru, 130),
        ("palacio-de-gobierno", draw_palacio_gobierno, 162),
    ]
}
