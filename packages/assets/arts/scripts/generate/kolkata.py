"""Bespoke landmark portraits for Kolkata."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "kolkata"


def draw_victoria_memorial_kolkata(c,x,base):
    """Victoria Memorial: luminous white marble museum — great central dome with
    Angel of Victory, clustered cupolas and long colonnaded wings."""
    white=rgb(238,236,222); shade=rgb(154,154,142); gold=GOLD
    # low marble terrace and colonnaded wings
    c.fill_rect(x-15,base-4,x+15,base,white)
    c.fill_rect(x-14,base-11,x-6,base-4,white); c.fill_rect(x+6,base-11,x+14,base-4,white)
    for wx in list(range(x-13,x-6,3))+list(range(x+7,x+14,3)):
        c.line(wx,base-10,wx,base-4,shade)
    # central hall
    c.fill_rect(x-7,base-17,x+7,base-4,white)
    for wx in (x-5,x-2,x+1,x+4): c.line(wx,base-15,wx,base-4,shade)
    # bulbous central dome and four corner cupolas
    c.fill_circle(x,base-21,7,white)
    c.fill_rect(x-7,base-21,x+7,base-16,white)
    for cx in (x-8,x+8):
        c.fill_circle(cx,base-18,3,white); c.line(cx,base-21,cx,base-24,gold)
    c.line(x,base-28,x,base-32,gold)
    # tiny angel silhouette at the crown
    c.set(x,base-33,gold); c.line(x-2,base-32,x+2,base-32,gold)


def draw_howrah_bridge(c,x,base):
    """Howrah Bridge: immense red-brown cantilever railway bridge — twin riveted
    portal towers, deep trussed suspended span and river below."""
    steel=rgb(132,58,42); dark=rgb(72,38,30); water=rgb(38,112,152)
    # Hooghly river strip
    c.fill_rect(x-18,base-1,x+18,base,water)
    deck=base-10
    # long trussed deck
    c.line(x-18,deck,x+18,deck,steel)
    c.line(x-18,deck+3,x+18,deck+3,steel)
    for px in range(x-18,x+19,4):
        c.line(px,deck,px+2,deck+3,dark)
        c.line(px+2,deck,px,deck+3,dark)
    # two towering cantilever portal frames
    for tx in (x-9,x+9):
        c.fill_rect(tx-2,base-32,tx,base-8,steel)
        c.fill_rect(tx+1,base-32,tx+3,base-8,steel)
        for yy in range(base-30,base-9,5): c.line(tx-2,yy,tx+3,yy,dark)
        c.line(tx-2,base-32,tx+3,base-24,steel)
        c.line(tx+3,base-32,tx-2,base-24,steel)
    # cantilever top chords sweeping toward center
    c.line(x-15,base-24,x-3,base-15,steel); c.line(x+15,base-24,x+3,base-15,steel)
    c.line(x-3,base-15,x+3,base-15,steel)
    # tiny roadway vehicles
    c.fill_rect(x-5,deck-2,x-1,deck-1,rgb(40,80,140)); c.fill_rect(x+5,deck-2,x+8,deck-1,rgb(180,60,40))


def draw_dakshineswar_kali_temple(c,x,base):
    """Dakshineswar Kali Temple: riverside Nava-ratna temple — nine miniature
    Bengal spires rising over a long ochre arcade and broad river ghats."""
    ochre=rgb(202,112,58); dark=rgb(104,58,38); cream=rgb(230,190,124); water=rgb(42,116,150)
    # river and stepped ghat
    c.fill_rect(x-15,base-1,x+15,base,water)
    for i in range(3): c.fill_rect(x-13+i,base-4-i,x+13-i,base-3-i,cream)
    # long temple/veranda block
    c.fill_rect(x-12,base-12,x+12,base-4,ochre)
    for wx in range(x-9,x+10,5):
        c.fill_circle(wx+1,base-8,2,INK); c.fill_rect(wx,base-8,wx+2,base-4,INK)
    # nine spires: central tall, four middle, four small at corners
    positions=[(0,29,4),(-5,23,3),(5,23,3),(-10,19,2),(10,19,2),(-3,18,2),(3,18,2),(-13,16,2),(13,16,2)]
    for dx,h,w in positions:
        cx=x+dx; top=base-h
        c.fill_poly([(cx-w,base-12),(cx,top),(cx+w,base-12)],cream)
        c.line(cx,top,cx,top-3,GOLD)
        c.line(cx-w,base-12,cx,top,dark); c.line(cx,top,cx+w,base-12,dark)


def draw_st_paul_s_cathedral_kolkata(c,x,base):
    """St Paul's Cathedral Kolkata: white Gothic cathedral — tall central tower,
    pointed spire, lancet windows and steeply pitched nave roof."""
    white=rgb(232,232,218); roof=rgb(102,82,66); dark=rgb(70,64,56)
    # nave and steep roof
    c.fill_rect(x-11,base-11,x+11,base,white)
    c.fill_poly([(x-13,base-11),(x,base-18),(x+13,base-11)],roof)
    # central tower and spire
    c.fill_rect(x-4,base-25,x+4,base,white)
    for yy in range(base-22,base-3,5): c.line(x-4,yy,x+4,yy,dark)
    c.fill_poly([(x-5,base-25),(x,base-34),(x+5,base-25)],roof)
    c.line(x,base-34,x,base-38,dark)
    # pointed doorway and lancets
    c.fill_circle(x,base-7,3,INK); c.fill_rect(x-3,base-7,x+3,base,INK)
    for wx in (x-8,x+7):
        c.fill_rect(wx,base-8,wx+1,base-3,INK); c.set(wx,base-9,INK)


def draw_eden_gardens(c,x,base):
    """Eden Gardens: great Kolkata cricket ground — deep circular stands, dark
    upper seating tier, bright outfield and tall floodlight masts."""
    concrete=rgb(170,166,148); dark=rgb(76,82,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete)
    c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green)
    c.fill_rect(x-7,base-5,x+7,base-3,green)
    for fx in (-13,13):
        c.line(x+fx,base-8,x+fx,base-19,INK)
        c.fill_rect(x+fx-2,base-20,x+fx+2,base-18,rgb(224,224,196))


LANDMARKS=[
    ("victoria-memorial-kolkata",draw_victoria_memorial_kolkata,18),
    ("howrah-bridge",draw_howrah_bridge,54),
    ("dakshineswar-kali-temple",draw_dakshineswar_kali_temple,92),
    ("st-paul-s-cathedral-kolkata",draw_st_paul_s_cathedral_kolkata,126),
    ("eden-gardens",draw_eden_gardens,162),
]
