"""Bespoke landmark portraits for Chattogram."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "chattogram"


def draw_chittagong_court_building(c,x,base):
    """Chittagong Court Building: red Indo-British courthouse on Fairy Hill —
    long arched two-storey facade with corner towers capped by Mughal cupolas."""
    brick=rgb(168,72,46); dark=rgb(92,46,34); cream=rgb(218,184,126); green=rgb(64,108,62)
    # green hill plinth
    c.fill_poly([(x-17,base),(x-8,base-5),(x+9,base-5),(x+17,base)],green)
    # long two-storey red facade
    c.fill_rect(x-14,base-16,x+14,base-5,brick)
    # continuous ground arches and twin upper arches
    for wx in range(x-11,x+12,5):
        c.fill_circle(wx+1,base-9,2,INK)
        c.fill_rect(wx,base-9,wx+2,base-5,INK)
        c.fill_circle(wx+1,base-13,1,INK)
    c.fill_rect(x-15,base-17,x+15,base-16,cream)
    # flanking square towers with little Mughal domes/cupolas
    for tx in (x-15,x+15):
        c.fill_rect(tx-2,base-20,tx+2,base-5,brick)
        c.fill_circle(tx,base-21,3,cream)
        c.line(tx,base-24,tx,base-26,GOLD)
        for ox in (-2,2): c.set(tx+ox,base-20,GOLD)


def draw_guliakhali_mosque(c,x,base):
    """Guliakhali Mosque: modest Bengal mosque — white prayer hall, central
    arched portal, single dome and slender corner minaret."""
    white=rgb(232,230,214); shade=rgb(148,146,130); green=rgb(58,130,92)
    c.fill_rect(x-13,base-12,x+13,base,white)
    # central pointed-arched portal and flanking slit windows
    c.fill_circle(x,base-9,4,INK)
    c.fill_rect(x-4,base-9,x+4,base,INK)
    for wx in (x-9,x+8): c.fill_rect(wx,base-8,wx+2,base-3,shade)
    # central green dome and drum
    c.fill_circle(x,base-14,7,green)
    c.fill_rect(x-7,base-14,x+7,base-12,green)
    c.line(x,base-21,x,base-25,GOLD)
    # slim detached-looking corner minaret
    mx=x+13
    c.fill_rect(mx-1,base-24,mx+1,base,white)
    c.fill_circle(mx,base-25,2,green)
    c.line(mx,base-27,mx,base-30,GOLD)


def draw_ethnological_museum_chittagong(c,x,base):
    """Ethnological Museum Chittagong: low museum block with deep central porch,
    tribal-textile color bands and rows of small exhibit windows."""
    wall=rgb(204,174,124); brick=rgb(158,82,50); dark=rgb(76,54,38)
    x0=x-15
    c.fill_rect(x0,base-13,x0+30,base,wall)
    c.fill_rect(x0-1,base-15,x0+31,base-13,brick)
    # central recessed museum porch
    c.fill_rect(x-4,base-11,x+4,base,dark)
    c.fill_rect(x-2,base-7,x+2,base,INK)
    # ethnographic woven-pattern band across facade
    colors=[rgb(210,62,44),rgb(54,128,112),rgb(224,170,48),rgb(70,98,164)]
    for i,wx in enumerate(range(x0+2,x0+28,4)):
        c.fill_rect(wx,base-10,wx+1,base-9,colors[i%4])
    for wx in range(x0+2,x0+29,5): c.fill_rect(wx,base-5,wx+1,base-2,INK)


def draw_ma_aziz_stadium(c,x,base):
    """M. A. Aziz Stadium: compact concrete cricket bowl, green square pitch and
    simple scoreboard."""
    concrete=rgb(166,164,148); dark=rgb(84,86,80); green=rgb(58,130,72)
    c.fill_ellipse(x,base-6,17,7,concrete)
    c.fill_ellipse(x,base-6,14,5,dark)
    c.fill_ellipse(x,base-6,10,3,green)
    c.fill_rect(x-8,base-6,x+8,base-3,green)
    c.fill_rect(x-4,base-12,x+4,base-9,INK)
    for rx in range(-14,15,4): c.line(x+rx,base-11,x+rx+1,base-7,dark)


def draw_bayazid_bostami_shrine(c,x,base):
    """Bayazid Bostami Shrine: Mughal three-domed mosque at the tomb hill —
    three green domes, cusped arches, cupola-topped corner towers and pond."""
    white=rgb(226,222,204); green=rgb(38,130,84); dark=rgb(58,86,64); water=rgb(44,116,150)
    # pond before the shrine
    c.fill_rect(x-16,base-1,x+16,base,water)
    # oblong prayer hall
    c.fill_rect(x-13,base-13,x+13,base-2,white)
    # cusped central entry and flanking arches
    for cx,r in [(x,4),(x-8,2),(x+8,2)]:
        c.fill_circle(cx,base-8,r,INK)
        c.fill_rect(cx-r,base-8,cx+r,base-2,INK)
    # corner octagonal-looking towers capped with little cupolas
    for tx in (x-14,x+14):
        c.fill_rect(tx-1,base-17,tx+1,base-2,white)
        c.fill_circle(tx,base-18,2,green)
        c.line(tx,base-20,tx,base-23,GOLD)
    # signature three green domes, central largest
    for cx,r,top in [(x,7,base-14),(x-8,4,base-13),(x+8,4,base-13)]:
        c.fill_circle(cx,top,r,green)
        c.fill_rect(cx-r,top,cx+r,base-12,green)
        c.line(cx,top-r,cx,top-r-3,GOLD)
        c.set(cx,top-r-4,GOLD)
    # floral colored dots beneath domes
    for px,col in [(x-5,rgb(210,70,80)),(x+5,rgb(230,170,50)),(x,rgb(90,150,200))]: c.set(px,base-14,col)


LANDMARKS=[
    ("chittagong-court-building",draw_chittagong_court_building,20),
    ("guliakhali-mosque",draw_guliakhali_mosque,56),
    ("ethnological-museum-chittagong",draw_ethnological_museum_chittagong,94),
    ("ma-aziz-stadium",draw_ma_aziz_stadium,128),
    ("bayazid-bostami-shrine",draw_bayazid_bostami_shrine,163),
]
