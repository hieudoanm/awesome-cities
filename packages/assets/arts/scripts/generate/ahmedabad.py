"""Bespoke landmark portraits for Ahmedabad."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "ahmedabad"


def draw_sidi_saiyyed_mosque(c,x,base):
    """Sidi Saiyyed Mosque: small sandstone mosque famous for the Tree of Life
    jali — broad carved lattice windows framed by simple arches."""
    stone=rgb(204,164,104); dark=rgb(98,70,42); light=rgb(232,198,136)
    c.fill_rect(x-14,base-13,x+14,base,stone)
    # plain parapet and small flanking domes
    for cx in (x-10,x+10):
        c.fill_circle(cx,base-15,3,stone); c.line(cx,base-18,cx,base-21,GOLD)
    # three openings: large side jali windows and central door
    for cx,w in [(x-8,6),(x+8,6)]:
        c.fill_rect(cx-w//2,base-11,cx+w//2,base-3,dark)
        # tree-of-life lattice: branching tracery in pale stone
        c.line(cx,base-4,cx,base-10,light)
        c.line(cx,base-8,cx-2,base-10,light); c.line(cx,base-8,cx+2,base-10,light)
        c.line(cx,base-6,cx-2,base-8,light); c.line(cx,base-6,cx+2,base-8,light)
        c.line(cx-w//2+1,base-5,cx+w//2-1,base-5,light)
    c.fill_circle(x,base-8,3,INK); c.fill_rect(x-3,base-8,x+3,base,INK)


def draw_sabarmati_ashram_memorial(c,x,base):
    """Sabarmati Ashram Memorial: austere Gandhian ashram architecture — low
    white plastered cottages, red tiled roofs, deep veranda and riverbank steps."""
    white=rgb(232,224,198); roof=rgb(158,72,42); wood=rgb(96,58,36); water=rgb(44,116,150)
    # Sabarmati river edge and steps
    c.fill_rect(x-15,base-1,x+15,base,water)
    for i in range(2): c.fill_rect(x-13+i,base-3-i,x+13-i,base-2-i,rgb(168,142,100))
    # long low cottage ranges
    c.fill_rect(x-13,base-10,x+13,base-3,white)
    c.fill_poly([(x-15,base-10),(x-7,base-15),(x+1,base-10)],roof)
    c.fill_poly([(x-1,base-10),(x+7,base-16),(x+15,base-10)],roof)
    # veranda posts and simple rectangular doors/windows
    for px in range(x-10,x+11,5): c.line(px,base-9,px,base-3,wood)
    c.fill_rect(x-2,base-7,x+2,base-3,INK)
    for wx in (x-9,x+8): c.fill_rect(wx,base-7,wx+2,base-4,INK)


def draw_adalaj_stepwell_steps(c,x,base):
    """Adalaj Stepwell: subterranean vav — zigzag stone stairs descending through
    ornate pillared pavilions into dark water."""
    stone=rgb(198,156,96); dark=rgb(82,58,38); water=rgb(38,98,132)
    # ground-line pavilions framing the opening
    c.fill_rect(x-15,base-3,x+15,base,stone)
    for px in (x-13,x+13):
        c.fill_rect(px-3,base-12,px+3,base-3,stone)
        for ox in (-2,0,2): c.line(px+ox,base-11,px+ox,base-3,dark)
        c.fill_poly([(px-4,base-12),(px,base-17),(px+4,base-12)],dark)
    # dramatic descending zigzag stair void at center
    for i in range(6):
        y=base-4-i*3
        c.fill_rect(x-5+i,y,x+5-i,y+1,dark if i%2==0 else stone)
    # carved crossbeams/pillars down the well shaft
    for i in range(3):
        y=base-8-i*5
        c.line(x-6,y,x+6,y,stone)
        c.line(x-5,y,x-5,y+4,dark); c.line(x+5,y,x+5,y+4,dark)
    # black-blue water at the deepest point
    c.fill_rect(x-3,base-22,x+3,base-19,water)


def draw_narendra_modi_stadium(c,x,base):
    """Narendra Modi Stadium: immense continuous circular cricket bowl — broad
    pale concrete ring, dark upper tier and vivid green field."""
    concrete=rgb(172,168,150); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,17,6,concrete)
    c.fill_ellipse(x,base-5,14,4,dark)
    c.fill_ellipse(x,base-5,10,3,green)
    c.fill_rect(x-9,base-5,x+9,base-3,green)
    # continuous upper fascia and four subtle floodlight strips
    c.line(x-16,base-10,x+16,base-10,concrete)
    for fx in (-13,-5,5,13): c.fill_rect(x+fx-1,base-13,x+fx+1,base-10,rgb(224,224,196))


def draw_jama_masjid_ahmedabad(c,x,base):
    """Jama Masjid Ahmedabad: grand Sultanate mosque — sandstone arcaded facade,
    many small domes, tall flanking minaret bases and deep central portal."""
    stone=rgb(204,158,92); dark=rgb(92,62,38); dome=rgb(220,190,124)
    c.fill_rect(x-15,base-13,x+15,base,stone)
    # central high portal frame and pointed arch
    c.fill_rect(x-5,base-18,x+5,base,dark)
    c.fill_circle(x,base-9,4,INK); c.fill_rect(x-4,base-9,x+4,base,INK)
    # flanking arcade
    for cx in (x-10,x+10):
        c.fill_circle(cx,base-8,3,INK); c.fill_rect(cx-3,base-8,cx+3,base,INK)
    # rows of small domes across roofline
    for cx in range(x-10,x+11,5):
        c.fill_circle(cx,base-15,2,dome); c.line(cx,base-17,cx,base-19,GOLD)
    # tall ruined-looking corner minaret shafts with balconies
    for mx in (x-15,x+15):
        c.fill_rect(mx-1,base-28,mx+1,base,stone)
        for yy in (base-23,base-18): c.fill_rect(mx-2,yy,mx+2,yy+1,dark)
        c.line(mx,base-28,mx,base-31,GOLD)


LANDMARKS=[
    ("sidi-saiyyed-mosque",draw_sidi_saiyyed_mosque,18),
    ("sabarmati-ashram-memorial",draw_sabarmati_ashram_memorial,54),
    ("adalaj-stepwell-steps",draw_adalaj_stepwell_steps,92),
    ("narendra-modi-stadium",draw_narendra_modi_stadium,128),
    ("jama-masjid-ahmedabad",draw_jama_masjid_ahmedabad,162),
]
