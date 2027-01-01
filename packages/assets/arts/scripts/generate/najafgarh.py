"""Bespoke landmark portraits for Najafgarh."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "najafgarh"


def draw_najafgarh_stadium(c,x,base):
    """Najafgarh Stadium: community sports ground — oval seating ring, green
    playing field and small scoreboard."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete);c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-7,base-5,x+7,base-3,green)
    c.fill_rect(x-4,base-12,x+4,base-9,INK);c.fill_rect(x-3,base-11,x+3,base-10,rgb(220,210,160))


def draw_najafgarh_mosque(c,x,base):
    """Najafgarh Mosque: local congregational mosque — white arches, green dome
    and two narrow minarets."""
    white=rgb(238,236,218); green=rgb(56,126,88)
    c.fill_rect(x-12,base-10,x+12,base,white)
    for cx in (x-6,x,x+6):c.fill_circle(cx,base-6,2,INK);c.fill_rect(cx-2,base-6,cx+2,base,INK)
    c.fill_circle(x,base-14,5,green);c.fill_rect(x-5,base-14,x+5,base-10,green);c.line(x,base-19,x,base-23,GOLD)
    for mx in (x-14,x+14):c.fill_rect(mx-1,base-22,mx+1,base,white);c.fill_circle(mx,base-24,2,green);c.line(mx,base-26,mx,base-29,GOLD)


def draw_najafgarh_temple(c,x,base):
    """Najafgarh Temple: neighborhood Hindu temple — pillared hall and saffron
    stepped shikhara."""
    white=rgb(238,232,210); saffron=rgb(222,104,36); cream=rgb(230,198,132)
    c.fill_rect(x-11,base-9,x+11,base,white)
    for wx in range(x-9,x+10,4):c.fill_rect(wx,base-7,wx+1,base-2,cream)
    for i,w in enumerate([13,10,8,6,4]):
        y0=base-9-i*3;c.fill_rect(x-w//2,y0-2,x+w//2,y0,saffron if i%2==0 else white)
    c.line(x,base-25,x,base-29,GOLD)


def draw_najafgarh_church(c,x,base):
    """Najafgarh Church: small whitewashed church — gabled nave, central tower
    and simple cross."""
    white=rgb(238,238,226); roof=rgb(132,82,52); dark=rgb(70,64,56)
    c.fill_rect(x-9,base-9,x+9,base,white);c.fill_poly([(x-11,base-9),(x,base-15),(x+11,base-9)],roof)
    c.fill_rect(x-3,base-19,x+3,base,white);c.fill_poly([(x-4,base-19),(x,base-26),(x+4,base-19)],white)
    c.line(x,base-26,x,base-30,dark);c.line(x-2,base-28,x+2,base-28,dark)
    c.fill_circle(x,base-6,2,INK);c.fill_rect(x-2,base-6,x+2,base,INK)


def draw_najafgarh_fort(c,x,base):
    """Najafgarh Fort: old local fort — rough masonry walls, rounded corner
    bastions, crenellations and arched gate."""
    stone=rgb(142,104,70); dark=rgb(74,52,34)
    c.fill_rect(x-13,base-11,x+13,base,stone)
    for bx in (x-13,x+13):c.fill_circle(bx,base-6,4,stone);c.fill_rect(bx-4,base-6,bx+4,base,stone)
    for px in range(x-12,x+13,4):c.fill_rect(px,base-14,px+1,base-11,stone)
    c.fill_rect(x-4,base-17,x+4,base-11,stone)
    for px in (x-4,x,x+4):c.fill_rect(px-1,base-19,px,base-17,stone)
    c.fill_circle(x,base-7,3,INK);c.fill_rect(x-3,base-7,x+3,base,INK)


LANDMARKS=[
    ("najafgarh-stadium",draw_najafgarh_stadium,18),
    ("najafgarh-mosque",draw_najafgarh_mosque,54),
    ("najafgarh-temple",draw_najafgarh_temple,92),
    ("najafgarh-church",draw_najafgarh_church,128),
    ("najafgarh-fort",draw_najafgarh_fort,162),
]
