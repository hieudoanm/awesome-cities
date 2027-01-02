"""Bespoke landmark portraits for Sofia — registered into BESPOKE_LANDMARKS."""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb, shade
from generate.europe_kit import mosque, orthodox, palace, stadium

CITY_ID = "sofia"


def draw_nevsky(c, x, base):
    """Alexander Nevsky Cathedral: vast neo-Byzantine cathedral with golden
    central dome and clustered cupolas."""
    stone = rgb(204, 190, 154)
    orthodox(c, x, base, stone, GOLD, domes=4)
    # dominant central golden dome emphasis
    c.fill_rect(x - 3, base - 19, x + 3, base - 15, stone)
    paint_dome(c, x, base - 19, 5, GOLD, shade(GOLD, 0.64))


def draw_ivan_vazov(c, x, base):
    """Ivan Vazov National Theatre: ochre colonnaded theater facade with broad
    pediment."""
    palace(c, x, base, rgb(204, 158, 82), width=28, height=9, columns=True, pediment=True)


def draw_banya_bashi(c, x, base):
    """Banya Bashi Mosque: Ottoman stone mosque with broad lead dome and single
    brick minaret."""
    mosque(c, x, base, rgb(184, 158, 112), minarets=1)


def draw_rotunda(c, x, base):
    """St George Rotunda: low round Roman brick cylinder with shallow dome."""
    brick = rgb(150, 82, 60)
    dark = shade(brick, 0.55)
    c.fill_rect(x - 7, base - 9, x + 7, base, brick)
    paint_dome(c, x, base - 9, 7, shade(brick, 0.78), dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, INK)
    c.line(x - 7, base, x + 7, base, dark)


def draw_vasil_levski(c, x, base):
    """Vasil Levski National Stadium: the historic bowl in borisova gradina —
    open concrete ring, blue seat sweep, athletics track apron, tall corner
    floodlight masts."""
    concrete = rgb(190, 188, 182)
    dark = rgb(148, 146, 140)
    blue = rgb(70, 110, 170)
    track = rgb(196, 120, 70)
    width = 24
    x0 = x - width // 2
    # ochre athletics track apron
    c.fill_rect(x0, base - 1, x0 + width, base, track)
    # open concrete bowl — no roof
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base - 1, concrete)
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    # blue seat sweep — the national colour band
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, blue)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, blue)
    # tall corner floodlight masts
    for px in (x0 + 2, x0 + width - 2):
        c.line(px, base - 5, px, base - 13, dark)
        c.line(px - 1, base - 13, px + 1, base - 13, INK)



BESPOKE = {
    CITY_ID: [
        ("alexander-nevsky-cathedral-sofia", draw_nevsky, 20),
        ("ivan-vazov-national-theatre", draw_ivan_vazov, 56),
        ("banya-bashi-mosque", draw_banya_bashi, 94),
        ("st-george-rotunda-sofia", draw_rotunda, 128),
        ("vasil-levski-national-stadium", draw_vasil_levski, 162),
    ]
}
