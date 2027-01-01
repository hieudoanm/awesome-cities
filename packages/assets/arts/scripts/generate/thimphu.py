"""Bespoke landmark portraits for Thimphu."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "thimphu"


def draw_tashichho_dzong(c,x,base):
    """Tashichho Dzong: massive Bhutanese fortress-monastery — inward-sloping
    white walls, red-brown timber roof bands, small windows and tall central utse."""
    white=rgb(224,216,192); red=rgb(150,54,40); wood=rgb(92,52,34); gold=rgb(216,154,48)
    # tapered monastic walls
    c.fill_poly([(x-17,base),(x-14,base-18),(x+14,base-18),(x+17,base)],white)
    c.line(x-14,base-18,x+14,base-18,red)
    c.line(x-15,base-8,x+15,base-8,red)
    for wx in range(x-11,x+12,5):
        c.fill_rect(wx,base-13,wx+1,base-10,INK)
    # central tower utse rising above the rectangle
    c.fill_poly([(x-6,base-18),(x-4,base-29),(x+4,base-29),(x+6,base-18)],white)
    for wy in (base-25,base-21):
        for wx in range(x-3,x+4,3): c.fill_rect(wx,wy,wx+1,wy+1,INK)
    # layered painted timber roofs
    c.fill_poly([(x-8,base-29),(x,base-34),(x+8,base-29)],wood)
    c.line(x-8,base-29,x,base-34,red)
    c.line(x,base-34,x+8,base-29,red)
    c.line(x,base-34,x,base-37,GOLD)
    c.set(x,base-38,GOLD)


def draw_buddha_dordenma_statue(c,x,base):
    """Buddha Dordenma: colossal seated golden Buddha above a broad meditation
    hall, serene rounded silhouette with halo and folded legs on a hillside."""
    gold=rgb(210,148,42); bright=rgb(244,190,68); bronze=rgb(132,88,34); green=rgb(70,112,64)
    # hillside and white pedestal hall
    c.fill_poly([(x-16,base),(x-9,base-5),(x+10,base-4),(x+16,base)],green)
    c.fill_rect(x-10,base-5,x+10,base-1,rgb(204,198,174))
    for wx in range(x-8,x+9,4): c.fill_rect(wx,base-4,wx+1,base-2,INK)
    # folded legs as broad golden oval masses
    c.fill_ellipse(x,base-8,9,4,gold)
    c.fill_ellipse(x-4,base-9,4,3,bright)
    c.fill_ellipse(x+4,base-9,4,3,bright)
    # upright torso, shoulders and arms in meditation pose
    c.fill_ellipse(x,base-15,6,8,gold)
    c.fill_circle(x,base-23,4,gold)
    c.line(x-5,base-15,x-2,base-10,bronze)
    c.line(x+5,base-15,x+2,base-10,bronze)
    # ears, ushnisha and halo hint
    c.set(x-4,base-23,bronze); c.set(x+4,base-23,bronze)
    c.fill_circle(x,base-27,2,bright)
    c.set(x,base-29,GOLD)


def draw_memorial_chorten_thimphu(c,x,base):
    """Memorial Chorten Thimphu: whitewashed Tibetan stupa — stepped square base,
    round dome, golden harmika and tapering thirteen-ring spire."""
    white=rgb(226,220,198); red=rgb(158,56,38); dark=rgb(104,92,70)
    # stepped polygonal base
    c.fill_rect(x-10,base-3,x+10,base,white)
    c.fill_rect(x-8,base-8,x+8,base-3,white)
    c.line(x-10,base-3,x+10,base-3,red)
    # rounded dome/bumpa
    c.fill_circle(x,base-12,7,white)
    c.fill_rect(x-6,base-12,x+6,base-8,white)
    c.line(x-5,base-15,x+5,base-15,dark)
    # square harmika with painted eyes hinted as black marks
    c.fill_rect(x-3,base-21,x+3,base-16,red)
    c.set(x-1,base-19,INK); c.set(x+1,base-19,INK)
    # narrowing golden rings and finial
    for i in range(7):
        yy=base-22-i*2; half=max(1,3-i//2)
        c.line(x-half,yy,x+half,yy,GOLD)
    c.set(x,base-36,GOLD)


def draw_changlimithang_stadium(c,x,base):
    """Changlimithang Stadium: open national stadium bowl backed by hills, simple
    concrete tiers and bright green pitch."""
    concrete=rgb(158,154,136); dark=rgb(88,88,78); green=rgb(62,132,70)
    # mountain backdrop
    c.fill_poly([(x-17,base-8),(x-8,base-18),(x-2,base-10),(x+6,base-17),(x+16,base-8)],rgb(68,104,66))
    c.fill_ellipse(x,base-5,16,6,concrete)
    c.fill_ellipse(x,base-5,13,4,dark)
    c.fill_ellipse(x,base-5,9,3,green)
    c.fill_rect(x-8,base-5,x+8,base-3,green)
    for rx in range(-12,13,4): c.line(x+rx,base-9+abs(rx)//5,x+rx,base-5,concrete)


def draw_thimphu_clocktower(c,x,base):
    """Thimphu Clocktower: compact Bhutanese clock tower — tapered timber-framed
    shaft, round clock face and richly painted layered roof."""
    white=rgb(216,204,170); red=rgb(154,54,38); wood=rgb(88,50,32); dark=rgb(52,40,30)
    # tapered shaft
    c.fill_poly([(x-5,base),(x-3,base-25),(x+3,base-25),(x+5,base)],white)
    c.line(x-3,base-25,x-5,base,wood)
    c.line(x+3,base-25,x+5,base,wood)
    # painted horizontal bands and clock face
    c.line(x-4,base-8,x+4,base-8,red)
    c.line(x-3,base-15,x+3,base-15,red)
    c.fill_circle(x,base-20,3,INK)
    c.fill_circle(x,base-20,2,white)
    c.set(x,base-20,INK)
    # layered Bhutanese roof with upturned timber eaves
    c.fill_rect(x-5,base-27,x+5,base-25,red)
    c.fill_poly([(x-7,base-27),(x,base-33),(x+7,base-27)],wood)
    c.line(x-7,base-27,x,base-33,dark)
    c.line(x,base-33,x+7,base-27,dark)
    c.line(x,base-33,x,base-36,GOLD)


LANDMARKS=[
    ("tashichho-dzong",draw_tashichho_dzong,20),
    ("buddha-dordenma-statue",draw_buddha_dordenma_statue,56),
    ("memorial-chorten-thimphu",draw_memorial_chorten_thimphu,94),
    ("changlimithang-stadium",draw_changlimithang_stadium,130),
    ("thimphu-clocktower",draw_thimphu_clocktower,162),
]
