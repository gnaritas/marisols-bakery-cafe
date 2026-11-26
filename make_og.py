#!/usr/bin/env python3
"""make_og.py v2 — og.png 1200x630 for Marisol's Bakery & Cafe demo host (t_3469abda).
Lane painter pattern. v1 lesson (vision pass 2026-11-26): headline line 2 and the sub
line collided with the cake art — v2 enforces a hard text column (every measured line
must end <= TEXT_RIGHT) and keeps all art geometry >= ART_LEFT, asserted before save."""
import math, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630
TEXT_RIGHT = 782
ART_LEFT = 838
fails = []

PLUM   = (58, 22, 51)     # --plum
PLUM2  = (76, 31, 66)     # --plum2
CREAM  = (250, 241, 224)  # --cream
CORAL  = (200, 70, 47)    # --coral
GOLD   = (215, 169, 74)   # --gold
GUAVA  = (229, 141, 161)  # --guava
GREEN  = (31, 122, 77)    # --green
GREENL = (62, 156, 95)    # lighter leaf

def F(size, bold=False):
    cands = (["/System/Library/Fonts/Supplemental/Iowan Old Style Bold.ttf",
              "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf"] if bold else
             ["/System/Library/Fonts/Supplemental/Iowan Old Style Roman.ttf",
              "/System/Library/Fonts/Supplemental/Times New Roman.ttf"])
    for c in cands:
        if os.path.exists(c):
            try: return ImageFont.truetype(c, size)
            except OSError: pass
    return ImageFont.load_default()

def SANS(size, bold=False):
    cands = (["/System/Library/Fonts/Supplemental/Futura Bold.ttc", "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
              "/System/Library/Fonts/Arial Bold.ttf"] if bold else
             ["/System/Library/Fonts/Supplemental/Futura.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf",
              "/System/Library/Fonts/Arial.ttf"])
    for c in cands:
        if os.path.exists(c):
            try: return ImageFont.truetype(c, size)
            except OSError: pass
    return ImageFont.load_default()

def MONO(size):
    for c in ["/System/Library/Fonts/Menlo.ttc", "/System/Library/Fonts/Monaco.ttf"]:
        if os.path.exists(c):
            try: return ImageFont.truetype(c, size)
            except OSError: pass
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), PLUM)
# soft depth: plum2 lower band + wedge upper-right
d0 = ImageDraw.Draw(img)
d0.rectangle([0, 470, W, H], fill=PLUM2)
ov = Image.new("RGB", (W, H), PLUM)
od = ImageDraw.Draw(ov)
od.rounded_rectangle([900, -140, W, 320], radius=190, fill=(PLUM2[0] + 14, PLUM2[1] + 14, PLUM2[2] + 14))
img = Image.blend(img, ov, 0.6)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 6], fill=GOLD)
d.rectangle([0, H - 6, W, H], fill=GOLD)

LX = 72

def put_tracked(text, f, x, y, fill, tracking, label):
    widths = [d.textlength(ch, font=f) for ch in text]
    tw = sum(widths) + tracking * (len(text) - 1)
    if x + tw > TEXT_RIGHT: fails.append(f"{label}: right {x + tw:.0f} > {TEXT_RIGHT}")
    cx = x
    for ch, cw in zip(text, widths):
        d.text((cx, y), ch, font=f, fill=fill, anchor="lm")
        cx += cw + tracking
    return tw

def put(text, f, x, y, fill, label):
    w = d.textlength(text, font=f)
    if x + w > TEXT_RIGHT: fails.append(f"{label}: right {x + w:.0f} > {TEXT_RIGHT}")
    d.text((x, y), text, font=f, fill=fill)
    return w

put_tracked("PRICETOWN ROAD · TEMPLE, PA", MONO(19), LX, 100, GOLD, 3, "kick")

h1 = F(74, True)
t1, t2 = "Puerto Rican cakes", "& plates & pastries"
w1, w2 = d.textlength(t1, font=h1), d.textlength(t2, font=h1)
if max(w1, w2) > TEXT_RIGHT - LX: fails.append(f"h1: width {max(w1, w2):.0f} > {TEXT_RIGHT - LX}")
d.text((LX, 150), t1, font=h1, fill=CREAM)
d.text((LX, 238), t2, font=h1, fill=GUAVA)

sub = SANS(22, True)
s1 = "Custom cakes  ·  Breakfast till noon"
s2 = "Online ordering 8:30 AM–4:45 PM  ·  Dine-in & takeout"
w1s, w2s = d.textlength(s1, font=sub), d.textlength(s2, font=sub)
if max(w1s, w2s) > TEXT_RIGHT - LX: fails.append(f"sub: width {max(w1s, w2s):.0f} > {TEXT_RIGHT - LX}")
d.text((LX, 350), s1, font=sub, fill=(CREAM[0] - 22, CREAM[1] - 22, CREAM[2] - 26))
d.text((LX, 388), s2, font=sub, fill=(CREAM[0] - 22, CREAM[1] - 22, CREAM[2] - 26))

# coral stub pill above footer (menu CTA feel)
stubf = SANS(19, True)
stxt = "ORDER ONLINE  ·  8:30 AM TO 4:45 PM"
wstub = trackedstub = None
wstub = d.textlength(stxt, font=stubf)
def put_stub(text, f, x, y, fillbg, fillfg, pad, label):
    tw = d.textlength(text, font=f)
    bb = d.textbbox((x + pad, y), text, font=f, anchor="lm")
    box = [x, bb[1] - 11, x + tw + 2 * pad, bb[3] + 11]
    if box[2] > TEXT_RIGHT: fails.append(f"{label}: right {box[2]} > {TEXT_RIGHT}")
    d.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=fillbg)
    d.text((x + pad, y), text, font=f, fill=fillfg, anchor="lm")
put_stub(stxt, stubf, LX, 460, CORAL, (255, 252, 246), 16, "stub")

foot = SANS(21)
ft = "2903 Pricetown Rd, Temple, PA 19560   ·   "
phone = SANS(21, True)
pt = "(484) 709-2388"
wf = put(ft + pt if False else ft, foot, LX, 546, (CREAM[0] - 34, CREAM[1] - 34, CREAM[2] - 34), "foot-a")
wpt = put(pt, phone, LX + wf, 546, GOLD, "foot-b")

# ---- right art: three-tier cake + candles + leaves; all geometry >= ART_LEFT ----
cx, cy = 1012, 316
def leaf(bx, by, ang, ln, fill, tag):
    pts = []
    for t in (0, .25, .5, .75, 1):
        r = ln * (1 - abs(2 * t - 1) ** 1.3) * .42
        bx_, by_ = bx + math.cos(ang) * ln * t, by + math.sin(ang) * ln * t
        pts.append((bx_ + math.cos(ang - 1.57) * r, by_ + math.sin(ang - 1.57) * r))
    for t in (.75, .5, .25, 0):
        r = ln * (1 - abs(2 * t - 1) ** 1.3) * .42
        bx_, by_ = bx + math.cos(ang) * ln * t, by + math.sin(ang) * ln * t
        pts.append((bx_ - math.cos(ang - 1.57) * r, by_ - math.sin(ang - 1.57) * r))
    xs = [p[0] for p in pts]
    if min(xs) < ART_LEFT: fails.append(f"leaf {tag}: left {min(xs):.0f} < {ART_LEFT}")
    d.polygon(pts, fill=fill)

leaf(cx - 88, cy + 132, 2.05, 128, GREEN, "L")      # lower-left napkin leaf
leaf(cx + 96, cy + 132, 1.09, 132, GREEN, "R")      # lower-right leaf
leaf(cx - 62, cy + 118, 2.45, 96, GREENL, "L2")     # small accent leaf
leaf(cx + 66, cy + 118, 0.69, 96, GREENL, "R2")

def ell(box, fill, tag):
    if box[0] < ART_LEFT: fails.append(f"art {tag}: left {box[0]} < {ART_LEFT}")
    d.ellipse(box, fill=fill)

ell([cx - 148, cy + 118, cx + 148, cy + 154], GOLD, "plate")
def rrect(x0, y0, x1, y1, r, fill, tag):
    if x0 < ART_LEFT: fails.append(f"art {tag}: left {x0} < {ART_LEFT}")
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill)

rrect(cx - 100, cy - 8, cx + 100, cy + 122, 12, (253, 246, 233), "tier1")
for dx in (-86, -46, 6, 58):
    ell([cx + dx, cy + 2, cx + dx + 32, cy + 34], (255, 255, 255), "drip")
d.rectangle([cx - 100, cy + 2, cx + 100, cy + 10], fill=(229, 205, 178))
for ox, oy in ((-70, 60), (0, 68), (70, 60)):
    ell([cx + ox - 7, cy + oy - 7, cx + ox + 7, cy + oy + 7], CORAL, "berry")
rrect(cx - 70, cy - 82, cx + 70, cy - 6, 10, (244, 201, 207), "tier2")
d.rectangle([cx - 70, cy - 26, cx + 70, cy - 16], fill=GUAVA)
rrect(cx - 46, cy - 140, cx + 46, cy - 86, 9, (253, 246, 233), "tier3")
rrect(cx - 46, cy - 140, cx + 46, cy - 125, 7, CORAL, "tier3-band")

def flame(fcx, fcy, s, stick):
    ell([fcx - 8 * s, fcy - 15 * s, fcx + 8 * s, fcy + 9 * s], GOLD, f"flame{fcx}")
    ell([fcx - 4 * s, fcy - 8 * s, fcx + 4 * s, fcy + 5 * s], (255, 248, 237), "inner")
    d.rectangle([fcx - 2.5 * s, fcy + 6 * s, fcx + 2.5 * s, fcy + 22 * s], fill=stick)
flame(cx - 14, cy - 168, 1.1, GUAVA)
flame(cx + 14, cy - 162, 1.1, GREEN)

# confetti dots — only above/right, clear of text column
for x, y, c in [(890, 84, GOLD), (1122, 70, GUAVA), (918, 486, GREENL), (1132, 468, GOLD),
                (868, 396, GUAVA), (1152, 232, GREENL), (1006, 40, CORAL), (1088, 112, GOLD)]:
    if x - 6 < ART_LEFT: fails.append(f"dot@{x}")
    d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=c)

if fails:
    print("OG GUARD FAILS:\n  " + "\n  ".join(fails), file=sys.stderr)
    sys.exit(1)
img.save(OUT, "PNG")
print("wrote", OUT, img.size, "| text right edge max", TEXT_RIGHT, "| art left min", ART_LEFT)
