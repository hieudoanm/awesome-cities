"""Bespoke landmark portraits for Ludhiana."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "ludhiana"


def draw_ludhiana_clock_tower(c,x,base):
    """Ludhiana Clock Tower: colonial civic clock tower — red brick shaft, pale
    clock face, arched base and small pyramidal cap."""
    brick=rgb(164,82,52); cream=rgb(226,204,154); dark=rgb(78,56,40)
    # arched brick base
    c.fill_rect(x-8,base-8,x+8,base,brick)
    c.fill_circle(x,base-5,3,INK);c.fill_rect(x-3,base-5,x+3,base,INK)
    # tapered clock shaft
    c.fill_rect(x-4,base-27,x+4,base-8,brick)
    for yy in (base-22,base-16):c.line(x-4,yy,x+4,yy,cream)
    c.fill_circle(x,base-23,3,cream);c.line(x,base-23,x,base-25,INK);c.line(x,base-23,x+2,base-23,INK)
    c.fill_poly([(x-5,base-27),(x,base-34),(x+5,base-27)],cream)
    c.line(x,base-34,x,base-38,dark)


def draw_punjab_agricultural_university_museum(c,x,base):
    """Punjab Agricultural University Museum: rural heritage museum — low brick
    hall with broad tiled roof, veranda posts and agricultural motifs."""
    brick=rgb(164,88,54); roof=rgb(126,68,42); cream=rgb(226,204,154); dark=rgb(78,56,40)
    x0=x-14;c.fill_rect(x0,base-10,x0+28,base,brick)
    c.fill_poly([(x0-2,base-10),(x,base-16),(x0+30,base-10)],roof)
    for wx in range(x0+2,x0+27,4):c.line(wx,base-9,wx,base-1,cream)
    # ox-cart-wheel-like circular motif
    c.fill_circle(x,base-6,3,dark);c.fill_circle(x,base-6,1,brick)
    for dx,dy in [(-2,0),(2,0),(0,-2),(0,2)]:c.line(x,base-6,x+dx,base-6+dy,cream)


def draw_jama_masjid_ludhiana(c,x,base):
    """Jama Masjid Ludhiana: congregational mosque — broad arched prayer hall,
    central onion dome and paired pencil minarets."""
    white=rgb(238,236,218); green=rgb(56,126,88); dark=rgb(72,64,50)
    c.fill_rect(x-13,base-11,x+13,base,white)
    for cx in (x-7,x,x+7):c.fill_circle(cx,base-7,2,INK);c.fill_rect(cx-2,base-7,cx+2,base,INK)
    c.fill_circle(x,base-15,6,green);c.fill_rect(x-6,base-15,x+6,base-11,green);c.line(x,base-21,x,base-25,GOLD)
    for mx in (x-15,x+15):
        c.fill_rect(mx-1,base-25,mx+1,base,white);c.fill_circle(mx,base-27,2,green);c.line(mx,base-29,mx,base-32,GOLD)


def draw_guru_nanak_stadium(c,x,base):
    """Guru Nanak Stadium: athletics and football stadium — oval concrete seating,
    green pitch and tall corner floodlights."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete);c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-7,base-5,x+7,base-3,green)
    for mx in (x-13,x+13):c.line(mx,base-7,mx,base-18,dark);c.fill_rect(mx-1,base-20,mx+1,base-18,rgb(230,220,150))


def draw_gurdwara_dukhniwaran_sahib(c,x,base):
    """Gurdwara Dukhniwaran Sahib: luminous Sikh gurdwara — white marble facade,
    golden central dome and smaller domed pavilions."""
    white=rgb(238,236,218); gold=GOLD
    c.fill_rect(x-14,base-11,x+14,base,white)
    for wx in range(x-12,x+13,5):c.fill_rect(wx,base-8,wx+1,base-2,INK)
    # golden central dome with white drum
    c.fill_rect(x-5,base-15,x+5,base-11,white);c.fill_circle(x,base-17,5,gold);c.line(x,base-22,x,base-27,gold)
    for cx in (x-10,x+10):
        c.fill_circle(cx,base-13,3,white);c.fill_rect(cx-3,base-13,cx+3,base-10,white);c.line(cx,base-16,cx,base-19,gold)
    c.fill_circle(x,base-7,3,INK);c.fill_rect(x-3,base-7,x+3,base,INK)


LANDMARKS=[
    ("ludhiana-clock-tower",draw_ludhiana_clock_tower,18),
    ("punjab-agricultural-university-museum",draw_punjab_agricultural_university_museum,54),
    ("jama-masjid-ludhiana",draw_jama_masjid_ludhiana,92),
    ("guru-nanak-stadium",draw_guru_nanak_stadium,128),
    ("gurdwara-dukhniwaran-sahib",draw_gurdwara_dukhniwaran_sahib,162),
]
