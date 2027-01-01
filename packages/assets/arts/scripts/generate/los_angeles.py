"""Bespoke landmark portraits for Los Angeles — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import INK, rgb


CITY_ID = "los-angeles"


def draw_la_city_hall(c, x, base):
    """Los Angeles City Hall: the 1928 ziggurat tower — broad stepped base,
    slender classical shaft, and the tiled temple crown housing the
    Lindbergh beacon."""
    stone = rgb(228, 224, 212)
    dark = rgb(188, 184, 172)
    tile = rgb(150, 96, 72)
    # broad stepped base — the ziggurat shoulders
    c.fill_rect(x - 9, base - 4, x + 9, base, stone)
    c.fill_rect(x - 7, base - 8, x + 7, base - 4, stone)
    c.fill_rect(x - 5, base - 12, x + 5, base - 8, stone)
    for wx in range(x - 6, x + 7, 2):
        c.line(wx, base - 7, wx, base - 5, dark)
    # slender shaft with vertical striping
    c.fill_rect(x - 3, base - 30, x + 3, base - 12, stone)
    for wx in (x - 2, x, x + 2):
        c.line(wx, base - 29, wx, base - 13, dark)
    # the temple crown — columned lantern with tiled pyramidal roof
    c.fill_rect(x - 4, base - 34, x + 4, base - 30, stone)
    for wx in range(x - 3, x + 4, 2):
        c.line(wx, base - 33, wx, base - 31, INK)
    c.fill_poly([(x - 4, base - 34), (x, base - 39), (x + 4, base - 34)], tile)
    c.line(x, base - 39, x, base - 41, INK)


def draw_wilshire_grand(c, x, base):
    """Wilshire Grand Tower: the glass shaft with the signature curved
    sail-like crown — a sloping illuminated crest sweeping up to the
    spire."""
    glass = rgb(150, 184, 206)
    dark = rgb(110, 144, 166)
    light = rgb(198, 220, 232)
    height = 44
    top = base - height
    # tapered glass shaft
    for i in range(height - 8):
        y = base - i
        half = 5 - i // 12
        c.line(x - half, y, x + half, y, glass)
        if i % 5 == 0:
            c.line(x - half, y, x + half, y, dark)
    c.line(x + 5, base, x + 4, top + 8, light)
    # the sail crown — curving crest rising to the leeward side
    c.fill_poly([(x - 5, top + 8), (x - 2, top + 3), (x + 4, top + 1), (x + 4, top + 8)], light)
    c.line(x - 5, top + 8, x - 2, top + 3, dark)
    # spire
    c.line(x + 3, top + 1, x + 3, top - 3, INK)
    c.set(x + 3, top - 4, rgb(226, 96, 96))


def draw_cathedral_of_angels(c, x, base):
    """Cathedral of Our Lady of the Angels: Moneo's postmodern concrete
    fortress — massive off-white angular walls avoiding right angles, the
    tilted campanile slab, alabaster window slots."""
    concrete = rgb(216, 204, 182)
    dark = rgb(176, 164, 144)
    # angular main mass — leaning walls
    c.fill_poly([(x - 11, base), (x - 9, base - 12), (x + 6, base - 14), (x + 9, base)], concrete)
    c.line(x - 9, base - 12, x + 6, base - 14, dark)
    # alabaster window slots — thin vertical cuts
    for wx in (x - 5, x - 1, x + 3):
        c.line(wx, base - 4, wx, base - 8, rgb(240, 232, 208))
    # tilted campanile slab — the leaning bell wall
    c.fill_poly([(x + 8, base), (x + 10, base - 16), (x + 12, base - 16), (x + 11, base)], concrete)
    c.line(x + 10, base - 16, x + 12, base - 16, dark)
    c.set(x + 11, base - 13, INK)
    # entrance recess shadow
    c.fill_rect(x - 8, base - 3, x - 5, base, rgb(72, 66, 58))


def draw_griffith_observatory(c, x, base):
    """Griffith Observatory: the white art deco hilltop crown — grand
    central copper dome flanked by two smaller domes, long colonnaded
    facade between them."""
    white = rgb(232, 230, 222)
    dark = rgb(192, 190, 182)
    copper = rgb(102, 150, 128)
    cdark = rgb(76, 120, 100)
    # long low facade
    c.fill_rect(x - 13, base - 5, x + 13, base, white)
    for wx in range(x - 11, x + 12, 3):
        c.line(wx, base - 4, wx, base - 1, dark)
    # central dome on its drum — verdigris copper
    c.fill_rect(x - 3, base - 8, x + 3, base - 5, white)
    c.fill_ellipse(x, base - 8, 4, 3, copper)
    c.line(x - 3, base - 9, x + 3, base - 9, cdark)
    c.line(x, base - 11, x, base - 13, INK)
    # flanking small domes
    for dx in (x - 9, x + 9):
        c.fill_rect(dx - 2, base - 7, dx + 2, base - 5, white)
        c.fill_ellipse(dx, base - 7, 2, 2, copper)
        c.line(dx, base - 9, dx, base - 10, INK)


def draw_sixth_street_viaduct(c, x, base):
    """Sixth Street Viaduct: the ribbon of light — a rhythmic sequence of
    white concrete arches, paired ribs swooping up and over the deck in
    waves."""
    white = rgb(230, 230, 226)
    dark = rgb(190, 190, 186)
    # deck
    c.fill_rect(x - 17, base - 2, x + 17, base, rgb(88, 92, 100))
    # the arch sequence — five paired swoops, heights alternating
    for i, ax in enumerate((x - 14, x - 7, x, x + 7, x + 14)):
        h = 8 if i % 2 == 0 else 6
        # parabolic arch rib — connected segments so the swoop reads solid
        px, py = ax - 3, base - 2
        for t10 in range(1, 11):
            t = t10 / 10.0
            rx = int(round(ax - 3 + t * 6))
            ry = int(round(base - 2 - h * (1 - (2 * t - 1) ** 2)))
            c.line(px, py, rx, ry, white)
            px, py = rx, ry
        # slender pylon where ribs meet the deck
        c.line(ax, base - 2, ax, base - h - 2, white)
    # deck railing
    c.line(x - 17, base - 3, x + 17, base - 3, dark)


LANDMARKS = [
    ("los-angeles-city-hall", draw_la_city_hall, 20),
    ("wilshire-grand-tower", draw_wilshire_grand, 56),
    ("cathedral-of-our-lady-of-the-angels", draw_cathedral_of_angels, 94),
    ("griffith-observatory", draw_griffith_observatory, 130),
    ("sixth-street-viaduct-bridge", draw_sixth_street_viaduct, 162),
]
