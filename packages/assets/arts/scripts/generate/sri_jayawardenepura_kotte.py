"""Bespoke landmark portraits for Sri Jayawardenepura Kotte."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "sri-jayawardenepura-kotte"


def draw_sri_lankan_parliament(c,x,base):
    """Sri Lankan Parliament: Geoffrey Bawa's island legislature — cascading pale
    copper hip roofs on white colonnades, surrounded by Diyawanna water."""
    water=rgb(42,112,148); white=rgb(230,226,210); roof=rgb(150,96,58); dark=rgb(74,60,46)
    # lake and island plinth
    c.fill_rect(x-17,base-1,x+17,base,water)
    c.fill_rect(x-14,base-4,x+14,base-1,rgb(126,132,102))
    # long white colonnaded base
    c.fill_rect(x-13,base-11,x+13,base-4,white)
    for wx in range(x-11,x+12,4): c.line(wx,base-10,wx,base-4,dark)
    c.fill_rect(x-3,base-9,x+3,base-4,INK)
    # asymmetric cascade of hipped roof pavilions
    roofs=[(0,17,12),(-8,10,9),(8,10,9)]
    for dx,half,h in roofs:
        cx=x+dx; y=base-11
        c.fill_poly([(cx-half,y),(cx,y-h),(cx+half,y)],roof)
        c.line(cx-half,y,cx,y-h,dark); c.line(cx,y-h,cx+half,y,dark)
    c.line(x,base-23,x,base-26,GOLD)


def draw_diyatha_uyana_pagoda(c,x,base):
    """Diyatha Uyana Pagoda: serene white Sri Lankan bubble stupa on terraces,
    crowned by a gilt harmika and slender ceremonial spire."""
    white=rgb(236,232,214); shade=rgb(148,142,120); stone=rgb(150,138,110)
    # stepped circular terraces
    c.fill_ellipse(x,base-1,14,3,stone)
    c.fill_ellipse(x,base-4,11,3,stone)
    c.fill_rect(x-10,base-6,x+10,base-3,stone)
    # bubble dome and basal rings
    c.fill_circle(x,base-13,9,white)
    c.fill_rect(x-8,base-13,x+8,base-6,white)
    c.line(x-9,base-9,x+9,base-9,shade)
    # square harmika and tapering spire rings
    c.fill_rect(x-3,base-23,x+3,base-18,white)
    for i in range(6):
        yy=base-24-i*2; half=max(1,3-i//2)
        c.line(x-half,yy,x+half,yy,GOLD)
    c.line(x,base-36,x,base-39,GOLD)


def draw_dipendranatha_temple(c,x,base):
    """Dipendranatha Temple: compact Hindu kovil — stepped colorful gopuram
    tower crowded with shrine niches above a red-striped mandapa."""
    basecol=rgb(178,76,48); cream=rgb(226,196,132); colors=[rgb(210,70,50),rgb(52,140,118),rgb(230,176,54),rgb(70,110,170)]
    # striped mandapa hall
    c.fill_rect(x-14,base-8,x+14,base,basecol)
    for wx in range(x-12,x+13,4): c.fill_rect(wx,base-6,wx+1,base-2,cream)
    # tapering gopuram storeys, dense and polychrome
    widths=[22,18,14,10,7]
    for i,w in enumerate(widths):
        y0=base-9-i*5; y1=y0-4
        c.fill_rect(x-w//2,y1,x+w//2,y0,colors[i%4])
        for wx in range(x-w//2+2,x+w//2,4):
            c.fill_rect(wx,y1+1,wx+1,y0-1,INK)
        c.fill_rect(x-w//2-1,y0,x+w//2+1,y0,cream)
    # gold crown finials
    c.fill_rect(x-3,base-34,x+3,base-30,GOLD)
    for fx in (-2,0,2): c.line(x+fx,base-34,x+fx,base-37,GOLD)


def draw_beddegana_monument(c,x,base):
    """Beddegana monument: Veherakanda ruins — two non-identical ancient brick
    stupas on one long raised laterite platform."""
    laterite=rgb(154,82,52); dark=rgb(90,52,38); brick=rgb(184,104,68)
    # long rectangular kabok/laterite terrace
    c.fill_rect(x-16,base-5,x+16,base,laterite)
    for wx in range(x-15,x+16,4): c.line(wx,base-5,wx,base,dark)
    c.fill_rect(x-2,base-3,x+2,base,dark)
    # large ancient stupa left and smaller stupa right
    c.fill_circle(x-6,base-11,6,brick)
    c.fill_rect(x-11,base-11,x-1,base-5,brick)
    c.fill_circle(x+7,base-9,4,brick)
    c.fill_rect(x+4,base-9,x+10,base-5,brick)
    # three visible basal tiers on each stupa
    for cx,r in [(x-6,6),(x+7,4)]:
        for j in range(3): c.line(cx-r+j,base-5,cx+r-j,base-5,dark)
        c.line(cx,base-11-r//2,cx,base-14-r//2,dark)


def draw_jayawardenepura_museum(c,x,base):
    """Jayawardenepura Museum: low archaeological museum with columned porch,
    red tiled roof and small displayed-artifact windows."""
    wall=rgb(214,198,160); roof=rgb(142,70,44); dark=rgb(80,58,42)
    x0=x-15
    c.fill_rect(x0,base-12,x0+30,base,wall)
    c.fill_poly([(x0-2,base-12),(x,base-19),(x0+32,base-12)],roof)
    c.line(x0-2,base-12,x,base-19,dark); c.line(x,base-19,x0+32,base-12,dark)
    # central columned porch
    c.fill_rect(x-5,base-10,x+5,base,dark)
    for px in (x-4,x,x+4): c.line(px,base-9,px,base-1,wall)
    c.fill_rect(x-2,base-6,x+2,base,INK)
    # artifact-like colored displays in side windows
    for wx,col in [(x0+3,rgb(170,90,48)),(x0+8,rgb(80,116,140)),(x0+20,rgb(190,150,54)),(x0+25,rgb(100,130,80))]:
        c.fill_rect(wx,base-8,wx+3,base-4,INK)
        c.set(wx+1,base-6,col); c.set(wx+2,base-5,col)


LANDMARKS=[
    ("sri-lankan-parliament",draw_sri_lankan_parliament,20),
    ("diyatha-uyana-pagoda",draw_diyatha_uyana_pagoda,56),
    ("dipendranatha-temple",draw_dipendranatha_temple,94),
    ("beddegana-monument",draw_beddegana_monument,128),
    ("jayawardenepura-museum",draw_jayawardenepura_museum,163),
]
