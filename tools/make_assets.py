#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACC = (245, 158, 11)
BG, PANEL, LINE, TXT, MUT = (11,15,23), (22,32,47), (38,52,76), (232,237,245), (159,176,199)
TITLE = 'Churrasco Gathering Planner'
SUB = 'Cuts, sides, charcoal and fire timing for the Brazilian barbecue.'
STATS = [('Total meat (kg)', 4.73), ('Charcoal (kg)', 6.6), ('Guests', 12), ('Cuts', 5)]
MOTIF = 'skewer'
N = 1950

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
        p = base + name
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def motif(d, cx, cy, s, phase=0.0):
    if MOTIF == "skewer":
        # fire line: charcoal bed, flames, two skewers with chunks
        for i in range(14):
            x = cx + (-150 + i*23 + 4*math.sin(phase+i)) * s
            d.ellipse([x-11*s, cy+58*s, x+11*s, cy+78*s], fill=(60,32,20), outline=(245,120,40), width=2)
        for i in range(9):
            x = cx + (-130 + i*32) * s
            h = (52 + 26*math.sin(phase*2+i*1.3)) * s
            d.polygon([(x-13*s, cy+62*s), (x+13*s, cy+62*s), (x, cy+62*s-h)], fill=(245,120,40) if i%2 else ACC)
        for row, yy in enumerate((-38, 6)):
            d.line([cx-175*s, cy+yy*s, cx+185*s, cy+yy*s], fill=(210,215,225), width=max(2,int(4*s)))
            d.polygon([(cx+185*s, cy+yy*s-6*s), (cx+205*s, cy+yy*s), (cx+185*s, cy+yy*s+6*s)], fill=(210,215,225))
            cols = [ACC, (220,80,60), (120,200,90), (245,200,90), (200,90,70), (90,180,120)]
            for i in range(6):
                x = cx + (-140 + i*52 + (10 if row else 0)) * s
                d.rounded_rectangle([x-19*s, cy+(yy-17)*s, x+19*s, cy+(yy+17)*s], radius=8*s,
                                    fill=cols[(i+row*2) % 6], outline=(20,16,12), width=2)
    elif MOTIF == "cart":
        # street cart with striped awning
        for i in range(8):
            x0 = cx + (-160 + i*40) * s
            col = ACC if i % 2 == 0 else (240,244,248)
            d.polygon([(x0, cy-88*s), (x0+40*s, cy-88*s), (x0+52*s, cy-38*s), (x0-12*s, cy-38*s)], fill=col)
            d.pieslice([x0-12*s, cy-52*s, x0+28*s, cy-24*s], 0, 180, fill=col)
        d.rounded_rectangle([cx-140*s, cy-30*s, cx+140*s, cy+52*s], radius=10*s, fill=PANEL, outline=LINE, width=3)
        for i in range(5):
            x = cx + (-104 + i*52) * s
            d.ellipse([x-17*s, cy-12*s, x+17*s, cy+22*s], fill=[ACC,(245,158,11),(74,222,128),(244,114,182),(250,204,21)][i])
            d.line([x, cy+22*s, x, cy+42*s], fill=(210,215,225), width=max(2,int(4*s)))
        for dx in (-95, 95):
            d.ellipse([cx+(dx-24)*s, cy+52*s, cx+(dx+24)*s, cy+100*s], outline=ACC, width=max(3,int(6*s)))
            d.ellipse([cx+(dx-5)*s, cy+71*s, cx+(dx+5)*s, cy+81*s], fill=ACC)
        d.line([cx+140*s, cy+10*s, cx+185*s, cy-16*s], fill=LINE, width=max(3,int(6*s)))
    elif MOTIF == "truck":
        # food truck side with service window
        d.rounded_rectangle([cx-180*s, cy-84*s, cx+96*s, cy+56*s], radius=14*s, fill=PANEL, outline=LINE, width=3)
        for i in range(7):
            x0 = cx + (-172 + i*38) * s
            d.polygon([(x0, cy-84*s), (x0+38*s, cy-84*s), (x0+46*s, cy-52*s), (x0-8*s, cy-52*s)],
                      fill=ACC if i % 2 == 0 else (240,244,248))
        d.rounded_rectangle([cx-150*s, cy-38*s, cx+40*s, cy+30*s], radius=10*s, fill=(12,26,20), outline=ACC, width=3)
        for i, wd in enumerate((120, 92, 140)):
            d.rounded_rectangle([cx-132*s, cy+(-24+i*20)*s, cx+(-132+wd)*s, cy+(-14+i*20)*s], radius=5*s, fill=ACC if i==1 else LINE)
        d.polygon([(cx+96*s, cy-30*s), (cx+150*s, cy-30*s), (cx+178*s, cy+16*s), (cx+178*s, cy+56*s), (cx+96*s, cy+56*s)],
                  fill=PANEL, outline=LINE, width=3)
        d.polygon([(cx+106*s, cy-20*s), (cx+142*s, cy-20*s), (cx+162*s, cy+12*s), (cx+106*s, cy+12*s)], fill=(30,50,44), outline=ACC, width=2)
        for dx in (-118, 118):
            d.ellipse([cx+(dx-27)*s, cy+40*s, cx+(dx+27)*s, cy+94*s], fill=(14,18,26), outline=ACC, width=max(3,int(6*s)))
            d.ellipse([cx+(dx-8)*s, cy+59*s, cx+(dx+8)*s, cy+75*s], fill=ACC)
        d.line([cx-196*s, cy+94*s, cx+196*s, cy+94*s], fill=LINE, width=3)
    elif MOTIF == "rack":
        # bakery rack with trays
        for dx in (-150, 150):
            d.line([cx+dx*s, cy-96*s, cx+dx*s, cy+84*s], fill=LINE, width=max(3,int(7*s)))
            d.ellipse([cx+(dx-13)*s, cy+84*s, cx+(dx+13)*s, cy+110*s], outline=ACC, width=max(3,int(5*s)))
        cols = [ACC, (250,204,21), (245,158,11), (251,146,60)]
        for r in range(4):
            y = cy + (-84 + r*46) * s
            d.rounded_rectangle([cx-162*s, y+22*s, cx+162*s, y+34*s], radius=5*s, fill=(40,30,44), outline=ACC, width=2)
            for c in range(5):
                x = cx + (-128 + c*64 + (8 if r % 2 else 0)) * s
                bob = 2*math.sin(phase + r + c)
                d.pieslice([x-24*s, y+(bob-4)*s, x+24*s, y+(bob+30)*s], 180, 360, fill=cols[(r+c) % 4])
                d.line([x-12*s, y+(bob+6)*s, x+12*s, y+(bob+6)*s], fill=(60,34,20), width=max(2,int(3*s)))
    elif MOTIF == "matrix":
        # menu-engineering quadrants with dish dots
        d.rounded_rectangle([cx-150*s, cy-104*s, cx+150*s, cy+104*s], radius=14*s, fill=PANEL, outline=LINE, width=3)
        d.line([cx, cy-104*s, cx, cy+104*s], fill=LINE, width=3)
        d.line([cx-150*s, cy, cx+150*s, cy], fill=LINE, width=3)
        quads = [(-75,-52,(56,189,248)), (75,-52,ACC), (-75,52,(244,114,182)), (75,52,(74,222,128))]
        for qx, qy, col in quads:
            d.rounded_rectangle([cx+(qx-58)*s, cy+(qy-38)*s, cx+(qx+58)*s, cy+(qy+38)*s], radius=10*s, outline=col, width=2)
        dots = [(-95,-70),(-55,-38),(48,-76),(92,-60),(70,-30),(-88,34),(-48,66),(52,44),(98,72),(76,28)]
        for i,(dx,dy) in enumerate(dots):
            r = (9 + (i % 3)*4) * s
            x, y = cx+dx*s, cy+(dy+3*math.sin(phase+i))*s
            d.ellipse([x-r, y-r, x+r, y+r], fill=ACC if dx>0 and dy<0 else (200,205,220), outline=BG, width=2)

def frame(wpx, hpx, phase=0.0, full=True):
    img = Image.new("RGB", (wpx, hpx), BG)
    d = ImageDraw.Draw(img)
    for i in range(160):
        d.line([(wpx-i*3, 0), (wpx, i*2)], fill=tuple(int(BG[c]+(ACC[c]-BG[c])*0.10*(1-i/160)) for c in range(3)))
    d.text((48, 40), f"ara{N}", font=font(30, True), fill=ACC)
    d.text((48, 82), TITLE, font=font(44 if full else 34, True), fill=TXT)
    d.text((48, 140 if full else 128), SUB[:74], font=font(21), fill=MUT)
    for i, lab in enumerate(("EN", "PT", "ES")):
        x = wpx-250+i*66
        d.rounded_rectangle([x, 44, x+56, 84], radius=20, fill=ACC if i == 0 else PANEL, outline=LINE)
        d.text((x+14, 54), lab, font=font(19, True), fill=BG if i == 0 else MUT)
    motif(d, wpx//2, int(hpx*0.52), 1.45 if full else 1.05, phase)
    if full:
        cw = (wpx-96-3*16)//4
        for i, (lab, val) in enumerate(STATS[:4]):
            x = 48+i*(cw+16); y = hpx-168
            d.rounded_rectangle([x, y, x+cw, y+118], radius=18, fill=PANEL, outline=LINE, width=2)
            d.text((x+20, y+18), str(val), font=font(38, True), fill=ACC)
            d.text((x+20, y+72), lab.upper()[:26], font=font(16, True), fill=MUT)
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1280, 800).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(800, 500, phase=i*0.45, full=False) for i in range(14)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=110, loop=0)
    print("assets ok")

if __name__ == "__main__":
    main()
