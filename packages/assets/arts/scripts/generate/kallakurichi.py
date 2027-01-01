"""Bespoke landmark portraits for Kallakurichi."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "kallakurichi"


def _gopuram(c,x,base,height_seed=0):
    colors=[rgb(210,72,48),rgb(52,138,112),rgb(226,176,52),rgb(72,104,170)]
    cream=rgb(230,198,132)
    c.fill_rect(x-12,base-8,x+12,base,rgb(180,86,50))
    for wx in range(x-10,x+11,4):c.fill_rect(wx,base-6,wx+1,base-2,cream)
    widths=([16,13,10,7,5] if height_seed==0 else [14,11,9,7,5])
    for i,w in enumerate(widths):
        y0=base-8-i*4;c.fill_rect(x-w//2,y0-3,x+w//2,y0,colors[(i+height_seed)%4])
        for wx in range(x-w//2+1,x+w//2,3):c.set(wx,y0-2,INK)
    top=base-8-len(widths)*4;c.fill_rect(x-2,top,x+2,top+2,GOLD);c.line(x,top,x,top-4,GOLD)


def draw_ulagalanda_perumal_temple(c,x,base):
    """Ulagalanda Perumal Temple: Vishnu temple — high colored gopuram and broad
    pillared mandapam honoring the cosmic giant form."""
    _gopuram(c,x,base,0)
    # tall golden vertical deity hint in the central portal
    c.line(x,base-7,x,base-2,GOLD);c.fill_circle(x,base-8,1,GOLD)


def draw_veeratteswarar_thirukkoilur(c,x,base):
    """Veeratteswarar Temple Thirukkoilur: Shiva temple — darker stone base and
    red-green stepped Dravidian tower."""
    _gopuram(c,x,base,1)
    # small Nandi-like block before the entrance
    c.fill_rect(x-3,base-2,x+3,base,rgb(226,204,154))


def draw_melnariyappanoor_church(c,x,base):
    """Melnariyappanoor Church: whitewashed Tamil Catholic church — pointed nave,
    central tower, small flanking pinnacles and cross."""
    white=rgb(238,238,226); roof=rgb(112,84,66); dark=rgb(70,64,56)
    c.fill_rect(x-10,base-10,x+10,base,white);c.fill_poly([(x-12,base-10),(x,base-16),(x+12,base-10)],roof)
    c.fill_rect(x-3,base-21,x+3,base,white);c.fill_poly([(x-4,base-21),(x,base-30),(x+4,base-21)],white)
    c.line(x,base-30,x,base-34,dark);c.line(x-2,base-32,x+2,base-32,dark)
    for tx in (x-8,x+8):c.fill_rect(tx-1,base-15,tx+1,base-10,white);c.fill_poly([(tx-2,base-15),(tx,base-20),(tx+2,base-15)],white)
    c.fill_circle(x,base-6,2,INK);c.fill_rect(x-2,base-6,x+2,base,INK)


def draw_gomukhi_dam(c,x,base):
    """Gomukhi Dam: irrigation dam in the Kalrayan foothills — long concrete
    gravity wall, spillway gates and blue reservoir water."""
    concrete=rgb(176,176,160); dark=rgb(82,86,78); water=rgb(54,132,164); green=rgb(70,112,64)
    c.fill_poly([(x-16,base-4),(x-8,base-12),(x+1,base-6),(x+9,base-13),(x+16,base-4)],green)
    c.fill_rect(x-15,base-9,x+15,base-1,concrete)
    for gx in range(x-10,x+11,5):c.fill_rect(gx,base-8,gx+2,base-1,dark)
    c.fill_rect(x-15,base-1,x+15,base,water)
    c.line(x-15,base-10,x+15,base-10,dark)


def draw_adhi_thiruvarangam_temple(c,x,base):
    """Adhi Thiruvarangam Temple: ancient Ranganatha temple — broad walled
    complex fronted by a large colorful Dravidian gopuram."""
    _gopuram(c,x,base,2)
    # enclosing white prakara walls stretching sideways
    white=rgb(238,232,210)
    c.fill_rect(x-16,base-5,x-12,base,white);c.fill_rect(x+12,base-5,x+16,base,white)


LANDMARKS=[
    ("ulagalanda-perumal-temple",draw_ulagalanda_perumal_temple,18),
    ("veeratteswarar-temple-thirukkoilur",draw_veeratteswarar_thirukkoilur,54),
    ("melnariyappanoor-church",draw_melnariyappanoor_church,92),
    ("gomukhi-dam",draw_gomukhi_dam,128),
    ("adhi-thiruvarangam-temple",draw_adhi_thiruvarangam_temple,162),
]
