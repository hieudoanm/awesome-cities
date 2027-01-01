"""Bespoke landmark portraits for Pimpri-Chinchwad."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "pimpri-chinchwad"


def draw_pimpri_chinchwad_science_park(c,x,base):
    """Pimpri Chinchwad Science Park: interactive science center — modern glass
    wing with a geodesic dome and angled roof planes."""
    glass=rgb(112,156,172);pale=rgb(178,206,210);dark=rgb(70,92,102)
    c.fill_rect(x-14,base-10,x+8,base,glass);c.fill_poly([(x-14,base-10),(x-4,base-17),(x+8,base-10)],pale)
    for wx in range(x-12,x+7,4):c.line(wx,base-9,wx,base-1,dark)
    c.fill_circle(x+9,base-10,6,pale);c.fill_rect(x+3,base-10,x+15,base,pale)
    for dx in range(-4,5,4):c.line(x+9+dx,base-5,x+9,base-16,dark)
    c.line(x+3,base-10,x+15,base-10,dark)


def draw_morya_gosavi_ganpati_mandir(c,x,base):
    """Morya Gosavi Ganpati Mandir: important Ganesh temple — saffron stepped
    shikhara, white pillared hall and small Ganesh-orange sanctum glow."""
    white=rgb(238,232,210);saffron=rgb(222,104,36);cream=rgb(230,198,132)
    c.fill_rect(x-11,base-9,x+11,base,white)
    for wx in range(x-9,x+10,4):c.fill_rect(wx,base-7,wx+1,base-2,cream)
    for i,w in enumerate([13,10,8,6,4]):
        y0=base-9-i*3;c.fill_rect(x-w//2,y0-2,x+w//2,y0,saffron)
    c.line(x,base-25,x,base-29,GOLD);c.fill_circle(x,base-5,2,INK);c.fill_rect(x-2,base-5,x+2,base,INK)
    c.fill_circle(x,base-4,1,saffron)


def draw_bhakti_shakti_flag_mast(c,x,base):
    """Bhakti Shakti Flag Mast: monumental flag memorial — tall white mast on a
    stepped plinth, broad saffron-white-green flag rippling above."""
    white=rgb(232,232,220);dark=rgb(78,84,80)
    # stepped memorial base
    for i,w in enumerate([22,17,12]):c.fill_rect(x-w//2,base-4-i*3,x+w//2,base-1-i*3, white)
    # very tall mast and horizontal tricolor bands
    c.line(x,base-10,x,base-38,dark)
    fy=base-36
    for j,col in enumerate([rgb(222,104,36),rgb(238,238,226),rgb(58,132,72)]):
        c.fill_poly([(x,fy+j*3),(x+13,fy+j*3+1),(x+13,fy+j*3+3),(x,fy+j*3+2)],col)
    c.fill_circle(x+7,fy+4,1,INK)


def draw_chapekar_wada(c,x,base):
    """Chapekar Wada: historic Maharashtrian courtyard mansion — timber-framed
    upper story, deep veranda columns and tiled hipped roof."""
    timber=rgb(126,72,40);cream=rgb(222,198,150);roof=rgb(112,58,36)
    x0=x-13;c.fill_rect(x0,base-11,x0+26,base,timber)
    c.fill_poly([(x0-2,base-11),(x,base-17),(x0+28,base-11)],roof)
    # pale plaster panels and dark timber posts
    for wx in range(x0+2,x0+25,5):c.fill_rect(wx,base-9,wx+2,base-3,cream);c.line(wx-1,base-10,wx-1,base-1,INK)
    c.line(x0,base-6,x0+26,base-6,roof)
    c.fill_rect(x-2,base-7,x+2,base,INK)


def draw_durga_tekdi_temple(c,x,base):
    """Durga Tekdi Temple: hilltop Durga shrine — small saffron temple tower on
    a green rocky tekdi reached by a zigzag path."""
    green=rgb(58,112,62);saffron=rgb(222,104,36);white=rgb(238,232,210);dark=rgb(72,58,42)
    c.fill_poly([(x-16,base),(x-9,base-12),(x-1,base-7),(x+8,base-14),(x+16,base)],green)
    # winding pale steps up hill
    for px,py in [(x-11,base-3),(x-8,base-5),(x-5,base-6),(x-2,base-8),(x+1,base-10)]:c.fill_rect(px,py,px+2,py+1,white)
    # compact shrine at crest
    c.fill_rect(x-3,base-17,x+5,base-10,white)
    for i,w in enumerate([8,6,4]):
        y0=base-17-i*3;c.fill_rect(x+1-w//2,y0-2,x+1+w//2,y0,saffron)
    c.line(x+1,base-26,x+1,base-30,GOLD)


LANDMARKS=[
    ("pimpri-chinchwad-science-park",draw_pimpri_chinchwad_science_park,18),
    ("morya-gosavi-ganpati-mandir",draw_morya_gosavi_ganpati_mandir,54),
    ("bhakti-shakti-flag-mast",draw_bhakti_shakti_flag_mast,92),
    ("chapekar-wada",draw_chapekar_wada,128),
    ("durga-tekdi-temple",draw_durga_tekdi_temple,162),
]
