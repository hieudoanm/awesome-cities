"""Bespoke landmark portraits for Khulna."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "khulna"


def draw_sixty_dome_mosque(c,x,base):
    """Sixty Dome Mosque: vast Sultanate brick prayer hall at Bagerhat — a long
    low fortress-like rectangle crowned by rows of many small domes."""
    brick=rgb(156,78,48); dark=rgb(84,46,34); stone=rgb(188,132,88)
    # massive low rectangular mass
    c.fill_rect(x-16,base-13,x+16,base,brick)
    c.fill_rect(x-16,base-2,x+16,base,dark)
    # curved Bengali cornice suggestion
    c.line(x-16,base-13,x+16,base-13,dark)
    for wx in range(x-15,x+16,4): c.set(wx,base-14,stone)
    # seven visible small domes along the roofline, implying the many-domed roof
    for i in range(7):
        cx=x-12+i*4
        c.fill_circle(cx,base-16,3,brick)
        c.fill_rect(cx-3,base-16,cx+3,base-13,brick)
        c.line(cx,base-19,cx,base-21,stone)
    # rounded corner bastions
    for tx in (x-17,x+17):
        c.fill_rect(tx-1,base-15,tx+1,base,brick)
        c.fill_circle(tx,base-16,2,brick)
    # row of arched entrances, larger central arch
    for cx,r in [(x,4),(x-8,2),(x+8,2),(x-13,2),(x+13,2)]:
        c.fill_circle(cx,base-7,r,INK)
        c.fill_rect(cx-r,base-7,cx+r,base,INK)


def draw_khan_jahan_ali_shrine(c,x,base):
    """Khan Jahan Ali Shrine: square fifteenth-century brick mausoleum with one
    great hemispherical dome, four solid circular corner towers and lake steps."""
    brick=rgb(170,88,54); dark=rgb(92,52,36); stone=rgb(142,126,98); water=rgb(44,116,150)
    # Thakur Dighi water and broad steps
    c.fill_rect(x-16,base-1,x+16,base,water)
    for i in range(3): c.fill_rect(x-14+i,base-4-i,x+14-i,base-3-i,stone)
    # square tomb mass
    c.fill_rect(x-11,base-18,x+11,base-4,brick)
    # four heavy engaged circular corner towers
    for tx in (x-12,x+12):
        c.fill_rect(tx-2,base-18,tx+2,base-4,brick)
        for yy in range(base-16,base-5,3): c.line(tx-2,yy,tx+2,yy,dark)
    # central framed archway
    c.fill_circle(x,base-10,4,INK); c.fill_rect(x-4,base-10,x+4,base-4,INK)
    # single great dome and finial
    c.fill_circle(x,base-20,9,brick)
    c.fill_rect(x-9,base-20,x+9,base-17,brick)
    c.line(x,base-29,x,base-33,GOLD)
    c.set(x,base-34,GOLD)


def draw_khulna_circuit_house_museum(c,x,base):
    """Khulna Circuit House Museum: colonial circuit-house form — symmetrical
    cream facade, arched veranda bays and low red hip roof."""
    cream=rgb(220,200,154); brick=rgb(150,72,46); dark=rgb(78,56,40)
    x0=x-15
    c.fill_rect(x0,base-13,x0+30,base,cream)
    c.fill_poly([(x0-2,base-13),(x,base-19),(x0+32,base-13)],brick)
    c.line(x0-2,base-13,x,base-19,dark); c.line(x,base-19,x0+32,base-13,dark)
    # arched veranda colonnade
    for wx in range(x0+2,x0+28,5):
        c.fill_circle(wx+1,base-7,2,INK)
        c.fill_rect(wx,base-7,wx+2,base,INK)
    # central slightly projected entrance bay
    c.fill_rect(x-4,base-12,x+4,base,cream)
    c.fill_circle(x,base-8,3,INK); c.fill_rect(x-3,base-8,x+3,base,INK)


def draw_khulna_stadium(c,x,base):
    """Khulna Stadium: open concrete cricket oval with grass field, dark seating
    ring and compact scoreboard."""
    concrete=rgb(168,164,146); dark=rgb(80,84,80); green=rgb(58,132,72)
    c.fill_ellipse(x,base-5,16,6,concrete)
    c.fill_ellipse(x,base-5,13,4,dark)
    c.fill_ellipse(x,base-5,9,3,green)
    c.fill_rect(x-8,base-5,x+8,base-3,green)
    c.fill_rect(x-4,base-12,x+4,base-9,INK)
    c.line(x-14,base-9,x+14,base-9,concrete)


def draw_khulna_clock_tower(c,x,base):
    """Khulna Clock Tower: slender civic clock tower — brick shaft, white clock
    face, small belfry and pyramidal cap."""
    brick=rgb(160,76,46); cream=rgb(224,204,160); dark=rgb(78,52,38); roof=rgb(96,62,46)
    # stepped base and tapering shaft
    c.fill_rect(x-6,base-3,x+6,base,brick)
    c.fill_rect(x-4,base-20,x+4,base-3,brick)
    c.line(x-4,base-20,x-2,base-3,dark); c.line(x+4,base-20,x+2,base-3,dark)
    for yy in range(base-17,base-4,4): c.line(x-4,yy,x+4,yy,dark)
    # clock stage and pale face
    c.fill_rect(x-5,base-27,x+5,base-20,cream)
    c.fill_circle(x,base-23,3,rgb(238,238,220))
    c.set(x,base-23,INK); c.line(x,base-23,x,base-25,INK); c.line(x,base-23,x+2,base-23,INK)
    # belfry/cap
    c.fill_rect(x-3,base-31,x+3,base-27,brick)
    c.fill_poly([(x-5,base-31),(x,base-37),(x+5,base-31)],roof)
    c.line(x,base-37,x,base-40,GOLD)


LANDMARKS=[
    ("sixty-dome-mosque",draw_sixty_dome_mosque,20),
    ("khan-jahan-ali-shrine",draw_khan_jahan_ali_shrine,56),
    ("khulna-circuit-house-museum",draw_khulna_circuit_house_museum,94),
    ("khulna-stadium",draw_khulna_stadium,130),
    ("khulna-clock-tower",draw_khulna_clock_tower,162),
]
