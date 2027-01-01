"""Bespoke landmark portraits for Najafgarh."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "najafgarh"


def draw_najafgarh_fort(c,x,base):
    """Najafgarh Fort: old local fort — rough masonry walls, rounded corner
    bastions, crenellations and arched gate."""
    stone=rgb(142,104,70)
    c.fill_rect(x-13,base-11,x+13,base,stone)
    for bx in (x-13,x+13):c.fill_circle(bx,base-6,4,stone);c.fill_rect(bx-4,base-6,bx+4,base,stone)
    for px in range(x-12,x+13,4):c.fill_rect(px,base-14,px+1,base-11,stone)
    c.fill_rect(x-4,base-17,x+4,base-11,stone)
    for px in (x-4,x,x+4):c.fill_rect(px-1,base-19,px,base-17,stone)
    c.fill_circle(x,base-7,3,INK);c.fill_rect(x-3,base-7,x+3,base,INK)


def draw_pavapuri_jain_temple(c,x,base):
    """Pavapuri Jain Temple: white marble Jain shrine — symmetrical clustered
    shikharas, arched openings and gold finials."""
    white=rgb(238,232,210);cream=rgb(224,204,154)
    c.fill_rect(x-12,base-10,x+12,base,white)
    for wx in range(x-10,x+11,4):c.fill_circle(wx,base-6,1,INK);c.fill_rect(wx-1,base-6,wx+1,base-2,INK)
    for tx,h,w in [(x-8,10,4),(x-4,13,5),(x,18,6),(x+4,13,5),(x+8,10,4)]:
        top=base-10-h;c.fill_poly([(tx-w//2,base-10),(tx,top),(tx+w//2,base-10)],white);c.line(tx,top,tx,top-3,GOLD)
    for i,w in enumerate([22,18,14]):c.fill_rect(x-w//2,base-11-i,x+w//2,base-10-i,cream)


def draw_najafgarh_jheel(c,x,base):
    """Najafgarh Jheel: wide urban wetland — blue water, reed beds, low bank
    and a few wading birds."""
    water=rgb(54,132,164); reed=rgb(92,126,60); dark=rgb(70,72,48)
    c.fill_rect(x-16,base-5,x+16,base,water)
    # marshy irregular reed edge
    for rx in range(x-14,x+15,5):
        h=4+(rx-x)%3;c.line(rx,base-5,rx,base-5-h,reed);c.set(rx+1,base-6-h,reed)
    # tiny wading birds
    for bx,by in [(x-7,base-7),(x+4,base-8),(x+10,base-6)]:
        c.fill_circle(bx,by,1,INK);c.line(bx,by,bx+3,by-2,INK);c.line(bx,by+1,bx,base-5,dark)
    c.fill_rect(x-16,base-1,x+16,base,reed)


def draw_bijwasan_mosque(c,x,base):
    """Bijwasan Mosque: neighborhood congregational mosque — white triple-arched
    hall, green dome and paired narrow minarets."""
    white=rgb(238,236,218);green=rgb(56,126,88)
    c.fill_rect(x-12,base-10,x+12,base,white)
    for cx in (x-6,x,x+6):c.fill_circle(cx,base-6,2,INK);c.fill_rect(cx-2,base-6,cx+2,base,INK)
    c.fill_circle(x,base-14,5,green);c.fill_rect(x-5,base-14,x+5,base-10,green);c.line(x,base-19,x,base-23,GOLD)
    for mx in (x-14,x+14):c.fill_rect(mx-1,base-22,mx+1,base,white);c.fill_circle(mx,base-24,2,green);c.line(mx,base-26,mx,base-29,GOLD)


def draw_najafgarh_stadium(c,x,base):
    """Najafgarh Stadium: community sports ground — oval seating ring, green
    playing field and small scoreboard."""
    concrete=rgb(170,166,148);dark=rgb(78,84,80);green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete);c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-7,base-5,x+7,base-3,green)
    c.fill_rect(x-4,base-12,x+4,base-9,INK);c.fill_rect(x-3,base-11,x+3,base-10,rgb(220,210,160))


LANDMARKS=[
    ("najafgarh-fort",draw_najafgarh_fort,18),
    ("pavapuri-jain-temple",draw_pavapuri_jain_temple,54),
    ("najafgarh-jheel",draw_najafgarh_jheel,92),
    ("bijwasan-mosque",draw_bijwasan_mosque,128),
    ("najafgarh-stadium",draw_najafgarh_stadium,162),
]
