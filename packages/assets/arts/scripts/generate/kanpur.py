"""Bespoke landmark portraits for Kanpur."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "kanpur"


def draw_kanpur_memorial_church(c,x,base):
    """Kanpur Memorial Church: red-brick Gothic memorial — lancet arcading,
    steep nave roof and a tall square tower capped by a slender spire."""
    brick=rgb(154,70,48); dark=rgb(76,48,38); slate=rgb(88,78,70)
    c.fill_rect(x-11,base-11,x+11,base,brick)
    c.fill_poly([(x-13,base-11),(x,base-17),(x+13,base-11)],slate)
    for wx in (x-8,x-4,x+3,x+7): c.fill_rect(wx,base-8,wx+1,base-2,INK)
    # tall tower and needle spire
    c.fill_rect(x-4,base-23,x+4,base-11,brick)
    c.fill_rect(x-3,base-18,x+3,base-14,INK)
    c.fill_poly([(x-5,base-23),(x,base-34),(x+5,base-23)],slate)
    c.line(x,base-34,x,base-38,dark)
    c.fill_circle(x,base-6,3,INK);c.fill_rect(x-3,base-6,x+3,base,INK)


def draw_jk_temple_kanpur(c,x,base):
    """JK Temple Kanpur: white Radha-Krishna temple — a symmetrical cluster of
    five marble shikharas around broad arched shrine halls."""
    white=rgb(238,232,210); gold=GOLD; dark=rgb(90,78,62)
    # broad plinth and shrine halls
    c.fill_rect(x-14,base-10,x+14,base,white)
    c.fill_rect(x-14,base-12,x+14,base-10,gold)
    for cx in (x-9,x,x+9):
        c.fill_circle(cx,base-6,2,INK);c.fill_rect(cx-2,base-6,cx+2,base,INK)
    # five tapering shikharas of varied heights
    for tx,h,w in [(x-11,15,5),(x-5,20,6),(x,25,7),(x+5,20,6),(x+11,15,5)]:
        top=base-12-h
        for yy in range(top,base-12,3):
            frac=(yy-top)/(base-12-top); half=max(1,int(w*(1-frac)/2))
            c.fill_rect(tx-half,yy,tx+half,min(yy+2,base-12),white)
        c.fill_circle(tx,top-1,1,gold);c.line(tx,top-2,tx,top-5,gold)


def draw_green_park_stadium(c,x,base):
    """Green Park Stadium: historic cricket ground — oval concrete bowl, green
    outfield and old-fashioned scoreboard."""
    concrete=rgb(170,166,148); dark=rgb(78,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,15,6,concrete);c.fill_ellipse(x,base-5,12,4,dark)
    c.fill_ellipse(x,base-5,8,3,green);c.fill_rect(x-7,base-5,x+7,base-3,green)
    c.fill_rect(x-5,base-13,x+5,base-9,INK);c.fill_rect(x-4,base-12,x+4,base-10,rgb(220,210,160))
    for mx in (x-12,x+12): c.line(mx,base-7,mx,base-17,dark);c.fill_rect(mx-1,base-19,mx+1,base-17,rgb(230,220,150))


def draw_allen_forest_zoo_gate(c,x,base):
    """Allen Forest Zoo Gate: zoo entrance — brick gatehouse towers joined by a
    broad arched sign, with simple animal silhouettes."""
    brick=rgb(164,88,54); dark=rgb(78,50,36); gold=rgb(216,170,72); green=rgb(70,116,66)
    for tx in (x-11,x+11):
        c.fill_rect(tx-2,base-15,tx+2,base,brick)
        c.fill_poly([(tx-3,base-15),(tx,base-19),(tx+3,base-15)],dark)
    # spanning arched sign/gateway
    c.fill_rect(x-10,base-14,x+10,base-11,gold)
    c.fill_circle(x,base-11,7,gold)
    c.fill_circle(x,base-9,5,INK);c.fill_rect(x-5,base-9,x+5,base,INK)
    # tiny elephant silhouette on sign: body, head, trunk
    c.fill_ellipse(x-2,base-14,3,2,green);c.fill_circle(x+1,base-15,2,green);c.line(x+2,base-14,x+4,base-11,green)


def draw_kanpur_sangrahalaya_museum(c,x,base):
    """Kanpur Sangrahalaya Museum: colonial museum hall — red brick facade,
    arched windows, white central portico and low dome."""
    brick=rgb(162,82,52); white=rgb(232,224,198); dark=rgb(78,56,40)
    x0=x-14;c.fill_rect(x0,base-11,x0+28,base,brick)
    for wx in range(x0+2,x0+27,5):
        c.fill_circle(wx,base-6,1,INK);c.fill_rect(wx-1,base-6,wx+1,base-2,INK)
    # central neoclassical portico
    c.fill_rect(x-5,base-15,x+5,base,white)
    c.fill_poly([(x-6,base-15),(x,base-20),(x+6,base-15)],white)
    for px in (x-4,x,x+4): c.line(px,base-14,px,base-1,dark)
    c.fill_circle(x,base-21,3,white);c.line(x,base-24,x,base-27,GOLD)
    c.fill_rect(x-2,base-8,x+2,base,INK)


LANDMARKS=[
    ("kanpur-memorial-church",draw_kanpur_memorial_church,18),
    ("jk-temple-kanpur",draw_jk_temple_kanpur,54),
    ("green-park-stadium",draw_green_park_stadium,92),
    ("allen-forest-zoo-gate",draw_allen_forest_zoo_gate,128),
    ("kanpur-sangrahalaya-museum",draw_kanpur_sangrahalaya_museum,162),
]
