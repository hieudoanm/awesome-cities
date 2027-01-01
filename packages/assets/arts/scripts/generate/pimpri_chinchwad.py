"""Bespoke landmark portraits for Pimpri-Chinchwad."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "pimpri-chinchwad"


def draw_pimpri_chinchwad_science_park(c,x,base):
    """Pimpri Chinchwad Science Park: interactive science center — modern glass
    wing with a geodesic dome and angled roof planes."""
    glass=rgb(112,156,172); pale=rgb(178,206,210); dark=rgb(70,92,102)
    c.fill_rect(x-14,base-10,x+8,base,glass);c.fill_poly([(x-14,base-10),(x-4,base-17),(x+8,base-10)],pale)
    for wx in range(x-12,x+7,4):c.line(wx,base-9,wx,base-1,dark)
    # geodesic dome at right
    c.fill_circle(x+9,base-10,6,pale);c.fill_rect(x+3,base-10,x+15,base,pale)
    for dx in range(-4,5,4):c.line(x+9+dx,base-5,x+9,base-16,dark)
    c.line(x+3,base-10,x+15,base-10,dark)


def draw_saint_patrick_s_churchyard(c,x,base):
    """Saint Patrick's Churchyard: old churchyard — small stone church, uneven
    gravestones and a simple tower cross."""
    stone=rgb(196,184,154); roof=rgb(112,88,66); dark=rgb(70,64,56)
    c.fill_rect(x-9,base-10,x+7,base,stone);c.fill_poly([(x-11,base-10),(x-1,base-16),(x+9,base-10)],roof)
    c.fill_rect(x+3,base-19,x+8,base,stone);c.fill_poly([(x+2,base-19),(x+5,base-25),(x+9,base-19)],stone)
    c.line(x+5,base-25,x+5,base-29,dark);c.line(x+3,base-27,x+7,base-27,dark)
    c.fill_circle(x-1,base-6,2,INK);c.fill_rect(x-3,base-6,x+1,base,INK)
    # churchyard stones in foreground
    for gx,w,h in [(x-14,2,4),(x-11,3,5),(x+11,2,4),(x+14,2,3)]:
        c.fill_rect(gx,base-h,gx+w,base,stone);c.fill_circle(gx+w//2,base-h,1,stone)


def draw_dilawar_khan_s_tomb_and_mosque(c,x,base):
    """Dilawar Khan's Tomb and Mosque: medieval Islamic tomb-mosque — square
    stone chamber, arched openings, central dome and corner turrets."""
    stone=rgb(178,132,82); cream=rgb(224,190,130); dark=rgb(82,58,38)
    c.fill_rect(x-11,base-11,x+11,base,stone)
    for cx in (x-6,x,x+6):c.fill_circle(cx,base-7,2,INK);c.fill_rect(cx-2,base-7,cx+2,base,INK)
    c.fill_circle(x,base-15,6,cream);c.fill_rect(x-6,base-15,x+6,base-11,cream);c.line(x,base-21,x,base-24,dark)
    for tx in (x-11,x+11):c.fill_rect(tx-1,base-16,tx+1,base-11,stone);c.fill_circle(tx,base-17,2,cream)


def draw_pimpri_chinchwad_stadium(c,x,base):
    """Pimpri Chinchwad Stadium: suburban sports ground — oval concrete seating,
    green field and four small floodlight masts."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete);c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-7,base-5,x+7,base-3,green)
    for mx in (x-13,x-6,x+6,x+13):c.line(mx,base-7,mx,base-17,dark);c.set(mx,base-18,rgb(230,220,150))


def draw_pimpri_chinchwad_temple(c,x,base):
    """Pimpri Chinchwad Temple: local Hindu temple — simple pillared hall with
    white-and-saffron stepped shikhara."""
    white=rgb(238,232,210); saffron=rgb(222,104,36); cream=rgb(230,198,132)
    c.fill_rect(x-11,base-9,x+11,base,white)
    for wx in range(x-9,x+10,4):c.fill_rect(wx,base-7,wx+1,base-2,cream)
    for i,w in enumerate([13,10,8,6,4]):
        y0=base-9-i*3;c.fill_rect(x-w//2,y0-2,x+w//2,y0,saffron if i%2==0 else white)
    c.line(x,base-25,x,base-29,GOLD);c.fill_circle(x,base-5,2,INK);c.fill_rect(x-2,base-5,x+2,base,INK)


LANDMARKS=[
    ("pimpri-chinchwad-science-park",draw_pimpri_chinchwad_science_park,18),
    ("saint-patrick-s-churchyard",draw_saint_patrick_s_churchyard,54),
    ("dilawar-khan-s-tomb-and-mosque",draw_dilawar_khan_s_tomb_and_mosque,92),
    ("pimpri-chinchwad-stadium",draw_pimpri_chinchwad_stadium,128),
    ("pimpri-chinchwad-temple",draw_pimpri_chinchwad_temple,162),
]
