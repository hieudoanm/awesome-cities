"""Bespoke landmark portraits for incheon — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    INK,
    lighthouse,
    office_slab,
    rgb,
    stadium_bowl,
    tower_block,
)


def draw_incheon_bridge(c, x, base):
    """Incheon Bridge: the long cable-stayed crossing to the airport island —
    inverted-Y pylons, very low flat deck profile."""
    white = rgb(224, 224, 218)
    cable = rgb(160, 162, 168)
    water = rgb(72, 116, 150)
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    c.fill_rect(x - 14, base - 2, x + 14, base - 1, rgb(150, 146, 140))
    # inverted-Y pylons
    for tx in (x - 8, x + 8):
        c.line(tx, base - 2, tx, base - 12, white)
        c.line(tx - 1, base - 8, tx, base - 12, white)
        c.line(tx + 1, base - 8, tx, base - 12, white)
        for i in range(3):
            c.line(tx - 6 + i, base - 2, tx, base - 7 - i * 2, cable)
            c.line(tx + 6 - i, base - 2, tx, base - 7 - i * 2, cable)


def draw_jeondeungsa(c, x, base):
    """Jeondeungsa: the ancient island temple of ganghwa — timber hall on a
    high granite platform, stone pagoda sentinel, gnarled by a millennium."""
    timber = rgb(150, 100, 60)
    dark = rgb(112, 74, 44)
    granite = rgb(160, 158, 152)
    roof = rgb(80, 82, 88)
    # high granite platform — massive battered stone base
    c.fill_poly([(x - 7, base), (x - 5, base - 3), (x + 5, base - 3), (x + 7, base)], granite)
    c.line(x - 7, base, x - 5, base - 3, dark)
    # timber hall — modest and ancient
    c.fill_rect(x - 4, base - 6, x + 4, base - 3, timber)
    c.line(x - 4, base - 6, x + 4, base - 6, dark)
    # wide low roof with heavy eaves
    c.fill_poly([(x - 6, base - 6), (x - 4, base - 9), (x + 4, base - 9), (x + 6, base - 6)], roof)
    c.line(x - 6, base - 6, x - 4, base - 9, INK)
    c.line(x + 4, base - 9, x + 6, base - 6, INK)
    # stone pagoda sentinel beside the hall
    c.fill_rect(x + 6, base - 4, x + 7, base, granite)
    c.fill_rect(x + 6, base - 6, x + 7, base - 4, granite)
    c.line(x + 6, base - 6, x + 8, base - 6, dark)


def draw_incheon_munhak_stadium(c, x, base):
    """Incheon Munhak Stadium: the 2002 world cup arena — twin offset wing
    canopies swooping over the side stands like breaking waves."""
    white = rgb(232, 234, 236)
    dark = rgb(176, 180, 184)
    width = 26
    x0 = x - width // 2
    # low ring
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, rgb(140, 146, 152))
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    # twin wing canopies — one curling high left, one lower right
    c.fill_poly([(x0 + 2, base - 4), (x0 + 3, base - 10), (x0 + 13, base - 7), (x0 + 12, base - 4)], white)
    c.line(x0 + 3, base - 10, x0 + 13, base - 7, dark)
    c.fill_poly([(x0 + width - 2, base - 4), (x0 + width - 3, base - 8), (x0 + width - 12, base - 6), (x0 + width - 12, base - 4)], white)
    c.line(x0 + width - 3, base - 8, x0 + width - 12, base - 6, dark)


def draw_wolmido_lighthouse(c, x, base):
    """Wolmido Lighthouse: the west-sea beacon — white tower with red cap on
    the rocky causeway shore, wave-cut base."""
    white = rgb(244, 242, 236)
    red = rgb(190, 60, 50)
    dark = rgb(198, 196, 190)
    rock = rgb(110, 104, 96)
    sea = rgb(70, 110, 148)
    # sea + wave-cut rock base
    c.fill_rect(x - 6, base - 1, x + 6, base, sea)
    c.fill_poly([(x - 3, base - 1), (x - 2, base - 2), (x + 2, base - 2), (x + 3, base - 1)], rock)
    # the white tower — clean tapering shaft
    c.fill_poly([(x - 1, base - 2), (x - 1, base - 12), (x + 1, base - 12), (x + 1, base - 2)], white)
    c.line(x - 1, base - 2, x - 1, base - 12, dark)
    c.line(x + 1, base - 2, x + 1, base - 12, dark)
    # red cap — lantern room and gallery
    c.fill_rect(x - 2, base - 14, x + 2, base - 12, red)
    c.fill_poly([(x - 2, base - 14), (x, base - 16), (x + 2, base - 14)], red)


def draw_incheon_city_hall_tower(c, x, base):
    """Incheon City Hall: the civic glass slab — curved curtain-wall blade
    with horizontal banding, low civic annex wing."""
    glass = rgb(120, 170, 200)
    dark = rgb(84, 130, 160)
    white = rgb(230, 232, 234)
    # curved blade tower — leaning glass crescent
    c.fill_poly([(x - 2, base), (x - 3, base - 14), (x + 1, base - 14), (x + 3, base)], glass)
    c.line(x - 3, base - 14, x + 1, base - 14, dark)
    # horizontal banding up the blade
    for yy in range(base - 12, base, 3):
        c.line(x - 2, yy, x + 2, yy, dark)
    # low civic annex — horizontal white wing at the foot
    c.fill_rect(x + 3, base - 3, x + 8, base, white)
    c.line(x + 3, base - 3, x + 8, base - 3, dark)



BESPOKE = {
    "incheon": [
        ("incheon-bridge", draw_incheon_bridge, 20),
        ("jeondeungsa", draw_jeondeungsa, 56),
        ("incheon-munhak-stadium", draw_incheon_munhak_stadium, 94),
        ("wolmido-lighthouse", draw_wolmido_lighthouse, 130),
        ("incheon-city-hall-tower", draw_incheon_city_hall_tower, 162),
    ]
}
