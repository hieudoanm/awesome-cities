"""Bespoke landmark portraits for Mumbai."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "mumbai"


def draw_gateway_of_india(c,x,base):
    """Gateway of India: colossal basalt Indo-Saracenic seafront arch — broad
    central portal, flanking halls, chhatri domes and harbor water."""
    basalt=rgb(174,148,108); dark=rgb(92,76,58); water=rgb(42,116,150)
    # harbor foreground
    c.fill_rect(x-17,base-1,x+17,base,water)
    # broad pier/plinth
    c.fill_rect(x-15,base-3,x+15,base-1,basalt)
    # flanking lower wings
    c.fill_rect(x-15,base-12,x-7,base-3,basalt)
    c.fill_rect(x+7,base-12,x+15,base-3,basalt)
    # great central arch block
    c.fill_rect(x-8,base-20,x+8,base-3,basalt)
    c.fill_circle(x,base-12,5,INK)
    c.fill_rect(x-5,base-12,x+5,base-3,INK)
    # side arches in wings
    for cx in (x-11,x+11):
        c.fill_circle(cx,base-8,2,INK); c.fill_rect(cx-2,base-8,cx+2,base-3,INK)
    # open jali lattice above central arch
    for wx in range(x-5,x+6,3): c.set(wx,base-17,dark)
    # parapet and four little chhatris with a larger central cupola
    c.fill_rect(x-9,base-22,x+9,base-20,dark)
    for cx in (x-7,x+7):
        c.fill_circle(cx,base-23,2,basalt); c.line(cx,base-25,cx,base-27,GOLD)
    c.fill_circle(x,base-25,4,basalt)
    c.fill_rect(x-4,base-25,x+4,base-22,basalt)
    c.line(x,base-29,x,base-32,GOLD)


def draw_chhatrapati_shivaji_terminus(c,x,base):
    """Chhatrapati Shivaji Terminus: Victorian Gothic railway palace — central
    ribbed dome, spires, pointed arches and dense stone tracery."""
    stone=rgb(188,158,116); dark=rgb(82,66,52); roof=rgb(112,78,58)
    # long Gothic railway facade
    c.fill_rect(x-16,base-12,x+16,base,stone)
    c.fill_poly([(x-16,base-12),(x-8,base-18),(x,base-12),(x+8,base-18),(x+16,base-12)],roof)
    # central tall domed octagonal tower
    c.fill_rect(x-4,base-25,x+4,base-12,stone)
    c.fill_circle(x,base-26,5,stone)
    c.fill_rect(x-5,base-26,x+5,base-22,stone)
    for dx in (-3,0,3): c.line(x+dx,base-29,x+dx,base-22,dark)
    c.line(x,base-31,x,base-36,GOLD)
    # flanking Gothic spires
    for tx in (x-13,x+13):
        c.fill_rect(tx-2,base-21,tx+2,base,stone)
        c.fill_poly([(tx-3,base-21),(tx,base-31),(tx+3,base-21)],roof)
        c.line(tx,base-31,tx,base-35,GOLD)
    # pointed central portal and repeated lancets
    c.fill_circle(x,base-8,4,INK); c.fill_rect(x-4,base-8,x+4,base,INK)
    for wx in range(x-10,x+11,5):
        c.fill_rect(wx,base-9,wx+1,base-3,INK)
        c.set(wx,base-10,INK)


def draw_siddhivinayak_temple(c,x,base):
    """Siddhivinayak Temple: compact Mumbai shrine — red stone facade, golden
    shikhara-like dome canopy and small saffron flags."""
    red=rgb(166,64,40); goldroof=rgb(216,154,42); dark=rgb(88,46,32); saffron=rgb(238,126,34)
    c.fill_rect(x-12,base-13,x+12,base,red)
    # central sanctum tower above the roof
    c.fill_rect(x-5,base-20,x+5,base-13,red)
    # distinctive gilded bulbous canopy/shikhara
    c.fill_circle(x,base-22,7,goldroof)
    c.fill_rect(x-7,base-22,x+7,base-18,goldroof)
    c.line(x,base-29,x,base-33,GOLD)
    # small flanking shrine roofs
    for dx in (-9,9):
        c.fill_poly([(x+dx-4,base-13),(x+dx,base-18),(x+dx+4,base-13)],goldroof)
    # carved portal, pillars and saffron flags
    c.fill_circle(x,base-8,3,INK); c.fill_rect(x-3,base-8,x+3,base,INK)
    for px in (x-8,x-5,x+5,x+8): c.line(px,base-12,px,base,dark)
    for fx in (-6,6):
        c.line(x+fx,base-29,x+fx,base-34,dark)
        c.fill_poly([(x+fx,base-34),(x+fx+4,base-32),(x+fx,base-31)],saffron)


def draw_haji_ali_dargah_mosque(c,x,base):
    """Haji Ali Dargah: white marble tomb-mosque floating in the Arabian Sea —
    central dome, slender minarets and long narrow causeway."""
    white=rgb(238,236,224); shade=rgb(148,150,140); water=rgb(38,116,154); gold=rgb(212,160,48)
    # surrounding sea and linear causeway
    c.fill_rect(x-17,base-1,x+17,base,water)
    c.fill_rect(x-17,base-3,x-8,base-1,rgb(150,142,124))
    # compact white dargah block
    c.fill_rect(x-7,base-12,x+11,base-1,white)
    c.fill_circle(x+1,base-8,4,INK); c.fill_rect(x-3,base-8,x+5,base-1,INK)
    # central white dome with gold finial
    c.fill_circle(x+2,base-14,7,white)
    c.fill_rect(x-5,base-14,x+9,base-11,white)
    c.line(x+2,base-21,x+2,base-25,gold)
    # two slim minarets
    for mx,h in [(x-8,23),(x+13,20)]:
        c.fill_rect(mx-1,base-h,mx+1,base-1,white)
        c.fill_rect(mx-2,base-h+6,mx+2,base-h+8,shade)
        c.fill_circle(mx,base-h-1,2,white)
        c.line(mx,base-h-3,mx,base-h-5,gold)


def draw_wankhede_stadium(c,x,base):
    """Wankhede Stadium: compact Mumbai cricket bowl — sweeping oval stands,
    dark upper rim, green pitch and distinctive angled floodlights."""
    concrete=rgb(170,166,148); dark=rgb(78,84,82); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,17,6,concrete)
    c.fill_ellipse(x,base-5,14,4,dark)
    c.fill_ellipse(x,base-5,10,3,green)
    c.fill_rect(x-9,base-5,x+9,base-3,green)
    # four characteristic inclined floodlight masts
    for side in (-1,1):
        c.line(x+side*12,base-8,x+side*14,base-22,INK)
        c.line(x+side*7,base-8,x+side*9,base-18,INK)
        c.fill_rect(x+side*14-2,base-23,x+side*14+2,base-21,rgb(224,224,196))


LANDMARKS=[
    ("gateway-of-india",draw_gateway_of_india,20),
    ("chhatrapati-shivaji-terminus",draw_chhatrapati_shivaji_terminus,56),
    ("siddhivinayak-temple",draw_siddhivinayak_temple,94),
    ("haji-ali-dargah-mosque",draw_haji_ali_dargah_mosque,126),
    ("wankhede-stadium",draw_wankhede_stadium,162),
]
