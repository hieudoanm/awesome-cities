"""Bespoke landmark portraits for New Delhi."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "new-delhi"


def draw_india_gate(c,x,base):
    """India Gate: colossal sandstone triumphal arch — broad pylons, high round
    void, heavy cornice, shallow dome cap and recessed side arches."""
    stone=rgb(204,148,82); dark=rgb(130,88,48); light=rgb(230,184,110)
    x0=x-12; width=24
    # massive pylons and plinth
    c.fill_rect(x0,base-23,x0+6,base,stone)
    c.fill_rect(x0+width-6,base-23,x0+width,base,stone)
    c.fill_rect(x0-1,base-2,x0+width+1,base,dark)
    # central high arch void
    c.fill_rect(x-4,base-13,x+4,base,INK)
    c.fill_circle(x,base-13,4,INK)
    # arch ring, keystone and inner highlight
    c.line(x-5,base-13,x-5,base,dark); c.line(x+5,base-13,x+5,base,dark)
    c.fill_rect(x-1,base-18,x+1,base-16,light)
    # upper attic and cornice
    c.fill_rect(x0-1,base-27,x0+width+1,base-23,stone)
    c.line(x0-1,base-25,x0+width+1,base-25,dark)
    c.fill_rect(x-6,base-30,x+6,base-27,stone)
    c.fill_circle(x,base-31,3,stone)
    c.set(x,base-34,GOLD)
    # small side niches
    for px in (x0+2,x0+width-3):
        c.fill_rect(px-1,base-15,px+1,base-8,INK)
        c.fill_circle(px,base-15,1,INK)


def draw_qutb_minar(c,x,base):
    """Qutb Minar: tapering red sandstone victory tower — alternating angular
    and circular fluting, projecting balconies and a truncated crown."""
    red=rgb(170,82,50); dark=rgb(108,50,34); light=rgb(214,128,72)
    # stepped ruin/plinth
    c.fill_rect(x-9,base-2,x+9,base,dark)
    c.fill_rect(x-6,base-5,x+6,base-2,red)
    # tapering fluted shaft built in narrowing stages
    stages=[(5,base-5,base-15),(4,base-15,base-27),(3,base-27,base-38),(2,base-38,base-47)]
    for half,y1,y2 in stages:
        c.fill_poly([(x-half,y1),(x-half+1,y2),(x+half-1,y2),(x+half,y1)],red)
        for dx in range(-half+1,half):
            c.line(x+dx,y1,x+dx,y2,dark if dx%2 else light)
    # projecting circular balconies between stages
    for yy,hw in [(base-15,6),(base-27,5),(base-38,4)]:
        c.fill_rect(x-hw,yy-1,x+hw,yy+1,dark)
        for px in range(x-hw,x+hw+1,2): c.set(px,yy+2,red)
    c.fill_rect(x-2,base-49,x+2,base-47,red)
    c.line(x-2,base-49,x+2,base-49,dark)


def draw_red_fort(c,x,base):
    """Red Fort: immense red sandstone ramparts — crenellated curtain wall,
    arched Lahori gate, corner towers and white marble chhatri domes."""
    red=rgb(164,66,44); dark=rgb(98,38,30); white=rgb(220,206,174)
    # massive fort wall
    c.fill_rect(x-16,base-9,x+16,base,red)
    for bx in range(x-16,x+16,4): c.fill_rect(bx,base-11,bx+1,base-9,red)
    # rounded corner bastions
    for tx in (x-14,x+14):
        c.fill_circle(tx,base-9,4,red); c.fill_rect(tx-3,base-9,tx+3,base,red)
    # deep central gate with layered arch
    c.fill_rect(x-4,base-16,x+4,base,red)
    c.fill_rect(x-2,base-8,x+2,base,INK); c.fill_circle(x,base-8,2,INK)
    c.line(x-4,base-16,x+4,base-16,dark)
    # three small chhatris/domes above wall
    for dx in (-8,0,8):
        c.fill_rect(x+dx-2,base-15,x+dx+2,base-11,red)
        c.fill_circle(x+dx,base-16,3,white)
        c.set(x+dx,base-19,GOLD)


def draw_humayuns_tomb(c,x,base):
    """Humayun's Tomb: red sandstone Mughal mausoleum — high arched central iwan,
    great white double dome, corner chhatris and strict garden symmetry."""
    red=rgb(172,72,46); dark=rgb(104,42,30); white=rgb(226,216,190); green=rgb(68,126,66)
    # garden/plinth stripes
    c.fill_rect(x-14,base-1,x+14,base,green)
    c.fill_rect(x-12,base-4,x+12,base-1,red)
    # broad tomb body and high central iwan
    c.fill_rect(x-13,base-13,x+13,base-4,red)
    c.fill_rect(x-5,base-19,x+5,base-4,red)
    c.fill_rect(x-2,base-11,x+2,base-4,INK); c.fill_circle(x,base-11,2,INK)
    c.line(x-5,base-19,x+5,base-19,white)
    # side arches
    for ax in (x-9,x+9):
        c.fill_rect(ax-1,base-10,ax+1,base-4,INK); c.fill_circle(ax,base-10,1,INK)
    # iconic bulbous white dome on tall drum
    c.fill_rect(x-4,base-23,x+4,base-19,white)
    c.fill_circle(x,base-26,6,white)
    c.fill_circle(x,base-27,4,white)
    c.line(x,base-32,x,base-35,GOLD)
    # corner chhatris
    for dx in (-11,11):
        c.fill_rect(x+dx-2,base-16,x+dx+2,base-13,red)
        c.fill_circle(x+dx,base-17,2,white)


def draw_jama_masjid_delhi(c,x,base):
    """Jama Masjid Delhi: Mughal congregational mosque — broad red sandstone
    prayer hall, three white onion domes, striped minarets and grand stairway."""
    red=rgb(174,70,44); white=rgb(226,216,190); dark=rgb(102,42,30)
    # monumental stairs
    for i in range(4): c.fill_rect(x-10-i,base-i,x+10+i,base-i,rgb(128,72,52))
    # long prayer hall facade
    c.fill_rect(x-14,base-12,x+14,base-3,red)
    for ax in range(x-11,x+12,5):
        c.fill_rect(ax,base-8,ax+2,base-3,INK); c.fill_circle(ax+1,base-8,2,INK)
    # high central gate/iwan
    c.fill_rect(x-4,base-18,x+4,base-3,red)
    c.fill_rect(x-2,base-10,x+2,base-3,INK); c.fill_circle(x,base-10,2,INK)
    # three white onion domes
    for dx,r in [(-8,4),(0,6),(8,4)]:
        c.fill_rect(x+dx-r//2,base-14,x+dx+r//2,base-12,white)
        c.fill_circle(x+dx,base-14,r,white)
        c.set(x+dx,base-14-r-2,GOLD)
    # striped twin minarets
    for mx in (x-14,x+14):
        c.fill_rect(mx-2,base-24,mx+2,base,red)
        for yy in range(base-22,base-3,5): c.line(mx-2,yy,mx+2,yy,white)
        c.fill_circle(mx,base-25,3,white); c.set(mx,base-29,GOLD)


LANDMARKS=[
    ("india-gate",draw_india_gate,20),
    ("qutb-minar",draw_qutb_minar,56),
    ("red-fort",draw_red_fort,94),
    ("humayun-s-tomb",draw_humayuns_tomb,130),
    ("jama-masjid-delhi",draw_jama_masjid_delhi,162),
]
