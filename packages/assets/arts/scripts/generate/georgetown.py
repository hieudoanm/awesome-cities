"""Bespoke landmark portraits for Georgetown — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_st_georges_cathedral(c, x, base):
    """St George's Cathedral, Georgetown: one of the tallest WOODEN
    churches in the world — white timber gothic, steep nave roof, the
    tall open tower with its spire over the entrance."""
    white = rgb(240, 238, 230)
    dark = rgb(198, 196, 186)
    slate = rgb(128, 122, 112)
    # steep-roofed nave
    c.fill_rect(x - 7, base - 6, x + 7, base, white)
    c.fill_poly(
        [(x - 8, base - 6), (x, base - 11), (x + 8, base - 6)],
        slate,
    )
    # lancet windows along the nave
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, INK)
        c.set(wx, base - 5, INK)
    # the tall entrance tower — open timber tiers
    c.fill_rect(x - 2, base - 14, x + 2, base - 6, white)
    c.line(x - 2, base - 10, x + 2, base - 10, dark)
    c.fill_rect(x - 1, base - 13, x, base - 11, INK)
    c.fill_rect(x - 1, base - 9, x, base - 7, INK)
    # broach spire
    c.fill_poly(
        [(x - 3, base - 14), (x, base - 21), (x + 3, base - 14)],
        slate,
    )
    c.line(x - 3, base - 14, x, base - 21, dark)
    c.line(x, base - 21, x + 3, base - 14, dark)
    c.set(x, base - 22, GOLD)


def draw_georgetown_lighthouse(c, x, base):
    """Georgetown Lighthouse: Guyana's red-and-white striped offshore
    light — tall tapered tower with bold horizontal bands, gallery and
    lantern."""
    red = rgb(192, 72, 60)
    white = rgb(238, 236, 228)
    dark = rgb(140, 134, 126)
    # tapered striped tower
    bands = [white, red, white, red, white]
    h = 4
    for i, col in enumerate(bands):
        spread = 2 if i < 2 else 1
        y0 = base - i * h - h + 1
        c.fill_rect(x - spread - 1, y0, x + spread + 1, base - i * h, col)
    # gallery + lantern
    c.fill_rect(x - 2, base - 21, x + 2, base - 20, dark)
    c.fill_rect(x - 1, base - 23, x + 1, base - 21, INK)
    c.fill_poly(
        [(x - 2, base - 23), (x, base - 25), (x + 2, base - 23)],
        red,
    )


def draw_guyana_parliament(c, x, base):
    """Parliament Building of Guyana: the white plastered colonial block —
    two-story arcaded front, central pediment, dark hipped roof."""
    white = rgb(238, 234, 224)
    dark = rgb(196, 190, 178)
    roof = rgb(112, 104, 94)
    c.fill_rect(x - 10, base - 8, x + 10, base, white)
    # hipped roof visible above the parapet
    c.fill_poly(
        [(x - 9, base - 8), (x - 6, base - 11), (x + 6, base - 11), (x + 9, base - 8)],
        roof,
    )
    # two-story arcade: ground arches + upper arches
    for wx in range(x - 8, x + 9, 3):
        c.fill_rect(wx, base - 3, wx + 1, base, INK)
        c.fill_rect(wx, base - 7, wx + 1, base - 5, INK)
        c.set(wx, base - 4, INK)
    c.line(x - 10, base - 4, x + 10, base - 4, dark)
    # central pediment tab
    c.fill_poly(
        [(x - 3, base - 8), (x, base - 11), (x + 3, base - 8)],
        white,
    )
    c.line(x - 3, base - 8, x, base - 11, dark)
    c.line(x, base - 11, x + 3, base - 8, dark)


def draw_stabroek_market(c, x, base):
    """Stabroek Market: Georgetown's great iron market hall — corrugated
    iron gables, open arched bays, and the famous clock tower fronting
    the whole composition."""
    iron = rgb(168, 162, 152)
    red = rgb(172, 84, 64)
    dark = rgb(128, 122, 112)
    cream = rgb(232, 224, 206)
    # the great iron hall — long gabled shed
    c.fill_rect(x - 12, base - 5, x + 8, base, iron)
    c.fill_poly(
        [(x - 12, base - 5), (x - 2, base - 9), (x + 8, base - 5)],
        dark,
    )
    # open arched bays
    for wx in range(x - 10, x + 7, 3):
        c.fill_rect(wx, base - 3, wx + 1, base, INK)
    # the clock tower at the front corner
    c.fill_rect(x + 9, base - 12, x + 12, base, cream)
    c.fill_circle(x + 10, base - 10, 1, INK)
    c.fill_rect(x + 9, base - 5, x + 10, base - 3, INK)
    c.fill_poly(
        [(x + 8, base - 12), (x + 10, base - 16), (x + 13, base - 12)],
        red,
    )
    c.set(x + 10, base - 17, dark)


def draw_georgetown_city_hall(c, x, base):
    """City Hall, Georgetown: the timber gothic revival fantasy — dark
    wooden facade with white trim, steep gables, pointed tower with
    decorative woodwork everywhere."""
    wood = rgb(122, 92, 64)
    trim = rgb(232, 228, 218)
    dark = rgb(88, 64, 44)
    slate = rgb(110, 104, 96)
    c.fill_rect(x - 8, base - 7, x + 8, base, wood)
    c.line(x - 8, base, x + 8, base, dark)
    # white trim edges — the stick-style timberwork
    c.line(x - 8, base - 7, x + 8, base - 7, trim)
    c.line(x - 8, base - 3, x + 8, base - 3, trim)
    # steep central gable
    c.fill_poly(
        [(x - 4, base - 7), (x, base - 12), (x + 4, base - 7)],
        wood,
    )
    c.line(x - 4, base - 7, x, base - 12, trim)
    c.line(x, base - 12, x + 4, base - 7, trim)
    # pointed corner tower
    c.fill_rect(x - 9, base - 10, x - 7, base, wood)
    c.line(x - 9, base - 10, x - 7, base - 10, trim)
    c.fill_poly(
        [(x - 10, base - 10), (x - 8, base - 15), (x - 6, base - 10)],
        slate,
    )
    c.set(x - 8, base - 16, GOLD)
    # gothic windows
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)
        c.set(wx, base - 6, INK)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


BESPOKE = {
    "georgetown": [
        ("st-george-s-cathedral", draw_st_georges_cathedral, 20),
        ("georgetown-lighthouse", draw_georgetown_lighthouse, 56),
        ("parliament-building-of-guyana", draw_guyana_parliament, 94),
        ("stabroek-market", draw_stabroek_market, 130),
        ("city-hall-georgetown", draw_georgetown_city_hall, 162),
    ]
}
