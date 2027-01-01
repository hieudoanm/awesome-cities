"""Bespoke landmark portraits for Hyderabad."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "hyderabad"


def draw_charminar(c,x,base):
    """Charminar: Hyderabad's square triumphal mosque-monument — four soaring
    minarets, great central pointed arch and ornate small upper arcades."""
    stone=rgb(202,168,112); dark=rgb(96,72,48); gold=GOLD
    # massive square body
    c.fill_rect(x-10,base-17,x+10,base,stone)
    # great pointed central arch and flanking smaller arches
    c.fill_circle(x,base-9,5,INK); c.fill_rect(x-5,base-9,x+5,base,INK)
    for cx in (x-7,x+7):
        c.fill_circle(cx,base-7,2,INK); c.fill_rect(cx-2,base-7,cx+2,base,INK)
    # upper arcade row and projecting balcony
    c.fill_rect(x-11,base-19,x+11,base-17,dark)
    for wx in range(x-8,x+9,4): c.fill_rect(wx,base-16,wx+1,base-13,INK)
    # four signature fluted minarets with balconies and onion caps
    for mx in (x-11,x-6,x+6,x+11):
        h=36 if abs(mx-x)>8 else 32
        c.fill_rect(mx-1,base-h,mx+1,base,stone)
        for yy in (base-h+7,base-h+15): c.fill_rect(mx-2,yy,mx+2,yy+1,dark)
        c.fill_circle(mx,base-h-1,2,stone)
        c.line(mx,base-h-3,mx,base-h-5,gold)


def draw_golconda_fort(c,x,base):
    """Golconda Fort: cyclopean granite hill fortress — crenellated ramparts
    climbing a rocky hill, rounded bastions and the citadel above."""
    rock=rgb(132,112,86); wall=rgb(164,132,88); dark=rgb(70,56,42)
    # rocky granite hill
    c.fill_poly([(x-17,base),(x-10,base-11),(x-3,base-7),(x+4,base-15),(x+15,base)],rock)
    # ascending rampart segments
    c.line(x-14,base-4,x-5,base-12,wall); c.line(x-5,base-12,x+5,base-7,wall); c.line(x+5,base-7,x+13,base-3,wall)
    for px,py in [(-14,-4),(-10,-8),(-5,-12),(0,-10),(5,-7),(10,-5),(13,-3)]:
        c.fill_rect(x+px,base+py-2,x+px+1,base+py,wall)
    # rounded bastions and gate
    for bx,by in [(x-11,base-5),(x+9,base-4)]:
        c.fill_circle(bx,by,3,wall); c.fill_rect(bx-3,by,bx+3,base,wall)
    c.fill_circle(x-2,base-4,3,INK); c.fill_rect(x-5,base-4,x+1,base,INK)
    # citadel block and lookout on summit
    c.fill_rect(x+1,base-22,x+9,base-13,wall)
    for wx in range(x+2,x+9,3): c.fill_rect(wx,base-24,wx+1,base-22,wall)
    c.line(x+5,base-24,x+5,base-29,dark)


def draw_mecca_masjid(c,x,base):
    """Mecca Masjid: monumental Hyderabad mosque — long granite arcaded facade,
    triple arched entry, small domes and paired minarets."""
    granite=rgb(204,178,126); dark=rgb(94,72,48); white=rgb(230,226,208)
    c.fill_rect(x-15,base-13,x+15,base,granite)
    # rhythmic facade arches with dominant central trio
    for cx,r in [(x,4),(x-6,3),(x+6,3),(x-12,2),(x+12,2)]:
        c.fill_circle(cx,base-8,r,INK); c.fill_rect(cx-r,base-8,cx+r,base,INK)
    # crenellated/arcaded parapet
    for wx in range(x-14,x+15,4): c.fill_rect(wx,base-15,wx+1,base-13,granite)
    # small white domes and tall corner minarets
    for cx in (x-8,x,x+8):
        c.fill_circle(cx,base-16,3,white); c.line(cx,base-19,cx,base-22,GOLD)
    for mx in (x-16,x+16):
        c.fill_rect(mx-1,base-28,mx+1,base,granite)
        c.fill_rect(mx-2,base-20,mx+2,base-18,dark)
        c.fill_circle(mx,base-29,2,white); c.line(mx,base-31,mx,base-34,GOLD)


def draw_falaknuma_palace(c,x,base):
    """Falaknuma Palace: white Italianate palace — long arcaded symmetrical
    facade, central pediment and domed tower, raised above gardens."""
    white=rgb(232,228,210); shade=rgb(146,146,134); roof=rgb(118,92,68); green=rgb(66,112,66)
    # garden/plinth strip
    c.fill_rect(x-16,base-1,x+16,base,green)
    # long palace wings
    c.fill_rect(x-15,base-11,x+15,base-1,white)
    for wx in range(x-12,x+13,4):
        c.fill_circle(wx+1,base-7,2,INK); c.fill_rect(wx,base-7,wx+2,base-1,INK)
    # central projecting pedimented block
    c.fill_rect(x-5,base-16,x+5,base-1,white)
    c.fill_poly([(x-6,base-16),(x,base-21),(x+6,base-16)],roof)
    # small dome/tower over the center
    c.fill_circle(x,base-22,4,white)
    c.fill_rect(x-4,base-22,x+4,base-17,white)
    c.line(x,base-26,x,base-30,GOLD)
    # corner cupolas
    for cx in (x-13,x+13): c.fill_circle(cx,base-13,2,white)


def draw_rajiv_gandhi_stadium_hyderabad(c,x,base):
    """Rajiv Gandhi Stadium Hyderabad: modern cricket bowl — pale oval stands,
    dark rim, green pitch and steep floodlight pylons."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete)
    c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green)
    c.fill_rect(x-7,base-5,x+7,base-3,green)
    for side in (-1,1):
        c.line(x+side*12,base-8,x+side*15,base-21,INK)
        c.fill_rect(x+side*15-2,base-22,x+side*15+2,base-20,rgb(224,224,196))


LANDMARKS=[
    ("charminar",draw_charminar,18),
    ("golconda-fort",draw_golconda_fort,54),
    ("mecca-masjid",draw_mecca_masjid,92),
    ("falaknuma-palace",draw_falaknuma_palace,128),
    ("rajiv-gandhi-stadium-hyderabad",draw_rajiv_gandhi_stadium_hyderabad,162),
]
