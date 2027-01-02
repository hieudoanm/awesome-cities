"""Bespoke landmark portraits for Konya — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "konya"


def draw_mevlana_museum(c, x, base):
    """Mevlana Museum — the green dome of rumi: the turquoise-glazed
    conical tomb cap soaring above the seljuk shrine, the whirling
    dervishes' lodge — konya's soul, unmistakable."""
    stone = rgb(220, 206, 180)
    dark = rgb(178, 164, 140)
    green = rgb(54, 148, 104)
    dark_green = rgb(38, 112, 78)
    # the seljuk shrine mass — domed halls around the tomb
    c.fill_rect(x - 7, base - 5, x + 7, base, stone)
    c.line(x - 7, base - 5, x + 7, base - 5, dark)
    # small lead domes across the hall roofs
    lead = rgb(110, 116, 124)
    for dx in (x - 5, x - 2, x + 3, x + 6):
        c.fill_ellipse(dx, base - 5, 1, 1, lead)
    # the green conical cap — the tall fluted cone over rumi's tomb
    c.fill_rect(x, base - 9, x + 2, base - 5, stone)
    c.fill_poly([(x - 1, base - 9), (x + 1, base - 16), (x + 3, base - 9)], green)
    c.line(x + 1, base - 16, x + 1, base - 9, dark_green)
    c.line(x + 1, base - 16, x + 1, base - 18, GOLD)
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)


def draw_ince_minaret(c, x, base):
    """Ince Minaret Mosque — the slender minaret: the seljuk medrese
    with its carved stone portal — the deeply recessed muqarnas niche
    framed by seljuk ornament, and the slim brick minaret stub."""
    stone = rgb(214, 198, 170)
    dark = rgb(172, 156, 130)
    brick = rgb(166, 88, 58)
    # the medrese mass
    c.fill_rect(x - 6, base - 6, x + 5, base, stone)
    c.line(x - 6, base - 6, x + 5, base - 6, dark)
    # the great carved portal — deeply recessed stepped niche
    c.fill_rect(x - 2, base - 8, x + 1, base, stone)
    c.fill_rect(x - 1, base - 7, x, base, INK)
    # muqarnas carving lines — the niche steps
    for ly in range(base - 7, base - 4):
        c.set(x - 2, ly, dark)
        c.set(x + 1, ly, dark)
    c.line(x - 2, base - 8, x + 1, base - 8, dark)
    # the slender brick minaret — tall shaft beside the portal
    tx = x + 4
    c.fill_rect(tx, base - 13, tx + 1, base, brick)
    c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
    c.fill_poly([(tx - 1, base - 13), (tx, base - 16), (tx + 2, base - 13)], rgb(100, 104, 112))


def draw_selimiye_konya(c, x, base):
    """Selimiye Mosque Konya: the classical ottoman mosque beside the
    mevlana shrine — lead dome on drum, twin pencil minarets."""
    cream = rgb(238, 234, 224)
    dark = rgb(192, 188, 178)
    lead = rgb(110, 116, 124)
    c.fill_rect(x - 8, base - 6, x + 8, base, cream)
    c.line(x - 8, base - 6, x + 8, base - 6, dark)
    c.fill_ellipse(x - 4, base - 6, 2, 2, lead)
    c.fill_ellipse(x + 4, base - 6, 2, 2, lead)
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, cream)
    c.fill_ellipse(x, base - 8, 3, 2, lead)
    c.line(x, base - 10, x, base - 12, GOLD)
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 14, tx + 1, base, cream)
        c.fill_rect(tx - 1, base - 10, tx + 2, base - 9, dark)
        c.fill_poly([(tx - 1, base - 14), (tx, base - 17), (tx + 2, base - 14)], lead)


def draw_konya_stadium(c, x, base):
    """Konya Büyükşehir Stadium: the 2014 all-covered modern arena — continuous
    white translucent shell undulating over the full ring, green seams."""
    white = rgb(238, 240, 240)
    dark = rgb(186, 190, 192)
    green = rgb(90, 140, 100)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(110, 118, 120))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    # undulating shell — the full-coverage roof with a wave crest line
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width // 2, base - 9, dark)
    c.line(x0 + width // 2, base - 9, x0 + width - 2, base - 8, dark)
    c.set(x, base - 9, dark)
    # green seam accents — seljuk-green cladding panels
    for px in range(x0 + 4, x0 + width - 2, 6):
        c.line(px, base - 3, px, base - 2, green)

def draw_alaeddin_mosque(c, x, base):
    """Alaeddin Mosque: the seljuk sultans' mosque on its citadel
    hill — the long prayer hall under the flat timber roof, the
    angled brick minaret, forest of columns within."""
    stone = rgb(206, 190, 160)
    dark = rgb(166, 150, 122)
    brick = rgb(166, 88, 58)
    terra = rgb(150, 92, 62)
    width = 18
    x0 = x - width // 2
    # hill footing
    c.fill_poly([(x0 - 1, base), (x0 + 2, base - 2), (x0 + width - 2, base - 2), (x0 + width + 1, base)], rgb(150, 138, 118))
    # the long prayer hall — low broad seljuk mass
    c.fill_rect(x0, base - 6, x0 + width, base - 2, stone)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # flat timber roof with a slight slope — the seljuk profile
    c.fill_poly([(x0 - 1, base - 6), (x0 + width + 1, base - 6), (x0 + width, base - 8), (x0, base - 8)], terra)
    # arched window slots
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    # the angled brick minaret — short and ancient
    tx = x0 + width - 2
    c.fill_rect(tx, base - 11, tx + 1, base - 6, brick)
    c.fill_poly([(tx - 1, base - 11), (tx, base - 13), (tx + 2, base - 11)], rgb(100, 104, 112))


LANDMARKS = [
    ("mevlana-museum-mausoleum", draw_mevlana_museum, 20),
    ("ince-minaret-mosque", draw_ince_minaret, 56),
    ("selimiye-mosque-konya", draw_selimiye_konya, 94),
    ("konya-stadium", draw_konya_stadium, 130),
    ("alaeddin-mosque", draw_alaeddin_mosque, 162),
]
