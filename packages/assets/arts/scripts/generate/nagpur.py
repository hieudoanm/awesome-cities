"""Bespoke landmark portraits for Nagpur."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "nagpur"


def draw_deekshabhoomi_stupa(c,x,base):
    """Deekshabhoomi Stupa: vast modern Buddhist monument — broad circular drum,
    huge white hollow dome, frontal arch and small ceremonial spire."""
    white=rgb(238,236,218); dark=rgb(94,82,66); gold=GOLD
    # stepped circular drum
    c.fill_ellipse(x,base-3,15,4,white)
    c.fill_rect(x-14,base-8,x+14,base-2,white)
    c.fill_ellipse(x,base-8,14,4,white)
    # massive dome, slightly flattened by drum
    c.fill_circle(x,base-17,10,white)
    c.fill_rect(x-10,base-17,x+10,base-8,white)
    # frontal entrance arch and radial doorways
    c.fill_circle(x,base-9,4,INK);c.fill_rect(x-4,base-9,x+4,base,INK)
    for dx in (-10,-5,5,10): c.line(x+dx,base-8,x+dx,base-2,dark)
    c.fill_rect(x-3,base-29,x+3,base-25,white);c.line(x,base-29,x,base-34,gold)


def draw_nagpur_central_museum(c,x,base):
    """Nagpur Central Museum: colonial red museum block — pedimented center,
    symmetric arched galleries and pale trim."""
    brick=rgb(162,82,52); cream=rgb(226,204,154); dark=rgb(78,56,40)
    x0=x-14;c.fill_rect(x0,base-10,x0+28,base,brick)
    c.fill_rect(x0,base-12,x0+28,base-10,cream)
    for wx in range(x0+2,x0+27,5):
        c.fill_circle(wx,base-6,1,INK);c.fill_rect(wx-1,base-6,wx+1,base-2,INK)
    c.fill_rect(x-4,base-15,x+4,base,brick)
    c.fill_poly([(x-5,base-15),(x,base-20),(x+5,base-15)],cream)
    c.fill_rect(x-2,base-8,x+2,base,INK)


def draw_sitabuldi_fort(c,x,base):
    """Sitabuldi Fort: British-era hill fort — crenellated ramparts climbing two
    rocky rises, barracks and flag above the high point."""
    rock=rgb(126,96,64); stone=rgb(154,136,98); dark=rgb(72,58,42); red=rgb(190,54,40)
    c.fill_poly([(x-16,base),(x-10,base-10),(x-3,base-5),(x+4,base-14),(x+15,base)],rock)
    # stepped crenellated wall following hills
    pts=[(x-12,base-4),(x-7,base-8),(x-1,base-5),(x+5,base-12),(x+11,base-6)]
    for px,py in pts: c.fill_rect(px,py,px+2,py+2,stone)
    # upper barrack block
    c.fill_rect(x+2,base-20,x+10,base-14,stone)
    c.fill_rect(x+3,base-18,x+5,base-16,INK);c.fill_rect(x+7,base-18,x+9,base-16,INK)
    c.line(x+6,base-20,x+6,base-27,dark);c.fill_poly([(x+6,base-27),(x+11,base-25),(x+6,base-23)],red)


def draw_orange_city_cathedral(c,x,base):
    """Orange City Cathedral: compact Gothic cathedral — pale stone nave, paired
    buttresses, central tower and needle spire."""
    white=rgb(232,228,208); roof=rgb(112,88,66); dark=rgb(70,64,56)
    c.fill_rect(x-11,base-11,x+11,base,white)
    c.fill_poly([(x-13,base-11),(x,base-17),(x+13,base-11)],roof)
    c.fill_rect(x-4,base-23,x+4,base,white)
    c.fill_poly([(x-5,base-23),(x,base-33),(x+5,base-23)],white)
    c.line(x,base-33,x,base-37,dark)
    for tx in (x-9,x+9): c.fill_rect(tx-1,base-16,tx+1,base-11,white);c.fill_poly([(tx-2,base-16),(tx,base-21),(tx+2,base-16)],white)
    c.fill_circle(x,base-7,3,INK);c.fill_rect(x-3,base-7,x+3,base,INK)


def draw_vidarbha_cricket_stadium(c,x,base):
    """Vidarbha Cricket Stadium: large modern oval — red seating tiers, green
    pitch, tall floodlights and roof rim."""
    concrete=rgb(170,166,148); red=rgb(150,70,52); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,16,7,concrete);c.fill_ellipse(x,base-5,13,5,red)
    c.fill_ellipse(x,base-5,9,3,green);c.fill_rect(x-8,base-5,x+8,base-3,green)
    c.line(x-14,base-10,x+14,base-10,dark)
    for mx in (x-13,x+13): c.line(mx,base-7,mx,base-19,dark);c.fill_rect(mx-1,base-21,mx+1,base-19,rgb(230,220,150))


LANDMARKS=[
    ("deekshabhoomi-stupa",draw_deekshabhoomi_stupa,18),
    ("nagpur-central-museum",draw_nagpur_central_museum,54),
    ("sitabuldi-fort",draw_sitabuldi_fort,92),
    ("orange-city-cathedral",draw_orange_city_cathedral,128),
    ("vidarbha-cricket-stadium",draw_vidarbha_cricket_stadium,162),
]
