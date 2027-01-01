"""Bespoke landmark portraits for Ngerulmud — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GLASS_DARK, rgb, paint_dome


CITY_ID = "ngerulmud"


def draw_palau_capitol(c, x, base):
    """Capitol of Palau: the white neoclassical complex — central domed
    block with columned portico, flanked by two open-breezeway wings."""
    white = rgb(244, 244, 240)
    dark = rgb(204, 204, 198)
    width = 30
    x0 = x - width // 2
    # wings — low colonnaded ranges
    c.fill_rect(x0, base - 5, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 5, x0 + width, base, dark)
    for cxn in range(x0 + 2, x0 + width - 2, 4):
        c.line(cxn, base - 4, cxn, base - 1, dark)
    # central block rising with portico
    c.fill_rect(x - 5, base - 9, x + 5, base - 5, white)
    c.line(x + 5, base - 9, x + 5, base - 5, dark)
    # pediment
    for i in range(3):
        span = 5 - i
        c.line(x - span, base - 10 - i, x + span, base - 10 - i, white)
    # the dome — pale green copper
    c.fill_rect(x - 3, base - 13, x + 3, base - 10, white)
    paint_dome(c, x, base - 13, 3, rgb(132, 172, 158), rgb(96, 134, 122))
    # lantern
    c.line(x, base - 16, x, base - 18, INK)

def draw_palau_bai(c, x, base):
    """Traditional Palauan bai: the great meeting house — steep gabled roof
    with overhanging ends, painted storyboard gable panels."""
    timber = rgb(150, 102, 62)
    dark = rgb(112, 72, 42)
    panel = rgb(200, 150, 92)
    width = 18
    x0 = x - width // 2
    # steep roof — tall isosceles with flared eave ends
    height = 11
    for i in range(height):
        y = base - height + i + 2
        span = int(width // 2 * (i + 1) / height)
        c.line(x - span, y, x + span, y, timber)
        c.line(x + span - 1, y, x + span, y, dark)
    # flared eave tips lifting up — the palau curve
    c.line(x0 - 1, base - 1, x0 - 2, base - 3, dark)
    c.line(x0 + width + 1, base - 1, x0 + width + 2, base - 3, dark)
    # ridge finials
    c.line(x, base - height + 1, x, base - height - 1, dark)
    # painted gable panel — the storyboard triangle
    for i in range(4):
        span = 3 - i
        y = base - 4 - i
        c.line(x - span, y, x + span, y, panel)
    c.set(x, base - 5, rgb(150, 60, 40))
    # open dark interior under the roof
    c.fill_rect(x - 5, base - 2, x + 5, base, INK)

def draw_kb_bridge(c, x, base):
    """Koror–Babeldaob (Japan–Palau Friendship) Bridge: slender concrete
    box-girder on tall paired piers, gentle haunched profile over the channel."""
    concrete = rgb(208, 204, 196)
    dark = rgb(162, 158, 150)
    width = 30
    x0 = x - width // 2
    # deck — slight arching haunch mid-span
    for xx in range(x0, x0 + width + 1):
        t = (xx - x) / (width / 2)
        lift = int(2 * (1 - t * t))
        c.line(xx, base - 6 - lift, xx, base - 5 - lift, concrete)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # tall paired piers — the deep channel spans
    for px in (x - 6, x + 6):
        c.fill_rect(px - 1, base - 4, px + 1, base, concrete)
        c.line(px + 1, base - 4, px + 1, base, dark)
    # railing posts rhythm
    for rx in range(x0, x0 + width + 1, 4):
        t = (rx - x) / (width / 2)
        lift = int(2 * (1 - t * t))
        c.set(rx, base - 7 - lift, dark)

def draw_belau_museum(c, x, base):
    """Belau National Museum: low island vernacular hall — white walls, wide
    hip roof with deep eaves, small bai-inspired gable entry."""
    white = rgb(238, 236, 228)
    roof = rgb(122, 88, 54)
    dark = rgb(150, 108, 70)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, white)
    # wide hip roof with deep eaves
    for i in range(4):
        span = width // 2 + 1 - i * 2
        y = base - 5 - i
        c.line(x - span, y, x + span, y, roof)
    # bai-style gable entry at centre
    c.fill_rect(x - 2, base - 4, x + 2, base, dark)
    for i in range(3):
        span = 2 - i
        y = base - 5 - i
        c.line(x - span, y, x + span, y, rgb(200, 150, 92))
    # windows
    for wx in (x0 + 4, x0 + width - 5):
        c.set(wx, base - 2, GLASS_DARK)

def draw_japanese_memorial(c, x, base):
    """Japanese WWII Memorial, Palau: simple white stone cenotaph — tapering
    obelisk on stepped base with the dark memorial plaque face."""
    white = rgb(232, 230, 224)
    dark = rgb(186, 184, 178)
    # stepped base
    c.fill_rect(x - 5, base - 1, x + 5, base, dark)
    c.fill_rect(x - 4, base - 2, x + 4, base - 1, white)
    c.fill_rect(x - 3, base - 3, x + 3, base - 2, white)
    # tapering obelisk
    height = 12
    for i in range(height):
        y = base - 4 - i
        half = max(0, 2 - i // 5)
        c.line(x - half, y, x + half, y, white)
        c.set(x + half, y, dark)
    # dark plaque face
    c.fill_rect(x - 1, base - 8, x + 1, base - 5, INK)
    c.line(x - 1, base - 8, x + 1, base - 8, white)

LANDMARKS = [
    ("capitol-of-palau", draw_palau_capitol, 22),
    ("bai-ra-rengarairrai", draw_palau_bai, 58),
    ("koror-babeldaob-bridge", draw_kb_bridge, 95),
    ("belau-national-museum", draw_belau_museum, 130),
    ("japanese-memorial-palau", draw_japanese_memorial, 162),
]
