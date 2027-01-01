"""Bespoke landmark portraits for Surat."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "surat"


def draw_surat_castle(c,x,base):
    """Surat Castle: riverside medieval fort — massive rough stone walls, round
    bastions, crenellations and a high central keep."""
    stone=rgb(142,104,70); dark=rgb(74,52,34)
    c.fill_rect(x-14,base-11,x+14,base,stone)
    for bx in (x-14,x+14):
        c.fill_circle(bx,base-6,5,stone);c.fill_rect(bx-5,base-6,bx+5,base,stone)
    for px in range(x-13,x+14,4):c.fill_rect(px,base-14,px+1,base-11,stone)
    c.fill_rect(x-4,base-18,x+4,base-11,stone)
    for px in (x-4,x,x+4):c.fill_rect(px-1,base-20,px,base-18,stone)
    c.fill_rect(x-2,base-8,x+2,base,INK)
    for wx in (x-9,x+8):c.fill_rect(wx,base-8,wx+1,base-5,INK)


def draw_swaminarayan_temple_surat(c,x,base):
    """Swaminarayan Temple Surat: bright Hindu temple — white marble plinth,
    three ochre shikharas and colorful arched shrine bays."""
    white=rgb(238,232,210); saffron=rgb(222,104,36); red=rgb(190,66,44)
    c.fill_rect(x-13,base-9,x+13,base,white)
    for wx in range(x-11,x+12,5):c.fill_circle(wx,base-6,1,INK);c.fill_rect(wx-1,base-6,wx+1,base-2,INK)
    for tx,h,w in [(x-8,13,5),(x,19,7),(x+8,13,5)]:
        top=base-9-h
        for i in range(5):
            ww=max(2,w-i);y0=base-9-i*3
            c.fill_rect(tx-ww//2,y0-2,tx+ww//2,y0,saffron if tx==x else red)
        c.line(tx,base-9-h,tx,base-9-h-4,GOLD)


def draw_dutch_garden_mausoleum(c,x,base):
    """Dutch Garden Mausoleum: colonial riverside tomb — octagonal stone pavilion,
    arched bays and a small onion dome."""
    stone=rgb(190,156,104); dark=rgb(82,58,38)
    # octagonal-ish tomb body
    c.fill_poly([(x-9,base),(x-11,base-7),(x-7,base-12),(x+7,base-12),(x+11,base-7),(x+9,base)],stone)
    for cx in (x-5,x,x+5):
        c.fill_circle(cx,base-6,2,INK);c.fill_rect(cx-2,base-6,cx+2,base,INK)
    c.fill_circle(x,base-15,5,stone);c.fill_rect(x-5,base-15,x+5,base-11,stone)
    c.line(x,base-20,x,base-24,dark);c.fill_circle(x,base-25,1,GOLD)


def draw_surat_diamond_bourse(c,x,base):
    """Surat Diamond Bourse: vast modern office megastructure — broad faceted
    glass grid with repeating vertical fin-like blocks."""
    glass=rgb(112,156,172); dark=rgb(70,92,102); pale=rgb(178,206,210)
    # long low stepped mega-block
    c.fill_rect(x-16,base-15,x+16,base,glass)
    c.fill_rect(x-13,base-20,x+13,base-15,glass)
    c.fill_rect(x-8,base-24,x+8,base-20,glass)
    # dense vertical fin/grid pattern
    for wx in range(x-15,x+16,4):c.line(wx,base-23,wx,base-1,dark)
    for yy in range(base-20,base-2,5):c.line(x-15,yy,x+15,yy,pale)
    # faceted roof edges
    c.fill_poly([(x-13,base-20),(x-8,base-24),(x+8,base-24),(x+13,base-20)],pale)


def draw_sardar_vallabhbhai_patel_museum(c,x,base):
    """Sardar Vallabhbhai Patel Museum: civic museum — colonnaded colonial hall
    with central pediment and small dome."""
    cream=rgb(226,204,154); roof=rgb(150,84,54); dark=rgb(78,56,40)
    x0=x-13;c.fill_rect(x0,base-10,x0+26,base,cream)
    c.fill_rect(x0,base-12,x0+26,base-10,roof)
    for wx in range(x0+2,x0+25,4):c.line(wx,base-10,wx,base-1,dark)
    c.fill_rect(x-4,base-15,x+4,base,cream)
    c.fill_poly([(x-5,base-15),(x,base-20),(x+5,base-15)],cream)
    c.fill_circle(x,base-21,3,cream);c.line(x,base-24,x,base-26,GOLD)
    c.fill_rect(x-2,base-8,x+2,base,INK)


def draw_chintamani_jain_temple(c,x,base):
    """Chintamani Jain Temple: ornate Jain shrine — white carved facade, clustered
    miniature shikharas and a slender central spire."""
    white=rgb(238,232,210); cream=rgb(224,204,154)
    c.fill_rect(x-12,base-10,x+12,base,white)
    # carved arcading
    for wx in range(x-10,x+11,4):c.fill_circle(wx,base-6,1,INK);c.fill_rect(wx-1,base-6,wx+1,base-2,INK)
    # cluster of five small white shikhara forms
    for tx,h,w in [(x-8,10,4),(x-4,13,5),(x,18,6),(x+4,13,5),(x+8,10,4)]:
        top=base-10-h
        c.fill_poly([(tx-w//2,base-10),(tx,top),(tx+w//2,base-10)],white)
        c.line(tx,top,tx,top-3,GOLD)
    # stepped ornamental parapet
    for i,w in enumerate([22,18,14]):
        c.fill_rect(x-w//2,base-11-i,x+w//2,base-10-i,cream)


LANDMARKS=[
    ("surat-castle",draw_surat_castle,17),
    ("swaminarayan-temple-surat",draw_swaminarayan_temple_surat,51),
    ("dutch-garden-mausoleum",draw_dutch_garden_mausoleum,77),
    ("surat-diamond-bourse",draw_surat_diamond_bourse,105),
    ("sardar-vallabhbhai-patel-museum",draw_sardar_vallabhbhai_patel_museum,139),
    ("chintamani-jain-temple",draw_chintamani_jain_temple,166),
]
