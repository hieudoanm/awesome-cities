"""Bespoke landmark portraits for ulaanbaatar — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    STONE,
    hip_roof,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_gandan_monastery(c, x, base):
    """Gandan Monastery: ulaanbaatar's great megit janraisig temple — white walls,
    gilt roof tiers, mongolian-tibetan massing."""
    white = rgb(238, 236, 228)
    gold_roof = rgb(214, 172, 60)
    c.fill_rect(x - 7, base - 5, x + 7, base, white)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    hip_roof(c, x - 8, x + 8, base - 5, 3, gold_roof)
    hip_roof(c, x - 5, x + 5, base - 8, 2, gold_roof)
    c.set(x, base - 10, GOLD)


def draw_zaisan_memorial(c, x, base):
    """Zaisan Memorial: the circular soviet-mongol friendship monument on its hill
    south of the city — ring wall with the mosaic frieze."""
    stone = rgb(214, 206, 192)
    dark = rgb(172, 164, 150)
    hill = rgb(108, 130, 88)
    c.fill_poly(
        [(x - 9, base), (x, base - 4), (x + 9, base)],
        hill,
    )
    # ring monument on the hilltop
    c.fill_rect(x - 4, base - 8, x + 4, base - 4, stone)
    for dx in range(-4, 5, 2):
        c.set(x + dx, base - 9, stone)
    c.line(x - 4, base - 7, x + 4, base - 7, dark)
    c.fill_rect(x - 1, base - 11, x + 1, base - 9, stone)
    c.set(x, base - 12, GOLD)


def draw_choijin_lama_temple_museum(c, x, base):
    """Choijin Lama Temple Museum: blue-brick manchu temples under green glazed
    tile roofs, animal figures riding the roof spines, white perimeter wall."""
    brick = rgb(136, 148, 158)
    dark = rgb(96, 106, 116)
    green_tile = rgb(84, 140, 110)
    width = 20
    x0 = x - width // 2
    # white perimeter wall with the gate gap
    c.fill_rect(x0, base - 2, x0 + width, base, rgb(232, 228, 218))
    c.fill_rect(x - 2, base - 2, x + 2, base, brick)
    # main temple — blue brick body, green tile hip roof
    c.fill_rect(x - 5, base - 7, x + 5, base - 2, brick)
    for wx in (x - 3, x, x + 3):
        c.set(wx, base - 4, dark)
    hip_roof(c, x - 6, x + 6, base - 7, 3, green_tile)
    # animal ornaments riding the spine ends
    c.set(x - 5, base - 9, GOLD)
    c.set(x + 5, base - 9, GOLD)
    c.set(x, base - 10, GOLD)
    # flanking smaller temple roofs — the five-temple complex
    hip_roof(c, x - 10, x - 7, base - 5, 2, green_tile)
    hip_roof(c, x + 7, x + 10, base - 5, 2, green_tile)


def draw_bogd_khan_palace(c, x, base):
    """Bogd Khan Palace: the peace gate — eight pillars carrying seven terraced
    green-glazed roofs, built without a single nail, bright painted beams."""
    red = rgb(178, 60, 42)
    green_tile = rgb(84, 140, 110)
    dark = rgb(60, 96, 76)
    width = 16
    x0 = x - width // 2
    # the eight red pillars
    for px in range(x0 + 1, x0 + width, 3):
        c.fill_rect(px, base - 7, px, base, red)
    # painted beam bands — blue and gold friezes between the pillars
    c.line(x0, base - 6, x0 + width, base - 6, rgb(72, 106, 164))
    c.line(x0, base - 4, x0 + width, base - 4, GOLD)
    # seven terraced roof layers stepping inward as they rise
    for i, (spread, lift) in enumerate(((8, 7), (7, 9), (6, 10), (5, 12), (4, 13), (3, 15), (2, 16))):
        c.fill_rect(x - spread, base - lift, x + spread, base - lift, green_tile)
        c.set(x - spread - 1, base - lift, green_tile)
        c.set(x + spread + 1, base - lift, green_tile)
    c.set(x, base - 17, GOLD)


def draw_national_stadium_ulaanbaatar(c, x, base):
    """National Stadium Ulaanbaatar: the 1958 concrete athletics oval — low open
    tiers all around, modest roofed grandstand, tall slim floodlight masts."""
    concrete = rgb(204, 200, 192)
    dark = rgb(150, 148, 142)
    green = rgb(90, 148, 88)
    width = 27
    x0 = x - width // 2
    # the low open oval bowl
    c.fill_ellipse(x, base - 3, 13, 3, concrete)
    c.fill_rect(x0 + 1, base - 4, x0 + width - 1, base, concrete)
    c.fill_ellipse(x, base - 3, 9, 2, green)
    c.fill_rect(x - 9, base - 3, x + 9, base - 1, green)
    c.line(x0 + 1, base - 2, x0 + width - 1, base - 2, dark)
    # the modest roofed grandstand on the west side
    c.fill_rect(x - 6, base - 7, x + 6, base - 6, concrete)
    c.line(x - 6, base - 7, x + 6, base - 7, dark)
    c.line(x - 6, base - 6, x - 6, base - 4, dark)
    c.line(x + 6, base - 6, x + 6, base - 4, dark)
    # four slim floodlight masts at the corners
    for fx in (x - 12, x - 7, x + 7, x + 12):
        c.line(fx, base - 4, fx, base - 12, dark)
        c.set(fx, base - 12, rgb(255, 240, 180))


BESPOKE = {
    "ulaanbaatar": [
        ("gandan-monastery", draw_gandan_monastery, 20),
        ("zaisan-memorial", draw_zaisan_memorial, 56),
        ("choijin-lama-temple-museum", draw_choijin_lama_temple_museum, 94),
        ("bogd-khan-palace", draw_bogd_khan_palace, 130),
        ("national-stadium-ulaanbaatar", draw_national_stadium_ulaanbaatar, 162),
    ]
}
