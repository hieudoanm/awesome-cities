"""Bespoke landmark portraits for Kallakurichi."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "kallakurichi"


def draw_our_lady_of_rosary_church_kallakurichi(c,x,base):
    """Our Lady of Rosary Church Kallakurichi: whitewashed Catholic church with
    pointed nave, twin pinnacles and slender central spire."""
    white=rgb(238,238,226); roof=rgb(112,84,66); dark=rgb(70,64,56)
    c.fill_rect(x-10,base-10,x+10,base,white);c.fill_poly([(x-12,base-10),(x,base-16),(x+12,base-10)],roof)
    c.fill_rect(x-3,base-21,x+3,base,white);c.fill_poly([(x-4,base-21),(x,base-30),(x+4,base-21)],white)
    c.line(x,base-30,x,base-34,dark);c.line(x-2,base-32,x+2,base-32,dark)
    for tx in (x-8,x+8):c.fill_rect(tx-1,base-15,tx+1,base-10,white);c.fill_poly([(tx-2,base-15),(tx,base-20),(tx+2,base-15)],white)
    c.fill_circle(x,base-6,2,INK);c.fill_rect(x-2,base-6,x+2,base,INK)


def draw_kallakurichi_stadium(c,x,base):
    """Kallakurichi Stadium: local athletics ground with oval terraces, green
    center and two simple floodlights."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete);c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-7,base-5,x+7,base-3,green)
    for mx in (x-12,x+12):c.line(mx,base-7,mx,base-16,dark);c.fill_rect(mx-1,base-18,mx+1,base-16,rgb(230,220,150))


def draw_kallakurichi_temple(c,x,base):
    """Kallakurichi Temple: Tamil temple with compact colored gopuram over a
    simple pillared stone mandapam."""
    colors=[rgb(210,72,48),rgb(52,138,112),rgb(226,176,52)];cream=rgb(230,198,132)
    c.fill_rect(x-11,base-8,x+11,base,rgb(180,86,50))
    for wx in range(x-9,x+10,4):c.fill_rect(wx,base-6,wx+1,base-2,cream)
    for i,w in enumerate([15,12,9,6,4]):
        y0=base-8-i*4;c.fill_rect(x-w//2,y0-3,x+w//2,y0,colors[i%3])
    c.fill_rect(x-2,base-28,x+2,base-25,GOLD);c.line(x,base-28,x,base-32,GOLD)


def draw_kallakurichi_mosque(c,x,base):
    """Kallakurichi Mosque: small town mosque with white arcades, green central
    dome and single paired minaret forms."""
    white=rgb(238,236,218); green=rgb(56,126,88)
    c.fill_rect(x-12,base-10,x+12,base,white)
    for cx in (x-6,x,x+6):c.fill_circle(cx,base-6,2,INK);c.fill_rect(cx-2,base-6,cx+2,base,INK)
    c.fill_circle(x,base-14,5,green);c.fill_rect(x-5,base-14,x+5,base-10,green);c.line(x,base-19,x,base-23,GOLD)
    for mx in (x-14,x+14):c.fill_rect(mx-1,base-21,mx+1,base,white);c.fill_circle(mx,base-23,2,green);c.line(mx,base-25,mx,base-28,GOLD)


def draw_kallakurichi_museum(c,x,base):
    """Kallakurichi Museum: modest local museum — low stone hall, tiled roof and
    symmetric arched display windows."""
    stone=rgb(188,160,112); roof=rgb(150,76,46)
    x0=x-13;c.fill_rect(x0,base-10,x0+26,base,stone)
    c.fill_poly([(x0-1,base-10),(x,base-15),(x0+27,base-10)],roof)
    for wx in range(x0+2,x0+25,5):c.fill_circle(wx,base-6,1,INK);c.fill_rect(wx-1,base-6,wx+1,base-2,INK)
    c.fill_rect(x-2,base-8,x+2,base,INK)


LANDMARKS=[
    ("our-lady-of-rosary-church-kallakurichi",draw_our_lady_of_rosary_church_kallakurichi,18),
    ("kallakurichi-stadium",draw_kallakurichi_stadium,54),
    ("kallakurichi-temple",draw_kallakurichi_temple,92),
    ("kallakurichi-mosque",draw_kallakurichi_mosque,128),
    ("kallakurichi-museum",draw_kallakurichi_museum,162),
]
