"""Bespoke landmark portraits for Agra."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "agra"


def draw_taj_mahal(c,x,base):
    """Taj Mahal: white marble mausoleum — enormous bulbous onion dome, four
    satellite chhatris, central pishtaq arch and four slender minarets."""
    white=rgb(238,236,220); shade=rgb(154,154,140); gold=GOLD
    # broad marble plinth
    c.fill_rect(x-15,base-3,x+15,base,white)
    # central tomb body and great pishtaq
    c.fill_rect(x-9,base-15,x+9,base-3,white)
    c.fill_rect(x-5,base-19,x+5,base-3,white)
    c.fill_circle(x,base-10,4,INK); c.fill_rect(x-4,base-10,x+4,base-3,INK)
    # iconic double-curved onion dome
    c.fill_circle(x,base-22,7,white)
    c.fill_circle(x,base-20,9,white)
    c.fill_rect(x-8,base-20,x+8,base-15,white)
    c.line(x,base-31,x,base-35,gold)
    # four small chhatris around the dome
    for cx in (x-8,x-3,x+3,x+8):
        c.fill_circle(cx,base-17,2,white); c.line(cx,base-19,cx,base-21,gold)
    # four detached minarets framing the tomb
    for mx,h in [(x-14,29),(x-11,26),(x+11,26),(x+14,29)]:
        c.fill_rect(mx-1,base-h,mx+1,base-3,white)
        for yy in (base-h+7,base-h+15): c.fill_rect(mx-2,yy,mx+2,yy+1,shade)
        c.fill_circle(mx,base-h-1,2,white); c.line(mx,base-h-3,mx,base-h-5,gold)


def draw_agra_fort(c,x,base):
    """Agra Fort: imperial red-sandstone fortress — massive crenellated walls,
    rounded bastions and imposing Amar Singh gate."""
    red=rgb(168,70,44); dark=rgb(88,42,30); light=rgb(204,112,70)
    c.fill_rect(x-13,base-11,x+13,base,red)
    # heavy rounded bastions
    for bx in (x-13,x+13):
        c.fill_circle(bx,base-7,3,red); c.fill_rect(bx-3,base-7,bx+3,base,red)
        c.line(bx-3,base-10,bx+3,base-10,dark)
    # crenellated wall top
    for wx in range(x-12,x+13,4): c.fill_rect(wx,base-13,wx+1,base-11,red)
    # central gate with pointed arch and raised parapet
    c.fill_rect(x-5,base-17,x+5,base,red)
    c.fill_circle(x,base-9,4,INK); c.fill_rect(x-4,base-9,x+4,base,INK)
    for wx in range(x-4,x+5,3): c.fill_rect(wx,base-19,wx+1,base-17,red)
    # pale sandstone trim and small bartizans
    c.line(x-12,base-11,x+12,base-11,light)
    for cx in (x-10,x+10): c.fill_circle(cx,base-14,2,light)


def draw_itimad_ud_daulah_tomb(c,x,base):
    """Itimad-ud-Daulah Tomb: marble jewel-box tomb — compact square white mass,
    intricate dark inlay lattice and four octagonal corner towers."""
    white=rgb(238,232,208); inlay=rgb(112,82,58); gold=GOLD
    c.fill_rect(x-11,base-13,x+11,base,white)
    # dense jewel-like marble inlay screen pattern
    for yy in range(base-11,base-2,3):
        for wx in range(x-8,x+9,4): c.set(wx,yy,inlay)
    # central arched opening
    c.fill_circle(x,base-8,3,INK); c.fill_rect(x-3,base-8,x+3,base,INK)
    # four small octagonal-looking corner towers with domed chhatris
    for tx in (x-11,x+11):
        c.fill_rect(tx-2,base-17,tx+2,base,white)
        c.fill_circle(tx,base-18,3,white)
        c.line(tx,base-21,tx,base-24,gold)
    # low central roof pavilion
    c.fill_rect(x-4,base-17,x+4,base-13,white)
    c.fill_circle(x,base-19,3,white); c.line(x,base-22,x,base-25,gold)


def draw_mehtab_bagh_pavilion(c,x,base):
    """Mehtab Bagh Pavilion: riverside Mughal garden chhatri — open domed kiosk
    on slim columns, formal garden axis and Yamuna water."""
    stone=rgb(210,168,104); dark=rgb(92,64,40); green=rgb(64,116,66); water=rgb(44,116,150)
    # river foreground and garden terrace
    c.fill_rect(x-16,base-1,x+16,base,water)
    c.fill_rect(x-14,base-3,x+14,base-1,green)
    # central axis path
    c.fill_rect(x-1,base-3,x+1,base-1,rgb(214,188,124))
    # open square chhatri on four slender pillars
    for px in (x-6,x+6): c.line(px,base-3,px,base-13,stone)
    for px in (x-3,x+3): c.line(px,base-3,px,base-12,stone)
    c.fill_rect(x-8,base-14,x+8,base-12,dark)
    # dome and four tiny corner finials
    c.fill_circle(x,base-16,5,stone)
    c.fill_rect(x-5,base-16,x+5,base-14,stone)
    c.line(x,base-21,x,base-25,GOLD)
    for cx in (x-7,x+7): c.line(cx,base-14,cx,base-17,GOLD)


def draw_jama_masjid_agra(c,x,base):
    """Jama Masjid Agra: red-sandstone congregational mosque — triple bulbous
    white domes, high central pishtaq, striped arches and slender minarets."""
    red=rgb(164,72,44); white=rgb(234,230,210); dark=rgb(82,46,32)
    c.fill_rect(x-15,base-13,x+15,base,red)
    # high central pishtaq with striped voussoirs
    c.fill_rect(x-5,base-19,x+5,base,dark)
    c.fill_circle(x,base-9,4,INK); c.fill_rect(x-4,base-9,x+4,base,INK)
    for wx in range(x-4,x+5,2): c.line(wx,base-18,wx,base-12,white)
    # flanking arched bays
    for cx in (x-10,x+10):
        c.fill_circle(cx,base-8,2,INK); c.fill_rect(cx-2,base-8,cx+2,base,INK)
    # three white onion domes
    for cx,r,top in [(x,6,base-20),(x-9,4,base-16),(x+9,4,base-16)]:
        c.fill_circle(cx,top,r,white); c.fill_rect(cx-r,top,cx+r,base-13,white)
        c.line(cx,top-r,cx,top-r-3,GOLD)
    # slim corner minarets
    for mx in (x-15,x+15):
        c.fill_rect(mx-1,base-26,mx+1,base,red)
        c.fill_circle(mx,base-27,2,white); c.line(mx,base-29,mx,base-32,GOLD)


LANDMARKS=[
    ("taj-mahal",draw_taj_mahal,18),
    ("agra-fort",draw_agra_fort,54),
    ("itimad-ud-daulah-tomb",draw_itimad_ud_daulah_tomb,92),
    ("mehtab-bagh-pavilion",draw_mehtab_bagh_pavilion,128),
    ("jama-masjid-agra",draw_jama_masjid_agra,162),
]
