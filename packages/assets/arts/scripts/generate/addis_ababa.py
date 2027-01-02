"""Bespoke landmark portraits for Addis Ababa — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "addis-ababa"


def draw_holy_trinity_addis(c, x, base):
    """Holy Trinity Cathedral, Addis Ababa: the imperial cathedral —
    ornate twin-towered stone facade, copper domelets, the royal tombs."""
    stone = rgb(206, 190, 160)
    dark = rgb(164, 148, 120)
    copper = rgb(108, 148, 122)
    # twin ornate towers with copper domelets
    for tx in (x - 9, x + 4):
        c.fill_rect(tx, base - 13, tx + 4, base, stone)
        c.line(tx, base - 13, tx, base, dark)
        c.line(tx + 4, base - 13, tx + 4, base, dark)
        c.fill_rect(tx + 1, base - 10, tx + 2, base - 7, INK)
        c.fill_ellipse(tx + 2, base - 13, 3, 2, copper)
        c.line(tx + 2, base - 15, tx + 2, base - 17, GOLD)
    # ornate facade — blind arcading
    c.fill_rect(x - 5, base - 10, x + 4, base, stone)
    for ax in range(x - 4, x + 4, 2):
        c.fill_rect(ax, base - 5, ax, base - 2, dark)
    c.fill_poly([(x - 5, base - 10), (x, base - 13), (x + 4, base - 10)], stone)
    # central copper dome behind
    c.fill_ellipse(x - 1, base - 10, 3, 2, copper)
    c.line(x - 1, base - 12, x - 1, base - 14, GOLD)


def draw_ethiopia_museum(c, x, base):
    """National Museum of Ethiopia: the low modernist museum — white
    block, deep entry, lucy's home."""
    white = rgb(230, 228, 220)
    dark = rgb(186, 184, 176)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    # deep central entry
    c.fill_rect(x - 1, base - 5, x + 1, base, rgb(74, 64, 52))
    # windows either side
    for wx in (x0 + 2, x0 + width - 4):
        c.fill_rect(wx, base - 4, wx + 2, base - 2, rgb(100, 128, 148))
    # flat roof slab
    c.fill_rect(x0 - 1, base - 8, x0 + width + 1, base - 7, white)
    c.line(x0 - 1, base - 8, x0 + width + 1, base - 8, dark)


def draw_menelik_palace(c, x, base):
    """Menelik Palace: the imperial compound — ornate stone-and-timber
    palace, deep veranda, steep pitched roofs."""
    stone = rgb(208, 190, 158)
    dark = rgb(166, 148, 118)
    terra = rgb(168, 98, 66)
    width = 22
    x0 = x - width // 2
    # palace mass with veranda
    c.fill_rect(x0, base - 7, x0 + width, base, stone)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    # steep pitched roofs — the imperial silhouette
    c.fill_poly([(x0 - 1, base - 7), (x, base - 13), (x0 + width + 1, base - 7)], terra)
    c.line(x0 - 1, base - 7, x, base - 13, dark)
    c.line(x, base - 13, x0 + width + 1, base - 7, dark)
    # roof dormers
    for dx in (x - 5, x + 4):
        c.fill_poly([(dx, base - 9), (dx + 1, base - 11), (dx + 3, base - 9)], terra)


def draw_meskel_monument(c, x, base):
    """Meskel Square Monument: the modernist celebration marker — tall
    white stele with the torch relief, stepped plaza base."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    # stepped plaza base
    c.fill_rect(x - 6, base - 1, x + 6, base, white)
    c.fill_rect(x - 4, base - 3, x + 4, base - 1, white)
    # tall stele — slight taper
    c.fill_poly([(x - 2, base - 3), (x - 1, base - 16), (x + 1, base - 16), (x + 2, base - 3)], white)
    c.line(x - 2, base - 3, x - 1, base - 16, dark)
    c.line(x + 2, base - 3, x + 1, base - 16, dark)
    # torch relief — the flame motif near the top
    c.fill_poly([(x - 1, base - 14), (x, base - 17), (x + 1, base - 14)], GOLD)


def draw_addis_stadium(c, x, base):
    """Addis Ababa Stadium: the 1940 italian-era concrete bowl — low open
    tiers all around, the single cantilevered roof of the main grandstand,
    athletics track ring around the pitch."""
    concrete = rgb(198, 192, 182)
    dark = rgb(150, 146, 138)
    rust = rgb(188, 106, 62)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    # open concrete tiers — stepped ring, no cover for most of the bowl
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 3, base - 5, x0 + width - 3, base - 4, dark)
    # terraced step lines of the old open seating
    for sx in range(x0 + 4, x0 + width - 3, 4):
        c.line(sx, base - 3, sx + 2, base - 3, dark)
    # the pitch and rust-coloured athletics track
    c.fill_rect(x - 7, base - 4, x + 7, base - 2, rust)
    c.fill_rect(x - 5, base - 3, x + 5, base - 2, green)
    # the one covered grandstand — its thin cantilevered roof slab
    c.fill_rect(x - 8, base - 8, x + 8, base - 7, concrete)
    c.line(x - 8, base - 8, x + 8, base - 8, dark)
    c.line(x - 8, base - 7, x - 8, base - 5, dark)
    c.line(x + 8, base - 7, x + 8, base - 5, dark)
    # small scoreboard block at the open end
    c.fill_rect(x - 13, base - 6, x - 10, base - 4, INK)


LANDMARKS = [
    ("holy-trinity-cathedral-addis-ababa", draw_holy_trinity_addis, 20),
    ("national-museum-of-ethiopia", draw_ethiopia_museum, 56),
    ("menelik-palace", draw_menelik_palace, 94),
    ("meskel-square-monument", draw_meskel_monument, 130),
    ("addis-ababa-stadium", draw_addis_stadium, 162),
]
