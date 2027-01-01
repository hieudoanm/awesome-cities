"""Bespoke landmark portraits for Vadodara."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "vadodara"


def draw_lakshmi_vilas_palace(c,x,base):
    """Lakshmi Vilas Palace: vast Indo-Saracenic royal palace — layered arcades,
    many domes and a soaring ornate central clock-like tower."""
    stone=rgb(202,154,94); cream=rgb(232,190,124); dark=rgb(88,58,36)
    x0=x-16;c.fill_rect(x0,base-12,x0+32,base,stone)
    # arcade across sprawling facade
    for wx in range(x0+2,x0+31,4):c.fill_circle(wx,base-7,1,INK);c.fill_rect(wx-1,base-7,wx+1,base-2,INK)
    # corner domes
    for cx in (x0+2,x0+30):
        c.fill_circle(cx,base-15,4,cream);c.fill_rect(cx-4,base-15,cx+4,base-12,cream);c.line(cx,base-19,cx,base-22,GOLD)
    # grand central tower with stages, clock and spire
    c.fill_rect(x-5,base-24,x+5,base,stone)
    c.fill_rect(x-4,base-19,x+4,base-15,cream);c.fill_circle(x,base-17,2,INK)
    c.fill_rect(x-3,base-31,x+3,base-24,stone)
    c.fill_circle(x,base-34,4,cream);c.line(x,base-38,x,base-42,GOLD)


def draw_eme_temple_vadodara(c,x,base):
    """EME Temple Vadodara: unique modern geodesic aluminium shrine — faceted
    silver dome of triangular panels rising from a low circular base."""
    silver=rgb(190,198,196); dark=rgb(86,94,94); saffron=rgb(222,104,36)
    # low circular plinth
    c.fill_ellipse(x,base-3,13,4,silver);c.fill_rect(x-12,base-5,x+12,base-2,silver)
    # faceted geodesic dome
    c.fill_circle(x,base-13,9,silver)
    c.fill_rect(x-9,base-13,x+9,base-5,silver)
    # triangular panel lattice
    for dx in range(-8,9,4):c.line(x+dx,base-5,x,base-22,dark)
    for yy in range(base-19,base-5,4):c.line(x-8,yy,x+8,yy,dark)
    # small saffron sacred finial
    c.line(x,base-22,x,base-27,saffron);c.fill_circle(x,base-28,1,GOLD)


def draw_sayaji_baug_museum(c,x,base):
    """Sayaji Baug Museum: Baroda museum building — red-brick colonial hall,
    central pediment, arched windows and small dome."""
    brick=rgb(164,82,52); cream=rgb(226,190,130); dark=rgb(78,56,40)
    x0=x-14;c.fill_rect(x0,base-10,x0+28,base,brick)
    c.fill_rect(x0,base-12,x0+28,base-10,cream)
    for wx in range(x0+2,x0+27,5):c.fill_circle(wx,base-6,1,INK);c.fill_rect(wx-1,base-6,wx+1,base-2,INK)
    c.fill_rect(x-4,base-15,x+4,base,brick)
    c.fill_poly([(x-5,base-15),(x,base-20),(x+5,base-15)],cream)
    c.fill_circle(x,base-21,3,cream);c.line(x,base-24,x,base-27,GOLD)
    c.fill_rect(x-2,base-8,x+2,base,INK)


def draw_kirti_mandir_vadodara(c,x,base):
    """Kirti Mandir Vadodara: royal cenotaph temple — pale marble platform with
    a soaring central shikhara and smaller corner shrines."""
    white=rgb(238,232,210); cream=rgb(224,204,154); saffron=rgb(222,104,36)
    c.fill_rect(x-13,base-9,x+13,base,white)
    for wx in range(x-11,x+12,5):c.fill_rect(wx,base-7,wx+1,base-2,INK)
    # high tapering central tower
    widths=[11,9,7,5,4,3]
    for i,w in enumerate(widths):
        y0=base-9-i*3;c.fill_rect(x-w//2,y0-2,x+w//2,y0,white)
        c.line(x-w//2,y0,x+w//2,y0,cream)
    c.fill_circle(x,base-29,2,cream);c.line(x,base-31,x,base-35,saffron)
    # corner miniature shikhara shrines
    for tx in (x-10,x+10):
        c.fill_rect(tx-2,base-13,tx+2,base-9,white);c.fill_poly([(tx-3,base-13),(tx,base-17),(tx+3,base-13)],cream)


def draw_vadodara_international_stadium(c,x,base):
    """Vadodara International Stadium: modern cricket stadium — broad oval ring,
    green square, roofline and four floodlight pylons."""
    concrete=rgb(170,166,148); blue=rgb(70,110,160); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,16,7,concrete);c.fill_ellipse(x,base-5,13,5,blue)
    c.fill_ellipse(x,base-5,9,3,green);c.fill_rect(x-8,base-5,x+8,base-3,green)
    c.line(x-14,base-10,x+14,base-10,dark)
    for mx in (x-13,x-6,x+6,x+13):c.line(mx,base-7,mx,base-18,dark);c.fill_rect(mx-1,base-20,mx+1,base-18,rgb(230,220,150))


LANDMARKS=[
    ("lakshmi-vilas-palace",draw_lakshmi_vilas_palace,18),
    ("eme-temple-vadodara",draw_eme_temple_vadodara,54),
    ("sayaji-baug-museum",draw_sayaji_baug_museum,92),
    ("kirti-mandir-vadodara",draw_kirti_mandir_vadodara,128),
    ("vadodara-international-stadium",draw_vadodara_international_stadium,162),
]
