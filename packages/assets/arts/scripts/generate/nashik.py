"""Bespoke landmark portraits for Nashik."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "nashik"


def draw_kalaram_temple(c,x,base):
    """Kalaram Temple: black-stone Panchavati temple — dark sanctum, pale trim
    and a tall stepped shikhara."""
    black=rgb(58,54,50); pale=rgb(224,210,170); dark=rgb(30,28,26)
    c.fill_rect(x-12,base-10,x+12,base,black)
    for wx in range(x-10,x+11,5):c.fill_rect(wx,base-8,wx+1,base-2,pale)
    # dark tapering tower with pale horizontal courses
    widths=[13,11,9,7,5,4]
    for i,w in enumerate(widths):
        y0=base-10-i*3;c.fill_rect(x-w//2,y0-2,x+w//2,y0,black)
        c.line(x-w//2,y0,x+w//2,y0,pale)
    c.fill_circle(x,base-29,2,pale);c.line(x,base-31,x,base-34,GOLD)
    c.fill_circle(x,base-6,3,INK);c.fill_rect(x-3,base-6,x+3,base,INK)


def draw_pandavleni_caves(c,x,base):
    """Pandavleni Caves: ancient Buddhist rock-cut caves — a sandstone cliff
    pierced by rows of dark chaitya and vihara openings."""
    rock=rgb(174,122,72); dark=rgb(82,54,34)
    c.fill_poly([(x-16,base),(x-14,base-16),(x-5,base-20),(x+7,base-17),(x+15,base-8),(x+16,base)],rock)
    # two horizontal rows of carved cave mouths
    for cx,y in [(x-9,base-6),(x-2,base-7),(x+6,base-6),(x-5,base-12),(x+3,base-13),(x+10,base-11)]:
        c.fill_circle(cx,y,2,INK);c.fill_rect(cx-2,y,cx+2,y+4,INK)
    # carved ledges/strata
    for yy in (base-4,base-9,base-15):c.line(x-13,yy,x+13,yy,dark)


def draw_trimbakeshwar_temple(c,x,base):
    """Trimbakeshwar Temple: black basalt Jyotirlinga shrine — broad temple
    court and a tall pyramidal shikhara beneath Brahmagiri-like slopes."""
    black=rgb(58,54,50); pale=rgb(224,210,170); green=rgb(58,102,58)
    c.fill_poly([(x-17,base),(x-10,base-11),(x-3,base-6),(x+7,base-14),(x+16,base)],green)
    c.fill_rect(x-11,base-9,x+11,base,black)
    # stepped pyramidal tower
    widths=[15,12,9,7,5,3]
    for i,w in enumerate(widths):
        y0=base-9-i*3;c.fill_rect(x-w//2,y0-2,x+w//2,y0,black)
        c.line(x-w//2,y0,x+w//2,y0,pale)
    c.fill_circle(x,base-28,2,pale);c.line(x,base-30,x,base-34,GOLD)
    c.fill_circle(x,base-5,3,INK);c.fill_rect(x-3,base-5,x+3,base,INK)


def draw_nashik_stadium(c,x,base):
    """Nashik Stadium: municipal sports bowl — oval concrete seating, green
    field and twin light masts."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete);c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-7,base-5,x+7,base-3,green)
    for mx in (x-12,x+12):c.line(mx,base-7,mx,base-17,dark);c.fill_rect(mx-1,base-19,mx+1,base-17,rgb(230,220,150))


def draw_sita_gumpha_temple(c,x,base):
    """Sita Gumpha Temple: tiny cave shrine — low rock grotto with dark cave
    mouth, sacred tree canopy and a small temple spire."""
    rock=rgb(150,104,66); dark=rgb(74,50,32); green=rgb(58,112,62); white=rgb(230,220,190)
    # low boulder/cave mass
    c.fill_poly([(x-13,base),(x-11,base-8),(x-5,base-11),(x+5,base-10),(x+12,base-5),(x+13,base)],rock)
    c.fill_circle(x,base-5,4,INK);c.fill_rect(x-4,base-5,x+4,base,INK)
    # sacred tree rising over grotto
    c.line(x-5,base-9,x-5,base-18,dark);c.fill_circle(x-5,base-20,5,green);c.fill_circle(x-9,base-18,3,green);c.fill_circle(x-1,base-18,3,green)
    # small adjacent temple spire
    c.fill_rect(x+8,base-11,x+12,base,white);c.fill_poly([(x+7,base-11),(x+10,base-16),(x+13,base-11)],white);c.line(x+10,base-16,x+10,base-19,GOLD)


LANDMARKS=[
    ("kalaram-temple",draw_kalaram_temple,18),
    ("pandavleni-caves",draw_pandavleni_caves,54),
    ("trimbakeshwar-temple",draw_trimbakeshwar_temple,92),
    ("nashik-stadium",draw_nashik_stadium,128),
    ("sita-gumpha-temple",draw_sita_gumpha_temple,162),
]
