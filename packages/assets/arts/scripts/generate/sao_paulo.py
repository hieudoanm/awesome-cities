"""Bespoke landmark portraits — registered into BESPOKE_LANDMARKS by the
loader at the end of generate_capitals.py. Draw idiom: c.fill_rect/line/
set/fill_poly/fill_circle with y growing downward, base = ground line.
"""

from generate_capitals import GOLD, INK, rgb


def draw_sao_paulo_cathedral(c, x, base):
    """Sao Paulo Cathedral: neo-gothic twin spires flanking the facade —
    and the signature large green copper dome rising behind the crossing,
    which no other gothic cathedral wears."""
    stone = rgb(206, 196, 172)
    dark = rgb(166, 156, 134)
    copper = rgb(88, 148, 122)
    copper_dark = rgb(64, 116, 96)
    # nave mass
    c.fill_rect(x - 9, base - 7, x + 9, base, stone)
    c.line(x - 9, base - 7, x + 9, base - 7, dark)
    # twin spired towers
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 16, tx + 3, base, stone)
        c.line(tx, base - 16, tx, base, dark)
        c.line(tx + 3, base - 16, tx + 3, base, dark)
        c.fill_rect(tx, base - 12, tx + 1, base - 10, INK)
        c.fill_poly(
            [(tx - 1, base - 16), (tx + 1, base - 23), (tx + 4, base - 16)],
            stone,
        )
        c.line(tx + 1, base - 23, tx + 1, base - 25, dark)
    # great arched portal and rose window between the towers
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.fill_circle(x, base - 8, 2, INK)
    c.set(x, base - 8, rgb(150, 170, 196))
    # the green copper dome on its drum — the signature
    c.fill_rect(x - 3, base - 13, x + 3, base - 8, stone)
    c.fill_circle(x, base - 15, 4, copper)
    c.fill_rect(x - 4, base - 14, x + 4, base - 13, copper_dark)
    c.line(x, base - 19, x, base - 21, copper_dark)
    c.set(x, base - 22, GOLD)


def draw_obelisk_sao_paulo(c, x, base):
    """Obelisk of Sao Paulo in Ibirapuera: the tallest plain obelisk in
    Brazil — a severe tapering travertine shaft with a small stepped
    pedestal and an austere flat cap."""
    stone = rgb(216, 204, 184)
    dark = rgb(176, 162, 140)
    height = 34
    top = base - height
    # stepped pedestal
    c.fill_rect(x - 3, base - 1, x + 3, base, dark)
    c.fill_rect(x - 2, base - 3, x + 2, base - 2, stone)
    # tall plain shaft, barely tapering — the monument is austere
    for i in range(4, height - 2):
        y = base - i
        half = 2 if i < 22 else 1
        c.line(x - half, y, x + half, y, stone)
        c.set(x - half, y, dark)
        c.set(x + half, y, dark)
    # flat cap with the slightest pyramidion
    c.fill_poly([(x - 1, top + 2), (x, top), (x + 1, top + 2)], stone)


def draw_morumbi(c, x, base):
    """Estadio do Morumbi: the great concrete oval — sweeping roof ring
    floating over continuous tier bands, red-painted end caps, tall
    floodlight masts at the corners."""
    concrete = rgb(196, 192, 182)
    dark = rgb(150, 146, 136)
    red = rgb(196, 50, 44)
    # continuous tier bands
    c.fill_rect(x - 15, base - 8, x + 15, base, concrete)
    c.line(x - 15, base - 3, x + 15, base - 3, dark)
    c.line(x - 15, base - 5, x + 15, base - 5, dark)
    # the sweeping oval roof ring cantilevering over the tiers
    c.fill_poly(
        [(x - 16, base - 12), (x - 13, base - 8), (x + 13, base - 8),
         (x + 16, base - 12), (x + 14, base - 13), (x - 14, base - 13)],
        rgb(226, 224, 216),
    )
    c.line(x - 14, base - 13, x + 14, base - 13, dark)
    # red end caps — Sao Paulo FC colours
    c.fill_rect(x - 16, base - 8, x - 14, base, red)
    c.fill_rect(x + 14, base - 8, x + 16, base, red)
    # corner floodlight masts
    for fx in (x - 18, x + 18):
        c.line(fx, base, fx, base - 17, dark)
        c.fill_rect(fx - 1, base - 19, fx + 1, base - 17, rgb(240, 240, 236))


def draw_masp(c, x, base):
    """MASP: Lina Bo Bardi's icon — a glass-and-concrete body suspended in
    mid-air inside a monumental red portal frame, the entire ground floor
    left open as the famous clear span over the avenue."""
    red = rgb(202, 48, 44)
    red_dark = rgb(156, 34, 34)
    glass = rgb(168, 196, 210)
    concrete = rgb(196, 196, 190)
    # the four red legs: two massive transverse beams on two rows of pillars
    for px_ in (x - 11, x + 9):
        c.fill_rect(px_, base - 12, px_ + 2, base, red)
    # suspended body floating clear of the ground — the void is the point
    body_top = base - 17
    # upper and lower red longitudinal beams clamping the body
    c.fill_rect(x - 13, body_top, x + 13, body_top + 1, red)
    c.fill_rect(x - 13, base - 13, x + 13, base - 12, red_dark)
    # glass body between the beams with its concrete side panels
    c.fill_rect(x - 12, base - 15, x + 12, base - 14, glass)
    c.fill_rect(x - 13, base - 15, x - 12, base - 13, concrete)
    c.fill_rect(x + 12, base - 15, x + 13, base - 13, concrete)
    # glazing bar rhythm
    for wx in range(x - 10, x + 11, 3):
        c.set(wx, base - 15, rgb(220, 232, 238))


def draw_mosteiro_sao_bento(c, x, base):
    """Mosteiro de Sao Bento: the mannerist abbey church — twin squat
    ornate towers with rounded cupolas flanking a tall central gable,
    cream plaster over stone trim."""
    cream = rgb(228, 216, 190)
    dark = rgb(184, 170, 144)
    slate = rgb(120, 108, 96)
    # main facade block
    c.fill_rect(x - 10, base - 10, x + 10, base, cream)
    c.line(x - 10, base, x + 10, base, dark)
    # twin towers with arched belfry openings and cupola caps
    for tx in (x - 9, x + 6):
        c.fill_rect(tx, base - 14, tx + 3, base, cream)
        c.line(tx, base - 14, tx, base, dark)
        c.fill_rect(tx, base - 13, tx + 1, base - 11, INK)
        c.fill_circle(tx + 1, base - 16, 2, slate)
        c.set(tx + 1, base - 18, dark)
    # tall central gable with its curved mannerist silhouette
    c.fill_poly(
        [(x - 4, base - 10), (x - 3, base - 13), (x, base - 15),
         (x + 3, base - 13), (x + 4, base - 10)],
        cream,
    )
    c.line(x, base - 15, x, base - 17, dark)
    c.set(x, base - 18, GOLD)
    # great round-arched portal and the choir window above
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.set(x, base - 4, INK)
    c.fill_circle(x, base - 8, 1, INK)
    c.set(x, base - 8, rgb(150, 170, 196))

BESPOKE = {
    "sao-paulo": [
        ("sao-paulo-cathedral", draw_sao_paulo_cathedral, 20),
        ("obelisk-of-sao-paulo", draw_obelisk_sao_paulo, 56),
        ("estadio-do-morumbi", draw_morumbi, 94),
        ("sao-paulo-museum-of-art", draw_masp, 130),
        ("mosteiro-de-sao-bento", draw_mosteiro_sao_bento, 162),
    ]
}
