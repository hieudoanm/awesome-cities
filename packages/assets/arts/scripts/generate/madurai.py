"""Bespoke landmark portraits for Madurai."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "madurai"


def draw_meenakshi_temple(c,x,base):
    """Meenakshi Temple: Madurai's towering Dravidian gopurams — dense colorful
    sculpted tiers, with the great south tower beside smaller shrine towers."""
    colors=[rgb(210,72,48),rgb(52,138,112),rgb(226,176,52),rgb(72,104,170),rgb(190,92,130)]
    cream=rgb(230,198,132)
    # temple base arcade
    c.fill_rect(x-14,base-7,x+14,base,rgb(180,86,50))
    for wx in range(x-12,x+13,4): c.fill_rect(wx,base-5,wx+1,base-2,cream)
    # dominant tall gopuram slightly left
    gx=x-4
    widths=[18,15,12,9,7,5,4]
    for i,w in enumerate(widths):
        y0=base-8-i*4; y1=y0-3
        c.fill_rect(gx-w//2,y1,gx+w//2,y0,colors[i%len(colors)])
        for wx in range(gx-w//2+1,gx+w//2,3): c.set(wx,y1+1,INK)
        c.fill_rect(gx-w//2-1,y0,gx+w//2+1,y0,cream)
    c.fill_rect(gx-3,base-37,gx+3,base-34,GOLD)
    for fx in (-2,0,2): c.line(gx+fx,base-37,gx+fx,base-40,GOLD)
    # smaller secondary gopuram right
    sx=x+10
    for i,w in enumerate([10,8,6,4]):
        y0=base-8-i*4; y1=y0-3
        c.fill_rect(sx-w//2,y1,sx+w//2,y0,colors[(i+2)%len(colors)])
    c.line(sx,base-24,sx,base-28,GOLD)


def draw_thirumalai_nayakkar_palace(c,x,base):
    """Thirumalai Nayakkar Palace: grand Indo-Saracenic court — colossal round
    arches, deep colonnades, cream stucco facade and central domed pavilion."""
    cream=rgb(226,204,154); dark=rgb(94,70,48); white=rgb(238,228,198)
    # long colonnaded facade
    c.fill_rect(x-15,base-12,x+15,base,cream)
    # giant round arches in the open court
    for cx in (x-10,x,x+10):
        c.fill_circle(cx,base-8,4,INK); c.fill_rect(cx-4,base-8,cx+4,base,INK)
    # massive columns between arches
    for px in (x-14,x-5,x+5,x+14): c.fill_rect(px-1,base-12,px+1,base,white)
    # central upper pavilion and low dome
    c.fill_rect(x-5,base-18,x+5,base-12,cream)
    c.fill_circle(x,base-20,5,white)
    c.fill_rect(x-5,base-20,x+5,base-17,white)
    c.line(x,base-25,x,base-29,GOLD)


def draw_alagar_temple(c,x,base):
    """Alagar Temple: hill-foot Dravidian shrine — compact colored gopuram before
    the green slopes of Alagar Hills."""
    green=rgb(64,108,62); colors=[rgb(210,72,48),rgb(52,138,112),rgb(226,176,52),rgb(72,104,170)]
    cream=rgb(230,198,132)
    # hills behind
    c.fill_poly([(x-16,base),(x-9,base-15),(x-2,base-7),(x+6,base-14),(x+15,base)],green)
    # compact temple base
    c.fill_rect(x-10,base-7,x+10,base,rgb(180,86,50))
    for wx in range(x-8,x+9,4): c.fill_rect(wx,base-5,wx+1,base-2,cream)
    # small stepped gopuram
    for i,w in enumerate([16,13,10,7,5]):
        y0=base-8-i*4; y1=y0-3
        c.fill_rect(x-w//2,y1,x+w//2,y0,colors[i%4])
        for wx in range(x-w//2+1,x+w//2,3): c.set(wx,y1+1,INK)
    c.fill_rect(x-3,base-29,x+3,base-26,GOLD)
    c.line(x,base-29,x,base-33,GOLD)


def draw_madurai_cathedral(c,x,base):
    """Madurai Cathedral: white Gothic Catholic cathedral — central spire,
    pointed nave roof, lancet windows and flanking pinnacles."""
    white=rgb(238,238,226); roof=rgb(104,84,68); dark=rgb(70,64,56)
    c.fill_rect(x-11,base-11,x+11,base,white)
    c.fill_poly([(x-13,base-11),(x,base-18),(x+13,base-11)],roof)
    # central tower/spire
    c.fill_rect(x-4,base-25,x+4,base,white)
    c.fill_poly([(x-5,base-25),(x,base-35),(x+5,base-25)],white)
    c.line(x,base-35,x,base-39,dark)
    for tx in (x-9,x+9):
        c.fill_rect(tx-1,base-17,tx+1,base-11,white)
        c.fill_poly([(tx-2,base-17),(tx,base-23),(tx+2,base-17)],white)
    c.fill_circle(x,base-7,3,INK); c.fill_rect(x-3,base-7,x+3,base,INK)
    for wx in (x-8,x+7): c.fill_rect(wx,base-8,wx+1,base-3,INK)


def draw_gandhi_memorial_museum_madurai(c,x,base):
    """Gandhi Memorial Museum Madurai: Tamukkam palace museum — long colonnaded
    white facade, central pedimented tower and red tiled roof."""
    white=rgb(232,226,204); roof=rgb(154,72,44); dark=rgb(78,56,40)
    x0=x-15
    c.fill_rect(x0,base-12,x0+30,base,white)
    c.fill_poly([(x0-1,base-12),(x,base-18),(x0+31,base-12)],roof)
    # columned veranda
    for wx in range(x0+2,x0+29,4): c.line(wx,base-11,wx,base-1,dark)
    # central museum portico/tower
    c.fill_rect(x-4,base-17,x+4,base,white)
    c.fill_poly([(x-5,base-17),(x,base-23),(x+5,base-17)],roof)
    c.fill_rect(x-2,base-8,x+2,base,INK)
    c.fill_circle(x,base-14,2,dark)


LANDMARKS=[
    ("meenakshi-temple",draw_meenakshi_temple,18),
    ("thirumalai-nayakkar-palace",draw_thirumalai_nayakkar_palace,54),
    ("alagar-temple",draw_alagar_temple,92),
    ("madurai-cathedral",draw_madurai_cathedral,128),
    ("gandhi-memorial-museum-madurai",draw_gandhi_memorial_museum_madurai,162),
]
