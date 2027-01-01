"""Bespoke landmark portraits for Thane."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "thane"


def draw_kopineshwar_temple(c,x,base):
    """Kopineshwar Temple: Thane's old Shiva temple — stone shrine hall with a
    tall stepped dark shikhara and saffron finial."""
    stone=rgb(112,94,72); cream=rgb(224,204,154); saffron=rgb(222,104,36)
    c.fill_rect(x-11,base-9,x+11,base,stone)
    for wx in range(x-9,x+10,5):c.fill_rect(wx,base-7,wx+1,base-2,INK)
    widths=[13,11,9,7,5,3]
    for i,w in enumerate(widths):
        y0=base-9-i*3;c.fill_rect(x-w//2,y0-2,x+w//2,y0,stone)
        c.line(x-w//2,y0,x+w//2,y0,cream)
    c.fill_circle(x,base-28,2,cream);c.line(x,base-30,x,base-34,saffron)
    c.fill_circle(x,base-5,3,INK);c.fill_rect(x-3,base-5,x+3,base,INK)


def draw_thane_ghantali_temple(c,x,base):
    """Thane Ghantali Temple: compact neighborhood temple — pale mandapam,
    small spire and the eponymous hanging bell."""
    white=rgb(238,232,210); cream=rgb(224,204,154); dark=rgb(82,58,38)
    c.fill_rect(x-10,base-9,x+10,base,white)
    for wx in range(x-8,x+9,4):c.fill_rect(wx,base-7,wx+1,base-2,INK)
    c.fill_rect(x-4,base-14,x+4,base-9,white)
    c.fill_poly([(x-5,base-14),(x,base-20),(x+5,base-14)],cream)
    c.line(x,base-20,x,base-24,GOLD)
    # hanging bell under entrance eave
    c.line(x,base-9,x,base-12,dark);c.fill_circle(x,base-12,2,GOLD);c.set(x,base-10,dark)


def draw_st_john_the_baptist_church_thane(c,x,base):
    """St John the Baptist Church Thane: old Portuguese-era church — pale gabled
    nave, central bell tower and simple cross."""
    white=rgb(238,238,226); roof=rgb(132,82,52); dark=rgb(70,64,56)
    c.fill_rect(x-10,base-10,x+10,base,white)
    c.fill_poly([(x-12,base-10),(x,base-16),(x+12,base-10)],roof)
    c.fill_rect(x-4,base-22,x+4,base,white)
    c.fill_rect(x-2,base-18,x+2,base-14,INK)
    c.fill_poly([(x-5,base-22),(x,base-29),(x+5,base-22)],white)
    c.line(x,base-29,x,base-33,dark);c.line(x-2,base-31,x+2,base-31,dark)
    c.fill_circle(x,base-6,2,INK);c.fill_rect(x-2,base-6,x+2,base,INK)


def draw_thane_municipal_stadium(c,x,base):
    """Thane Municipal Stadium: municipal sports ground — oval concrete terraces,
    green field and scoreboard."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete);c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-7,base-5,x+7,base-3,green)
    c.fill_rect(x-4,base-12,x+4,base-9,INK);c.fill_rect(x-3,base-11,x+3,base-10,rgb(220,210,160))
    for mx in (x-12,x+12):c.line(mx,base-7,mx,base-16,dark);c.set(mx,base-17,rgb(230,220,150))


def draw_thane_museum(c,x,base):
    """Thane Museum: civic museum — modest stone hall with arched windows,
    red roof and central entrance bay."""
    stone=rgb(188,160,112); roof=rgb(150,76,46); dark=rgb(78,56,40)
    x0=x-13;c.fill_rect(x0,base-10,x0+26,base,stone)
    c.fill_poly([(x0-1,base-10),(x,base-15),(x0+27,base-10)],roof)
    for wx in range(x0+2,x0+25,5):c.fill_circle(wx,base-6,1,INK);c.fill_rect(wx-1,base-6,wx+1,base-2,INK)
    c.fill_rect(x-4,base-14,x+4,base,stone)
    c.fill_poly([(x-5,base-14),(x,base-18),(x+5,base-14)],roof)
    c.fill_rect(x-2,base-8,x+2,base,INK)


LANDMARKS=[
    ("kopineshwar-temple",draw_kopineshwar_temple,18),
    ("thane-ghantali-temple",draw_thane_ghantali_temple,54),
    ("st-john-the-baptist-church-thane",draw_st_john_the_baptist_church_thane,92),
    ("thane-municipal-stadium",draw_thane_municipal_stadium,128),
    ("thane-museum",draw_thane_museum,162),
]
