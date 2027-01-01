"""Bespoke landmark portraits for Kathmandu."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "kathmandu"


def _eyes(c,x,y):
    """Painted nepali Buddha eyes."""
    c.set(x-2,y,INK); c.set(x+2,y,INK)
    c.set(x-3,y-1,INK); c.set(x+3,y-1,INK)
    c.set(x,y+2,INK)


def draw_boudhanath_stupa(c,x,base):
    """Boudhanath Stupa: enormous white mandala dome, gilded harmika with
    all-seeing eyes, thirteen-ring spire and radiating prayer flags."""
    white=rgb(232,226,204); dark=rgb(128,116,92)
    # broad circular mandala base terraces
    c.fill_ellipse(x,base-2,15,4,white)
    c.fill_ellipse(x,base-5,12,4,white)
    c.fill_ellipse(x,base-9,10,6,white)
    c.fill_rect(x-9,base-11,x+9,base-6,white)
    c.line(x-12,base-5,x+12,base-5,dark)
    # square golden harmika and eyes
    c.fill_rect(x-4,base-19,x+4,base-11,GOLD)
    c.line(x-4,base-19,x+4,base-19,dark)
    _eyes(c,x,base-16)
    # thirteen tapering rings and umbrella finial
    for i in range(8):
        yy=base-20-i*2; half=max(1,4-i//2)
        c.line(x-half,yy,x+half,yy,GOLD)
    c.fill_circle(x,base-37,2,GOLD)
    # prayer flags streaming from pinnacle
    colors=[rgb(64,120,180),rgb(230,230,220),rgb(200,50,40),rgb(60,140,80),rgb(230,180,50)]
    for side in (-1,1):
        for i in range(8):
            px=x+side*(3+i*2); py=base-35+i*2
            c.set(px,py,colors[i%len(colors)])


def draw_swayambhunath_temple(c,x,base):
    """Swayambhunath: monkey-temple stupa crowning a steep wooded hill — long
    pilgrim stairs, white dome, gilded eyes and dense prayer flags."""
    green=rgb(64,110,62); stone=rgb(164,150,116); white=rgb(226,220,198); dark=rgb(106,92,70)
    # wooded hill and central stair line
    c.fill_poly([(x-16,base),(x-9,base-10),(x,base-13),(x+11,base-7),(x+16,base)],green)
    c.line(x-5,base,x,base-13,stone); c.line(x+5,base,x,base-13,stone)
    for i in range(5): c.line(x-4+i,base-2-i*2,x+4-i,base-2-i*2,stone)
    # compact stupa at summit
    c.fill_circle(x,base-17,6,white)
    c.fill_rect(x-5,base-17,x+5,base-13,white)
    c.fill_rect(x-3,base-23,x+3,base-17,GOLD)
    _eyes(c,x,base-20)
    for i in range(5):
        yy=base-24-i*2; half=max(1,3-i//2)
        c.line(x-half,yy,x+half,yy,GOLD)
    c.set(x,base-35,GOLD)
    # two dense flag streamers
    for side in (-1,1):
        for i in range(7): c.set(x+side*(2+i*2),base-33+i*2,rgb(210,60+i*20,50))


def draw_pashupatinath_temple(c,x,base):
    """Pashupatinath Temple: sacred Hindu pagoda — two large gilded tiered roofs,
    carved timber struts, red brick base and riverside ghats."""
    brick=rgb(154,62,40); wood=rgb(92,50,32); goldroof=rgb(190,132,42); dark=rgb(58,40,28)
    # stone ghat steps and river edge
    for i in range(3): c.fill_rect(x-15+i,base-i,x+15-i,base-i,rgb(126,112,88))
    c.fill_rect(x-16,base,x+16,base,rgb(54,104,132))
    # red brick hall and carved wooden colonnade
    c.fill_rect(x-11,base-11,x+11,base-3,brick)
    for wx in range(x-8,x+9,4): c.fill_rect(wx,base-9,wx+1,base-4,INK)
    # first sweeping golden pagoda roof
    c.fill_poly([(x-15,base-11),(x,base-18),(x+15,base-11)],goldroof)
    c.line(x-15,base-11,x,base-18,dark); c.line(x,base-18,x+15,base-11,dark)
    for sx in range(x-10,x+11,5): c.line(sx,base-11,sx+2,base-15,wood)
    # upper chamber and second roof
    c.fill_rect(x-6,base-23,x+6,base-18,brick)
    c.fill_poly([(x-9,base-23),(x,base-30),(x+9,base-23)],goldroof)
    c.line(x-9,base-23,x,base-30,dark); c.line(x,base-30,x+9,base-23,dark)
    c.line(x,base-30,x,base-34,GOLD); c.set(x,base-35,GOLD)


def draw_kathmandu_durbar_square_palace(c,x,base):
    """Kathmandu Durbar Square Palace: Hanuman Dhoka/Newar palace — red brick
    tiers, elaborate dark timber windows and layered pagoda roofs."""
    brick=rgb(148,58,38); wood=rgb(70,42,28); roof=rgb(58,60,54); gold=GOLD
    # broad three-storey palace mass
    c.fill_rect(x-15,base-10,x+15,base,brick)
    c.fill_rect(x-11,base-17,x+11,base-10,brick)
    c.fill_rect(x-7,base-24,x+7,base-17,brick)
    # dense carved timber windows, darker and more elaborate upward
    for wx in range(x-12,x+13,4): c.fill_rect(wx,base-8,wx+2,base-4,wood)
    for wx in range(x-8,x+9,4): c.fill_rect(wx,base-15,wx+2,base-11,wood)
    for wx in range(x-4,x+5,4): c.fill_rect(wx,base-22,wx+2,base-18,wood)
    # three layered pagoda rooflines with lifted corners
    for y,half in [(base-10,18),(base-17,14),(base-24,10)]:
        c.fill_poly([(x-half,y),(x,y-5),(x+half,y)],roof)
        c.line(x-half,y,x,y-5,wood); c.line(x,y-5,x+half,y,wood)
        c.set(x-half-1,y-1,roof); c.set(x+half+1,y-1,roof)
    c.line(x,base-29,x,base-33,gold)


def draw_dasharath_stadium(c,x,base):
    """Dasharath Stadium: Kathmandu bowl — simple concrete seating ring, green
    pitch, scoreboard and mountainous backdrop."""
    concrete=rgb(164,160,144); dark=rgb(88,88,80); green=rgb(62,130,72)
    c.fill_poly([(x-15,base-9),(x-8,base-17),(x-3,base-10),(x+6,base-16),(x+14,base-9)],rgb(68,102,66))
    c.fill_ellipse(x,base-5,15,6,concrete)
    c.fill_ellipse(x,base-5,13,4,dark)
    c.fill_ellipse(x,base-5,9,3,green)
    c.fill_rect(x-8,base-5,x+8,base-3,green)
    c.fill_rect(x-3,base-12,x+3,base-9,INK)
    for rx in range(-12,13,4): c.line(x+rx,base-9+abs(rx)//5,x+rx,base-5,concrete)


LANDMARKS=[
    ("boudhanath-stupa",draw_boudhanath_stupa,20),
    ("swayambhunath-temple",draw_swayambhunath_temple,56),
    ("pashupatinath-temple",draw_pashupatinath_temple,94),
    ("kathmandu-durbar-square-palace",draw_kathmandu_durbar_square_palace,128),
    ("dasharath-stadium",draw_dasharath_stadium,164),
]
