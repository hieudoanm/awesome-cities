"""Bespoke landmark portraits for Rajkot."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "rajkot"


def draw_watson_museum(c,x,base):
    """Watson Museum: colonial museum in Jubilee Garden — arched stone facade,
    central pediment and flanking wings."""
    stone=rgb(190,156,104); cream=rgb(226,204,154); dark=rgb(82,58,38)
    x0=x-14;c.fill_rect(x0,base-10,x0+28,base,stone)
    c.fill_rect(x0,base-12,x0+28,base-10,cream)
    for wx in range(x0+2,x0+27,5):c.fill_circle(wx,base-6,1,INK);c.fill_rect(wx-1,base-6,wx+1,base-2,INK)
    c.fill_rect(x-4,base-15,x+4,base,stone)
    c.fill_poly([(x-5,base-15),(x,base-20),(x+5,base-15)],cream)
    c.fill_circle(x,base-17,2,INK);c.fill_rect(x-2,base-8,x+2,base,INK)


def draw_rajkot_clock_tower(c,x,base):
    """Rajkot Clock Tower: city-center clock tower — narrow masonry shaft with
    balconies, four-sided clock and small domed kiosk."""
    stone=rgb(176,126,76); cream=rgb(226,204,154); dark=rgb(82,58,38)
    c.fill_rect(x-5,base-24,x+5,base,stone)
    for yy in (base-8,base-14,base-20):c.line(x-5,yy,x+5,yy,cream)
    c.fill_circle(x,base-18,3,cream);c.line(x,base-18,x,base-20,INK);c.line(x,base-18,x+2,base-18,INK)
    c.fill_rect(x-6,base-25,x+6,base-24,cream)
    c.fill_circle(x,base-28,4,cream);c.line(x,base-32,x,base-36,dark)
    c.fill_rect(x-2,base-7,x+2,base,INK)


def draw_iskcon_rajkot_temple(c,x,base):
    """ISKCON Rajkot Temple: white devotional temple — symmetric marble facade,
    three stepped shikharas and saffron flags."""
    white=rgb(238,232,210); cream=rgb(224,204,154); saffron=rgb(222,104,36)
    c.fill_rect(x-13,base-10,x+13,base,white)
    for wx in range(x-11,x+12,5):c.fill_rect(wx,base-8,wx+1,base-2,INK)
    for tx,h,w in [(x-8,12,4),(x,18,6),(x+8,12,4)]:
        top=base-10-h
        c.fill_poly([(tx-w//2,base-10),(tx,top),(tx+w//2,base-10)],white)
        c.line(tx,top,tx,top-4,saffron);c.fill_poly([(tx,top-4),(tx+4,top-3),(tx,top-2)],saffron)
    for i,w in enumerate([24,20,16]):c.fill_rect(x-w//2,base-11-i,x+w//2,base-10-i,cream)


def draw_saurashtra_cricket_stadium(c,x,base):
    """Saurashtra Cricket Stadium: modern cricket ground — large oval ring,
    striped seating, green pitch and four light towers."""
    concrete=rgb(170,166,148); red=rgb(150,70,52); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,16,7,concrete);c.fill_ellipse(x,base-5,13,5,red)
    c.fill_ellipse(x,base-5,9,3,green);c.fill_rect(x-8,base-5,x+8,base-3,green)
    for mx in (x-13,x-6,x+6,x+13):c.line(mx,base-7,mx,base-18,dark);c.fill_rect(mx-1,base-20,mx+1,base-18,rgb(230,220,150))


def draw_rajkot_city_hall(c,x,base):
    """Rajkot City Hall: municipal neoclassical hall — columned portico,
    triangular pediment and low hipped roof."""
    cream=rgb(226,204,154); roof=rgb(150,84,54); dark=rgb(78,56,40)
    x0=x-13;c.fill_rect(x0,base-10,x0+26,base,cream)
    c.fill_rect(x0,base-12,x0+26,base-10,roof)
    for wx in range(x0+2,x0+25,4):c.line(wx,base-10,wx,base-1,dark)
    c.fill_rect(x-5,base-16,x+5,base,cream)
    c.fill_poly([(x-6,base-16),(x,base-21),(x+6,base-16)],cream)
    c.fill_circle(x,base-18,2,INK);c.fill_rect(x-2,base-8,x+2,base,INK)


LANDMARKS=[
    ("watson-museum",draw_watson_museum,18),
    ("rajkot-clock-tower",draw_rajkot_clock_tower,54),
    ("iskcon-rajkot-temple",draw_iskcon_rajkot_temple,92),
    ("saurashtra-cricket-stadium",draw_saurashtra_cricket_stadium,128),
    ("rajkot-city-hall",draw_rajkot_city_hall,162),
]
