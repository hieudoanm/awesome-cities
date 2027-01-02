"""Bespoke landmark portraits for Coimbatore."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "coimbatore"


def draw_marudamalai_temple(c,x,base):
    """Marudamalai Temple: Murugan hill temple — colorful Dravidian gopuram
    perched on the green slopes of Marudamalai hill."""
    green=rgb(66,116,68); red=rgb(210,72,48); teal=rgb(52,138,112); cream=rgb(230,198,132)
    c.fill_poly([(x-16,base),(x-9,base-13),(x-1,base-7),(x+8,base-12),(x+16,base)],green)
    c.fill_rect(x-9,base-10,x+9,base,red)
    for wx in range(x-7,x+8,4):c.fill_rect(wx,base-7,wx+1,base-3,cream)
    for i,w in enumerate([15,12,9,6,4]):
        y0=base-10-i*4;c.fill_rect(x-w//2,y0-3,x+w//2,y0,red if i%2==0 else teal)
        for wx in range(x-w//2+1,x+w//2,3):c.set(wx,y0-2,INK)
    c.fill_rect(x-2,base-31,x+2,base-28,GOLD);c.line(x,base-31,x,base-35,GOLD)


def draw_perur_temple(c,x,base):
    """Perur Temple: ancient Shiva temple — high sculpted gopuram with dense
    colored tiers above a broad pillared mandapam."""
    cream=rgb(230,198,132); colors=[rgb(210,72,48),rgb(52,138,112),rgb(226,176,52),rgb(72,104,170)]
    c.fill_rect(x-14,base-8,x+14,base,rgb(180,86,50))
    for wx in range(x-12,x+13,4):c.line(wx,base-7,wx,base-1,cream)
    # centered tall gopuram with dark deity niches
    for i,w in enumerate([18,15,12,9,6,4]):
        y0=base-8-i*4;c.fill_rect(x-w//2,y0-3,x+w//2,y0,colors[i%4])
        for wx in range(x-w//2+1,x+w//2,3):c.set(wx,y0-2,INK)
        c.line(x-w//2,y0,x+w//2,y0,cream)
    c.fill_rect(x-3,base-33,x+3,base-30,GOLD);c.line(x,base-33,x,base-37,GOLD)


def draw_voc_park_stadium(c,x,base):
    """VOC Park Stadium: coimbatore's municipal ground — intimate concrete
    stands tight to the pitch, small pavilion roof, the tall old lattice
    floodlight pylons of a 1980s indian venue."""
    concrete = rgb(204,200,192)
    dark = rgb(150,148,142)
    green = rgb(90,148,88)
    width = 22
    x0 = x - width//2
    c.fill_rect(x0+1, base-3, x0+width-1, base, concrete)
    c.line(x0+1, base-3, x0+width-1, base-3, dark)
    c.fill_rect(x-6, base-2, x+6, base, green)
    c.fill_rect(x-4, base-6, x+4, base-5, concrete)
    c.line(x-4, base-6, x+4, base-6, dark)
    c.line(x-4, base-5, x-4, base-3, dark)
    c.line(x+4, base-5, x+4, base-3, dark)
    for fx in (x-10, x+10):
        c.line(fx, base-3, fx, base-12, dark)
        c.line(fx-1, base-5, fx+1, base-8, dark)
        c.line(fx+1, base-5, fx-1, base-8, dark)
        c.fill_rect(fx-1, base-13, fx+1, base-12, rgb(226,226,220))


def draw_gass_forest_museum(c,x,base):
    """Gass Forest Museum: forest museum — low colonial timber hall framed by
    trees, with red tiled roof and specimen windows."""
    cream=rgb(222,202,154); roof=rgb(150,76,46); dark=rgb(82,56,38); green=rgb(56,112,62)
    # flanking forest trees
    for tx in (x-14,x+14):
        c.line(tx,base-1,tx,base-13,dark);c.fill_circle(tx,base-15,4,green)
    x0=x-10;c.fill_rect(x0,base-10,x0+20,base,cream)
    c.fill_poly([(x0-2,base-10),(x,base-17),(x0+22,base-10)],roof)
    for wx in range(x0+2,x0+19,5):c.fill_rect(wx,base-8,wx+2,base-3,INK)
    c.fill_rect(x-2,base-7,x+2,base,dark)


def draw_vellingiri_hill_temple(c,x,base):
    """Vellingiri Hill Temple: remote Shiva shrine beneath the sacred Vellingiri
    hills — small stone tower before steep forested peaks."""
    green=rgb(58,102,58); rock=rgb(128,106,78); white=rgb(232,226,204); dark=rgb(72,58,42)
    c.fill_poly([(x-17,base),(x-8,base-18),(x-2,base-8),(x+5,base-21),(x+16,base)],green)
    c.fill_poly([(x-8,base-18),(x-5,base-13),(x-10,base-13)],rock)
    # modest stone shrine in foreground
    c.fill_rect(x-7,base-8,x+7,base,white)
    c.fill_rect(x-5,base-12,x+5,base-8,white)
    for i,w in enumerate([8,6,4]):
        y0=base-12-i*3;c.fill_rect(x-w//2,y0-2,x+w//2,y0,white)
    c.line(x,base-21,x,base-25,GOLD)
    c.fill_circle(x,base-5,2,INK);c.fill_rect(x-2,base-5,x+2,base,INK)


LANDMARKS=[
    ("marudamalai-temple",draw_marudamalai_temple,18),
    ("perur-temple",draw_perur_temple,54),
    ("voc-park-stadium",draw_voc_park_stadium,92),
    ("gass-forest-museum",draw_gass_forest_museum,124),
    ("vellingiri-hill-temple",draw_vellingiri_hill_temple,162),
]
