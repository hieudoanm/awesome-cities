"""Bespoke landmark portraits for Panama City — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py. One file per city so
parallel authoring never contends over the monolith.
"""

from generate_capitals import INK, GOLD, GLASS_DARK, rgb, paint_dome


CITY_ID = "panama-city"


def draw_biomuseo(c, x, base):
    """Biomuseo: Gehry's riot of folded canopies — overlapping angular roof
    panels in red, orange, green and blue tumbling over the low hall."""
    red = rgb(204, 68, 52)
    orange = rgb(226, 138, 56)
    green = rgb(96, 158, 84)
    blue = rgb(76, 138, 190)
    width = 26
    x0 = x - width // 2
    # low glass hall beneath
    c.fill_rect(x0 + 3, base - 2, x0 + width - 3, base, rgb(210, 214, 218))
    c.line(x0 + 4, base - 1, x0 + width - 4, base - 1, GLASS_DARK)
    # tumbling folded canopy panels — overlapping tilts in bright colors
    panels = [
        (x0 + 1, base - 3, 8, 4, red),
        (x0 + 6, base - 4, 9, 5, orange),
        (x0 + 12, base - 3, 8, 4, green),
        (x0 + 17, base - 5, 8, 5, blue),
        (x0 + 8, base - 6, 7, 4, red),
        (x0 + 14, base - 7, 6, 3, orange),
    ]
    for px, py, w, tilt, col in panels:
        for i in range(w):
            y = py - int(i * tilt / w)
            c.line(px + i, y, px + i, y + 1, col)

def draw_ff_tower(c, x, base):
    """F&F Tower: Panama's corkscrew — the glass tower twisting floor by
    floor, golden-green glazing spiralling to the crown."""
    glass = rgb(138, 172, 148)
    dark = rgb(100, 134, 112)
    light = rgb(186, 210, 192)
    height = 30
    top = base - height
    width = 9
    x0 = x - width // 2
    # body with rotating floor plates — corners drift side to side
    for i in range(height):
        y = base - i
        shift = (
            int(2.5 * ((i % 12) / 12) - 1)
            if (i // 6) % 2 == 0
            else -int(2.5 * ((i % 12) / 12) - 1)
        )
        c.fill_rect(x0 + shift, y, x0 + width + shift, y, glass)
        c.line(x0 + width + shift - 2, y, x0 + width + shift, y, dark)
    # spiral glazing highlight
    for i in range(4, height, 4):
        y = base - i
        c.set(x - 2 + (i // 4) % 4, y, light)
    # crown frame + antenna
    c.fill_rect(x - 2, top - 1, x + 2, top, dark)
    c.line(x, top - 1, x, top - 4, INK)

def draw_catedral_panama(c, x, base):
    """Catedral Basílica Santa María la Antigua: casco viejo cathedral —
    white plastered facade between twin stone towers with red tiled pyramid caps."""
    white = rgb(238, 234, 224)
    dark = rgb(196, 192, 182)
    stone = rgb(186, 172, 150)
    width = 20
    x0 = x - width // 2
    # white facade with central pediment
    c.fill_rect(x0 + 4, base - 9, x0 + width - 4, base, white)
    c.fill_rect(x0 + width - 7, base - 9, x0 + width - 4, base, dark)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    for i in range(3):
        span = 3 - i
        y = base - 10 - i
        c.line(x - span, y, x + span, y, white)
    # twin stone towers — bare masonry with red tile pyramid caps
    for tx in (x0, x0 + width - 5):
        c.fill_rect(tx, base - 15, tx + 5, base, stone)
        c.line(tx + 4, base - 15, tx + 4, base, rgb(148, 134, 114))
        c.fill_rect(tx + 1, base - 13, tx + 3, base - 10, INK)
        for i in range(4):
            span = max(0, 2 - i)
            y = base - 16 - i
            c.line(tx + 2 - span, y, tx + 2 + span, y, rgb(172, 72, 52))
        c.line(tx + 2, base - 20, tx + 2, base - 21, GOLD)

def draw_panama_viejo(c, x, base):
    """Torre de Panamá Viejo: the ruined stone belltower of the first city —
    weathered grey masonry, empty arched belfry, grass-crowned broken parapet."""
    stone = rgb(172, 164, 150)
    dark = rgb(130, 122, 110)
    width = 7
    x0 = x - width // 2
    height = 20
    top = base - height
    # weathered shaft with corner stones
    c.fill_rect(x0, top, x0 + width, base, stone)
    c.fill_rect(x0 + width - 2, top, x0 + width, base, dark)
    # masonry banding — rough coursing
    for wy in range(top + 3, base, 4):
        c.line(x0, wy, x0 + width, wy, dark)
    # empty arched belfry — dark openings on two levels
    c.fill_rect(x0 + 2, top + 3, x0 + width - 3, top + 7, INK)
    c.line(x0 + width // 2, top + 3, x0 + width // 2, top + 7, stone)
    c.fill_rect(x0 + 2, top + 10, x0 + width - 3, top + 13, INK)
    # broken grass-crowned parapet — ruin tufts
    c.set(x0 + 1, top - 1, rgb(96, 140, 76))
    c.set(x0 + 4, top - 1, rgb(96, 140, 76))
    c.set(x0 + 2, top - 2, rgb(96, 140, 76))

def draw_canal_admin(c, x, base):
    """Panama Canal Administration Building: the white colonnaded hilltop
    landmark — long rotunda-fronted block with the red tiled dome."""
    white = rgb(240, 238, 232)
    dark = rgb(198, 196, 190)
    width = 26
    x0 = x - width // 2
    # long stepped wings climbing the hill
    c.fill_rect(x0, base - 4, x0 + width, base, white)
    c.fill_rect(x0 + width - 3, base - 4, x0 + width, base, dark)
    c.fill_rect(x0 + 3, base - 6, x0 + width - 3, base - 4, white)
    # columned frontispiece
    for cxn in range(x - 4, x + 5, 2):
        c.line(cxn, base - 5, cxn, base - 1, dark)
    # central block + red tiled dome — the landmark feature
    c.fill_rect(x - 4, base - 9, x + 4, base - 6, white)
    paint_dome(c, x, base - 9, 4, rgb(188, 96, 64), rgb(150, 70, 46))
    c.line(x, base - 13, x, base - 14, INK)
    # window rhythm
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.set(wx, base - 2, GLASS_DARK)

LANDMARKS = [
    ("biomuseo", draw_biomuseo, 20),
    ("f-f-tower", draw_ff_tower, 56),
    ("catedral-basilica-santa-maria-la-antigua", draw_catedral_panama, 92),
    ("torre-de-panama-viejo", draw_panama_viejo, 128),
    ("panama-canal-administration-building", draw_canal_admin, 160),
]
