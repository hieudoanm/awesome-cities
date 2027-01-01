"""Bespoke landmark portraits for Male."""

from generate_capitals import GOLD, INK, rgb

CITY_ID = "male"


def draw_hukuru_miskiy_mosque(c,x,base):
    """Hukuru Miskiy: seventeenth-century coral-stone Friday mosque — low white
    carved coral walls, layered hip roofs and delicate lace-like bargeboards."""
    coral=rgb(226,218,190); shadow=rgb(150,138,108); roof=rgb(104,84,58); trim=rgb(230,226,210)
    # long low coral-stone prayer hall
    c.fill_rect(x-15,base-10,x+15,base,coral)
    for wx in range(x-12,x+13,5): c.fill_rect(wx,base-7,wx+2,base-3,shadow)
    # carved white frieze as dense coral lacework
    for wx in range(x-14,x+15,3): c.set(wx,base-9,trim)
    # three shallow tiered coral/timber hip roofs
    for y,half in [(base-10,17),(base-14,13),(base-18,8)]:
        c.fill_poly([(x-half,y),(x,y-5),(x+half,y)],roof)
        c.line(x-half,y,x,y-5,INK); c.line(x,y-5,x+half,y,INK)
    # tiny ornamental finials along the ridges
    for fx in (-12,-6,0,6,12): c.set(x+fx,base-14,GOLD)
    c.line(x,base-23,x,base-26,GOLD)


def draw_grand_friday_mosque(c,x,base):
    """Grand Friday Mosque: monumental modern white mosque dominated by a huge
    gilded hemisphere and a plain marble-faced prayer hall."""
    white=rgb(232,230,216); shade=rgb(154,154,140); gold=rgb(214,158,46)
    # broad marble prayer hall and deep central portal
    c.fill_rect(x-15,base-14,x+15,base,white)
    for wx in (x-11,x-6,x+5,x+10): c.fill_rect(wx,base-9,wx+2,base-3,shade)
    c.fill_rect(x-4,base-11,x+4,base,INK)
    c.fill_circle(x,base-11,4,INK)
    # very large smooth golden dome, flattened into the facade
    c.fill_circle(x,base-17,9,gold)
    c.fill_rect(x-9,base-17,x+9,base-14,gold)
    c.line(x-8,base-21,x+8,base-21,rgb(238,192,76))
    c.line(x,base-27,x,base-31,GOLD)
    c.set(x,base-32,GOLD)
    # compact side wings
    c.fill_rect(x-17,base-9,x-15,base,white); c.fill_rect(x+15,base-9,x+17,base,white)


def draw_tsunami_monument(c,x,base):
    """Tsunami Monument: remembrance sculpture — a rising cluster of slender
    vertical steel rods around a dark memorial core beside the sea."""
    steel=rgb(176,190,198); dark=rgb(66,78,88); sea=rgb(42,116,150)
    # waterline and stone base
    c.fill_rect(x-16,base-1,x+16,base,sea)
    c.fill_rect(x-9,base-4,x+9,base-1,rgb(138,138,128))
    c.fill_rect(x-4,base-8,x+4,base-4,dark)
    # many uneven vertical rods evoke the wave/victims
    heights=[17,23,29,25,34,27,31,21,26,18]
    for i,h in enumerate(heights):
        px=x-9+i*2
        c.line(px,base-4,px,base-h,steel if i%2 else dark)
        c.set(px,base-h-1,steel)
    # curved connecting wave line near the top
    for i in range(8): c.set(x-7+i*2,base-20-(3-abs(i-4)),steel)


def draw_male_islamic_centre(c,x,base):
    """Male Islamic Centre: white modern religious complex — arcaded facade,
    broad gold dome and a separate tall slender minaret."""
    white=rgb(238,236,222); shade=rgb(158,156,140); gold=rgb(210,152,44)
    # minaret on the left, distinct from the mosque mass
    mx=x-13
    c.fill_rect(mx-2,base-30,mx+2,base,white)
    c.line(mx-2,base-30,mx-2,base,shade)
    c.fill_rect(mx-3,base-20,mx+3,base-18,white)
    c.fill_circle(mx,base-31,3,gold); c.line(mx,base-34,mx,base-37,GOLD)
    # main hall and arcade
    c.fill_rect(x-7,base-13,x+15,base,white)
    for wx in range(x-4,x+13,5):
        c.fill_rect(wx,base-8,wx+2,base-3,shade)
        c.fill_circle(wx+1,base-8,2,shade)
    # broad gold dome set back on the roof
    c.fill_circle(x+5,base-15,8,gold)
    c.fill_rect(x-3,base-15,x+13,base-13,gold)
    c.line(x+5,base-23,x+5,base-27,GOLD)


def draw_male_national_stadium(c,x,base):
    """Male National Stadium: compact island stadium — low oval concrete stands,
    bright green pitch and a small scoreboard."""
    concrete=rgb(166,164,148); dark=rgb(82,86,82); green=rgb(58,132,74)
    c.fill_ellipse(x,base-5,16,6,concrete)
    c.fill_ellipse(x,base-5,13,4,dark)
    c.fill_ellipse(x,base-5,9,3,green)
    c.fill_rect(x-8,base-5,x+8,base-3,green)
    c.fill_rect(x-4,base-12,x+4,base-9,INK)
    for rx in range(-12,13,4): c.line(x+rx,base-8+abs(rx)//6,x+rx,base-4,concrete)


LANDMARKS=[
    ("hukuru-miskiy-mosque",draw_hukuru_miskiy_mosque,20),
    ("grand-friday-mosque-male",draw_grand_friday_mosque,56),
    ("tsunami-monument",draw_tsunami_monument,94),
    ("male-islamic-centre",draw_male_islamic_centre,130),
    ("male-national-stadium",draw_male_national_stadium,162),
]
