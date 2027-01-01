"""Bespoke landmark portraits for Dhaka."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "dhaka"


def draw_ahsan_manzil(c, x, base):
    """Ahsan Manzil: the pink riverfront palace — long symmetrical facade,
    columned verandas, central projecting portico and broad ribbed dome."""
    pink = rgb(198, 104, 118)
    pale = rgb(232, 176, 176)
    white = rgb(226, 218, 198)
    dark = rgb(118, 62, 70)
    width=34; x0=x-width//2
    c.fill_rect(x0,base-14,x0+width,base,pink)
    c.fill_rect(x0+1,base-16,x0+width-1,base-14,white)
    # riverside arcade and upper windows
    for ax in range(x0+2,x0+width-1,4):
        c.fill_rect(ax,base-6,ax+1,base,INK)
        c.fill_circle(ax,base-6,1,INK)
        c.fill_rect(ax,base-12,ax+1,base-9,INK)
    # central portico and stairs
    c.fill_rect(x-4,base-18,x+4,base,pale)
    c.fill_poly([(x-5,base-18),(x,base-22),(x+5,base-18)],white)
    for cx in range(x-3,x+4,2): c.line(cx,base-16,cx,base-5,white)
    c.fill_rect(x-5,base-2,x+5,base,dark)
    # signature central dome
    c.fill_circle(x,base-23,5,pink)
    c.fill_rect(x-4,base-23,x+4,base-21,pink)
    c.line(x,base-28,x,base-31,GOLD)
    for dx in (-14,14):
        c.fill_circle(x+dx,base-16,3,pink)
        c.set(x+dx,base-20,GOLD)


def draw_baitul_mukarram_mosque(c, x, base):
    """Baitul Mukarram Mosque: modern national mosque — monumental stepped cube,
    deep geometric recesses, no traditional dome, with a single severe minaret."""
    white=rgb(216,214,198); shade=rgb(148,148,136); dark=rgb(82,86,82)
    # nested cubic massing
    c.fill_rect(x-15,base-11,x+12,base,white)
    c.fill_rect(x-12,base-16,x+9,base-11,white)
    c.fill_rect(x-8,base-20,x+5,base-16,white)
    # huge recessed square opening and smaller geometric grilles
    c.fill_rect(x-5,base-14,x+3,base-3,INK)
    c.fill_rect(x-3,base-12,x+1,base-5,shade)
    for wx in range(x-11,x+9,5):
        c.fill_rect(wx,base-9,wx+1,base-6,dark)
    c.line(x-12,base-16,x+9,base-16,shade)
    c.line(x-8,base-20,x+5,base-20,shade)
    # detached angular minaret at right
    mx=x+14
    c.fill_rect(mx-1,base-29,mx+1,base,white)
    c.line(mx-1,base-29,mx-1,base,shade)
    c.line(mx+1,base-29,mx+1,base,shade)
    c.fill_rect(mx-2,base-32,mx+2,base-29,white)
    c.set(mx,base-33,GOLD)


def draw_lalbagh_fort(c, x, base):
    """Lalbagh Fort: Mughal red sandstone defenses — crenellated walls, arched
    gateway, corner bastions and a small domed inner pavilion."""
    brick=rgb(158,72,48); dark=rgb(94,44,32); cream=rgb(210,178,126)
    # fort walls with battlements and rounded corner towers
    c.fill_rect(x-15,base-8,x+15,base,brick)
    for bx in range(x-15,x+15,4): c.fill_rect(bx,base-10,bx+1,base-8,brick)
    for tx in (x-14,x+14):
        c.fill_circle(tx,base-8,4,brick)
        c.fill_rect(tx-3,base-8,tx+3,base,brick)
    # central arched gate with pale trim
    c.fill_rect(x-4,base-13,x+4,base,brick)
    c.fill_rect(x-2,base-7,x+2,base,INK)
    c.fill_circle(x,base-7,2,INK)
    c.line(x-4,base-13,x+4,base-13,cream)
    # little white domed pavilion rising behind
    c.fill_rect(x-5,base-17,x+5,base-13,cream)
    c.fill_circle(x,base-18,4,cream)
    c.set(x,base-22,GOLD)
    for dx in (-5,5): c.set(x+dx,base-17,GOLD)


def draw_dhakeshwari_temple(c, x, base):
    """Dhakeshwari Temple: Bangladesh's national Hindu temple — clustered red
    and ochre shikhara spires rising over a simple prayer hall."""
    red=rgb(176,64,42); ochre=rgb(210,132,48); cream=rgb(224,198,148); dark=rgb(104,54,34)
    c.fill_rect(x-14,base-8,x+14,base,cream)
    for ax in range(x-11,x+12,5):
        c.fill_rect(ax,base-6,ax+1,base,INK)
        c.fill_circle(ax,base-6,1,INK)
    # clustered curving shikhara towers, tallest central
    for tx,h,w,col in [(-8,18,4,red),(0,28,5,ochre),(8,20,4,red)]:
        cx=x+tx; top=base-h
        c.fill_poly([(cx-w,base-8),(cx-w+1,top+6),(cx,top),(cx+w-1,top+6),(cx+w,base-8)],col)
        c.line(cx,top,cx,base-8,dark)
        for yy in range(top+5,base-9,4): c.line(cx-w+2,yy,cx+w-2,yy,dark)
        c.set(cx,top-1,GOLD)
    # temple entrance arch
    c.fill_rect(x-2,base-5,x+2,base,INK)
    c.fill_circle(x,base-5,2,INK)


def draw_sher_e_bangla_cricket_stadium(c, x, base):
    """Sher-e-Bangla Cricket Stadium: circular cricket bowl with sweeping roof,
    green outfield and tall floodlight masts."""
    concrete=rgb(168,168,154); dark=rgb(88,92,88); green=rgb(62,132,72); blue=rgb(70,106,150)
    c.fill_ellipse(x,base-7,17,8,concrete)
    c.fill_ellipse(x,base-7,14,6,blue)
    c.fill_ellipse(x,base-7,11,4,green)
    c.fill_rect(x-9,base-7,x+9,base-4,green)
    # continuous sweeping roof rim
    c.line(x-15,base-13,x+15,base-13,concrete)
    for rx in range(-14,15,4): c.line(x+rx,base-12,x+rx+1,base-8,dark)
    # cricket floodlights
    for lx in (x-15,x+15):
        c.line(lx,base-4,lx,base-23,dark)
        c.fill_rect(lx-2,base-24,lx+2,base-21,INK)
        for dx in (-1,0,1): c.set(lx+dx,base-23,GOLD)


LANDMARKS=[
    ("ahsan-manzil",draw_ahsan_manzil,20),
    ("baitul-mukarram-mosque",draw_baitul_mukarram_mosque,56),
    ("lalbagh-fort",draw_lalbagh_fort,94),
    ("dhakeshwari-temple",draw_dhakeshwari_temple,130),
    ("sher-e-bangla-cricket-stadium",draw_sher_e_bangla_cricket_stadium,162),
]
