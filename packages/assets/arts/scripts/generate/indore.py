"""Bespoke landmark portraits for Indore."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "indore"


def draw_rajwada_palace(c,x,base):
    """Rajwada Palace: seven-storey Holkar palace — tall stone lower block,
    receding timber upper stories, jharokha balconies and arched entry."""
    stone=rgb(170,124,82); wood=rgb(116,66,38); trim=rgb(218,174,102)
    # monumental lower masonry block and central arch
    c.fill_rect(x-11,base-16,x+11,base,stone)
    c.fill_circle(x,base-6,4,INK); c.fill_rect(x-4,base-6,x+4,base,INK)
    # receding multi-storey wooden facade
    widths=[19,17,15,12,9]
    for i,w in enumerate(widths):
        y0=base-16-i*5; y1=y0-4
        c.fill_rect(x-w//2,y1,x+w//2,y0,wood if i else stone)
        # repeated balcony/jharokha openings
        for wx in range(x-w//2+2,x+w//2-1,4):
            c.fill_rect(wx,y1+1,wx+1,y1+3,INK)
        c.line(x-w//2,y0,x+w//2,y0,trim)
    # small crowning pavilion
    c.fill_rect(x-3,base-42,x+3,base-38,stone)
    c.fill_poly([(x-4,base-42),(x,base-47),(x+4,base-42)],trim)


def draw_kanch_mandir(c,x,base):
    """Kanch Mandir: glass Jain temple — pale mirrored facade, ornate stepped
    parapet and a small silver-white shikhara."""
    white=rgb(236,232,214); glass=rgb(118,178,190); dark=rgb(90,82,70)
    c.fill_rect(x-10,base-12,x+10,base,white)
    # mirrored panels across facade
    for wx in range(x-8,x+9,4): c.fill_rect(wx,base-9,wx+1,base-3,glass)
    # stepped temple parapet
    for i,w in enumerate([20,16,12,8]):
        yy=base-13-i*2;c.fill_rect(x-w//2,yy,x+w//2,yy+1,white)
    # slender shikhara and finial
    for i,w in enumerate([7,5,3]):
        y0=base-21-i*3;c.fill_rect(x-w//2,y0-2,x+w//2,y0,white)
    c.fill_circle(x,base-30,2,glass);c.line(x,base-32,x,base-35,GOLD)
    c.fill_circle(x,base-5,3,INK);c.fill_rect(x-3,base-5,x+3,base,INK)


def draw_holkar_cricket_stadium(c,x,base):
    """Holkar Cricket Stadium: compact cricket bowl — oval seating decks, green
    pitch and four tall floodlight masts."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete);c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-7,base-5,x+7,base-3,green)
    for mx in (x-13,x-6,x+6,x+13):
        c.line(mx,base-7,mx,base-18,dark)
        c.fill_rect(mx-1,base-20,mx+1,base-18,rgb(230,220,150))
    for rx in range(-10,11,5):c.line(x+rx,base-8,x+rx,base-4,concrete)


def draw_lal_bagh_palace(c,x,base):
    """Lal Bagh Palace: European neoclassical Holkar palace — long colonnaded
    white facade, central pediment and domed corner pavilions."""
    white=rgb(232,226,204); roof=rgb(150,84,54); dark=rgb(78,56,40)
    x0=x-15;c.fill_rect(x0,base-13,x0+30,base,white)
    c.fill_rect(x0,base-15,x0+30,base-13,roof)
    # central pedimented portico
    c.fill_rect(x-5,base-17,x+5,base,white)
    c.fill_poly([(x-6,base-17),(x,base-22),(x+6,base-17)],white)
    for px in range(x0+2,x0+29,4):c.line(px,base-12,px,base-1,dark)
    # small domes over corners
    for cx in (x0+2,x0+28):
        c.fill_circle(cx,base-16,3,white);c.line(cx,base-19,cx,base-22,GOLD)
    c.fill_rect(x-2,base-8,x+2,base,INK)


def draw_indore_museum(c,x,base):
    """Indore Museum: modest colonial museum — symmetrical stone hall, arched
    windows and central stepped entrance block."""
    stone=rgb(188,160,112); dark=rgb(92,68,46); roof=rgb(138,76,50)
    x0=x-14;c.fill_rect(x0,base-10,x0+28,base,stone)
    c.fill_poly([(x0-1,base-10),(x,base-15),(x0+29,base-10)],roof)
    for wx in range(x0+2,x0+27,5):
        c.fill_circle(wx,base-6,1,INK);c.fill_rect(wx-1,base-6,wx+1,base-2,INK)
    c.fill_rect(x-4,base-14,x+4,base,stone)
    c.fill_poly([(x-5,base-14),(x,base-18),(x+5,base-14)],roof)
    c.fill_rect(x-2,base-8,x+2,base,INK)


LANDMARKS=[
    ("rajwada-palace",draw_rajwada_palace,18),
    ("kanch-mandir",draw_kanch_mandir,54),
    ("holkar-cricket-stadium",draw_holkar_cricket_stadium,92),
    ("lal-bagh-palace",draw_lal_bagh_palace,128),
    ("indore-museum",draw_indore_museum,162),
]
