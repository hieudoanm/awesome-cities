"""Bespoke landmark portraits for Islamabad."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "islamabad"


def draw_faisal_mosque(c,x,base):
    """Faisal Mosque: radical angular desert-tent mosque — sharp white triangular
    prayer hall planes and four exceptionally slender pencil minarets."""
    white=rgb(226,224,210); shade=rgb(150,152,142)
    # central tent-like faceted hall, no dome
    c.fill_poly([(x-14,base),(x-8,base-19),(x,base-24),(x+8,base-19),(x+14,base)],white)
    c.line(x-8,base-19,x,base-24,shade)
    c.line(x,base-24,x+8,base-19,shade)
    c.line(x,base-24,x,base,shade)
    # dark recessed entry under the central prow
    c.fill_poly([(x-4,base),(x,base-10),(x+4,base)],INK)
    # four needle minarets at the corners
    for mx,h in [(x-16,35),(x-11,31),(x+11,31),(x+16,35)]:
        c.fill_rect(mx-1,base-h,mx+1,base,white)
        c.line(mx-1,base-h,mx-1,base,shade)
        c.line(mx+1,base-h,mx+1,base,shade)
        c.line(mx,base-h-2,mx,base-h+2,white)
        c.set(mx,base-h-3,GOLD)


def draw_pakistan_monument(c,x,base):
    """Pakistan Monument: giant granite flower — four tall convex petals leaning
    inward around three smaller inner petals, on a star-shaped hill plinth."""
    granite=rgb(164,130,106); dark=rgb(96,72,58); light=rgb(210,178,148)
    # hill/plinth
    c.fill_poly([(x-16,base),(x-8,base-5),(x+8,base-5),(x+16,base)],rgb(82,112,70))
    c.fill_rect(x-10,base-5,x+10,base,granite)
    # four outer petals: tapered curved-looking triangular shells
    petals=[(-10,25,5),(-4,32,5),(4,32,5),(10,25,5)]
    for dx,h,w in petals:
        cx=x+dx; top=base-h
        c.fill_poly([(cx-w//2,base-5),(cx-1,top),(cx+w//2,base-5)],granite)
        c.line(cx,top,cx,base-5,light)
        c.line(cx-w//2,base-5,cx-1,top,dark)
    # three smaller inner petals
    for dx,h in [(-3,18),(0,21),(3,18)]:
        cx=x+dx; c.fill_poly([(cx-2,base-5),(cx,base-h),(cx+2,base-5)],light)
    c.set(x,base-34,GOLD)


def draw_margalla_hills_pavilion(c,x,base):
    """Margalla Hills Pavilion: small open hilltop viewing pavilion amid green
    ridges, pitched roof on slim posts above stone terraces."""
    green=rgb(66,108,64); stone=rgb(150,136,104); wood=rgb(102,62,38); roof=rgb(76,64,48)
    # layered margalla ridges
    c.fill_poly([(x-17,base),(x-10,base-10),(x-3,base-5),(x+5,base-13),(x+16,base)],green)
    for i in range(3): c.fill_rect(x-10+i,base-i,x+10-i,base-i,stone)
    # open pavilion posts
    for px in (x-6,x-2,x+2,x+6): c.line(px,base-3,px,base-12,wood)
    c.fill_rect(x-8,base-12,x+8,base-11,wood)
    # broad simple pitched roof
    c.fill_poly([(x-10,base-12),(x,base-19),(x+10,base-12)],roof)
    c.line(x-10,base-12,x,base-19,INK); c.line(x,base-19,x+10,base-12,INK)


def draw_jinnah_stadium(c,x,base):
    """Jinnah Stadium: broad cricket/football bowl with pale roof rim, dark open
    interior and green pitch."""
    concrete=rgb(168,166,150); dark=rgb(86,88,82); green=rgb(62,130,72)
    c.fill_ellipse(x,base-6,17,7,concrete)
    c.fill_ellipse(x,base-6,14,5,dark)
    c.fill_ellipse(x,base-6,10,3,green)
    c.fill_rect(x-9,base-6,x+9,base-3,green)
    c.line(x-15,base-12,x+15,base-12,concrete)
    for rx in range(-14,15,4): c.line(x+rx,base-11,x+rx+1,base-7,dark)


def draw_lok_virsa_museum(c,x,base):
    """Lok Virsa Museum: low brick folk-heritage museum with deep central entry,
    geometric screen blocks and colorful craft-like facade medallions."""
    brick=rgb(164,82,52); cream=rgb(216,190,140); dark=rgb(94,52,36)
    x0=x-15
    c.fill_rect(x0,base-13,x0+30,base,brick)
    c.fill_rect(x0-1,base-15,x0+31,base-13,cream)
    # central recessed entry porch
    c.fill_rect(x-4,base-11,x+4,base,dark)
    c.fill_rect(x-2,base-7,x+2,base,INK)
    c.fill_circle(x,base-7,2,INK)
    # patterned textile-like square medallions
    colors=[rgb(210,60,42),rgb(52,132,120),rgb(224,174,52),rgb(72,104,168)]
    for i,wx in enumerate(range(x0+2,x0+29,5)):
        c.fill_rect(wx,base-10,wx+2,base-8,colors[i%4])
        c.set(wx+1,base-9,INK)
    for wx in range(x0+2,x0+29,5): c.fill_rect(wx,base-5,wx+1,base-2,INK)


LANDMARKS=[
    ("faisal-mosque",draw_faisal_mosque,20),
    ("pakistan-monument",draw_pakistan_monument,56),
    ("margalla-hills-pavilion",draw_margalla_hills_pavilion,92),
    ("jinnah-stadium",draw_jinnah_stadium,127),
    ("lok-virsa-museum",draw_lok_virsa_museum,163),
]
