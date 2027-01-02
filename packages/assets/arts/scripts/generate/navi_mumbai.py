"""Bespoke landmark portraits for Navi Mumbai."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "navi-mumbai"


def draw_dy_patil_stadium(c,x,base):
    """DY Patil Stadium: major modern arena — broad oval bowl, sweeping roof rim,
    colored seats and tall floodlights."""
    concrete=rgb(170,166,148); blue=rgb(70,110,160); red=rgb(150,70,52); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,16,7,concrete);c.fill_ellipse(x,base-5,13,5,blue)
    c.fill_ellipse(x,base-5,10,4,red);c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-8,base-5,x+8,base-3,green)
    # sweeping white roof lip
    c.line(x-14,base-11,x+14,base-11,rgb(226,226,210));c.line(x-11,base-13,x+11,base-13,rgb(226,226,210))
    for mx in (x-13,x+13):c.line(mx,base-7,mx,base-20,dark);c.fill_rect(mx-1,base-22,mx+1,base-20,rgb(230,220,150))


def draw_nerul_balaji_temple(c,x,base):
    """Nerul Balaji Temple: Tirupati-style temple — white enclosing walls,
    colorful entrance gopuram and gold vimana over the sanctum."""
    white=rgb(238,232,210); colors=[rgb(210,72,48),rgb(52,138,112),rgb(226,176,52)]
    cream=rgb(230,198,132)
    c.fill_rect(x-13,base-9,x+13,base,white)
    # entrance gopuram
    for i,w in enumerate([13,10,8,6,4]):
        y0=base-9-i*3;c.fill_rect(x-w//2,y0-2,x+w//2,y0,colors[i%3])
        for wx in range(x-w//2+1,x+w//2,3):c.set(wx,y0-1,INK)
    # gold sanctum vimana behind
    c.fill_rect(x-5,base-24,x+5,base-17,GOLD)
    for i,w in enumerate([9,7,5]):c.fill_rect(x-w//2,base-24-i*2,x+w//2,base-23-i*2,GOLD)
    c.line(x,base-30,x,base-34,GOLD)
    c.fill_circle(x,base-6,3,INK);c.fill_rect(x-3,base-6,x+3,base,INK)


def draw_kharghar_hills_tower(c,x,base):
    """Kharghar Hills Tower: hilltop lookout — green rolling slopes with a slim
    modern observation tower and circular viewing deck."""
    green=rgb(58,112,62); concrete=rgb(178,178,160); dark=rgb(78,84,80)
    c.fill_poly([(x-16,base),(x-9,base-12),(x-1,base-6),(x+8,base-13),(x+16,base)],green)
    # slim central shaft
    c.fill_rect(x-1,base-31,x+1,base-8,concrete)
    c.line(x-4,base-8,x+4,base-8,dark)
    # circular mushroom-like viewing deck
    c.fill_ellipse(x,base-32,6,3,concrete);c.fill_rect(x-5,base-32,x+5,base-29,concrete)
    c.line(x,base-34,x,base-38,dark)


def draw_cbd_belapur_mosque(c, x, base):
    """CBD Belapur mosque: a crisp contemporary neighbourhood mosque —
    white lattice facade, shallow green dome, one off-centre minaret."""
    white = rgb(238, 238, 226)
    shade = rgb(190, 194, 178)
    green = rgb(48, 136, 96)
    # broad prayer hall, flat roof and deep lattice screen
    c.fill_rect(x - 8, base - 6, x + 6, base, white)
    c.line(x - 8, base - 6, x + 6, base - 6, shade)
    for wx in range(x - 6, x + 5, 3):
        for wy in (base - 4, base - 2):
            c.set(wx, wy, green)
            c.set(wx + 1, wy - 1, green)
    c.fill_rect(x - 2, base - 3, x, base, INK)
    # shallow central green dome, almost hidden behind the parapet
    c.fill_ellipse(x, base - 6, 4, 2, green)
    c.line(x, base - 8, x, base - 10, GOLD)
    # off-centre square modern minaret with small pavilion cap
    tx = x + 9
    c.fill_rect(tx - 1, base - 14, tx + 1, base, white)
    c.line(tx - 2, base - 10, tx + 2, base - 10, shade)
    c.fill_poly([(tx - 2, base - 14), (tx, base - 17), (tx + 2, base - 14)], green)
    c.line(tx, base - 17, tx, base - 19, GOLD)


def draw_karnala_fort(c,x,base):
    """Karnala Fort: hill fort below the famous thumb-shaped Karnala pinnacle —
    jagged green hill, stone ramparts and vertical rock finger."""
    green=rgb(58,112,62); rock=rgb(128,96,64); stone=rgb(154,136,98); dark=rgb(72,58,42)
    c.fill_poly([(x-16,base),(x-10,base-12),(x-2,base-8),(x+7,base-16),(x+16,base)],green)
    # fort walls on crest
    for px,py in [(x-8,base-11),(x-4,base-9),(x+1,base-10),(x+6,base-15)]:c.fill_rect(px,py,px+2,py+2,stone)
    # signature vertical thumb/pinnacle rock
    c.fill_poly([(x+5,base-15),(x+7,base-31),(x+10,base-34),(x+11,base-15)],rock)
    c.line(x+8,base-32,x+8,base-37,dark)
    c.fill_rect(x+3,base-16,x+9,base-13,stone)


LANDMARKS=[
    ("dy-patil-stadium",draw_dy_patil_stadium,18),
    ("nerul-balaji-temple",draw_nerul_balaji_temple,54),
    ("kharghar-hills-tower",draw_kharghar_hills_tower,92),
    ("cbd-belapur-mosque",draw_cbd_belapur_mosque,128),
    ("karnala-fort",draw_karnala_fort,162),
]
