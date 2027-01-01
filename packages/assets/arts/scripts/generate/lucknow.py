"""Bespoke landmark portraits for Lucknow."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "lucknow"


def draw_bara_imambara(c,x,base):
    """Bara Imambara: vast Nawabi ceremonial hall — extremely long arched facade,
    high central gateway and rhythmic rows of vaulted openings."""
    stone=rgb(210,166,100); dark=rgb(94,64,38); light=rgb(232,194,126)
    # very long horizontal hall
    c.fill_rect(x-15,base-13,x+15,base,stone)
    # repeated large arched bays
    for cx in (x-12,x-7,x+7,x+12):
        c.fill_circle(cx,base-8,2,INK); c.fill_rect(cx-2,base-8,cx+2,base,INK)
    # upper row of smaller vaulted niches
    for wx in range(x-13,x+14,3): c.set(wx,base-11,INK)
    # imposing central arched gateway rising above facade
    c.fill_rect(x-5,base-20,x+5,base,light)
    c.fill_circle(x,base-10,4,INK); c.fill_rect(x-4,base-10,x+4,base,INK)
    # stepped Nawabi parapet ornaments
    for cx in range(x-12,x+13,6):
        c.fill_circle(cx,base-15,2,stone); c.line(cx,base-17,cx,base-19,GOLD)


def draw_rumi_darwaza_gate(c,x,base):
    """Rumi Darwaza: soaring Awadhi gate — single great pointed arch beneath an
    elaborate tapering crown of arches, turrets and umbrella finials."""
    stone=rgb(212,160,92); dark=rgb(96,62,36); light=rgb(238,196,120)
    # broad gate legs and high pointed opening
    c.fill_rect(x-8,base-20,x+8,base,stone)
    c.fill_circle(x,base-10,5,INK); c.fill_rect(x-5,base-10,x+5,base,INK)
    # tapering ornate upper crown in three tiers
    c.fill_rect(x-6,base-26,x+6,base-20,stone)
    c.fill_rect(x-4,base-31,x+4,base-26,light)
    c.fill_rect(x-2,base-35,x+2,base-31,stone)
    for yy in (base-24,base-29,base-33):
        half=max(2,(yy-(base-35))//2)
        for wx in range(x-half+1,x+half,3): c.set(wx,yy,INK)
    # small flanking turrets and central umbrella
    for tx in (x-8,x+8):
        c.fill_rect(tx-1,base-26,tx+1,base-20,stone)
        c.fill_circle(tx,base-27,2,light); c.line(tx,base-29,tx,base-31,GOLD)
    c.line(x,base-35,x,base-39,GOLD)


def draw_chota_imambara(c,x,base):
    """Chota Imambara: white-and-gold Nawabi tomb — large ribbed central dome,
    smaller domes, slender corner minarets and arched facade."""
    white=rgb(236,230,208); gold=rgb(212,154,48); dark=rgb(92,70,48)
    c.fill_rect(x-13,base-13,x+13,base,white)
    # central arched entry and flanking arches
    for cx,r in [(x,4),(x-8,2),(x+8,2)]:
        c.fill_circle(cx,base-8,r,INK); c.fill_rect(cx-r,base-8,cx+r,base,INK)
    # dominant gilded ribbed dome
    c.fill_circle(x,base-17,7,gold)
    c.fill_rect(x-7,base-17,x+7,base-13,gold)
    for dx in (-4,-2,0,2,4): c.line(x+dx,base-23,x+dx,base-14,dark)
    c.line(x,base-24,x,base-29,GOLD)
    # two smaller white domes and corner minarets
    for cx in (x-9,x+9):
        c.fill_circle(cx,base-15,3,white); c.line(cx,base-18,cx,base-21,GOLD)
    for mx in (x-14,x+14):
        c.fill_rect(mx-1,base-25,mx+1,base,white)
        c.fill_circle(mx,base-26,2,gold); c.line(mx,base-28,mx,base-31,GOLD)


def draw_ambedkar_memorial(c,x,base):
    """Ambedkar Memorial: monumental sandstone park — great central domed stupa
    hall framed by a ceremonial row of stone elephants."""
    stone=rgb(198,122,72); dark=rgb(96,58,38); light=rgb(226,160,98)
    # broad stepped plinth
    for i in range(3): c.fill_rect(x-15+i,base-i,x+15-i,base-i,dark)
    # central monumental domed hall
    c.fill_rect(x-7,base-15,x+7,base-3,stone)
    c.fill_circle(x,base-18,8,stone)
    c.fill_rect(x-8,base-18,x+8,base-14,stone)
    c.line(x,base-26,x,base-30,GOLD)
    c.fill_circle(x,base-9,3,INK); c.fill_rect(x-3,base-9,x+3,base-3,INK)
    # signature elephant statues flanking the approach
    for side in (-1,1):
        for j in range(2):
            ex=x+side*(10+j*4)
            c.fill_ellipse(ex,base-3,2,2,dark)
            c.fill_circle(ex+side*2,base-4,1,dark)
            c.line(ex+side*2,base-3,ex+side*3,base-1,dark)


def draw_hazratganj_clock_tower(c,x,base):
    """Hazratganj Clock Tower: slender colonial civic tower — brick shaft, pale
    four-sided clock stage, small belfry and pyramidal cap."""
    brick=rgb(164,78,46); cream=rgb(226,204,156); dark=rgb(78,52,38); roof=rgb(96,62,46)
    c.fill_rect(x-5,base-3,x+5,base,brick)
    c.fill_rect(x-3,base-20,x+3,base-3,brick)
    for yy in range(base-17,base-4,4): c.line(x-3,yy,x+3,yy,dark)
    # clock stage and face
    c.fill_rect(x-4,base-27,x+4,base-20,cream)
    c.fill_circle(x,base-23,3,rgb(240,238,218))
    c.line(x,base-23,x,base-25,INK); c.line(x,base-23,x+2,base-23,INK)
    # belfry and cap
    c.fill_rect(x-3,base-31,x+3,base-27,brick)
    c.fill_poly([(x-5,base-31),(x,base-37),(x+5,base-31)],roof)
    c.line(x,base-37,x,base-40,GOLD)


LANDMARKS=[
    ("bara-imambara",draw_bara_imambara,18),
    ("rumi-darwaza-gate",draw_rumi_darwaza_gate,54),
    ("chota-imambara",draw_chota_imambara,92),
    ("ambedkar-memorial",draw_ambedkar_memorial,128),
    ("hazratganj-clock-tower",draw_hazratganj_clock_tower,162),
]
