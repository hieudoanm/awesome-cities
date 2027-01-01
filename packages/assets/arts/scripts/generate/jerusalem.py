"""Bespoke landmark portraits for Jerusalem — registered into BESPOKE_LANDMARKS
by the loader at the end of generate_capitals.py.
"""

from generate_capitals import GOLD, INK, paint_dome, rgb


def draw_dome_of_the_rock(c, x, base):
    """Dome of the Rock: the golden hemisphere on its high drum, floating
    over the octagonal blue-tiled and marble arcade."""
    blue = rgb(52, 112, 160)
    bd = rgb(34, 82, 126)
    marble = rgb(232, 224, 204)
    dark = rgb(160, 148, 126)
    gold = rgb(232, 178, 48)
    gd = rgb(186, 132, 28)
    # octagonal lower arcade — chamfered corners, blue tiled upper wall,
    # pale marble lower arcade
    c.fill_rect(x - 10, base - 8, x + 10, base, marble)
    c.fill_poly(
        [(x - 10, base - 8), (x - 7, base - 10), (x + 7, base - 10),
         (x + 10, base - 8)],
        blue,
    )
    c.fill_rect(x - 8, base - 10, x + 8, base - 8, blue)
    c.line(x - 10, base - 8, x + 10, base - 8, bd)
    # repeated bright arches in the marble screen
    for wx in range(x - 8, x + 9, 4):
        c.fill_rect(wx, base - 5, wx + 1, base, INK)
        c.set(wx, base - 6, marble)
    # high drum and the great gilded dome
    c.fill_rect(x - 5, base - 13, x + 5, base - 10, marble)
    for wx in range(x - 4, x + 5, 2):
        c.line(wx, base - 12, wx, base - 11, bd)
    paint_dome(c, x, base - 13, 6, gold, gd)
    c.line(x - 3, base - 18, x + 3, base - 18, rgb(246, 210, 92))
    # finial and crescent hint
    c.line(x, base - 19, x, base - 23, GOLD)
    c.set(x - 1, base - 24, GOLD)
    c.set(x + 1, base - 24, GOLD)


def draw_western_wall_plaza_steps(c, x, base):
    """Western Wall and plaza steps: the ancient retaining wall — very large
    warm limestone ashlars in long courses, with the broad stepped plaza
    falling away in front."""
    stone = rgb(210, 184, 138)
    dark = rgb(164, 138, 98)
    light = rgb(230, 206, 158)
    # massive wall face, slightly battered inward at the top
    c.fill_poly(
        [(x - 15, base - 13), (x + 13, base - 13), (x + 15, base), (x - 15, base)],
        stone,
    )
    c.line(x - 15, base - 13, x + 13, base - 13, light)
    c.line(x - 15, base, x + 15, base, dark)
    # long ashlar courses — deliberately large blocks rather than brick-scale
    # texture; their megalithic size is the wall's signature
    for row, yy in enumerate(range(base - 11, base, 3)):
        c.line(x - 14, yy, x + 14, yy, dark)
        offset = (row % 2) * 3
        for bx in range(x - 12 + offset, x + 13, 6):
            c.line(bx, yy, bx, min(base, yy + 2), dark)
    # a few darker inset stones and the worn lower course
    c.fill_rect(x - 8, base - 5, x - 5, base - 4, rgb(184, 156, 112))
    c.fill_rect(x + 5, base - 8, x + 8, base - 7, rgb(188, 160, 114))
    c.line(x - 15, base - 2, x + 15, base - 2, dark)
    # broad plaza steps fanning outward at the foot
    for i in range(3):
        y = base - i
        c.line(x - 15 - i, y, x + 15 + i, y, light if i == 0 else dark)


def draw_holy_sepulchre(c, x, base):
    """Church of the Holy Sepulchre: the crusader facade — two great arched
    doors under paired upper windows, square bell tower at the left, and the
    rotunda's grey dome rising behind."""
    stone = rgb(198, 178, 142)
    dark = rgb(152, 132, 100)
    lead = rgb(112, 116, 116)
    ld = rgb(82, 86, 86)
    # rotunda dome looming behind the facade, offset right
    c.fill_rect(x + 2, base - 15, x + 10, base - 8, stone)
    paint_dome(c, x + 6, base - 15, 5, lead, ld)
    # smaller dome behind at the left crossing
    paint_dome(c, x - 4, base - 12, 3, lead, ld)
    # main crusader facade
    c.fill_rect(x - 9, base - 11, x + 9, base, stone)
    c.line(x - 9, base - 11, x + 9, base - 11, dark)
    # paired upper arched windows with their stone mullion
    for wx in (x - 4, x + 2):
        c.fill_rect(wx, base - 9, wx + 2, base - 6, INK)
        c.set(wx + 1, base - 9, stone)
        c.line(wx + 1, base - 8, wx + 1, base - 6, stone)
    # two great ground-floor doors — the right one famously blocked
    for wx, blocked in ((x - 5, False), (x + 2, True)):
        c.fill_rect(wx, base - 5, wx + 2, base, INK)
        c.set(wx + 1, base - 6, INK)
        if blocked:
            c.fill_rect(wx, base - 4, wx + 2, base - 1, dark)
    # cornice and weathered horizontal courses
    c.line(x - 9, base - 6, x + 9, base - 6, dark)
    c.line(x - 9, base - 2, x + 9, base - 2, dark)
    # square campanile at left, with belfry openings and small cap
    tx = x - 12
    c.fill_rect(tx - 1, base - 19, tx + 3, base, stone)
    c.line(tx - 1, base - 19, tx - 1, base, dark)
    c.fill_rect(tx, base - 16, tx + 1, base - 13, INK)
    c.fill_rect(tx + 1, base - 9, tx + 2, base - 7, INK)
    c.fill_poly([(tx - 2, base - 19), (tx + 1, base - 23), (tx + 4, base - 19)], lead)
    c.set(tx + 1, base - 24, GOLD)


def draw_tower_of_david(c, x, base):
    """Tower of David Citadel: Herodian-Mamluk stone walls and blocky corner
    towers, crowned in the popular silhouette by the Ottoman cylindrical
    minaret with its bulbous copper cap."""
    stone = rgb(194, 174, 132)
    dark = rgb(148, 128, 92)
    light = rgb(220, 198, 152)
    copper = rgb(104, 124, 106)
    # citadel curtain wall and crenellations
    c.fill_rect(x - 13, base - 9, x + 13, base, stone)
    c.line(x - 13, base - 9, x + 13, base - 9, light)
    for bx in range(x - 12, x + 13, 3):
        c.fill_rect(bx, base - 11, bx + 1, base - 9, stone)
    # blocky ancient corner towers
    for tx in (x - 12, x + 9):
        c.fill_rect(tx, base - 13, tx + 4, base, stone)
        c.line(tx + 4, base - 13, tx + 4, base, dark)
        for bx in range(tx, tx + 5, 2):
            c.set(bx, base - 14, stone)
    # slit windows and massive gate shadow
    for wx in (x - 7, x, x + 6):
        c.set(wx, base - 6, INK)
    c.fill_rect(x - 2, base - 4, x + 1, base, INK)
    c.set(x - 1, base - 5, INK)
    # slim cylindrical Ottoman minaret rising behind the walls
    mx = x + 2
    c.fill_rect(mx - 1, base - 27, mx + 1, base - 9, light)
    c.line(mx + 1, base - 27, mx + 1, base - 9, dark)
    c.line(mx - 2, base - 20, mx + 2, base - 20, stone)
    # bulbous copper cap and crescent finial
    c.fill_circle(mx, base - 29, 2, copper)
    c.fill_poly([(mx - 2, base - 28), (mx, base - 33), (mx + 2, base - 28)], copper)
    c.line(mx, base - 33, mx, base - 35, GOLD)
    c.set(mx - 1, base - 36, GOLD)
    c.set(mx + 1, base - 36, GOLD)


def draw_jaffa_gate(c, x, base):
    """Jaffa Gate: the Ottoman breach in Jerusalem's western wall — a tall
    pointed stone arch in massive crenellated ashlar, flanked by the heavy
    corner tower of the citadel side."""
    stone = rgb(202, 180, 136)
    dark = rgb(154, 132, 94)
    light = rgb(226, 204, 158)
    # long city wall masses left and right
    c.fill_rect(x - 14, base - 10, x - 4, base, stone)
    c.fill_rect(x + 4, base - 10, x + 14, base, stone)
    # thicker flanking tower at right
    c.fill_rect(x + 8, base - 14, x + 14, base, stone)
    c.line(x + 14, base - 14, x + 14, base, dark)
    # crenellated parapet across both wall and tower
    for bx in range(x - 13, x + 14, 3):
        top = base - 15 if bx >= x + 8 else base - 11
        c.set(bx, top, stone)
    # gate bay rises slightly above the wall
    c.fill_rect(x - 4, base - 12, x + 4, base, stone)
    c.line(x - 4, base - 12, x + 4, base - 12, light)
    # the tall pointed arch void — deep, narrow, unmistakably medieval
    c.fill_rect(x - 2, base - 6, x + 2, base, INK)
    c.set(x - 1, base - 7, INK)
    c.set(x + 1, base - 7, INK)
    c.set(x, base - 8, INK)
    # voussoir rim and stone courses
    c.line(x - 3, base - 7, x - 3, base, light)
    c.line(x + 3, base - 7, x + 3, base, dark)
    for yy in (base - 9, base - 5, base - 2):
        c.line(x - 14, yy, x - 4, yy, dark)
        c.line(x + 4, yy, x + 14, yy, dark)


BESPOKE = {
    "jerusalem": [
        ("dome-of-the-rock", draw_dome_of_the_rock, 20),
        ("western-wall-plaza-steps", draw_western_wall_plaza_steps, 56),
        ("church-of-the-holy-sepulchre", draw_holy_sepulchre, 92),
        ("tower-of-david-citadel", draw_tower_of_david, 128),
        ("jaffa-gate", draw_jaffa_gate, 162),
    ]
}
