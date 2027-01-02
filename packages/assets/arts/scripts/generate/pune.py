"""Bespoke landmark portraits for Pune."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "pune"


def draw_shaniwar_wada_fort(c,x,base):
    """Shaniwar Wada Fort: Maratha seat — heavy basalt ramparts, rounded bastions
    and tall teak-framed Delhi Darwaza gate with iron spikes."""
    basalt=rgb(116,100,82); wood=rgb(118,64,36); dark=rgb(58,44,34); brass=rgb(204,154,62)
    # long massive fort wall
    c.fill_rect(x-15,base-11,x+15,base,basalt)
    for wx in range(x-15,x+16,4): c.fill_rect(wx,base-13,wx+1,base-11,basalt)
    # rounded bastions left/right
    for bx in (x-15,x+15):
        c.fill_circle(bx,base-7,4,basalt); c.fill_rect(bx-4,base-7,bx+4,base,basalt)
    # high wooden gatehouse and pointed arch
    c.fill_rect(x-5,base-18,x+5,base,wood)
    c.fill_circle(x,base-9,4,INK); c.fill_rect(x-4,base-9,x+4,base,INK)
    # iron spikes/studs on gate
    for wx in range(x-3,x+4,2):
        for yy in range(base-7,base-1,3): c.set(wx,yy,brass)
    # small upper watch windows
    for wx in (x-2,x+2): c.fill_rect(wx,base-16,wx+1,base-13,INK)


def draw_dagadusheth_halwai_ganapati_temple(c,x,base):
    """Dagadusheth Halwai Ganapati Temple: ornate Pune shrine — deep red facade,
    gold shikhara canopy, small domed pavilions and saffron flags."""
    red=rgb(176,58,40); goldroof=rgb(218,154,42); cream=rgb(232,190,116); saffron=rgb(238,126,34)
    # broad decorated temple facade
    c.fill_rect(x-13,base-12,x+13,base,red)
    for wx in range(x-10,x+11,5): c.fill_rect(wx,base-8,wx+1,base-3,cream)
    # central shrine tower and richly gilded layered shikhara
    c.fill_rect(x-5,base-18,x+5,base-12,red)
    for i,(half,y) in enumerate([(7,base-18),(5,base-22),(3,base-26)]):
        c.fill_poly([(x-half,y),(x,y-4),(x+half,y)],goldroof)
    c.line(x,base-30,x,base-34,GOLD)
    # flanking small domes
    for dx in (-9,9):
        c.fill_circle(x+dx,base-14,3,goldroof); c.line(x+dx,base-17,x+dx,base-20,GOLD)
    # central arched entry and saffron banners
    c.fill_circle(x,base-8,3,INK); c.fill_rect(x-3,base-8,x+3,base,INK)
    for fx in (-12,12):
        c.line(x+fx,base-12,x+fx,base-24,INK)
        c.fill_poly([(x+fx,base-24),(x+fx+4,base-22),(x+fx,base-21)],saffron)


def draw_aga_khan_palace(c,x,base):
    """Aga Khan Palace: Pune's white-and-cream Italianate palace — long arcaded
    veranda, low pitched roof, central projection and Gandhi memorial calm."""
    cream=rgb(226,206,160); white=rgb(238,232,210); roof=rgb(134,82,50); dark=rgb(80,58,40)
    # long low symmetrical palace
    c.fill_rect(x-15,base-11,x+15,base,cream)
    c.fill_poly([(x-16,base-11),(x,base-18),(x+16,base-11)],roof)
    # continuous arched veranda bays
    for wx in range(x-12,x+13,5):
        c.fill_circle(wx+1,base-7,2,INK); c.fill_rect(wx,base-7,wx+2,base,INK)
    # central slightly taller portico
    c.fill_rect(x-4,base-14,x+4,base,white)
    c.fill_poly([(x-5,base-14),(x,base-20),(x+5,base-14)],roof)
    c.fill_circle(x,base-8,3,INK); c.fill_rect(x-3,base-8,x+3,base,INK)
    # narrow upper windows
    for wx in range(x-10,x+11,5): c.fill_rect(wx,base-12,wx+1,base-9,dark)


def draw_sinhagad_fort(c,x,base):
    """Sinhagad Fort: rugged Sahyadri hill fort — steep green-black cliffs,
    zigzagging stone ramparts, gates and bastions on the summit."""
    hill=rgb(70,96,58); rock=rgb(108,94,74); wall=rgb(166,124,76); dark=rgb(58,46,36)
    # steep triangular mountain mass
    c.fill_poly([(x-17,base),(x-9,base-15),(x-2,base-23),(x+7,base-12),(x+16,base)],hill)
    c.fill_poly([(x-10,base),(x-2,base-23),(x+7,base),(x,base)],rock)
    # zigzag ramparts following summit edges
    pts=[(x-12,base-9),(x-6,base-17),(x-1,base-23),(x+6,base-13),(x+13,base-6)]
    for a,b in zip(pts,pts[1:]): c.line(a[0],a[1],b[0],b[1],wall)
    for px,py in pts:
        c.fill_rect(px-1,py-3,px+1,py,wall)
    # summit gate and watch bastion
    c.fill_rect(x-4,base-26,x+3,base-20,wall)
    c.fill_circle(x,base-23,2,INK)
    c.line(x+4,base-23,x+4,base-29,dark)


def draw_shree_shiv_chhatrapati_stadium(c,x,base):
    """Shree Shiv Chhatrapati Stadium: Balewadi's main athletics ground — oval
    red track framed by sculptural concrete and the bold cantilevered roof."""
    concrete=rgb(178,170,152); dark=rgb(82,86,82); green=rgb(58,132,72); track=rgb(178,70,46); roof=rgb(222,218,204)
    c.fill_ellipse(x,base-5,15,6,concrete)
    c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,9,3,track)
    c.fill_ellipse(x,base-5,6,2,green)
    c.fill_rect(x-6,base-5,x+6,base-3,green)
    c.fill_poly([(x-10,base-8),(x-2,base-13),(x+9,base-10),(x+7,base-7)],roof)
    c.line(x-10,base-8,x-2,base-13,dark)
    c.line(x-2,base-13,x+9,base-10,dark)
    c.fill_rect(x-3,base-9,x+2,base-7,dark)
    for fx in (-13,13):
        c.line(x+fx,base-8,x+fx,base-17,INK)
        c.fill_rect(x+fx-2,base-18,x+fx+2,base-16,rgb(224,224,196))

LANDMARKS=[
    ("shaniwar-wada-fort",draw_shaniwar_wada_fort,18),
    ("dagadusheth-halwai-ganapati-temple",draw_dagadusheth_halwai_ganapati_temple,54),
    ("aga-khan-palace",draw_aga_khan_palace,92),
    ("sinhagad-fort",draw_sinhagad_fort,128),
    ("shree-shiv-chhatrapati-stadium",draw_shree_shiv_chhatrapati_stadium,162),
]
