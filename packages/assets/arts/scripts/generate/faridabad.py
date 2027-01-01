"""Bespoke landmark portraits for Faridabad."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "faridabad"


def draw_faridabad_stadium(c,x,base):
    """Faridabad Stadium: compact municipal ground with oval concrete terraces,
    a green pitch and small covered stand."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete);c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-7,base-5,x+7,base-3,green)
    c.fill_rect(x-5,base-12,x+5,base-8,concrete);c.fill_poly([(x-6,base-12),(x,base-15),(x+6,base-12)],dark)
    for mx in (x-12,x+12):c.line(mx,base-7,mx,base-16,dark);c.set(mx,base-17,rgb(230,220,150))


def draw_faridabad_central_mosque(c,x,base):
    """Faridabad Central Mosque: broad white prayer hall with green dome, three
    arches and two slim urban minarets."""
    white=rgb(238,236,218); green=rgb(56,126,88)
    c.fill_rect(x-12,base-10,x+12,base,white)
    for cx in (x-6,x,x+6):c.fill_circle(cx,base-6,2,INK);c.fill_rect(cx-2,base-6,cx+2,base,INK)
    c.fill_circle(x,base-14,5,green);c.fill_rect(x-5,base-14,x+5,base-10,green);c.line(x,base-19,x,base-23,GOLD)
    for mx in (x-14,x+14):c.fill_rect(mx-1,base-22,mx+1,base,white);c.fill_circle(mx,base-24,2,green);c.line(mx,base-26,mx,base-29,GOLD)


def draw_faridabad_temple(c,x,base):
    """Faridabad Temple: neighborhood Hindu temple with saffron-and-white stepped
    shikhara above a simple pillared hall."""
    white=rgb(238,232,210); saffron=rgb(222,104,36); cream=rgb(230,198,132)
    c.fill_rect(x-11,base-9,x+11,base,white)
    for wx in range(x-9,x+10,4):c.fill_rect(wx,base-7,wx+1,base-2,cream)
    widths=[13,10,8,6,4]
    for i,w in enumerate(widths):
        y0=base-9-i*3;c.fill_rect(x-w//2,y0-2,x+w//2,y0,saffron if i%2==0 else white)
    c.line(x,base-25,x,base-29,GOLD);c.fill_circle(x,base-5,2,INK);c.fill_rect(x-2,base-5,x+2,base,INK)


def draw_faridabad_church(c,x,base):
    """Faridabad Church: modest whitewashed church with gabled nave, small bell
    opening and cross-topped spire."""
    white=rgb(238,238,226); roof=rgb(132,82,52); dark=rgb(70,64,56)
    c.fill_rect(x-9,base-9,x+9,base,white);c.fill_poly([(x-11,base-9),(x,base-15),(x+11,base-9)],roof)
    c.fill_rect(x-3,base-19,x+3,base,white);c.fill_rect(x-2,base-16,x+2,base-13,INK)
    c.fill_poly([(x-4,base-19),(x,base-26),(x+4,base-19)],white)
    c.line(x,base-26,x,base-30,dark);c.line(x-2,base-28,x+2,base-28,dark)
    c.fill_circle(x,base-6,2,INK);c.fill_rect(x-2,base-6,x+2,base,INK)


def draw_faridabad_museum(c,x,base):
    """Faridabad Museum: small civic museum — symmetrical stone hall, red roof,
    arched windows and central entrance bay."""
    stone=rgb(188,160,112); roof=rgb(150,76,46)
    x0=x-13;c.fill_rect(x0,base-10,x0+26,base,stone)
    c.fill_poly([(x0-1,base-10),(x,base-15),(x0+27,base-10)],roof)
    for wx in range(x0+2,x0+25,5):c.fill_circle(wx,base-6,1,INK);c.fill_rect(wx-1,base-6,wx+1,base-2,INK)
    c.fill_rect(x-4,base-14,x+4,base,stone);c.fill_poly([(x-5,base-14),(x,base-18),(x+5,base-14)],roof)
    c.fill_rect(x-2,base-8,x+2,base,INK)


LANDMARKS=[
    ("faridabad-stadium",draw_faridabad_stadium,18),
    ("faridabad-central-mosque",draw_faridabad_central_mosque,54),
    ("faridabad-temple",draw_faridabad_temple,92),
    ("faridabad-church",draw_faridabad_church,128),
    ("faridabad-museum",draw_faridabad_museum,162),
]
