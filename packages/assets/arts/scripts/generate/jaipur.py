"""Bespoke landmark portraits for Jaipur."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "jaipur"


def draw_hawa_mahal(c,x,base):
    """Hawa Mahal: Palace of Winds — pink five-storey screened facade with a
    curved crown and dense honeycomb of tiny arched jharokha windows."""
    pink=rgb(210,104,82); dark=rgb(112,52,42); cream=rgb(238,176,124)
    # five tapering storeys with curved/pyramidal silhouette
    tiers=[(15,9),(13,8),(11,8),(9,7),(6,7)]
    ybase=base
    for i,(half,h) in enumerate(tiers):
        y0=ybase-h
        c.fill_rect(x-half,y0,x+half,ybase,pink)
        # dense tiny arched windows, increasing upward
        step=max(3,5-i//2)
        for wx in range(x-half+2,x+half-1,step):
            c.fill_rect(wx,y0+2,wx+1,ybase-2,INK)
            c.set(wx,y0+1,INK)
        # white/cream trim line at each floor
        c.line(x-half,y0,x+half,y0,cream)
        ybase=y0
    # signature five small domed chhatris along crown
    for dx in (-8,-4,0,4,8):
        cx=x+dx; c.fill_circle(cx,ybase-1,2,pink); c.line(cx,ybase-3,cx,ybase-5,GOLD)
    # central curved crown peak
    c.fill_circle(x,ybase-3,4,pink)
    c.line(x,ybase-7,x,ybase-10,GOLD)


def draw_amber_fort(c,x,base):
    """Amber Fort: vast Rajput hill fort — ochre ramparts snaking over the hill,
    bastions, elephant gate and palace terraces above Maota water."""
    stone=rgb(198,142,78); dark=rgb(94,62,38); water=rgb(44,116,150); palace=rgb(224,176,104)
    # Maota lake strip
    c.fill_rect(x-17,base-1,x+17,base,water)
    # rugged hill and zigzagging walls
    c.fill_poly([(x-17,base-1),(x-12,base-12),(x-5,base-8),(x+2,base-17),(x+14,base-4),(x+17,base-1)],dark)
    pts=[(x-15,base-6),(x-9,base-13),(x-2,base-9),(x+5,base-15),(x+13,base-6)]
    for a,b in zip(pts,pts[1:]): c.line(a[0],a[1],b[0],b[1],stone)
    for px,py in pts:
        c.fill_rect(px-1,py-3,px+1,py,stone)
    # palace mass on terraces
    c.fill_rect(x-8,base-19,x+8,base-10,palace)
    for wx in range(x-6,x+7,4): c.fill_rect(wx,base-16,wx+1,base-12,INK)
    # central gate and small chhatris
    c.fill_circle(x,base-12,3,INK); c.fill_rect(x-3,base-12,x+3,base-10,INK)
    for cx in (x-6,x,x+6): c.fill_circle(cx,base-21,2,palace)


def draw_city_palace_jaipur(c,x,base):
    """City Palace Jaipur: rose-pink royal palace — symmetrical arched facade,
    deep central gate, small domed chhatris and Rajput-Mughal roofline."""
    pink=rgb(204,94,74); cream=rgb(234,184,124); dark=rgb(106,50,40)
    c.fill_rect(x-14,base-13,x+14,base,pink)
    # projecting central gateway
    c.fill_rect(x-5,base-17,x+5,base,cream)
    c.fill_circle(x,base-9,4,INK); c.fill_rect(x-4,base-9,x+4,base,INK)
    # flanking arched windows in two storeys
    for cx in (x-10,x+10):
        c.fill_circle(cx,base-8,2,INK); c.fill_rect(cx-2,base-8,cx+2,base,INK)
        c.fill_rect(cx-1,base-13,cx+1,base-10,INK)
    # ornate parapet and multiple chhatris
    c.fill_rect(x-15,base-15,x+15,base-13,dark)
    for cx,h in [(x-10,3),(x-5,4),(x,5),(x+5,4),(x+10,3)]:
        c.fill_circle(cx,base-16-h//2,h,cream)
        c.line(cx,base-16-h,cx,base-19-h,GOLD)


def draw_jantar_mantar_jaipur(c,x,base):
    """Jantar Mantar Jaipur: monumental masonry astronomy park — the giant
    triangular Samrat Yantra sundial, curved rama instruments and small stairs."""
    stone=rgb(216,142,82); dark=rgb(108,68,42); cream=rgb(238,190,124)
    # giant Samrat Yantra triangular gnomon dominating the composition
    c.fill_poly([(x-13,base),(x-1,base-30),(x+7,base)],stone)
    c.line(x-13,base,x-1,base-30,dark); c.line(x-1,base-30,x+7,base,dark)
    # central stair up the hypotenuse
    for i in range(8):
        c.line(x-10+i*2,base-2-i*3,x-7+i*2,base-2-i*3,cream)
    # curved quadrant walls left and right
    c.line(x-15,base,x-15,base-10,stone); c.line(x-15,base-10,x-8,base-14,stone); c.line(x-8,base-14,x-5,base,stone)
    c.line(x+9,base,x+9,base-11,stone); c.line(x+9,base-11,x+15,base-14,stone); c.line(x+15,base-14,x+15,base,stone)
    # small cylindrical rama yantra towers
    for cx in (x-11,x+13):
        c.fill_rect(cx-2,base-8,cx+2,base,cream)
        c.fill_circle(cx,base-9,2,cream)


def draw_nahargarh_fort(c,x,base):
    """Nahargarh Fort: long ridge-top defensive palace above Jaipur — crenellated
    walls, bastions and a compact palace block crowning the Aravalli ridge."""
    hill=rgb(82,104,62); wall=rgb(190,132,76); palace=rgb(220,168,98); dark=rgb(90,58,38)
    # aravalli ridge
    c.fill_poly([(x-17,base),(x-10,base-9),(x-3,base-6),(x+6,base-12),(x+17,base)],hill)
    # fort wall following ridge crest
    pts=[(x-14,base-4),(x-8,base-10),(x,base-7),(x+8,base-12),(x+14,base-6)]
    for a,b in zip(pts,pts[1:]): c.line(a[0],a[1],b[0],b[1],wall)
    for px,py in pts:
        c.fill_rect(px-1,py-3,px+1,py,wall)
    # compact palace at summit with repetitive arched windows
    c.fill_rect(x-6,base-22,x+7,base-12,palace)
    for wx in range(x-4,x+6,3): c.fill_rect(wx,base-18,wx+1,base-14,INK)
    c.fill_rect(x-7,base-24,x+8,base-22,dark)
    for cx in (x-4,x+1,x+6): c.fill_circle(cx,base-25,2,palace)


LANDMARKS=[
    ("hawa-mahal",draw_hawa_mahal,18),
    ("amber-fort",draw_amber_fort,54),
    ("city-palace-jaipur",draw_city_palace_jaipur,92),
    ("jantar-mantar-jaipur",draw_jantar_mantar_jaipur,128),
    ("nahargarh-fort",draw_nahargarh_fort,162),
]
