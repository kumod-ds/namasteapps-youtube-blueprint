"""Namaste Apps locked visual system (landscape 1280x720 design space,
upscaled to 1920x1080 on export). Character, salon set, props, kinetic
phrase, minimal captions, alignment lip-sync shapes. 100% code."""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, int(size))

CREAM = (250, 244, 230); GREEN = (10, 140, 78); DARK = (24, 28, 34)
ORANGE = (245, 124, 32); BLUE = (26, 92, 220); SKIN = (255, 190, 130)
WHITE = (255, 255, 255); GREY = (110, 118, 130); RED = (220, 60, 60)
YELLOW = (255, 209, 102)

def clamp(x): return max(0.0, min(1.0, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def bounce(x): x = clamp(x); return 1 - abs(math.cos(x * math.pi * 2.2)) * (1 - x) ** 1.5
def lerp(a, b, x): return a + (b - a) * x
def rr(d, box, r, **kw):
    r = max(0, min(int(r), int((box[2]-box[0])/2)-1, int((box[3]-box[1])/2)-1))
    d.rounded_rectangle(box, radius=r, **kw)
def text_center(d, cx, y, s, f, fill=DARK): d.text((cx, y), s, font=f, fill=fill, anchor="ma")

def mouth_shape(ch):
    """(open, wide) per letter for alignment lip-sync."""
    c = ch.lower()
    if c == "a": return (1.0, 0.75)
    if c in "eo": return (0.85, 0.35)
    if c in "iu": return (0.45, 0.9)
    if c in "bmp": return (0.05, 0.7)
    if c in "fv": return (0.3, 0.95)
    if c in " .,!?—-": return (0.0, 0.5)
    return (0.55, 0.65)

def _arm(d, sx, sy, ex, ey, hx, hy, s, shirt):
    # upper arm (sleeve) + forearm (skin) + hand with fingers
    d.line([sx, sy, ex, ey], fill=shirt, width=int(46*s))
    d.line([ex, ey, hx, hy], fill=SKIN, width=int(34*s))
    d.ellipse([hx-27*s, hy-27*s, hx+27*s, hy+27*s], fill=SKIN)
    for k in range(3):
        ang = -0.7 + k*0.55
        d.line([hx, hy, hx+math.cos(ang)*40*s, hy+math.sin(ang)*40*s], fill=SKIN, width=int(13*s))

def character(d, cx, ground, scale, shirt, beard=False, expr="normal", arm=0.0,
              bob=0.0, talk=0.0, blink=False, gesture="talk", look=0.0, lean=0.0, t=0.0):
    s = scale
    breathe = math.sin(t*2.2) * 5 * s
    gy = ground + bob
    d.ellipse([cx-155*s, ground-26*s, cx+155*s, ground+16*s], fill=(198,218,202))
    # legs with weight shift / walk swing
    swing = math.sin(t*9)*34*s if gesture == "walk" else math.sin(t*1.6)*7*s
    for side, sx in enumerate((-46, 46)):
        fx = cx + sx*s + (swing if side == 0 else -swing)
        knee_x = cx + sx*s*0.9 + (swing*0.5 if side == 0 else -swing*0.5)
        d.line([cx+sx*s*0.8, gy-200*s, knee_x, gy-105*s], fill=(38,42,54), width=int(40*s))
        d.line([knee_x, gy-105*s, fx, gy-26*s], fill=(38,42,54), width=int(34*s))
        d.ellipse([fx-44*s, gy-38*s, fx+56*s, gy], fill=ORANGE)
    # torso with lean + breathing squash
    tx = cx + lean*36*s
    top = gy - 438*s + breathe
    rr(d, [tx-108*s, top, tx+108*s, gy-160*s], int(72*s), fill=shirt)
    rr(d, [tx-108*s, gy-215*s, tx+108*s, gy-160*s], int(28*s), fill=tuple(max(0,c-28) for c in shirt))
    # pocket + collar
    rr(d, [tx+28*s, top+120*s, tx+84*s, top+176*s], int(12*s), outline=WHITE, width=max(2,int(5*s)))
    d.polygon([(tx-42*s, top+4*s), (tx+42*s, top+4*s), (tx, top+58*s)], fill=SKIN)
    # arms by gesture (elbow joints)
    shy = top + 62*s
    wave = math.sin(t*7)
    if gesture == "point":       # right arm points, left relaxed
        _arm(d, tx-96*s, shy, tx-168*s, shy+128*s, tx-150*s, shy+238*s, s, shirt)
        _arm(d, tx+96*s, shy, tx+196*s, shy+36*s, tx+308*s, shy-16*s+wave*8*s, s, shirt)
    elif gesture == "stop":      # open palm stop
        _arm(d, tx-96*s, shy, tx-168*s, shy+128*s, tx-150*s, shy+238*s, s, shirt)
        _arm(d, tx+96*s, shy, tx+188*s, shy+70*s, tx+228*s, shy-96*s, s, shirt)
    elif gesture == "both_up":   # surprised / celebrate
        _arm(d, tx-96*s, shy, tx-196*s, shy-40*s, tx-238*s, shy-168*s+wave*14*s, s, shirt)
        _arm(d, tx+96*s, shy, tx+196*s, shy-40*s, tx+238*s, shy-168*s-wave*14*s, s, shirt)
    elif gesture == "shrug":     # confused shrug
        _arm(d, tx-96*s, shy-16*s, tx-196*s, shy+52*s, tx-252*s, shy-24*s, s, shirt)
        _arm(d, tx+96*s, shy-16*s, tx+196*s, shy+52*s, tx+252*s, shy-24*s, s, shirt)
    elif gesture == "wave":
        _arm(d, tx-96*s, shy, tx-168*s, shy+128*s, tx-150*s, shy+238*s, s, shirt)
        _arm(d, tx+96*s, shy, tx+196*s, shy-30*s, tx+238*s+wave*36*s, shy-176*s, s, shirt)
    elif gesture == "thumbsup":
        _arm(d, tx-96*s, shy, tx-168*s, shy+128*s, tx-150*s, shy+238*s, s, shirt)
        _arm(d, tx+96*s, shy, tx+196*s, shy+66*s, tx+252*s, shy-38*s, s, shirt)
        d.line([tx+252*s, shy-38*s, tx+252*s, shy-104*s], fill=SKIN, width=int(20*s))
    elif gesture == "walk":
        sw = math.sin(t*9)
        _arm(d, tx-96*s, shy, tx-160*s, shy+120*s, tx-150*s+sw*44*s, shy+232*s, s, shirt)
        _arm(d, tx+96*s, shy, tx+160*s, shy+120*s, tx+150*s-sw*44*s, shy+232*s, s, shirt)
    else:  # talk: hands move with speech rhythm
        g1 = math.sin(t*5.2); g2 = math.cos(t*4.4)
        _arm(d, tx-96*s, shy, tx-176*s, shy+110*s, tx-196*s+g1*26*s, shy+196*s+g2*30*s, s, shirt)
        _arm(d, tx+96*s, shy, tx+176*s, shy+110*s, tx+206*s+g2*26*s, shy+176*s+g1*34*s, s, shirt)
    # head with tilt
    hx = tx + lean*22*s + math.sin(t*1.8)*4*s
    hy0 = top - 212*s + breathe*0.6
    # ears + nose
    d.ellipse([hx-118*s, hy0+92*s, hx-84*s, hy0+142*s], fill=SKIN)
    d.ellipse([hx+84*s, hy0+92*s, hx+118*s, hy0+142*s], fill=SKIN)
    d.ellipse([hx-106*s, hy0, hx+106*s, hy0+214*s], fill=SKIN)
    d.pieslice([hx-110*s, hy0-30*s, hx+110*s, hy0+132*s], 180, 360, fill=DARK)
    d.line([hx+look*10*s, hy0+112*s, hx-6*s+look*10*s, hy0+140*s], fill=(214,150,96), width=int(8*s))
    if beard:
        d.pieslice([hx-94*s, hy0+64*s, hx+94*s, hy0+242*s], 12, 168, fill=DARK)
    # cheeks
    if expr in ("normal", "happy"):
        for sx in (-72, 72):
            d.ellipse([hx+(sx-22)*s, hy0+128*s, hx+(sx+22)*s, hy0+156*s], fill=(250,170,140))
    # eyes: pupils look, lids by expression, blink
    ey = hy0 + 104*s
    for sx in (-40, 40):
        if blink:
            d.line([hx+(sx-17)*s, ey, hx+(sx+17)*s, ey], fill=DARK, width=int(8*s)); continue
        r = 21*s if expr == "surprised" else 15*s
        d.ellipse([hx+sx*s-r, ey-r, hx+sx*s+r, ey+r], fill=WHITE)
        pr = 8*s if expr == "surprised" else 7.5*s
        px = hx + sx*s + look*8*s
        d.ellipse([px-pr, ey-pr, px+pr, ey+pr], fill=DARK)
        d.ellipse([px-3*s, ey-6*s, px+3*s, ey], fill=WHITE)
        if expr == "worried":  # upper lid droop
            d.pieslice([hx+sx*s-r-2, ey-r-4, hx+sx*s+r+2, ey+r], 180, 360, fill=SKIN)
    # eyebrows by expression
    by = ey - 42*s
    brow = {"worried": (-30, 14), "surprised": (-16, -22), "happy": (-8, -10)}.get(expr, (-4, -6))
    for sx in (-40, 40):
        inner = sx - math.copysign(26, sx)
        d.line([hx+(sx+math.copysign(26, sx))*s, by+brow[0]*s*0.4,
                hx+inner*s, by+brow[1]*s], fill=DARK, width=int(10*s))
    # sweat drops when worried
    if expr == "worried":
        for i, sx in enumerate((-118, 118)):
            yy = hy0 + 60*s + ((t*130 + i*70) % 130)*s
            d.ellipse([hx+sx*s-11*s, yy, hx+sx*s+11*s, yy+30*s], fill=(110,190,240))
    # mouth: lip-sync shapes
    my = hy0 + 162*s
    mo, mw = talk if isinstance(talk, tuple) else (talk, 0.65)
    if mo > 0.06:
        oh = (8 + 40*mo)*s; ow = (16 + 26*mw)*s
        d.ellipse([hx-ow, my-oh/2, hx+ow, my+oh/2+8*s], fill=(110,45,38))
        if mo > 0.45:
            d.ellipse([hx-ow*0.55, my+oh*0.08, hx+ow*0.55, my+oh/2+6*s], fill=(205,110,100))
            d.rectangle([hx-ow*0.8, my-oh/2, hx+ow*0.8, my-oh/2+11*s], fill=WHITE)
    elif expr == "worried":
        d.arc([hx-36*s, my-4*s, hx+36*s, my+54*s], 200, 340, fill=(120,50,40), width=int(9*s))
    elif expr == "surprised":
        d.ellipse([hx-17*s, my-14*s, hx+17*s, my+24*s], fill=(110,45,38))
    else:
        d.arc([hx-42*s, my-36*s, hx+42*s, my+32*s], 15, 165, fill=WHITE if beard else (120,50,40), width=int(11*s))


def salon_bg(d, t):
    for i in range(0, 500, 10):
        c = tuple(int(lerp(a, b, i/500)) for a, b in zip((252,246,232),(238,226,200)))
        d.rectangle([0, i, W, i+10], fill=c)
    d.rectangle([0, 500, W, H], fill=(196,150,104))
    for i in range(6):
        y = 500 + i*i*8
        d.line([0, y, W, y], fill=(170,126,84), width=3)
    for x in range(-200, 1500, 220):
        d.line([x, 500, x-160, H], fill=(176,132,90), width=3)
    for mx in (200, 500, 800, 1100):
        rr(d, [mx-105, 90, mx+105, 380], 44, fill=(190,220,228), outline=(120,84,50), width=8)
        d.polygon([(mx-70,370),(mx+10,100),(mx+60,100),(mx-20,370)], fill=(214,236,240))
        for by in range(120, 380, 64):
            glow = 0.65 + 0.35*math.sin(t*3 + by)
            r = int(10*glow)+6
            d.ellipse([mx-118-r, by-r, mx-118+r, by+r], fill=(255,214,110))
            d.ellipse([mx+118-r, by-r, mx+118+r, by+r], fill=(255,214,110))
    d.rectangle([40, 430, 1240, 448], fill=(120,84,50))
    cols=[(220,80,80),(80,160,220),(90,190,120),(245,170,60),(160,100,220),(240,120,160)]
    for i in range(16):
        bx = 70 + i*74; bh = 52 + (i*37) % 36
        rr(d, [bx, 430-bh, bx+34, 430], 9, fill=cols[i % len(cols)])
        d.rectangle([bx+10, 430-bh-14, bx+24, 430-bh], fill=DARK)
    for cx in (150, 1130):
        rr(d, [cx-72, 470, cx+72, 580], 32, fill=(70,74,86))
        rr(d, [cx-84, 575, cx+84, 618], 22, fill=(52,56,68))
        d.rectangle([cx-12, 618, cx+12, 680], fill=(90,94,106))
        d.ellipse([cx-64, 672, cx+64, 698], fill=(70,74,86))
    d.ellipse([604, 26, 676, 98], fill=WHITE, outline=DARK, width=5)
    d.line([640,62,640,40], fill=DARK, width=5)
    d.line([640,62,658,70], fill=RED, width=5)
    text_center(d, 640, 108, "NAMASTE APPS", font(26), GREEN)

def diary(d, cx, cy, w, t):
    h = w * 0.78
    rr(d, [cx-w/2, cy-h/2, cx+w/2, cy+h/2], 18, fill=WHITE, outline=GREY, width=5)
    d.line([cx, cy-h/2, cx, cy+h/2], fill=GREY, width=5)
    flip = abs(math.sin(t * 5))
    d.polygon([(cx, cy-h/2), (cx+w/2*flip, cy-h/2+22), (cx+w/2*flip, cy+h/2-22), (cx, cy+h/2)],
              fill=(238,242,248), outline=GREY)
    for i in range(6):
        yy = cy - h/2 + 46 + i * (h-92)/5
        d.line([cx-w/2+28, yy, cx-24, yy], fill=(190,198,210), width=8)
        d.line([cx+24, yy, cx+w/2-28, yy], fill=(205,212,222), width=8)

def phone_app(d, cx, cy, w, progress, title="Salon Booking"):
    h = w * 1.95
    rr(d, [cx-w/2, cy-h/2, cx+w/2, cy+h/2], 34, fill=DARK)
    rr(d, [cx-w/2+12, cy-h/2+12, cx+w/2-12, cy+h/2-12], 26, fill=(214,246,226))
    rr(d, [cx-42, cy-h/2+22, cx+42, cy-h/2+40], 9, fill=DARK)
    text_center(d, cx, cy-h/2+56, title, font(26), GREEN)
    rows = [("Ramesh", "4:00 PM ✓", GREEN), ("Priya", "5:00 PM ✓", BLUE),
            ("Aman", "6:00 PM ✓", ORANGE), ("Reminder", "Auto ✓", GREEN)]
    yy = cy - h/2 + 104
    for i, (label, val, col) in enumerate(rows):
        a = ease(progress * 3 - i * 0.55)
        if a <= 0: continue
        bx = cx - w/2 + 28 + (1-a)*70
        rr(d, [bx, yy, cx+w/2-28, yy+68], 16, fill=WHITE)
        d.ellipse([bx+14, yy+16, bx+50, yy+52], fill=col)
        d.text((bx+64, yy+8), label, font=font(24), fill=DARK)
        d.text((bx+64, yy+36), val, font=font(21, False), fill=GREY)
        yy += 84

def chip(d, cx, cy, label, col, size=40):
    f = font(size); tw = d.textlength(label, font=f)
    rr(d, [cx-tw/2-30, cy-42, cx+tw/2+30, cy+42], 26, fill=col)
    text_center(d, cx, cy-size*0.62, label, f, WHITE)

def card(d, cx, cy, w, h, title, lines, title_col=GREEN):
    rr(d, [cx-w/2, cy-h/2, cx+w/2, cy+h/2], 24, fill=WHITE, outline=GREY, width=4)
    rr(d, [cx-w/2, cy-h/2, cx+w/2, cy-h/2+64], 24, fill=title_col)
    d.rectangle([cx-w/2, cy-h/2+40, cx+w/2, cy-h/2+64], fill=title_col)
    text_center(d, cx, cy-h/2+12, title, font(34), WHITE)
    yy = cy - h/2 + 88
    for ln, col in lines:
        d.text((cx-w/2+36, yy), ln, font=font(30), fill=col)
        yy += 48

def kinetic(d, label, col, lt, t, cy=600):
    a = bounce(lt / 0.38)
    size = int(64 * (0.55 + 0.45 * a))
    f = font(size); tw = d.textlength(label, font=f)
    if tw > 980:
        size = int(size * 980 / tw); f = font(size); tw = d.textlength(label, font=f)
    cy = cy + math.sin(t * 5) * 4
    pw = max(40, (tw/2 + 44) * ease(lt / 0.3))
    rr(d, [640-pw, cy-56, 640+pw, cy+56], 32, fill=(16,18,24))
    if a > 0.35 and pw >= tw/2 + 24:  # never show text wider than its pill
        d.text((640, cy-size*0.62), label, font=f, fill=WHITE, anchor="ma")
    uw = (tw/2) * ease((lt - 0.18) / 0.35)
    if uw > 6: d.rounded_rectangle([640-uw, cy+40, 640+uw, cy+51], radius=5, fill=col)
    for sx in (-1, 1):
        for i in range(3):
            x = 640 + sx * (tw/2 + 72 + i*26)
            y = cy - 24 + i*24
            d.line([x, y, x + sx*17, y - 13], fill=col, width=8)

def mini_caption(d, words, cur, speaker):
    lo = (cur // 4) * 4; hi = min(len(words), lo + 4)  # stable chunk, no per-word sliding
    chunk = words[lo:hi]
    f = font(34)
    widths = [d.textlength(w, font=f) for w in chunk]
    gap = d.textlength(' ', font=f)
    total = sum(widths) + gap * (len(chunk)-1)
    x = 640 - total/2; y = 662
    rr(d, [x-58, y-16, x+total+36, y+58], 24, fill=(16,18,24))
    col = ORANGE if speaker == "ROHIT" else BLUE
    d.ellipse([x-44, y+8, x-18, y+34], fill=col)
    for j, (w, wd) in enumerate(zip(chunk, widths)):
        c = YELLOW if lo + j == cur else WHITE
        d.text((x, y), w, font=f, fill=c)
        x += wd + gap
