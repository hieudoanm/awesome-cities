"""Bespoke landmark portraits for qingdao — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    INK,
    RED_WALL,
    TEMPLE_GREEN,
    rgb,
    stadium_bowl,
    temple_hall,
    tv_tower,
)


def draw_zhanqiao_pier_pavilion(c, x, base):
    """Zhanqiao Pier: qingdao's emblem — the long pier reaching into the bay ending
    in the octagonal huilan pavilion, green-tiled."""
    stone = rgb(200, 194, 180)
    sea = rgb(60, 110, 155)
    c.fill_rect(x - 14, base - 1, x + 14, base, sea)
    c.fill_rect(x - 12, base - 2, x + 6, base - 1, stone)
    # octagonal pavilion at the pier end
    temple_hall(c, x + 8, base - 1, 6, RED_WALL, TEMPLE_GREEN, steps=False)


def draw_st_michael_s_cathedral_qingdao(c, x, base):
    """St Michael's Cathedral Qingdao: the german romanesque twin-towered church on
    the hill — yellow walls, red copper spires."""
    cream = rgb(228, 206, 150)
    spire = rgb(170, 90, 60)
    c.fill_rect(x - 6, base - 7, x + 6, base, cream)
    for tx in (x - 6, x + 4):
        c.fill_rect(tx, base - 11, tx + 2, base, cream)
        c.fill_poly(
            [(tx - 1, base - 11), (tx + 1, base - 14), (tx + 3, base - 11)],
            spire,
        )
        c.set(tx + 1, base - 15, GOLD)
    c.fill_circle(x, base - 5, 1, INK)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)


def draw_may_fourth_square_sculpture(c, x, base):
    """May Fourth Square Sculpture: qingdao's 'wind of may' — the great red spiral
    torch twisting upward by the bay."""
    red = rgb(200, 50, 40)
    sea = rgb(72, 116, 150)
    c.fill_rect(x - 6, base - 1, x + 8, base, sea)
    # spiral ribbon twisting up — offset blocks
    offs = [0, 1, 2, 2, 1, 0, -1, -2, -2, -1]
    for i, ox in enumerate(offs):
        c.fill_rect(x + ox, base - 2 - i, x + ox + 2, base - 1 - i, red)
    c.set(x, base - 12, red)


def draw_qingdao_tv_tower(c, x, base):
    """Qingdao TV Tower: lattice tv tower — tapering shaft, observation pod, antenna."""
    tv_tower(c, x, base, 15, GREY_TILE)


def draw_qingdao_guoxin_stadium(c, x, base):
    """Qingdao Guoxin Stadium: China's first large cable-membrane stadium — sixty
    small cone-shaped white canopies ringing the concrete bowl."""
    concrete = rgb(174, 172, 162)
    dark = rgb(100, 104, 102)
    seat = rgb(62, 116, 164)
    membrane = rgb(234, 232, 222)
    grass = rgb(62, 132, 83)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, seat)
    c.fill_ellipse(x, base - 4, 8, 2, grass)
    for dx in range(-12, 13, 3):
        peak = base - 10 - (2 - abs(dx) // 5)
        c.fill_poly([(x + dx - 2, base - 7), (x + dx, peak), (x + dx + 2, base - 7)], membrane)
        c.line(x + dx, peak, x + dx, base - 7, dark)
    c.line(x - 13, base - 7, x + 13, base - 7, dark)

BESPOKE = {
    "qingdao": [
        ("zhanqiao-pier-pavilion", draw_zhanqiao_pier_pavilion, 20),
        ("st-michael-s-cathedral-qingdao", draw_st_michael_s_cathedral_qingdao, 56),
        ("may-fourth-square-sculpture", draw_may_fourth_square_sculpture, 94),
        ("qingdao-tv-tower", draw_qingdao_tv_tower, 130),
        ("qingdao-guoxin-stadium", draw_qingdao_guoxin_stadium, 162),
    ]
}
