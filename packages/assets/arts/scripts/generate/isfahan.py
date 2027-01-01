"""Bespoke landmark portraits for Isfahan — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "isfahan"


def draw_shah_mosque(c, x, base):
    """Shah Mosque — the blue jewel of naqsh-e jahan: the great turquoise
    dome swelling on its drum, twin towering minarets rising from the
    deep pishtaq portal — half the world, they say."""
    tile = rgb(72, 148, 172)
    dark_tile = rgb(52, 116, 138)
    sand = rgb(226, 208, 172)
    dark = rgb(180, 164, 132)
    width = 18
    x0 = x - width // 2
    # the mosque mass
    c.fill_rect(x0, base - 6, x0 + width, base, sand)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # the deep pishtaq — towering tiled portal frame
    c.fill_rect(x - 2, base - 10, x + 2, base, tile)
    c.fill_rect(x - 1, base - 5, x + 1, base, INK)
    c.line(x - 2, base - 10, x + 2, base - 10, dark_tile)
    # muqarnas band at the iwan crown
    c.line(x - 1, base - 9, x + 1, base - 9, dark_tile)
    # the great turquoise dome — swelling bulbous cap
    c.fill_rect(x - 2, base - 13, x + 2, base - 10, sand)
    c.fill_ellipse(x, base - 13, 3, 2, tile)
    c.line(x - 2, base - 13, x - 2, base - 14, dark_tile)
    c.line(x + 2, base - 13, x + 2, base - 14, dark_tile)
    c.line(x, base - 15, x, base - 17, GOLD)
    # twin towering minarets flanking the pishtaq
    for tx in (x - 4, x + 3):
        c.fill_rect(tx, base - 16, tx + 1, base, tile)
        c.fill_rect(tx - 1, base - 12, tx + 2, base - 11, dark_tile)
        c.fill_poly([(tx - 1, base - 16), (tx, base - 18), (tx + 2, base - 16)], rgb(100, 104, 112))
        c.line(tx, base - 18, tx, base - 20, GOLD)


def draw_sheikh_lotfollah(c, x, base):
    """Sheikh Lotfollah Mosque: the exquisite dome-chamber — the cream-
    tiled dome that blushes pink at dusk, its arabesque medallion,
    no minarets at all — the shah's private mosque."""
    cream = rgb(232, 214, 178)
    dark = rgb(186, 170, 138)
    tile = rgb(104, 148, 148)
    width = 12
    x0 = x - width // 2
    # the simple mass — no minarets, no courtyard
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    # deep arched entry recess
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 1, base - 5, INK)
    c.set(x + 1, base - 5, INK)
    # the cream-tiled dome — the blushing dome, arabesque medallion hint
    c.fill_rect(x - 2, base - 8, x + 2, base - 6, cream)
    c.fill_ellipse(x, base - 8, 3, 2, cream)
    # arabesque medallion — the sunburst tile-work at the dome's center
    c.line(x, base - 8, x, base - 10, tile)
    c.set(x - 1, base - 9, tile)
    c.set(x + 1, base - 9, tile)
    # dark tile inscription band at the dome base
    c.line(x - 3, base - 8, x + 3, base - 8, tile)


def draw_ali_qapu(c, x, base):
    """Ali Qapu Palace: the imperial palace — the great columned talar
    veranda raised high over the square, slender wooden columns,
    the music room above."""
    sand = rgb(230, 210, 172)
    dark = rgb(184, 166, 132)
    wood = rgb(150, 104, 68)
    width = 14
    x0 = x - width // 2
    # the tall palace mass
    c.fill_rect(x0, base - 9, x0 + width, base, sand)
    c.line(x0, base - 9, x0 + width, base - 9, dark)
    c.line(x0, base - 9, x0, base, dark)
    c.line(x0 + width, base - 9, x0 + width, base, dark)
    # recessed window arcs
    for wx in range(x0 + 2, x0 + width - 1, 3):
        c.fill_rect(wx, base - 5, wx, base - 3, INK)
    # the great columned veranda — open talar atop the mass
    for px in range(x0, x0 + width + 1, 3):
        c.line(px, base - 12, px, base - 9, wood)
    # veranda roof slab
    c.fill_rect(x0 - 1, base - 13, x0 + width + 1, base - 12, sand)
    c.line(x0 - 1, base - 13, x0 + width + 1, base - 13, dark)


def draw_si_o_se_pol(c, x, base):
    """Si-o-se-pol — the bridge of thirty-three arches: the double-tiered
    safavid bridge spanning the zayandeh, arched arcades above vaulted
    piers — isfahan's evening soul."""
    brick = rgb(196, 150, 102)
    dark = rgb(158, 116, 76)
    water = rgb(96, 132, 164)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0, base - 1, x0 + width, base, water)
    # lower tier — the vaulted piers in the water
    for px in range(x0 + 1, x0 + width - 2, 3):
        c.fill_rect(px, base - 3, px + 1, base - 1, brick)
    # deck mass
    c.fill_rect(x0, base - 5, x0 + width, base - 3, brick)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # the upper arcade — the famous thirty-three arch rhythm
    for ax in range(x0 + 1, x0 + width - 2, 3):
        c.fill_rect(ax, base - 6, ax + 1, base - 5, INK)
    # arcade cap
    c.fill_rect(x0, base - 7, x0 + width, base - 6, brick)
    c.line(x0, base - 7, x0 + width, base - 7, dark)
    # kiosk pavilions at the ends
    c.fill_rect(x0 - 1, base - 9, x0 + 1, base - 7, brick)
    c.fill_rect(x0 + width - 1, base - 9, x0 + width + 1, base - 7, brick)


def draw_vank_cathedral(c, x, base):
    """Vank Cathedral: the armenian cathedral of new julfa — the
    persian-domed church: islamic dome over a christian nave,
    bell tower with its tiny spire."""
    brick = rgb(206, 162, 114)
    dark = rgb(166, 126, 84)
    tile = rgb(104, 148, 148)
    # the church mass
    c.fill_rect(x - 6, base - 6, x + 3, base, brick)
    c.line(x - 6, base - 6, x + 3, base - 6, dark)
    # the persian-style dome — islamic cap over the christian nave
    c.fill_rect(x - 3, base - 8, x - 1, base - 6, brick)
    c.fill_ellipse(x - 2, base - 8, 2, 2, tile)
    # the cross atop the dome — east meets east
    c.line(x - 2, base - 10, x - 2, base - 13, GOLD)
    c.line(x - 3, base - 12, x - 1, base - 12, GOLD)
    # arched windows
    for wx in (x - 5, x + 1):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    # the bell tower — slender, tiny spire
    tx = x + 5
    c.fill_rect(tx, base - 10, tx + 2, base, brick)
    c.line(tx, base - 10, tx, base, dark)
    c.fill_rect(tx - 1, base - 8, tx + 3, base - 7, dark)
    c.fill_poly([(tx - 1, base - 10), (tx + 1, base - 12), (tx + 3, base - 10)], rgb(100, 104, 112))


LANDMARKS = [
    ("shah-mosque-isfahan", draw_shah_mosque, 20),
    ("sheikh-lotfollah-mosque", draw_sheikh_lotfollah, 56),
    ("ali-qapu-palace", draw_ali_qapu, 94),
    ("si-o-se-pol-bridge", draw_si_o_se_pol, 130),
    ("vank-cathedral", draw_vank_cathedral, 162),
]
