"""Bespoke landmark portraits for Karachi — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "karachi"


def draw_mazar_e_quaid(c, x, base):
    """Mazar-e-Quaid: the founder's mausoleum — the vast white marble
    cube crowned by the sweeping curved dome, pointed arches on every
    face — jinnah's resting place, karachi's white beacon."""
    marble = rgb(244, 242, 238)
    dark = rgb(198, 196, 192)
    width = 18
    x0 = x - width // 2
    # the vast white cube
    c.fill_rect(x0, base - 8, x0 + width, base, marble)
    c.line(x0, base - 8, x0 + width, base - 8, dark)
    c.line(x0, base - 8, x0, base, dark)
    c.line(x0 + width, base - 8, x0 + width, base, dark)
    # pointed arches piercing every face — the great recessed entries
    for ax in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(ax, base - 4, ax + 1, base, INK)
        c.set(ax, base - 5, INK)
    # the sweeping curved dome — the signature copper-green sweep
    c.fill_poly([(x0 + 3, base - 8), (x0 + 6, base - 12), (x0 + width - 6, base - 12), (x0 + width - 3, base - 8)], marble)
    c.line(x0 + 6, base - 12, x0 + width - 6, base - 12, dark)
    c.line(x, base - 12, x, base - 14, GOLD)


def draw_frere_hall(c, x, base):
    """Frere Hall: the venetian gothic library-hall of the raj —
    ochre stone, pointed arcades, the octagonal corner towers with
    their little spires."""
    ochre = rgb(222, 190, 140)
    dark = rgb(178, 148, 104)
    width = 16
    x0 = x - width // 2
    # gothic mass
    c.fill_rect(x0, base - 6, x0 + width, base, ochre)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # pointed arcade
    for ax in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(ax, base - 4, ax, base - 2, INK)
        c.set(ax, base - 5, INK)
    # pitched roofline
    c.fill_poly([(x0, base - 6), (x0 + width // 2, base - 9), (x0 + width, base - 6)], ochre)
    c.line(x0, base - 6, x0 + width // 2, base - 9, dark)
    c.line(x0 + width // 2, base - 9, x0 + width, base - 6, dark)
    # octagonal corner towers with little spires
    for tx in (x0 - 1, x0 + width - 1):
        c.fill_rect(tx, base - 9, tx + 1, base, ochre)
        c.fill_poly([(tx - 1, base - 9), (tx, base - 12), (tx + 2, base - 9)], rgb(100, 104, 112))


def draw_mohatta_palace(c, x, base):
    """Mohatta Palace: the pink-stone palace of clifton — rajput-mughal
    revival, domed corner chhatris, arched colonnades, the summer
    fantasy of a marwari merchant."""
    pink = rgb(214, 150, 128)
    dark = rgb(172, 112, 94)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, pink)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # arched colonnade
    for ax in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(ax, base - 3, ax, base - 1, INK)
        c.set(ax, base - 4, INK)
    # domed corner chhatris — the mughal cupolas at each corner
    for tx in (x0, x0 + width - 2):
        c.fill_rect(tx, base - 8, tx + 1, base - 6, pink)
        c.fill_ellipse(tx, base - 8, 1, 1, rgb(168, 88, 70))
        c.line(tx, base - 9, tx, base - 10, GOLD)
    # central parapet dome
    c.fill_ellipse(x, base - 6, 1, 1, rgb(168, 88, 70))


def draw_national_stadium(c, x, base):
    """National Stadium Karachi: the cricket cathedral — every enclosure
    ringed by scalloped white teflon membrane roofs, the great oval
    outfield, floodlight pylons at the rim."""
    shell = rgb(240, 240, 236)
    dark = rgb(150, 152, 148)
    concrete = rgb(196, 194, 186)
    green = rgb(96, 152, 92)
    pitch = rgb(214, 196, 150)
    # the broad cricket oval
    c.fill_ellipse(x, base - 4, 13, 4, concrete)
    c.fill_ellipse(x, base - 4, 10, 3, green)
    c.fill_rect(x - 8, base - 4, x + 8, base - 3, green)
    # the pale pitch strip square in the middle
    c.fill_rect(x - 2, base - 4, x + 2, base - 3, pitch)
    # continuous scalloped membrane ring — repeating shell arcs
    for px in range(x - 12, x + 11, 4):
        c.fill_poly([(px, base - 7), (px + 2, base - 9), (px + 4, base - 7)], shell)
        c.line(px, base - 7, px + 2, base - 9, dark)
    # twin floodlight pylons with lamp heads
    for fx in (x - 14, x + 14):
        c.line(fx, base - 4, fx, base - 13, dark)
        c.fill_rect(fx - 1, base - 15, fx + 1, base - 13, shell)
        c.set(fx, base - 14, rgb(255, 240, 180))


def draw_chaukhandi(c, x, base):
    """Chaukhandi Monument: the carved sandstone tombs of the desert
    necropolis — stacked pyramidal tiers of yellow stone, every face
    chiseled with riders and jewels."""
    sand = rgb(222, 190, 136)
    dark = rgb(178, 148, 100)
    # stacked pyramidal tiers — the chaukhandi wedding-cake form
    for tier in range(3):
        ty = base - tier * 3
        inset = tier * 2
        c.fill_rect(x - 5 + inset, ty - 2, x + 5 - inset, ty, sand)
        c.line(x - 5 + inset, ty - 2, x + 5 - inset, ty - 2, dark)
    # carved surface hint — the chiseled relief dots
    c.set(x - 2, base - 1, dark)
    c.set(x + 2, base - 1, dark)
    c.set(x, base - 4, dark)
    # small finial cap
    c.line(x, base - 8, x, base - 10, sand)


LANDMARKS = [
    ("mazar-e-quaid", draw_mazar_e_quaid, 20),
    ("frere-hall", draw_frere_hall, 56),
    ("mohatta-palace", draw_mohatta_palace, 94),
    ("national-stadium-karachi", draw_national_stadium, 130),
    ("chaukhandi-monument", draw_chaukhandi, 162),
]
