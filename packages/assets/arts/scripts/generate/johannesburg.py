"""Bespoke landmark portraits for Johannesburg — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import W, INK, GLASS_DARK, rgb


CITY_ID = "johannesburg"


def draw_mandela_bridge(c, x, base):
    """Nelson Mandela Bridge: two tall blue pylons with a fan of cable stays
    carrying the low deck — Johannesburg's cable-stayed landmark."""
    steel = rgb(84, 120, 172)
    dark = rgb(56, 86, 130)
    deck = rgb(120, 124, 130)
    width = 34
    x0 = x - width // 2
    # deck
    c.fill_rect(x0, base - 3, x0 + width, base - 1, deck)
    c.line(x0, base - 3, x0 + width, base - 3, INK)
    # twin pylons
    for px in (x - 7, x + 7):
        c.line(px - 1, base - 16, px - 1, base - 3, steel)
        c.line(px + 1, base - 16, px + 1, base - 3, steel)
        c.line(px - 1, base - 16, px + 1, base - 16, steel)
        c.line(px + 1, base - 16, px + 1, base - 3, dark)
        # fan of stays to the deck
        for i in range(4):
            c.line(px, base - 15 + i, px - 6 - i * 2, base - 3, steel)
            c.line(px, base - 15 + i, px + 6 + i * 2, base - 3, steel)
    # pylon cross-struts hint
    c.line(x - 7, base - 10, x + 7, base - 10, dark)

def draw_soccer_city(c, x, base):
    """Soccer City (FNB Stadium): the giant calabash — rounded earthen bowl
    with the ring of rectangular cladding panels and open top rim."""
    clay = rgb(196, 120, 72)
    dark = rgb(150, 88, 50)
    ochre = rgb(214, 152, 100)
    # solid rounded calabash profile, bottom-up
    spans = [15, 16, 17, 17, 16, 15, 13, 10]
    for i, half in enumerate(spans):
        y = base - i
        c.line(x - half, y, x + half, y, clay)
        c.line(x + half - 3, y, x + half, y, dark)
    # mottled earth-tone panels — the calabash skin patches
    for px in range(x - 12, x + 12, 5):
        c.set(px, base - 3, ochre)
        c.set(px + 1, base - 5, ochre)
        c.set(px + 2, base - 2, dark)
        c.set(px + 3, base - 6, dark)
    # open dark mouth at the rim — pitch void, then re-cap the near edge
    rim = base - len(spans) + 1
    c.fill_rect(x - 9, rim, x + 9, rim + 2, rgb(0, 0, 0, 0))
    for xx in range(x - 9, x + 10):
        for yy in range(rim, rim + 3):
            i = (yy * W + xx) * 4
            if 0 <= xx < W:
                c.pixels[i : i + 4] = b"\x00\x00\x00\x00"
    c.line(x - 9, rim, x + 9, rim, INK)
    c.line(x - 13, rim - 1, x + 13, rim - 1, dark)
    # near rim edge redrawn
    c.line(x - 10, rim + 3, x + 10, rim + 3, clay)

def draw_ponte_city(c, x, base):
    """Ponte City: the hollow-cylinder tower — a full drum of repeating
    windows with the open core hinted by the pale crown band."""
    concrete = rgb(176, 168, 156)
    dark = rgb(134, 126, 114)
    glass = rgb(70, 98, 122)
    height = 28
    top = base - height
    width = 14
    x0 = x - width // 2
    c.fill_rect(x0, top, x0 + width, base, concrete)
    c.fill_rect(x0 + width - 3, top, x0 + width, base, dark)
    # dense window grid wrapping the drum
    for wy in range(top + 2, base - 1, 3):
        for wx in range(x0 + 1, x0 + width - 1, 3):
            c.set(wx, wy, glass)
    # crown band — the sign ring that crowns the hollow core
    c.fill_rect(x0, top - 1, x0 + width, top + 1, rgb(224, 226, 230))
    c.line(x0, top - 1, x0 + width, top - 1, INK)
    c.line(x, top - 1, x, top - 3, INK)

def draw_carlton_centre(c, x, base):
    """Carlton Centre: Africa's long-time tallest office slab — broad dark
    gridded shaft with the slight shoulder setbacks near the crown."""
    concrete = rgb(112, 118, 128)
    dark = rgb(82, 88, 98)
    glass = rgb(52, 78, 102)
    height = 32
    top = base - height
    width = 12
    x0 = x - width // 2
    c.fill_rect(x0, top, x0 + width, base, concrete)
    c.fill_rect(x0 + width - 3, top, x0 + width, base, dark)
    # dense grid
    for wy in range(top + 2, base, 3):
        c.line(x0, wy, x0 + width - 1, wy, glass)
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.line(wx, top + 1, wx, base, dark)
    # crown setback + mast
    c.fill_rect(x0 + 1, top - 2, x0 + width - 1, top, dark)
    c.line(x, top - 2, x, top - 5, INK)
    # shopping arcade skirt
    c.fill_rect(x0 - 4, base - 3, x0 + width + 4, base, rgb(150, 156, 164))

def draw_hillbrow_tower(c, x, base):
    """Hillbrow Tower: Africa's tall concrete telecom tower — gently tapering
    shaft, two stacked equipment discs and the needle mast."""
    concrete = rgb(196, 192, 182)
    dark = rgb(150, 146, 136)
    height = 36
    top = base - height
    # tapering shaft
    for i in range(height - 8):
        y = base - i
        half = 3 - i // 12
        c.line(x - half, y, x + half, y, concrete)
        c.set(x + half, y, dark)
    # lower wide disc
    c.fill_rect(x - 5, top + 6, x + 5, top + 7, concrete)
    c.line(x - 5, top + 7, x + 5, top + 7, dark)
    # upper smaller disc
    c.fill_rect(x - 4, top + 2, x + 4, top + 3, concrete)
    c.line(x - 4, top + 3, x + 4, top + 3, dark)
    # glazed band between discs
    c.fill_rect(x - 2, top + 4, x + 2, top + 5, GLASS_DARK)
    # needle
    c.line(x, top + 1, x, top - 3, INK)

LANDMARKS = [
    ("nelson-mandela-bridge", draw_mandela_bridge, 24),
    ("soccer-city", draw_soccer_city, 60),
    ("ponte-city", draw_ponte_city, 96),
    ("carlton-centre", draw_carlton_centre, 128),
    ("hillbrow-tower", draw_hillbrow_tower, 162),
]
