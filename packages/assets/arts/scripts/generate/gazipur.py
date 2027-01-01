"""Bespoke landmark portraits for Gazipur."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "gazipur"


def draw_baitur_rauf(c,x,base):
    """Baitur Rauf: Marina Tabassum's domeless brick mosque — a perfect square
    terracotta envelope on a high plinth, porous brick walls and a qibla slit."""
    brick=rgb(166,82,52); dark=rgb(92,48,34); light=rgb(218,150,104)
    # high communal plinth and steps
    c.fill_rect(x-16,base-3,x+16,base,dark)
    c.fill_rect(x-4,base-5,x+4,base-3,light)
    # severe square brick envelope, no dome or minaret
    c.fill_rect(x-14,base-20,x+14,base-3,brick)
    # porous brick lattice: ordered small voids across the facade
    for yy in range(base-17,base-5,3):
        for wx in range(x-11,x+12,4): c.set(wx,yy,dark)
    # qibla light slit and thick splayed edge
    c.fill_rect(x-1,base-18,x+1,base-4,INK)
    c.line(x-2,base-18,x-4,base-4,light)
    c.line(x+2,base-18,x+4,base-4,light)
    # flat shadowed roof plane
    c.fill_rect(x-14,base-21,x+14,base-20,dark)


def draw_masjid_al_mustafa(c,x,base):
    """Masjid Al Mustafa: neighborhood mosque with a broad pale prayer hall,
    green central dome and two slim white minarets."""
    white=rgb(230,230,216); green=rgb(48,132,88); shade=rgb(142,146,136)
    c.fill_rect(x-12,base-12,x+12,base,white)
    # central pointed portal and flanking windows
    c.fill_circle(x,base-8,3,INK); c.fill_rect(x-3,base-8,x+3,base,INK)
    for wx in (x-8,x+6): c.fill_rect(wx,base-7,wx+2,base-3,shade)
    # green dome on octagonal-looking drum
    c.fill_rect(x-5,base-15,x+5,base-12,white)
    c.fill_circle(x,base-16,6,green)
    c.fill_rect(x-6,base-16,x+6,base-13,green)
    c.line(x,base-22,x,base-26,GOLD)
    # paired corner minarets with balconies
    for mx in (x-14,x+14):
        c.fill_rect(mx-1,base-25,mx+1,base,white)
        c.fill_rect(mx-3,base-17,mx+3,base-15,white)
        c.fill_circle(mx,base-26,2,green)
        c.line(mx,base-28,mx,base-31,GOLD)


def draw_gazipur_stadium(c,x,base):
    """Gazipur Stadium: compact concrete sports bowl with dark seating cavity,
    vivid field and corner floodlight masts."""
    concrete=rgb(168,164,146); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,16,6,concrete)
    c.fill_ellipse(x,base-5,13,4,dark)
    c.fill_ellipse(x,base-5,9,3,green)
    c.fill_rect(x-8,base-5,x+8,base-3,green)
    # four spindly floodlights make this ground distinct
    for fx in (-15,15):
        c.line(x+fx,base-8,x+fx,base-18,INK)
        c.fill_rect(x+fx-2,base-19,x+fx+2,base-17,rgb(220,220,190))


def draw_gazipur_central_mosque(c,x,base):
    """Gazipur Central Mosque: formal city mosque — symmetrical three-arch front,
    large white central dome flanked by two smaller domes and tall minarets."""
    white=rgb(236,234,220); shade=rgb(150,150,136); dome=rgb(210,170,72)
    c.fill_rect(x-14,base-13,x+14,base,white)
    # triple arcade
    for cx,r in [(x,4),(x-8,2),(x+8,2)]:
        c.fill_circle(cx,base-8,r,INK)
        c.fill_rect(cx-r,base-8,cx+r,base,INK)
    # three domes, center largest
    for cx,r,top in [(x,7,base-14),(x-9,4,base-13),(x+9,4,base-13)]:
        c.fill_circle(cx,top,r,dome)
        c.fill_rect(cx-r,top,cx+r,base-12,dome)
        c.line(cx,top-r,cx,top-r-3,GOLD)
    # tall paired minarets
    for mx in (x-15,x+15):
        c.fill_rect(mx-1,base-28,mx+1,base,white)
        c.fill_rect(mx-3,base-19,mx+3,base-17,shade)
        c.fill_circle(mx,base-29,2,dome)
        c.line(mx,base-31,mx,base-34,GOLD)


def draw_gazipur_church(c,x,base):
    """Gazipur Church: small white Bangladeshi church — steep gable, pointed
    windows, central tower and simple cross."""
    white=rgb(232,230,216); roof=rgb(116,72,52); dark=rgb(74,64,56)
    # nave and steep roof
    c.fill_rect(x-11,base-11,x+11,base,white)
    c.fill_poly([(x-13,base-11),(x,base-19),(x+13,base-11)],roof)
    c.line(x-13,base-11,x,base-19,dark); c.line(x,base-19,x+13,base-11,dark)
    # central front tower rising through the gable
    c.fill_rect(x-3,base-23,x+3,base,white)
    c.fill_poly([(x-4,base-23),(x,base-29),(x+4,base-23)],roof)
    c.line(x,base-29,x,base-34,dark); c.line(x-2,base-32,x+2,base-32,dark)
    # pointed doorway and lancet windows
    c.fill_circle(x,base-7,3,INK); c.fill_rect(x-3,base-7,x+3,base,INK)
    for wx in (x-8,x+6): c.fill_rect(wx,base-8,wx+2,base-3,INK)


LANDMARKS=[
    ("baitur-rauf",draw_baitur_rauf,20),
    ("masjid-al-mustafa",draw_masjid_al_mustafa,56),
    ("gazipur-stadium",draw_gazipur_stadium,90),
    ("gazipur-central-mosque",draw_gazipur_central_mosque,128),
    ("gazipur-church",draw_gazipur_church,162),
]
