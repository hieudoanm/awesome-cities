"""Bespoke landmark portraits for Ashgabat — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "ashgabat"


def draw_arch_of_neutrality(c, x, base):
    """Arch of Neutrality: the three-legged white rocket-arch — the
    tripod tower crowned by the golden statue of turkmenbashi that
    once rotated to face the sun."""
    white = rgb(240, 240, 236)
    dark = rgb(194, 194, 190)
    gold = rgb(216, 176, 88)
    c.fill_poly([(x - 8, base), (x - 2, base - 12), (x - 1, base - 12), (x - 6, base)], white)
    c.fill_poly([(x + 6, base), (x + 1, base - 12), (x + 2, base - 12), (x + 8, base)], white)
    c.fill_rect(x - 1, base - 12, x + 1, base, white)
    c.fill_rect(x - 3, base - 13, x + 3, base - 12, white)
    c.line(x - 3, base - 13, x + 3, base - 13, dark)
    c.fill_rect(x - 2, base - 15, x + 2, base - 13, white)
    c.fill_rect(x - 1, base - 18, x + 1, base - 15, gold)
    c.set(x, base - 19, gold)
    c.line(x + 1, base - 17, x + 2, base - 19, gold)


def draw_independence_ashgabat(c, x, base):
    """Independence Monument, Ashgabat: the white-marble colossus —
    the tapering minaret-like shaft ringed with sculpture, the crescent
    finial, in the white-marble capital's heart."""
    marble = rgb(242, 242, 238)
    dark = rgb(196, 196, 192)
    gold = rgb(216, 176, 88)
    c.fill_rect(x - 6, base - 1, x + 6, base, marble)
    c.fill_rect(x - 5, base - 3, x + 5, base - 1, marble)
    c.line(x - 5, base - 3, x + 5, base - 3, dark)
    c.fill_poly([(x - 3, base - 3), (x - 1, base - 17), (x + 1, base - 17), (x + 3, base - 3)], marble)
    c.line(x - 3, base - 3, x - 1, base - 17, dark)
    c.line(x + 3, base - 3, x + 1, base - 17, dark)
    for ry in (base - 6, base - 10, base - 13):
        half = 3 - (base - ry) // 6
        c.line(x - half - 1, ry, x + half + 1, ry, gold)
    c.fill_poly([(x - 1, base - 17), (x, base - 21), (x + 1, base - 17)], marble)
    c.set(x, base - 22, gold)


def draw_turkmenbashi_mosque(c, x, base):
    """Turkmenbashi Ruhy Mosque — Gypjak: the vast white marble mosque —
    the great ribbed central dome ringed by golden scripture, four
    towering minarets, central asia's largest."""
    marble = rgb(242, 242, 238)
    dark = rgb(196, 196, 192)
    gold = rgb(216, 176, 88)
    c.fill_rect(x - 10, base - 7, x + 10, base, marble)
    c.line(x - 10, base - 7, x + 10, base - 7, dark)
    c.fill_rect(x - 4, base - 9, x + 4, base - 7, marble)
    c.fill_ellipse(x, base - 9, 4, 3, marble)
    for rx in range(x - 3, x + 4, 2):
        c.line(rx, base - 9, rx, base - 12, dark)
    c.line(x, base - 12, x, base - 14, GOLD)
    c.line(x - 4, base - 8, x + 4, base - 8, gold)
    for wx in range(x - 8, x + 9, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x - 12, x - 10, x + 10, x + 11):
        c.fill_rect(tx, base - 16, tx + 1, base, marble)
        c.fill_rect(tx - 1, base - 12, tx + 2, base - 11, dark)
        c.fill_poly([(tx - 1, base - 16), (tx, base - 19), (tx + 2, base - 16)], gold)


def draw_wedding_palace(c, x, base):
    """Wedding Palace, Ashgabat: the white drum crowned by the great
    gilded globe — the golden ball of the earth held aloft, the most
    surreal of ashgabat's marble monuments."""
    marble = rgb(242, 242, 238)
    dark = rgb(196, 196, 192)
    gold = rgb(216, 176, 88)
    amber = rgb(198, 152, 66)
    c.fill_rect(x - 6, base - 4, x + 6, base, marble)
    c.fill_rect(x - 5, base - 6, x + 5, base - 4, marble)
    c.line(x - 6, base - 4, x + 6, base - 4, dark)
    for wx in range(x - 4, x + 5, 2):
        c.fill_rect(wx, base - 3, wx, base - 2, INK)
    c.fill_rect(x - 3, base - 9, x + 3, base - 6, marble)
    c.line(x - 3, base - 9, x + 3, base - 9, dark)
    c.fill_ellipse(x, base - 11, 3, 3, gold)
    c.line(x - 2, base - 11, x + 2, base - 11, amber)
    c.line(x, base - 14, x, base - 16, GOLD)


def draw_ashgabat_stadium(c, x, base):
    """Ashgabat Olympic Stadium: the white marble bowl crowned by the
    largest horse head in the world — the great akhal-teke profile rising
    off the northern roof, the 82-metre torch lance above it."""
    white = rgb(240, 240, 236)
    dark = rgb(170, 172, 168)
    gold = rgb(228, 190, 84)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    # the white marble bowl, gold signage band
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, white)
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, gold)
    c.fill_rect(x - 5, base - 3, x + 5, base - 1, green)
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    # the white ptfe roof plane
    c.fill_rect(x0 + 3, base - 7, x0 + width - 3, base - 5, white)
    c.line(x0 + 3, base - 7, x0 + width - 3, base - 7, dark)
    # the great horse head rearing off the roof — arched neck, long head,
    # pricked ears: the largest horse symbol in the world
    c.fill_poly([(x + 1, base - 7), (x + 2, base - 11), (x + 3, base - 14), (x + 5, base - 15), (x + 7, base - 14), (x + 8, base - 12), (x + 6, base - 11), (x + 5, base - 8), (x + 4, base - 7)], white)
    c.line(x + 2, base - 11, x + 3, base - 14, dark)
    # pricked ear tips and the extended muzzle
    c.set(x + 4, base - 16, white)
    c.set(x + 6, base - 16, white)
    c.line(x + 7, base - 13, x + 9, base - 11, white)
    c.set(x + 9, base - 11, dark)
    # the torch lance above it all with golden flame
    c.line(x + 8, base - 7, x + 8, base - 17, dark)
    c.set(x + 8, base - 18, gold)
    c.set(x + 8, base - 19, rgb(240, 120, 40))


LANDMARKS = [
    ("arch-of-neutrality", draw_arch_of_neutrality, 20),
    ("independence-monument-ashgabat", draw_independence_ashgabat, 56),
    ("turkmenbashi-mosque", draw_turkmenbashi_mosque, 94),
    ("wedding-palace-dome", draw_wedding_palace, 130),
    ("ashgabat-stadium", draw_ashgabat_stadium, 162),
]
