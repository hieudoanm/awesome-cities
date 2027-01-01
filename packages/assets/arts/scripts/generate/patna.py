"""Bespoke landmark portraits for Patna."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "patna"


def draw_golghar_dome(c,x,base):
    """Golghar Dome: beehive-shaped colonial granary — massive rounded dome with
    the signature external staircase spiralling up its flank."""
    stone=rgb(184,142,88); dark=rgb(92,66,42)
    # stepped circular plinth
    c.fill_ellipse(x,base-2,14,3,stone)
    c.fill_rect(x-12,base-4,x+12,base-1,stone)
    # broad beehive granary body/dome
    c.fill_circle(x,base-13,10,stone)
    c.fill_rect(x-10,base-13,x+10,base-4,stone)
    c.fill_ellipse(x,base-20,6,4,stone)
    # unmistakable zigzag external stair climbing the side
    pts=[(x-11,base-3),(x-8,base-7),(x-4,base-9),(x-1,base-13),(x+2,base-17)]
    for i in range(len(pts)-1):
        x1,y1=pts[i];x2,y2=pts[i+1]
        steps=max(abs(x2-x1),abs(y2-y1))*2+1
        for s in range(steps+1):
            t=s/steps;c.set(round(x1+(x2-x1)*t),round(y1+(y2-y1)*t),dark)
    # tiny top cap and doorway
    c.fill_rect(x-1,base-25,x+1,base-22,stone);c.fill_rect(x-1,base-6,x+1,base-1,INK)


def draw_takht_sri_patna_sahib(c,x,base):
    """Takht Sri Patna Sahib: Sikh shrine — white marble facade with multiple
    fluted domes, golden finials and a tall central cupola."""
    white=rgb(238,236,218); cream=rgb(224,204,154)
    c.fill_rect(x-14,base-11,x+14,base,white)
    for wx in range(x-12,x+13,5):c.fill_rect(wx,base-8,wx+1,base-2,INK)
    # central high onion dome and smaller flanking domes
    for cx,r,top in [(x,6,base-15),(x-9,4,base-13),(x+9,4,base-13),(x-14,3,base-11),(x+14,3,base-11)]:
        c.fill_circle(cx,top,r,white);c.fill_rect(cx-r,top,cx+r,base-10,white)
        c.line(cx,top-r,cx,top-r-4,GOLD);c.set(cx,top-r-5,GOLD)
    # arched entry and Sikh ochre pennant
    c.fill_circle(x,base-7,4,INK);c.fill_rect(x-4,base-7,x+4,base,INK)
    c.line(x,base-25,x,base-29,INK);c.fill_poly([(x,base-29),(x+5,base-27),(x,base-25)],rgb(230,132,30))


def draw_patna_museum(c,x,base):
    """Patna Museum: Indo-Saracenic museum — sandstone arcaded facade, corner
    chhatris and a prominent central bulbous dome."""
    stone=rgb(190,140,82); cream=rgb(226,190,130); dark=rgb(90,62,40)
    x0=x-15;c.fill_rect(x0,base-11,x0+30,base,stone)
    for wx in range(x0+2,x0+29,4):c.fill_circle(wx,base-7,1,INK);c.fill_rect(wx-1,base-7,wx+1,base-2,INK)
    # big central dome behind raised entrance bay
    c.fill_circle(x,base-17,6,cream);c.fill_rect(x-6,base-17,x+6,base-12,cream)
    c.line(x,base-23,x,base-27,GOLD)
    c.fill_rect(x-4,base-14,x+4,base,stone);c.fill_circle(x,base-7,3,INK);c.fill_rect(x-3,base-7,x+3,base,INK)
    # corner chhatris
    for cx in (x0+1,x0+29):
        c.fill_circle(cx,base-13,3,cream);c.line(cx,base-16,cx,base-19,dark)


def draw_mahavir_mandir(c,x,base):
    """Mahavir Mandir: landmark Hanuman temple — bright orange-white modern
    tower rising from a crowded rectangular shrine base."""
    saffron=rgb(222,104,36); white=rgb(238,230,204); dark=rgb(100,64,40)
    c.fill_rect(x-12,base-10,x+12,base,white)
    for wx in range(x-10,x+11,5):c.fill_rect(wx,base-8,wx+1,base-2,INK)
    # high tapering central shikhara
    widths=[13,11,9,7,5,4,3]
    for i,w in enumerate(widths):
        y0=base-10-i*3;c.fill_rect(x-w//2,y0-2,x+w//2,y0,saffron if i%2==0 else white)
        for wx in range(x-w//2+1,x+w//2,3):c.set(wx,y0-1,dark)
    c.line(x,base-31,x,base-35,GOLD)
    # small side shrines
    for tx in (x-10,x+10):
        c.fill_rect(tx-2,base-14,tx+2,base-10,white);c.fill_poly([(tx-3,base-14),(tx,base-18),(tx+3,base-14)],saffron)


def draw_moin_ul_haq_stadium(c,x,base):
    """Moin-ul-Haq Stadium: multi-use sports ground — oval concrete terraces,
    green field and compact pavilion."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete);c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-7,base-5,x+7,base-3,green)
    c.fill_rect(x-5,base-13,x+5,base-9,concrete);c.fill_poly([(x-6,base-13),(x,base-16),(x+6,base-13)],dark)
    for mx in (x-12,x+12):c.line(mx,base-7,mx,base-17,dark);c.fill_rect(mx-1,base-19,mx+1,base-17,rgb(230,220,150))


LANDMARKS=[
    ("golghar-dome",draw_golghar_dome,18),
    ("takht-sri-patna-sahib",draw_takht_sri_patna_sahib,54),
    ("patna-museum",draw_patna_museum,92),
    ("mahavir-mandir",draw_mahavir_mandir,128),
    ("moin-ul-haq-stadium",draw_moin_ul_haq_stadium,162),
]
