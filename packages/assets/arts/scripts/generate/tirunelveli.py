"""Bespoke landmark portraits for Tirunelveli."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "tirunelveli"


def draw_nellaiappar_temple(c,x,base):
    """Nellaiappar Temple: vast Shiva-Parvati temple complex — broad pillared
    mandapam fronted by twin towering multicolored Dravidian gopurams."""
    colors=[rgb(210,72,48),rgb(52,138,112),rgb(226,176,52),rgb(72,104,170)]
    cream=rgb(230,198,132)
    c.fill_rect(x-16,base-7,x+16,base,rgb(180,86,50))
    for wx in range(x-14,x+15,4):c.line(wx,base-6,wx,base-1,cream)
    for gx,h in [(x-7,24),(x+7,29)]:
        levels=5 if h==24 else 6
        for i in range(levels):
            w=[14,11,9,7,5,4][i];y0=base-7-i*4
            c.fill_rect(gx-w//2,y0-3,gx+w//2,y0,colors[i%4])
            for wx in range(gx-w//2+1,gx+w//2,3):c.set(wx,y0-2,INK)
        top=base-7-levels*4;c.fill_rect(gx-2,top,gx+2,top+2,GOLD);c.line(gx,top,gx,top-4,GOLD)


def draw_tirunelveli_cathedral(c,x,base):
    """Tirunelveli Cathedral: large Gothic cathedral — pale nave, pointed roof,
    lancet windows and a soaring central spire."""
    white=rgb(238,238,226); roof=rgb(104,84,68); dark=rgb(70,64,56)
    c.fill_rect(x-11,base-11,x+11,base,white)
    c.fill_poly([(x-13,base-11),(x,base-18),(x+13,base-11)],roof)
    for wx in (x-8,x-4,x+3,x+7):c.fill_rect(wx,base-8,wx+1,base-2,INK)
    c.fill_rect(x-4,base-24,x+4,base,white)
    c.fill_poly([(x-5,base-24),(x,base-35),(x+5,base-24)],white)
    c.line(x,base-35,x,base-39,dark)
    c.fill_circle(x,base-7,3,INK);c.fill_rect(x-3,base-7,x+3,base,INK)


def draw_manimuttam_church(c,x,base):
    """Manimuttam Church: local whitewashed church — compact gabled nave, small
    bell tower and cross-topped spire."""
    white=rgb(238,238,226); roof=rgb(132,82,52); dark=rgb(70,64,56)
    c.fill_rect(x-9,base-9,x+9,base,white)
    c.fill_poly([(x-11,base-9),(x,base-15),(x+11,base-9)],roof)
    c.fill_rect(x-3,base-19,x+3,base,white)
    c.fill_poly([(x-4,base-19),(x,base-27),(x+4,base-19)],white)
    c.line(x,base-27,x,base-31,dark);c.line(x-2,base-29,x+2,base-29,dark)
    c.fill_circle(x,base-6,2,INK);c.fill_rect(x-2,base-6,x+2,base,INK)


def draw_voc_stadium_tirunelveli(c,x,base):
    """VOC Stadium Tirunelveli: municipal athletics ground — oval stands, green
    field and small covered pavilion."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete);c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-7,base-5,x+7,base-3,green)
    c.fill_rect(x-5,base-12,x+5,base-8,concrete);c.fill_poly([(x-6,base-12),(x,base-15),(x+6,base-12)],dark)
    for mx in (x-12,x+12):c.line(mx,base-7,mx,base-16,dark);c.set(mx,base-17,rgb(230,220,150))


def draw_krishnapuram_temple(c,x,base):
    """Krishnapuram Temple: village Vishnu temple — compact colored gopuram over
    a simple stone mandapam."""
    colors=[rgb(210,72,48),rgb(52,138,112),rgb(226,176,52),rgb(72,104,170)]
    cream=rgb(230,198,132)
    c.fill_rect(x-11,base-8,x+11,base,rgb(180,86,50))
    for wx in range(x-9,x+10,4):c.fill_rect(wx,base-6,wx+1,base-2,cream)
    for i,w in enumerate([15,12,9,6,4]):
        y0=base-8-i*4;c.fill_rect(x-w//2,y0-3,x+w//2,y0,colors[i%4])
        for wx in range(x-w//2+1,x+w//2,3):c.set(wx,y0-2,INK)
    c.fill_rect(x-2,base-29,x+2,base-26,GOLD);c.line(x,base-29,x,base-33,GOLD)


LANDMARKS=[
    ("nellaiappar-temple",draw_nellaiappar_temple,18),
    ("tirunelveli-cathedral",draw_tirunelveli_cathedral,54),
    ("manimuttam-church",draw_manimuttam_church,92),
    ("voc-stadium-tirunelveli",draw_voc_stadium_tirunelveli,128),
    ("krishnapuram-temple",draw_krishnapuram_temple,162),
]
