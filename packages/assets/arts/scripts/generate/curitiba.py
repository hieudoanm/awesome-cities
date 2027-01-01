"""Bespoke landmark portraits for Curitiba — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, rgb


def draw_arena_da_baixada(c, x, base):
    """Arena da Baixada: Curitiba's modern arena — tight rectangular bowl
    wrapped in a continuous white membrane roof, the closest thing Brazil
    has to a European football box."""
    shell = rgb(220, 216, 206)
    dark = rgb(150, 144, 132)
    concrete = rgb(186, 180, 168)
    # compact steep bowl
    c.fill_rect(x - 13, base - 8, x + 13, base, concrete)
    c.line(x - 13, base - 2, x + 13, base - 2, dark)
    c.line(x - 13, base - 4, x + 13, base - 4, dark)
    c.line(x - 13, base - 6, x + 13, base - 6, dark)
    # the continuous membrane roof wrapping all four sides
    c.fill_rect(x - 14, base - 11, x + 14, base - 9, shell)
    c.line(x - 14, base - 11, x + 14, base - 11, dark)
    c.fill_rect(x - 14, base - 9, x - 13, base, shell)
    c.fill_rect(x + 13, base - 9, x + 14, base, shell)


def draw_curitiba_cathedral(c, x, base):
    """Cathedral Basilica Minor of Our Lady of Light: Curitiba's gothic
    revival cathedral — rose brick facade, pointed central spire over the
    entrance gable, lancet windows."""
    brick = rgb(188, 140, 106)
    dark = rgb(150, 106, 76)
    c.fill_rect(x - 8, base - 8, x + 8, base, brick)
    c.fill_poly(
        [(x - 8, base - 8), (x, base - 13), (x + 8, base - 8)],
        brick,
    )
    c.line(x - 8, base - 8, x, base - 13, dark)
    c.line(x, base - 13, x + 8, base - 8, dark)
    # central spire astride the gable
    c.fill_rect(x - 1, base - 17, x + 1, base - 13, brick)
    c.fill_rect(x, base - 16, x, base - 14, INK)
    c.fill_poly(
        [(x - 2, base - 17), (x, base - 22), (x + 2, base - 17)],
        dark,
    )
    c.set(x, base - 23, GOLD)
    # lancet windows and pointed portal
    for wx in (x - 5, x + 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, INK)
        c.set(wx, base - 6, INK)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x, base - 5, INK)
    c.fill_circle(x, base - 10, 1, INK)


def draw_guaira_theatre(c, x, base):
    """Guaira Theatre: Curitiba's modernist cultural block — strong
    horizontal concrete bands, deep recessed glass seams, floating roof
    plane."""
    concrete = rgb(206, 200, 190)
    dark = rgb(164, 158, 148)
    glass = rgb(110, 140, 164)
    # stacked horizontal bands with glass seams between
    c.fill_rect(x - 10, base - 4, x + 10, base, concrete)
    c.fill_rect(x - 9, base - 6, x + 9, base - 4, glass)
    c.fill_rect(x - 10, base - 8, x + 10, base - 6, concrete)
    c.fill_rect(x - 8, base - 10, x + 8, base - 8, glass)
    # floating roof plane extending beyond the body
    c.fill_rect(x - 12, base - 12, x + 12, base - 10, concrete)
    c.line(x - 12, base - 12, x + 12, base - 12, dark)
    # entrance slit
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def draw_oscar_niemeyer_museum(c, x, base):
    """Oscar Niemeyer Museum: THE EYE — the great yellow lattice tower
    carrying a huge horizontal eye-shaped gallery pod, the most
    recognisable museum silhouette in Brazil."""
    white = rgb(236, 232, 224)
    dark = rgb(194, 190, 180)
    yellow = rgb(230, 190, 70)
    glass = rgb(60, 62, 66)
    # long low plinth gallery at ground level
    c.fill_rect(x - 12, base - 2, x + 10, base, white)
    c.line(x - 12, base - 2, x + 10, base - 2, dark)
    # the lattice support tower with yellow bracing
    c.line(x + 8, base, x + 8, base - 12, yellow)
    c.line(x + 10, base, x + 10, base - 12, yellow)
    for fy in range(base - 10, base - 1, 4):
        c.line(x + 8, fy, x + 10, fy - 2, yellow)
        c.line(x + 10, fy, x + 8, fy - 2, yellow)
    # THE EYE pod: wide flattened ellipse with the dark glass pupil band
    c.fill_circle(x, base - 13, 5, white)
    c.fill_rect(x - 8, base - 14, x + 8, base - 11, white)
    c.fill_rect(x - 6, base - 13, x + 6, base - 12, glass)


def draw_panoramic_tower(c, x, base):
    """Panoramic Tower: Curitiba's telecom needle — tapering lattice mast,
    small glazed observation drum, antenna spike."""
    steel = rgb(168, 166, 158)
    dark = rgb(128, 126, 118)
    # tapering mast
    for dy in range(20):
        spread = max(2 - dy // 10, 0)
        y = base - dy
        c.set(x - spread, y, steel)
        c.set(x + spread, y, steel)
        if dy % 4 == 0:
            c.line(x - spread, y, x + spread, y, steel)
    # observation drum
    c.fill_rect(x - 3, base - 17, x + 3, base - 14, rgb(140, 170, 192))
    c.line(x - 3, base - 17, x + 3, base - 17, dark)
    c.line(x - 3, base - 14, x + 3, base - 14, dark)
    # antenna spike
    c.line(x, base - 20, x, base - 26, dark)


BESPOKE = {
    "curitiba": [
        ("arena-da-baixada", draw_arena_da_baixada, 20),
        (
            "cathedral-basilica-minor-of-our-lady-of-light",
            draw_curitiba_cathedral,
            56,
        ),
        ("guaira-theatre", draw_guaira_theatre, 94),
        ("oscar-niemeyer-museum", draw_oscar_niemeyer_museum, 130),
        ("panoramic-tower", draw_panoramic_tower, 162),
    ]
}
