"""Bespoke landmark portraits for puning — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, INK, hip_roof, rgb


def draw_puning_museum(c, x, base):
    """Puning Museum: the chaoshan county city's museum — pale hall with
    the swallowtail ridge profile of teochew craft, grey tile banding."""
    stone = rgb(214, 208, 196)
    dark = rgb(156, 150, 138)
    roof = rgb(96, 96, 92)
    width = 18
    x0 = x - width // 2
    # pale hall mass
    c.fill_rect(x0 + 1, base - 4, x0 + width - 1, base, stone)
    for wy in range(base - 3, base, 2):
        c.line(x0 + 1, wy, x0 + width - 1, wy, dark)
    # recessed dark entry
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # chaoshan swallowtail roofline — curved ridge with sharply lifted ends
    c.fill_rect(x0, base - 6, x0 + width, base - 4, roof)
    c.fill_poly([(x0, base - 6), (x0 - 1, base - 8), (x0 + 2, base - 6)], roof)
    c.fill_poly([(x0 + width, base - 6), (x0 + width + 1, base - 8), (x0 + width - 2, base - 6)], roof)
    c.line(x0 + 3, base - 6, x0 + width - 3, base - 6, rgb(214, 172, 60))


def draw_puning_stadium(c, x, base):
    """Puning Stadium: the liusha county ground — compact concrete bowl,
    green seats, small covered grandstand with upturned canopy edges."""
    concrete = rgb(202, 198, 190)
    dark = rgb(146, 144, 138)
    green_seat = rgb(96, 150, 96)
    shell = rgb(238, 238, 232)
    green = rgb(90, 148, 88)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 3, base - 5, x0 + width - 3, base - 4, green_seat)
    c.fill_rect(x - 5, base - 3, x + 5, base - 1, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # small canopy with lifted ends — a southern chinese flourish
    c.fill_rect(x - 6, base - 8, x + 6, base - 7, shell)
    c.set(x - 7, base - 9, shell)
    c.set(x + 7, base - 9, shell)
    c.line(x - 6, base - 8, x + 6, base - 8, dark)
    # single pair of light poles
    for fx in (x - 11, x + 11):
        c.line(fx, base - 4, fx, base - 10, dark)
        c.set(fx, base - 10, rgb(255, 240, 180))


def draw_puning_confucius_temple(c, x, base):
    """Puning Confucius Temple: the chaoshan xuegong — red walls behind
    golden-green ceramic ridge ornament, swallowtail eaves of the teochew
    tradition, stone drum pairs at the gate."""
    red = rgb(178, 60, 42)
    dark = rgb(120, 42, 30)
    roof = rgb(84, 140, 110)
    gold = rgb(214, 172, 60)
    stone = rgb(196, 190, 178)
    width = 15
    x0 = x - width // 2
    # red walled hall
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, red)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # column shading
    for cx in range(x0 + 3, x0 + width - 2, 3):
        c.line(cx, base - 5, cx, base, dark)
    # green ceramic roof with golden ridge and sharp swallowtail ends
    hip_roof(c, x0, x0 + width, base - 5, 2, roof)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, gold)
    c.set(x0, base - 8, roof)
    c.set(x0 + width, base - 8, roof)
    c.set(x0 - 1, base - 9, roof)
    c.set(x0 + width + 1, base - 9, roof)
    # stone drum pairs at the entrance steps
    c.set(x - 3, base, stone)
    c.set(x + 3, base, stone)


def draw_puning_mosque(c, x, base):
    """Puning Mosque: the small chaoshan mosque — whitewashed prayer hall,
    modest green dome, one slender white minaret with green cap and
    balcony."""
    white = rgb(236, 234, 226)
    dark = rgb(170, 168, 160)
    green = rgb(74, 132, 96)
    width = 13
    x0 = x - width // 2
    # whitewashed hall with pointed-arch windows
    c.fill_rect(x0 + 1, base - 4, x0 + width - 1, base, white)
    for wx in range(x0 + 2, x0 + width - 3, 3):
        c.fill_rect(wx, base - 3, wx + 1, base - 1, INK)
        c.set(wx, base - 4, INK)
    c.line(x0 + 1, base - 4, x0 + width - 1, base - 4, dark)
    # modest green dome on the roofline centre
    c.fill_ellipse(x, base - 5, 2, 2, green)
    c.line(x, base - 7, x, base - 8, GOLD)
    # one slender minaret with balcony and green cap
    c.fill_rect(x0 + width, base - 9, x0 + width + 1, base, white)
    c.line(x0 + width - 1, base - 7, x0 + width + 2, base - 7, dark)
    c.fill_poly([(x0 + width - 1, base - 9), (x0 + width, base - 12), (x0 + width + 2, base - 9)], green)
    c.set(x0 + width, base - 12, GOLD)


def draw_puning_church(c, x, base):
    """Puning Church: the teochew protestant church — white rendered nave,
    single slim steeple with red cross, blue-tinted window band."""
    white = rgb(236, 234, 226)
    dark = rgb(170, 168, 160)
    glass = rgb(108, 142, 160)
    red = rgb(196, 52, 40)
    roof = rgb(96, 96, 92)
    width = 12
    x0 = x - width // 2
    # white nave with pitched roof
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, white)
    c.fill_poly([(x0 + 2, base - 5), (x, base - 8), (x0 + width - 2, base - 5)], white)
    c.line(x0 + 2, base - 5, x, base - 8, dark)
    c.line(x, base - 8, x0 + width - 2, base - 5, dark)
    # blue-tinted window band
    c.fill_rect(x0 + 3, base - 3, x0 + width - 3, base - 2, glass)
    # slim steeple rising from the front with red cross
    c.fill_rect(x0, base - 9, x0 + 2, base, white)
    c.fill_poly([(x0 - 1, base - 9), (x0 + 1, base - 12), (x0 + 3, base - 9)], roof)
    c.line(x0 + 1, base - 12, x0 + 1, base - 14, red)
    c.line(x0, base - 13, x0 + 2, base - 13, red)


BESPOKE = {
    "puning": [
        ("puning-museum", draw_puning_museum, 20),
        ("puning-stadium", draw_puning_stadium, 56),
        ("puning-confucius-temple", draw_puning_confucius_temple, 94),
        ("puning-mosque", draw_puning_mosque, 130),
        ("puning-church", draw_puning_church, 162),
    ]
}
