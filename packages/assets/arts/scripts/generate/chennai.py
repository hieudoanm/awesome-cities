"""Bespoke landmark portraits for Chennai."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "chennai"


def draw_kapaleeshwarar_temple(c,x,base):
    """Kapaleeshwarar Temple: Mylapore Dravidian gopuram — stepped pyramidal
    tower densely banded in color above a pillared temple base."""
    colors=[rgb(210,72,48),rgb(52,138,112),rgb(226,176,52),rgb(72,104,170),rgb(190,92,130)]
    cream=rgb(230,198,132); dark=rgb(76,50,34)
    # broad mandapa base with colonnette rhythm
    c.fill_rect(x-14,base-8,x+14,base,rgb(180,86,50))
    for wx in range(x-12,x+13,4): c.fill_rect(wx,base-6,wx+1,base-2,cream)
    c.fill_circle(x,base-5,3,INK); c.fill_rect(x-3,base-5,x+3,base,INK)
    # receding gopuram storeys, each packed with tiny niches
    widths=[24,20,16,12,9,6]
    for i,w in enumerate(widths):
        y0=base-9-i*4; y1=y0-3
        col=colors[i%len(colors)]
        c.fill_rect(x-w//2,y1,x+w//2,y0,col)
        for wx in range(x-w//2+1,x+w//2,3): c.set(wx,y1+1,INK)
        c.fill_rect(x-w//2-1,y0,x+w//2+1,y0,cream)
    # golden barrel crown and finials
    c.fill_rect(x-4,base-34,x+4,base-31,GOLD)
    for fx in (-3,0,3): c.line(x+fx,base-34,x+fx,base-37,GOLD)


def draw_fort_st_george_india(c,x,base):
    """Fort St George: first British fort in India — pale ramparts, bastion
    corners, gatehouse and flag above the colonial parade ground."""
    wall=rgb(214,190,142); dark=rgb(112,84,58); green=rgb(68,116,66)
    # glacis/grass strip and long fort wall
    c.fill_rect(x-16,base-1,x+16,base,green)
    c.fill_rect(x-14,base-9,x+14,base-1,wall)
    # crenellations
    for wx in range(x-14,x+15,4): c.fill_rect(wx,base-11,wx+1,base-9,wall)
    # projecting angular bastions
    for bx in (x-15,x+15):
        c.fill_poly([(bx-3,base-1),(bx,base-12),(bx+3,base-1)],wall)
        c.line(bx,base-12,bx,base-1,dark)
    # central gatehouse and flagstaff
    c.fill_rect(x-4,base-14,x+4,base-1,wall)
    c.fill_circle(x,base-7,3,INK); c.fill_rect(x-3,base-7,x+3,base-1,INK)
    c.line(x,base-14,x,base-24,dark)
    c.fill_poly([(x,base-24),(x+7,base-22),(x,base-20)],rgb(190,50,42))


def draw_santhome_basilica(c,x,base):
    """Santhome Basilica: brilliant white neo-Gothic basilica — tall central
    spire, lancets and twin smaller pinnacles over the apostolic tomb church."""
    white=rgb(238,238,226); roof=rgb(106,88,72); dark=rgb(70,66,58)
    # nave and steep roof
    c.fill_rect(x-11,base-11,x+11,base,white)
    c.fill_poly([(x-13,base-11),(x,base-18),(x+13,base-11)],roof)
    # very tall central tower and needle spire
    c.fill_rect(x-4,base-27,x+4,base,white)
    c.fill_poly([(x-5,base-27),(x,base-38),(x+5,base-27)],white)
    c.line(x,base-38,x,base-41,dark)
    # twin small pinnacles
    for tx in (x-9,x+9):
        c.fill_rect(tx-1,base-18,tx+1,base-11,white)
        c.fill_poly([(tx-2,base-18),(tx,base-24),(tx+2,base-18)],white)
    # pointed doorway and lancets
    c.fill_circle(x,base-7,3,INK); c.fill_rect(x-3,base-7,x+3,base,INK)
    for wx in (x-7,x+6): c.fill_rect(wx,base-8,wx+1,base-3,INK)


def draw_marina_lighthouse(c,x,base):
    """Marina Lighthouse: tall cylindrical Madras lighthouse with bold red and
    white horizontal bands, gallery and lantern above the beach."""
    red=rgb(190,52,42); white=rgb(238,236,222); dark=rgb(80,70,62); sand=rgb(220,188,124)
    # sandy base
    c.fill_rect(x-13,base-1,x+13,base,sand)
    # tapering striped shaft
    bands=[(base-4,base,red),(base-9,base-5,white),(base-14,base-10,red),(base-19,base-15,white),(base-24,base-20,red),(base-28,base-25,white)]
    for y0,y1,col in bands:
        inset=max(0,(base-y0)//8)
        c.fill_rect(x-4+inset,y0,x+4-inset,y1,col)
    # gallery, lantern room and dome cap
    c.fill_rect(x-6,base-31,x+6,base-28,dark)
    c.fill_rect(x-3,base-35,x+3,base-31,rgb(240,220,120))
    c.fill_circle(x,base-36,3,dark)
    c.line(x,base-39,x,base-41,dark)


def draw_chepauk_stadium(c,x,base):
    """Chepauk Stadium: Chennai cricket ground — oval concrete stands, dark
    sightscreen blocks, green square and tall floodlights."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete)
    c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green)
    c.fill_rect(x-7,base-5,x+7,base-3,green)
    # sightscreens and floodlights
    c.fill_rect(x-5,base-11,x+5,base-8,rgb(230,230,210))
    for fx in (-13,13):
        c.line(x+fx,base-8,x+fx,base-18,INK)
        c.fill_rect(x+fx-2,base-19,x+fx+2,base-17,rgb(224,224,196))


LANDMARKS=[
    ("kapaleeshwarar-temple",draw_kapaleeshwarar_temple,18),
    ("fort-st-george-india",draw_fort_st_george_india,54),
    ("santhome-basilica",draw_santhome_basilica,92),
    ("marina-lighthouse",draw_marina_lighthouse,126),
    ("chepauk-stadium",draw_chepauk_stadium,162),
]
