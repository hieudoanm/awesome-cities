"""Bespoke landmark portraits for Bhopal."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "bhopal"


def draw_taj_ul_masajid(c,x,base):
    """Taj-ul-Masajid: one of India's largest mosques — vast pink facade, three
    white domes and two exceptionally tall minarets."""
    pink=rgb(196,92,74); white=rgb(238,234,214); dark=rgb(98,50,40)
    # very broad pink prayer hall
    c.fill_rect(x-15,base-13,x+15,base,pink)
    # three high arched entrances
    for cx,r in [(x,4),(x-8,3),(x+8,3)]:
        c.fill_circle(cx,base-8,r,INK); c.fill_rect(cx-r,base-8,cx+r,base,INK)
    # three white domes, center largest
    for cx,r,top in [(x,6,base-15),(x-9,4,base-14),(x+9,4,base-14)]:
        c.fill_circle(cx,top,r,white); c.fill_rect(cx-r,top,cx+r,base-12,white)
        c.line(cx,top-r,cx,top-r-3,GOLD)
    # signature twin towering minarets
    for mx in (x-16,x+16):
        c.fill_rect(mx-1,base-34,mx+1,base,pink)
        for yy in (base-27,base-20): c.fill_rect(mx-2,yy,mx+2,yy+1,dark)
        c.fill_circle(mx,base-35,2,white); c.line(mx,base-37,mx,base-40,GOLD)


def draw_sanchi_stupa(c,x,base):
    """Sanchi Stupa: Great Stupa — perfect stone hemisphere with squared harmika,
    triple railings and ornate torana gateway in front."""
    stone=rgb(188,152,98); dark=rgb(96,72,46); light=rgb(220,184,124)
    # circular vedika/base terraces
    c.fill_ellipse(x,base-2,14,3,stone)
    c.fill_rect(x-12,base-5,x+12,base-2,stone)
    # great hemispherical anda
    c.fill_circle(x,base-11,9,stone)
    c.fill_rect(x-9,base-11,x+9,base-5,stone)
    # square harmika and triple chattra spire
    c.fill_rect(x-3,base-22,x+3,base-18,light)
    for i in range(3):
        yy=base-23-i*2; half=4-i
        c.line(x-half,yy,x+half,yy,dark)
    c.line(x,base-29,x,base-31,dark)
    # ornate torana gateway: two pillars and three architraves
    for px in (x-11,x+11): c.fill_rect(px-1,base-17,px+1,base-2,dark)
    for yy,w in [(base-18,13),(base-21,11),(base-24,9)]:
        c.line(x-w,yy,x+w,yy,dark)
        for px in range(x-w+2,x+w,4): c.set(px,yy-1,light)


def draw_bhimbetka_monument(c,x,base):
    """Bhimbetka Monument: ancient sandstone rock shelters — layered ochre cliff
    overhangs, dark cave mouths and faint red rock-art marks."""
    rock=rgb(178,116,66); dark=rgb(82,54,36); red=rgb(190,54,40)
    # stacked weathered rock mass
    c.fill_poly([(x-16,base),(x-14,base-15),(x-6,base-20),(x+5,base-17),(x+13,base-9),(x+16,base)],rock)
    # layered sedimentary strata
    for yy,w in [(base-6,15),(base-10,13),(base-14,10)]:
        c.line(x-w,yy,x+w,yy,dark)
    # multiple black shelter/cave mouths beneath overhangs
    for cx,y,rx,ry in [(x-7,base-5,4,3),(x+4,base-8,5,4),(x+9,base-3,3,2)]:
        c.fill_ellipse(cx,y,rx,ry,INK)
    # tiny red ochre rock-art figures inside largest shelter
    c.line(x+3,base-9,x+3,base-7,red); c.line(x+3,base-8,x+5,base-8,red)
    c.line(x+6,base-9,x+6,base-7,red)


def draw_bhopal_lake_bridge(c,x,base):
    """Bhopal Lake Bridge: long low causeway across Upper Lake — repeated arches,
    lamp posts and broad blue water."""
    concrete=rgb(176,164,136); dark=rgb(86,76,62); water=rgb(38,116,154)
    # lake and long horizontal bridge deck
    c.fill_rect(x-17,base-1,x+17,base,water)
    c.fill_rect(x-16,base-8,x+16,base-5,concrete)
    # repeated arch openings through causeway
    for cx in range(x-12,x+13,6):
        c.fill_circle(cx,base-4,2,water); c.fill_rect(cx-2,base-4,cx+2,base-1,water)
    # railings and evenly spaced lamps
    c.line(x-16,base-10,x+16,base-10,dark)
    for px in range(x-13,x+14,7):
        c.line(px,base-10,px,base-15,dark); c.set(px,base-16,rgb(230,220,150))


def draw_tatya_tope_stadium(c,x,base):
    """Tatya Tope Stadium: municipal sports bowl — oval concrete seating, green
    field and simple scoreboard."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete)
    c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green)
    c.fill_rect(x-7,base-5,x+7,base-3,green)
    c.fill_rect(x-4,base-12,x+4,base-9,INK)
    for rx in range(-11,12,5): c.line(x+rx,base-8,x+rx,base-4,concrete)


LANDMARKS=[
    ("taj-ul-masajid",draw_taj_ul_masajid,18),
    ("sanchi-stupa",draw_sanchi_stupa,54),
    ("bhimbetka-monument",draw_bhimbetka_monument,92),
    ("bhopal-lake-bridge",draw_bhopal_lake_bridge,128),
    ("tatya-tope-stadium",draw_tatya_tope_stadium,162),
]
