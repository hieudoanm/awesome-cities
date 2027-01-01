"""Bespoke landmark portraits for Bengaluru."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "bengaluru"


def draw_bangalore_palace(c,x,base):
    """Bangalore Palace: Tudor-style palace — battlemented granite facade,
    crenellated corner towers, pointed turrets and arched windows."""
    stone=rgb(178,142,100); dark=rgb(88,64,46); roof=rgb(104,70,50)
    # broad castellated facade
    c.fill_rect(x-15,base-13,x+15,base,stone)
    for wx in range(x-15,x+16,4): c.fill_rect(wx,base-15,wx+1,base-13,stone)
    # corner towers with taller crenellations and conical caps
    for tx in (x-14,x+14):
        c.fill_rect(tx-3,base-20,tx+3,base,stone)
        for ox in (-2,0,2): c.fill_rect(tx+ox,base-22,tx+ox+1,base-20,stone)
        c.fill_poly([(tx-3,base-22),(tx,base-28),(tx+3,base-22)],roof)
    # central Tudor gable and arched entrance
    c.fill_rect(x-5,base-18,x+5,base,stone)
    c.fill_poly([(x-6,base-18),(x,base-25),(x+6,base-18)],roof)
    c.fill_circle(x,base-8,3,INK); c.fill_rect(x-3,base-8,x+3,base,INK)
    for wx in range(x-10,x+11,5):
        c.fill_rect(wx,base-10,wx+1,base-4,INK); c.set(wx,base-11,INK)


def draw_vidhana_soudha(c,x,base):
    """Vidhana Soudha: monumental neo-Dravidian legislature — grand symmetrical
    colonnade, broad stairs, central dome and smaller corner pavilions."""
    granite=rgb(212,188,136); dark=rgb(106,82,54); gold=rgb(210,158,48)
    # wide ceremonial stairs
    for i in range(4): c.fill_rect(x-15+i,base-i,x+15-i,base-i,dark)
    # long columned facade
    c.fill_rect(x-14,base-12,x+14,base-3,granite)
    for wx in range(x-11,x+12,3): c.line(wx,base-11,wx,base-3,dark)
    # projecting central portico
    c.fill_rect(x-6,base-17,x+6,base-3,granite)
    c.fill_poly([(x-7,base-17),(x,base-22),(x+7,base-17)],dark)
    # large central neo-Dravidian dome and flanking cupolas
    c.fill_circle(x,base-23,6,granite)
    c.fill_rect(x-6,base-23,x+6,base-17,granite)
    c.line(x,base-29,x,base-33,gold)
    for cx in (x-11,x+11):
        c.fill_circle(cx,base-15,3,granite); c.line(cx,base-18,cx,base-21,gold)


def draw_bull_temple_bangalore(c,x,base):
    """Bull Temple: Dodda Basavana Gudi — compact Vijayanagara shrine sheltering
    the enormous black Nandi bull, with stepped brick tower behind."""
    stone=rgb(204,156,92); brick=rgb(164,82,48); dark=rgb(70,54,40)
    # shrine base and pillared porch
    c.fill_rect(x-13,base-10,x+13,base,stone)
    for px in (x-10,x-5,x,x+5,x+10): c.line(px,base-9,px,base,dark)
    # receding Dravidian vimana tiers
    for i,(w,h) in enumerate([(18,4),(14,4),(10,4),(6,3)]):
        y0=base-11-i*h-(i*0); y1=y0-h+1
        c.fill_rect(x-w//2,y1,x+w//2,y0,brick if i%2==0 else stone)
    c.line(x,base-28,x,base-31,GOLD)
    # huge dark Nandi silhouette reclining before the shrine
    c.fill_ellipse(x,base-3,8,4,INK)
    c.fill_circle(x-7,base-5,3,INK)
    c.line(x-9,base-7,x-11,base-10,GOLD); c.line(x-6,base-7,x-5,base-10,GOLD)
    c.set(x-8,base-6,rgb(230,230,210))


def draw_bangalore_fort(c,x,base):
    """Bangalore Fort: surviving granite-and-brick fortification — crenellated
    walls, rounded bastion and arched Mysore gateway."""
    stone=rgb(162,128,88); brick=rgb(148,78,48); dark=rgb(78,54,38)
    # irregular fort wall and rounded bastions
    c.fill_rect(x-15,base-10,x+15,base,stone)
    for bx in (x-15,x+15):
        c.fill_circle(bx,base-6,4,stone)
        c.fill_rect(bx-4,base-6,bx+4,base,stone)
    # crenellated top
    for wx in range(x-15,x+16,4): c.fill_rect(wx,base-12,wx+1,base-10,brick)
    # central arched gate with brick frame
    c.fill_rect(x-5,base-14,x+5,base,brick)
    c.fill_circle(x,base-8,4,INK); c.fill_rect(x-4,base-8,x+4,base,INK)
    # small parapet finials
    for fx in (-10,-5,0,5,10): c.line(x+fx,base-12,x+fx,base-15,dark)


def draw_kanteerava_stadium(c,x,base):
    """Kanteerava Stadium: Bengaluru athletics bowl — sweeping concrete terraces,
    red running track rim and grass center."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72); track=rgb(174,72,48)
    c.fill_ellipse(x,base-5,15,6,concrete)
    c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,9,3,track)
    c.fill_ellipse(x,base-5,6,2,green)
    c.fill_rect(x-6,base-5,x+6,base-3,green)
    # two simple floodlight pylons
    for fx in (-13,13):
        c.line(x+fx,base-8,x+fx,base-17,INK)
        c.fill_rect(x+fx-2,base-18,x+fx+2,base-16,rgb(224,224,196))


LANDMARKS=[
    ("bangalore-palace",draw_bangalore_palace,18),
    ("vidhana-soudha",draw_vidhana_soudha,54),
    ("bull-temple-bangalore",draw_bull_temple_bangalore,92),
    ("bangalore-fort",draw_bangalore_fort,126),
    ("kanteerava-stadium",draw_kanteerava_stadium,162),
]
