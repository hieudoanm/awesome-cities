"""Bespoke landmark portraits for Faridabad."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "faridabad"


def draw_surajkund(c,x,base):
    """Surajkund: ancient semicircular reservoir — stepped stone amphitheater
    embankment curving around a small blue water pool."""
    stone=rgb(176,142,92); dark=rgb(90,66,42); water=rgb(54,132,164)
    # terraced arc-like reservoir walls, broad at top and narrowing downward
    for i,(y,w) in enumerate([(base-15,30),(base-12,26),(base-9,22),(base-6,18)]):
        c.fill_rect(x-w//2,y,x+w//2,y+2,stone)
        for sx in range(x-w//2+2,x+w//2,5):c.line(sx,y,sx,y+2,dark)
    # central water catchment
    c.fill_ellipse(x,base-3,8,3,water);c.fill_rect(x-8,base-3,x+8,base,water)
    # small sun/crest marker recalling the sun-pool origin
    c.fill_circle(x,base-18,2,GOLD)


def draw_raja_nahar_singh_palace(c,x,base):
    """Raja Nahar Singh Palace: Ballabhgarh palace-fort — crenellated sandstone
    walls, arched entry, corner chhatris and a high central bastion."""
    stone=rgb(184,132,78); cream=rgb(224,184,120); dark=rgb(84,58,36)
    c.fill_rect(x-14,base-11,x+14,base,stone)
    for px in range(x-13,x+14,4):c.fill_rect(px,base-14,px+1,base-11,stone)
    c.fill_circle(x,base-7,4,INK);c.fill_rect(x-4,base-7,x+4,base,INK)
    c.fill_rect(x-4,base-18,x+4,base-11,stone)
    c.fill_circle(x,base-20,3,cream);c.line(x,base-23,x,base-26,dark)
    for cx in (x-14,x+14):
        c.fill_circle(cx,base-13,3,cream);c.fill_rect(cx-3,base-13,cx+3,base-10,cream);c.line(cx,base-16,cx,base-19,GOLD)


def draw_baba_farid_tomb(c,x,base):
    """Baba Farid Tomb: Sufi shrine — white cubical tomb chamber with central
    dome, arched doorway and slender minaret-like corner shafts."""
    white=rgb(238,236,218); green=rgb(56,126,88); dark=rgb(72,64,50)
    c.fill_rect(x-11,base-11,x+11,base,white)
    c.fill_circle(x,base-7,3,INK);c.fill_rect(x-3,base-7,x+3,base,INK)
    for wx in (x-7,x+6):c.fill_rect(wx,base-7,wx+1,base-3,dark)
    c.fill_circle(x,base-15,5,green);c.fill_rect(x-5,base-15,x+5,base-11,green);c.line(x,base-20,x,base-24,GOLD)
    for tx in (x-12,x+12):c.fill_rect(tx-1,base-17,tx+1,base,white);c.fill_circle(tx,base-18,2,white);c.line(tx,base-20,tx,base-23,GOLD)


def draw_nahar_singh_cricket_stadium(c,x,base):
    """Nahar Singh Cricket Stadium: Faridabad cricket ground — oval stands,
    green square and compact pavilion."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete);c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-7,base-5,x+7,base-3,green)
    c.fill_rect(x-5,base-12,x+5,base-8,concrete);c.fill_poly([(x-6,base-12),(x,base-15),(x+6,base-12)],dark)
    for mx in (x-12,x+12):c.line(mx,base-7,mx,base-16,dark);c.set(mx,base-17,rgb(230,220,150))


def draw_anangpur_dam(c,x,base):
    """Anangpur Dam: ancient stone dam — long stepped masonry barrier between
    low hills, with spillway water below."""
    stone=rgb(150,122,82); dark=rgb(78,58,38); water=rgb(54,132,164); green=rgb(70,112,64)
    c.fill_poly([(x-17,base),(x-12,base-9),(x-5,base-3),(x+5,base-6),(x+13,base-10),(x+17,base)],green)
    # massive stepped dam face
    c.fill_rect(x-14,base-10,x+14,base-1,stone)
    for i,w in enumerate([28,24,20]):
        yy=base-10+i*3;c.line(x-w//2,yy,x+w//2,yy,dark)
    for bx in range(x-12,x+13,5):c.line(bx,base-9,bx,base-1,dark)
    # thin blue spill at foot
    c.fill_rect(x-6,base-1,x+6,base,water)


LANDMARKS=[
    ("surajkund",draw_surajkund,18),
    ("raja-nahar-singh-palace",draw_raja_nahar_singh_palace,54),
    ("baba-farid-tomb",draw_baba_farid_tomb,92),
    ("nahar-singh-cricket-stadium",draw_nahar_singh_cricket_stadium,128),
    ("anangpur-dam",draw_anangpur_dam,162),
]
