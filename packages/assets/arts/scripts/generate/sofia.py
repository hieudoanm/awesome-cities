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
    """Vasil Levski National Stadium: broad open athletics bowl with low concrete rim."""
    stadium(c, x, base, rgb(170, 164, 148), fins=True)


BESPOKE = {
    CITY_ID: [
        ("alexander-nevsky-cathedral-sofia", draw_nevsky, 20),
        ("ivan-vazov-national-theatre", draw_ivan_vazov, 56),
        ("banya-bashi-mosque", draw_banya_bashi, 94),
        ("st-george-rotunda-sofia", draw_rotunda, 128),
        ("vasil-levski-national-stadium", draw_vasil_levski, 162),
    ]
}
