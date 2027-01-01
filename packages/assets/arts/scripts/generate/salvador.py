"""Bespoke landmark portraits for Salvador — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_farol_da_barra(c, x, base):
    """Farol da Barra: the lighthouse inside the fort at the entrance of
    the Bay of All Saints — black-and-white banded tapered tower rising
    from the stone fort walls."""
    white = rgb(238, 236, 228)
    black = rgb(56, 54, 52)
    stone = rgb(160, 148, 128)
    sea = rgb(72, 120, 158)
    # the sea and the fort wall
    c.fill_rect(x - 12, base - 1, x + 12, base, sea)
    c.fill_rect(x - 9, base - 4, x + 9, base - 1, stone)
    for wx in range(x - 8, x + 9, 3):
        c.set(wx, base - 5, stone)
    # banded lighthouse — alternating black and white hoops
    bands = [white, black, white, black, white]
    h = 3
    for i, col in enumerate(bands):
        spread = 2 if i < 2 else 1
        y0 = base - 4 - i * h - h + 1
        c.fill_rect(x - spread, y0, x + spread, y0 + h - 1, col)
    # lantern + cap
    c.fill_rect(x - 1, base - 20, x + 1, base - 18, INK)
    c.fill_poly(
        [(x - 2, base - 20), (x, base - 22), (x + 2, base - 20)],
        black,
    )


def draw_elevador_lacerda(c, x, base):
    """Elevador Lacerda: the great art deco elevator linking the upper
    and lower city — the tall white tower shaft standing free of the
    cliff, the arched viaduct reaching back to the upper city."""
    white = rgb(236, 234, 226)
    dark = rgb(194, 190, 182)
    stone = rgb(170, 160, 144)
    # the lower city ground and upper city cliff ledge
    c.fill_rect(x - 13, base - 1, x + 3, base, stone)
    c.fill_rect(x + 3, base - 10, x + 13, base - 8, stone)
    c.fill_rect(x + 3, base - 8, x + 13, base, rgb(120, 108, 92))
    # THE free-standing tower shaft — the deco landmark
    c.fill_rect(x - 2, base - 15, x + 2, base, white)
    c.line(x - 2, base - 15, x + 2, base - 15, dark)
    # deco vertical ribs
    c.line(x, base - 15, x, base, dark)
    for fy in range(base - 12, base - 2, 4):
        c.line(x - 2, fy, x + 2, fy, dark)
    # the arched viaduct from tower top back to the upper city
    c.fill_rect(x + 2, base - 12, x + 11, base - 10, white)
    for ax in range(x + 4, x + 11, 3):
        c.set(ax, base - 11, INK)
    # crown cap
    c.fill_rect(x - 3, base - 17, x + 3, base - 15, white)
    c.line(x - 3, base - 17, x + 3, base - 17, dark)


def draw_igreja_do_bonfim(c, x, base):
    """Igreja do Bonfim: Salvador's pilgrimage church — the white facade
    with twin slim towers, rococo curved gable, the church of the fitas
    ribbons."""
    white = rgb(240, 238, 230)
    dark = rgb(198, 194, 184)
    c.fill_rect(x - 8, base - 8, x + 8, base, white)
    c.line(x - 8, base, x + 8, base, dark)
    # twin slim towers with small blue-ish domed caps
    for tx in (x - 8, x + 6):
        c.fill_rect(tx, base - 13, tx + 2, base, white)
        c.fill_rect(tx, base - 11, tx + 1, base - 9, INK)
        c.fill_circle(tx + 1, base - 15, 2, rgb(140, 160, 190))
        c.set(tx + 1, base - 17, GOLD)
    # rococo curved gable — stepped ogee hint
    c.fill_poly(
        [(x - 4, base - 8), (x - 1, base - 11), (x + 1, base - 11), (x + 4, base - 8)],
        white,
    )
    c.line(x - 4, base - 8, x - 1, base - 11, dark)
    c.line(x + 1, base - 11, x + 4, base - 8, dark)
    c.set(x, base - 12, GOLD)
    # triple arched doors
    for px in (x - 4, x, x + 4):
        c.fill_rect(px - 1, base - 3, px, base, INK)
    c.fill_rect(x - 1, base - 6, x + 1, base - 5, INK)


def draw_arena_fonte_nova(c, x, base):
    """Arena Fonte Nova: Salvador's World Cup bowl — the ring wrapped in
    white membrane petals folding over the rim."""
    shell = rgb(224, 220, 210)
    dark = rgb(150, 144, 132)
    concrete = rgb(186, 180, 168)
    c.fill_rect(x - 14, base - 7, x + 14, base, concrete)
    c.line(x - 14, base - 2, x + 14, base - 2, dark)
    c.line(x - 14, base - 4, x + 14, base - 4, dark)
    # membrane petal roof — scalloped rim line
    c.fill_rect(x - 13, base - 10, x + 13, base - 8, shell)
    for px in range(x - 12, x + 13, 4):
        c.set(px, base - 11, shell)
    c.line(x - 13, base - 10, x + 13, base - 10, dark)


def draw_rio_branco_palace(c, x, base):
    """Rio Branco Palace: the colonial governor's palace of the upper
    city — long white two-story facade with blue-framed arched windows,
    hipped roof."""
    white = rgb(238, 236, 228)
    blue = rgb(110, 140, 170)
    dark = rgb(196, 192, 182)
    roof = rgb(120, 108, 92)
    c.fill_rect(x - 10, base - 8, x + 10, base, white)
    c.fill_poly(
        [
            (x - 10, base - 8),
            (x - 6, base - 11),
            (x + 6, base - 11),
            (x + 10, base - 8),
        ],
        roof,
    )
    # blue-framed arched windows, two registers
    for wx in range(x - 8, x + 9, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, blue)
        c.fill_rect(wx, base - 3, wx + 1, base - 1, blue)
        c.set(wx, base - 7, blue)
    c.line(x - 10, base - 4, x + 10, base - 4, dark)
    # central door
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


BESPOKE = {
    "salvador": [
        ("farol-da-barra", draw_farol_da_barra, 20),
        ("elevador-lacerda", draw_elevador_lacerda, 56),
        ("igreja-do-bonfim", draw_igreja_do_bonfim, 94),
        ("arena-fonte-nova", draw_arena_fonte_nova, 130),
        ("rio-branco-palace", draw_rio_branco_palace, 162),
    ]
}
