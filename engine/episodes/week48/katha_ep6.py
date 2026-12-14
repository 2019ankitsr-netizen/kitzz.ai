"""Dev Katha · Ep 6 · "Gita sabse pehle Arjun ne nahin suni thi!" (Gita Jayanti, Sun 20 Dec 2026) — STYLE: Kalamkari Ink (approved 9 Nov 2026).
Copies the Ep 1-5 look: everything draws itself stroke by stroke in dark-brown ink on cream paper, flat folk fills,
quill nib on headlines, ink-bleed transitions, scalloped borders outside the safe zone. Original folk figures only.
New motifs: two armies of pennants and spears, folk chariot with white horses and a saffron flag, Krishna with a peacock feather,
Arjuna with Gandiva (bow from Ep 4), Bhishma with white beard, sun-god disc with a face, the Surya -> Manu -> Ikshvaku medallion chain,
Sanjaya's divine-sight vision circle, the karma / phal card, and a Gita Jayanti calendar card."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
from drawon import Sketch, ellipse_pts, bez, leaf
import lines_katha6 as LN
import audio as A
from katha_ep1 import (BGI, INK, RED, SAF, GOLD, GOLDL, IND, DIND, GRN, SKIN, CREAM, BLUE,
                       eye, head, figure, nib, write, glow, flames)
from katha_ep3 import sage
from katha_ep4 import king, draw_bow

NAME = "DevKatha_Ep06_GitaJayanti"
WOOD = (120, 70, 36); HORSE = (246, 240, 226); WHITE = (245, 245, 240); KYEL = (226, 178, 52); DUST = (214, 190, 150)

# ---------------------------------------------------------------- new folk motifs
def peacock(sk, cx, cy, s):
    """Peacock feather tucked in the crown (Krishna)."""
    x, y = cx + 34 * s, cy - 150 * s
    sk.line(bez((cx + 10 * s, cy - 110 * s), (cx + 20 * s, cy - 150 * s), (x, y - 20 * s), (x + 20 * s, y - 70 * s), 10), INK, max(2, int(5 * s)))
    sk.shape(leaf(x + 22 * s, y - 70 * s, 110 * s, 52 * s, -70), fill=GRN, col=INK, w=max(2, int(4 * s)))
    sk.shape(ellipse_pts(x + 26 * s, y - 84 * s, 18 * s, 22 * s), fill=GOLD, col=INK, w=2, cost=4)
    sk.shape(ellipse_pts(x + 26 * s, y - 84 * s, 9 * s, 12 * s), fill=IND, col=INK, w=2, cost=4)

def krishna(cx, cy, s, seed=11):
    sk = figure(cx, cy, s, BLUE, KYEL, halo=GOLDL, seed=seed)
    peacock(sk, cx, cy, s)
    return sk

def arjuna(cx, cy, s, seed=21):
    return king(cx, cy, s, RED, seed)

def bhishma(cx, cy, s, seed=31):
    """Grandsire: white robe, white beard, gold crown, no halo."""
    sk = figure(cx, cy, s, SKIN, (236, 232, 216), halo=None, seed=seed)
    sk.shape([(cx - 50 * s, cy + 22 * s), (cx + 50 * s, cy + 22 * s), (cx + 30 * s, cy + 130 * s), (cx, cy + 160 * s), (cx - 30 * s, cy + 130 * s)],
             fill=WHITE, col=INK, w=4)
    return sk

def blind_king(cx, cy, s, seed=41):
    """Dhritarashtra: crowned king on a throne, eyes closed."""
    sk = Sketch(wobble=1.1, seed=seed)
    sk.shape([(cx - 150 * s, cy - 120 * s), (cx + 150 * s, cy - 120 * s), (cx + 150 * s, cy + 380 * s), (cx - 150 * s, cy + 380 * s)], fill=GOLD, col=INK, w=5)
    fig = figure(cx, cy, s, SKIN, IND, halo=None, seed=seed + 1); sk.ops += fig.ops
    for sx in (-1, 1):
        sk.shape(leaf(cx + sx * 21 * s, cy, 44 * s, 22 * s, 0), fill=SKIN, col=SKIN, w=2, cost=4)
        sk.line(bez((cx + sx * 40 * s, cy), (cx + sx * 30 * s, cy + 10 * s), (cx + sx * 14 * s, cy + 10 * s), (cx + sx * 4 * s, cy), 8), INK, max(2, int(5 * s)))
    return sk

def sanjaya(cx, cy, s, seed=51):
    sk = figure(cx, cy, s, SKIN, GRN, halo=None, seed=seed)
    sk.line(bez((cx - 26 * s, cy + 26 * s), (cx - 10 * s, cy + 18 * s), (cx + 10 * s, cy + 18 * s), (cx + 26 * s, cy + 26 * s), 8), INK, max(2, int(6 * s)))
    return sk

def horse(sk, cx, cy, s, flip=1):
    """Folk horse, white with red saddle cloth, facing left (flip=1)."""
    f = -flip
    body = bez((cx - 110 * s, cy), (cx - 90 * s, cy - 60 * s), (cx + 90 * s, cy - 60 * s), (cx + 110 * s, cy), 14) + \
        bez((cx + 110 * s, cy), (cx + 90 * s, cy + 50 * s), (cx - 90 * s, cy + 50 * s), (cx - 110 * s, cy), 14)
    body = [(cx + (x - cx) * -f, y) for x, y in body]
    sk.shape(body, fill=HORSE, col=INK, w=5)
    nx = cx + f * 100 * s
    neck = [(nx, cy - 20 * s), (nx + f * 50 * s, cy - 120 * s), (nx + f * 110 * s, cy - 110 * s), (nx + f * 60 * s, cy - 20 * s)]
    sk.shape(neck, fill=HORSE, col=INK, w=5)
    sk.line([(nx + f * 50 * s, cy - 120 * s), (nx + f * 20 * s, cy - 60 * s)], RED, max(2, int(10 * s)))     # mane
    sk.dot(nx + f * 80 * s, cy - 100 * s, 5 * s, INK)
    sk.shape([(cx - 50 * s, cy - 46 * s), (cx + 50 * s, cy - 46 * s), (cx + 40 * s, cy + 20 * s), (cx - 40 * s, cy + 20 * s)], fill=RED, col=INK, w=3, cost=8)
    for lx, ph in ((-80, 1), (-50, -1), (60, -1), (90, 1)):
        x0 = cx + lx * s
        sk.line([(x0, cy + 30 * s), (x0 + ph * 18 * s, cy + 90 * s), (x0 + ph * 6 * s, cy + 140 * s)], INK, max(2, int(11 * s)))
    sk.line(bez((cx - f * 110 * s, cy - 10 * s), (cx - f * 150 * s, cy + 10 * s), (cx - f * 150 * s, cy + 70 * s), (cx - f * 140 * s, cy + 90 * s), 8), INK, max(2, int(8 * s)))

def chariot(cx=560, cy=820, s=1.0, seed=61, horses=True):
    """Folk ratha: gold deck with red panels, one big spoked wheel, saffron flag on a tall pole, two white horses in front (left)."""
    sk = Sketch(wobble=1.0, seed=seed)
    if horses:
        horse(sk, cx - 330 * s, cy - 10 * s, .8 * s); horse(sk, cx - 250 * s, cy + 30 * s, .8 * s)
        sk.line([(cx - 160 * s, cy - 10 * s), (cx - 330 * s, cy - 40 * s)], INK, max(2, int(6 * s)))     # yoke pole
    deck = [(cx - 150 * s, cy - 60 * s), (cx + 200 * s, cy - 60 * s), (cx + 220 * s, cy + 40 * s), (cx - 160 * s, cy + 40 * s)]
    sk.shape(deck, fill=GOLD, col=INK, w=6)
    for k in range(4): sk.shape([(cx - 130 * s + k * 85 * s, cy - 50 * s), (cx - 70 * s + k * 85 * s, cy - 50 * s), (cx - 70 * s + k * 85 * s, cy + 30 * s), (cx - 130 * s + k * 85 * s, cy + 30 * s)], fill=RED, col=INK, w=3, cost=8)
    wx, wy, wr = cx + 40 * s, cy + 70 * s, 90 * s
    sk.shape(ellipse_pts(wx, wy, wr, wr), fill=WOOD, col=INK, w=6)
    sk.shape(ellipse_pts(wx, wy, wr * .72, wr * .72), fill=GOLDL, col=INK, w=4)
    for i in range(8):
        a = i / 8 * 2 * math.pi; sk.line([(wx, wy), (wx + wr * .72 * math.cos(a), wy + wr * .72 * math.sin(a))], INK, max(2, int(5 * s)))
    sk.dot(wx, wy, 16 * s, RED)
    px = cx + 190 * s
    sk.line([(px, cy - 60 * s), (px, cy - 430 * s)], WOOD, max(3, int(12 * s)))
    sk.shape([(px, cy - 430 * s), (px + 130 * s, cy - 390 * s), (px, cy - 350 * s)], fill=SAF, col=INK, w=4)
    return sk

def sun(cx, cy, r, seed=71):
    """Sun god disc: rays alternate saffron / red, gold face with calm eyes and a red tilak."""
    sk = Sketch(wobble=1.0, seed=seed)
    for i in range(16):
        a = i / 16 * 2 * math.pi
        sk.shape(leaf(cx + r * 1.25 * math.cos(a), cy + r * 1.25 * math.sin(a), r * .7, r * .3, math.degrees(a)), fill=SAF if i % 2 else RED, col=INK, w=3, cost=6)
    sk.shape(ellipse_pts(cx, cy, r, r), fill=GOLD, col=INK, w=6)
    sk.shape(ellipse_pts(cx, cy, r * .78, r * .78), fill=GOLDL, col=INK, w=3)
    s = r / 140
    eye(sk, cx - 34 * s, cy - 10 * s, s * 1.2); eye(sk, cx + 34 * s, cy - 10 * s, s * 1.2)
    sk.dot(cx, cy - 46 * s, 8 * s, RED)
    sk.line(bez((cx - 30 * s, cy + 40 * s), (cx - 10 * s, cy + 58 * s), (cx + 10 * s, cy + 58 * s), (cx + 30 * s, cy + 40 * s), 8), RED, max(2, int(6 * s)))
    return sk

def army(d, t, t0, side, col, k_rows=1.0):
    """Rows of folk soldiers: round shield, spear and pennant, row by row."""
    x0, x1 = (85, 455) if side < 0 else (625, 995)
    for row in range(4):
        kr = prog(t, t0 + row * .18, .3) * k_rows
        if kr <= 0: continue
        y = 560 + row * 105
        for i in range(5):
            x = x0 + 30 + i * (x1 - x0 - 60) / 4 + (row % 2) * 18 * side
            h = 160 * kr
            d.line([(x + 18 * side, y + 40), (x + 18 * side, y + 40 - h)], fill=INK, width=5)
            if kr > .8:
                tip = y + 40 - h
                sx_ = x + 18 * side
                d.polygon([(sx_, tip), (sx_ - 50 * side, tip + 16), (sx_, tip + 32)], fill=col, outline=INK)
            d.ellipse((x - 26, y + 18, x + 26, y + 70), fill=GOLD if row % 2 else col, outline=INK, width=4)
            d.ellipse((x - 7, y + 37, x + 7, y + 51), fill=RED)

def medallion(fr, cx, cy, r, k, inner, label):
    if k <= 0: return
    rr_ = r * eback(k)
    fr.d.ellipse((cx - rr_, cy - rr_, cx + rr_, cy + rr_), fill=CREAM, outline=INK, width=6)
    fr.d.ellipse((cx - rr_ * .86, cy - rr_ * .86, cx + rr_ * .86, cy + rr_ * .86), outline=RED, width=4)
    if k > .85:
        inner(fr.d, cx, cy)
        fr.text((cx, cy + r + 52), label, HF(56, "y"), RED, anchor="mm")

def mini_sun(d, cx, cy):
    for i in range(12):
        a = i / 12 * 2 * math.pi; d.polygon(leaf(cx + 66 * math.cos(a), cy + 66 * math.sin(a), 40, 18, math.degrees(a)), fill=SAF if i % 2 else RED, outline=INK)
    d.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=GOLD, outline=INK, width=4)

def mini_head(col):
    def f(d, cx, cy):
        d.ellipse((cx - 34, cy - 20, cx + 34, cy + 56), fill=SKIN, outline=INK, width=4)
        d.polygon([(cx - 30, cy - 10), (cx + 30, cy - 10), (cx + 18, cy - 70), (cx, cy - 86), (cx - 18, cy - 70)], fill=col, outline=INK)
        for sx in (-1, 1): d.ellipse((cx + sx * 13 - 6, cy + 12, cx + sx * 13 + 6, cy + 22), fill=INK)
    return f

def arrow(d, x0, x1, y, k):
    if k <= 0: return
    xe = x0 + (x1 - x0) * k
    d.line([(x0, y), (xe, y)], fill=INK, width=7)
    if k > .95: d.polygon([(x1 + 12, y), (x1 - 14, y - 16), (x1 - 14, y + 16)], fill=INK)

def tick(d, cx, cy, k, col=GRN):
    pts = [(cx - 30, cy), (cx - 8, cy + 26), (cx + 36, cy - 30)]
    m = max(2, int(3 * clamp(k) + .99)); d.line(pts[:m], fill=col, width=14, joint="curve")

def cross(d, cx, cy, k, col=RED):
    if k > 0: d.line([(cx - 28, cy - 28), (cx - 28 + 56 * clamp(k * 2), cy - 28 + 56 * clamp(k * 2))], fill=col, width=14)
    if k > .5: d.line([(cx + 28, cy - 28), (cx + 28 - 56 * clamp(k * 2 - 1), cy - 28 + 56 * clamp(k * 2 - 1))], fill=col, width=14)

SK = {}
def sk(key):
    if key in SK: return SK[key]
    v = {"sun_hook": lambda: sun(540, 690, 170, seed=71),
         "sun_big": lambda: sun(540, 690, 180, seed=72),
         "chariot": lambda: chariot(610, 830, .95, seed=61),
         "chariot_mini": lambda: chariot(575, 590, .3, seed=62, horses=True),
         "kr_ch": lambda: krishna(470, 560, .42, seed=12),
         "ar_ch": lambda: arjuna(680, 520, .46, seed=22),
         "bhishma": lambda: bhishma(250, 600, .58, seed=31),
         "drona": lambda: sage(540, 590, .58, seed=32),
         "bro": lambda: king(830, 600, .58, IND, 33),
         "ar_c": lambda: arjuna(540, 560, .82, seed=23),
         "kr_l": lambda: krishna(330, 600, .74, seed=13),
         "ar_r": lambda: arjuna(790, 660, .58, seed=24),
         "dhrita": lambda: blind_king(250, 760, .5, seed=41),
         "sanjaya": lambda: sanjaya(830, 760, .5, seed=51),
         "ar_rise": lambda: arjuna(470, 600, .78, seed=25),
         }[key]()
    SK[key] = v; return v

def drawsk(fr, key, t, t0, dur, tipnib=False):
    tip = sk(key).draw(fr.d, prog(t, t0, dur))
    if tipnib and prog(t, t0, dur) < 1: nib(fr.d, tip, t)

def card(fr, t, t0, box, lines_, col=RED, size=58):
    k = eback(prog(t, t0, .3))
    if k <= 0: return
    x0, y0, x1, y1 = box; cx = (x0 + x1) / 2; cy = (y0 + y1) / 2; hw = (x1 - x0) / 2 * k; hh = (y1 - y0) / 2 * k
    fr.d.rounded_rectangle((cx - hw, cy - hh, cx + hw, cy + hh), 30, fill=CREAM, outline=INK, width=6)
    if k > .85:
        n = len(lines_)
        for i, s_ in enumerate(lines_):
            fr.text((cx, cy + (i - (n - 1) / 2) * size * 1.25), s_, HF(size, "b"), col, anchor="mm")

def scene(fr, t, R):
    compose(fr, t, R, draw, trans="ink", TR=.42, same=lambda a, b: {"cta": "hook", "loop": "hook"}.get(a, a) == {"cta": "hook", "loop": "hook"}.get(b, b))

def hook_frame(fr, t, h0, fast):
    write(fr, t, h0, "गीता सबसे पहले…", (540, 340), HF(88, "y"), RED, dur=.55)
    k = prog(t, h0 + .1, .4) if fast else 1
    glow(fr, 540, 690, 300 * k, (250, 200, 90), 150)
    drawsk(fr, "sun_hook", t, h0 + (.1 if fast else -2), .6)
    if t > h0 + (.7 if fast else -2):
        write(fr, t, h0 + .7 if fast else h0 - 2, "अर्जुन ने नहीं!", (520, 1010), HF(92, "y"), RED, dur=.45, stroke=6)
    if t > h0 + 1.2:                                                           # slow ray pulse
        q = ((t - h0) * 1.1) % 1; r = 250 + 70 * q
        fr.d.ellipse((540 - r, 690 - r, 540 + r, 690 + r), outline=SAF, width=max(2, int(9 * (1 - q))))

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); t0 = L.t0; D = min(2.2, (L.t1 - t0) * .75)
    p = (t - t0) / max(.1, L.t1 - t0); mid = t0 + (L.t1 - t0) * .5
    if tag == "hook":
        hook_frame(fr, t, R.T("hook"), True)
    elif tag in ("cta", "loop"):
        hook_frame(fr, t, t0 - 2, False)
    elif tag == "war":
        for i in range(14):                                                    # dust in the middle
            q = ((t - t0) * .35 + i * .071) % 1
            x = 470 + 140 * math.sin(i * 2.3); y = 950 - 420 * q; r = 14 + 22 * q
            fr.d.ellipse((x - r, y - r, x + r, y + r), fill=DUST)
        army(fr.d, t, t0, -1, SAF); army(fr.d, t, t0 + .3, 1, IND)
        write(fr, t, t0 + .1, "कुरुक्षेत्र", (540, 340), HF(100, "y"), RED, dur=.6)
        if p > .5: write(fr, t, mid, "आमने-सामने", (520, 1010), HF(84, "y"), INK, dur=.5, stroke=6)
    elif tag == "chariot":
        drawsk(fr, "chariot", t, t0, D * .55, True)
        drawsk(fr, "kr_ch", t, t0 + D * .45, D * .4); drawsk(fr, "ar_ch", t, t0 + D * .55, D * .4)
        write(fr, t, t0 + .2, "रथ बीच में!", (540, 340), HF(92, "y"), RED, dur=.6)
    elif tag == "family":
        for i, (key, lab, x) in enumerate((("bhishma", "भीष्म", 250), ("drona", "गुरु द्रोण", 540), ("bro", "भाई-बंधु", 820))):
            ti = t0 + i * (L.t1 - t0) * .22
            drawsk(fr, key, t, ti, .7)
            if t > ti + .5: write(fr, t, ti + .5, lab, (x, 1010), HF(58, "y"), RED if i < 2 else IND, dur=.4, stroke=5)
        write(fr, t, t0 + .1, "सामने कौन?", (540, 340), HF(92, "y"), INK, dur=.5)
    elif tag == "drop":
        drawsk(fr, "ar_c", t, t0 - 3, .1)
        tb = t0 + .25; k = eout(prog(t, tb, .9))
        draw_bow(fr.d, 700 + 40 * k, 620 + 330 * k, 380, ang=-70 + 150 * k, k=1.0, string=True)
        if t > tb + .85:
            for i in range(5):                                                 # ink splash where it lands
                a = math.pi + i * .55; fr.d.line([(760 + 70 * math.cos(a), 980 + 30 * math.sin(a)), (760 + 120 * math.cos(a), 980 + 52 * math.sin(a))], fill=INK, width=6)
        write(fr, t, t0 + .1, "गांडीव छूटा", (540, 340), HF(92, "y"), INK, dur=.5)
        if p > .5: write(fr, t, mid, "मैं नहीं लड़ूँगा!", (500, 1010), HF(86, "y"), RED, dur=.5, stroke=6)
    elif tag == "gita":
        glow(fr, 330, 600, 300 * prog(t, t0, .6), (250, 210, 120), 140)
        drawsk(fr, "kr_l", t, t0, D * .55, True); drawsk(fr, "ar_r", t, t0 + .3, D * .5)
        write(fr, t, t0 + .2, "गीता का ज्ञान", (540, 340), HF(92, "y"), RED, dur=.6)
        for i in range(5):                                                     # little floating palm-leaf verses
            q = ((t - t0) * .5 + i * .2) % 1; x = 520 + 30 * math.sin(i * 1.7 + t); y = 760 - 260 * q
            if t > t0 + .6: fr.d.rounded_rectangle((x - 46, y - 12, x + 46, y + 12), 10, fill=(214, 184, 120), outline=INK, width=3)
        if p > .5: card(fr, t, mid, (150, 960, 900, 1060), ["700 श्लोक · 18 अध्याय"], INK, 56)
    elif tag == "sun":
        k = prog(t, t0, .5)
        glow(fr, 540, 690, 400 * k, (250, 190, 80), 170)
        drawsk(fr, "sun_big", t, t0, .9)
        write(fr, t, t0 + .1, "सबसे पहले:", (540, 340), HF(84, "y"), INK, dur=.45)
        if p > .35: write(fr, t, t0 + (L.t1 - t0) * .35, "सूर्य देव!", (520, 1000), HF(104, "y"), RED, dur=.5, stroke=6)
    elif tag == "chain":
        write(fr, t, t0 + .1, "ज्ञान की परंपरा", (540, 340), HF(88, "y"), RED, dur=.55)
        xs = (215, 540, 865); inn = (mini_sun, mini_head(GOLD), mini_head(RED)); labs = ("सूर्य", "मनु", "इक्ष्वाकु")
        for i in range(3):
            ti = t0 + .2 + i * (L.t1 - t0) * .25
            medallion(fr, xs[i], 640, 130, prog(t, ti, .35), inn[i], labs[i])
            if i: arrow(fr.d, xs[i - 1] + 120, xs[i] - 132, 640, prog(t, ti - .15, .3))
        if p > .7: card(fr, t, t0 + (L.t1 - t0) * .7, (240, 900, 820, 1000), ["गीता 4.1"], RED, 58)
    elif tag == "sanjay":
        write(fr, t, t0 + .1, "दिव्य दृष्टि", (540, 340), HF(92, "y"), RED, dur=.55)
        drawsk(fr, "dhrita", t, t0 + .1, .7); drawsk(fr, "sanjaya", t, t0 + .3, .7)
        k = prog(t, t0 + .7, .5)
        if k > 0:
            for i in range(5):                                                 # beams from Sanjaya's eyes to the vision
                fr.d.line([(812, 760), (640 + i * 4, 520 + i * 28)], fill=GOLD, width=4)
            r = 150 * eback(k)
            fr.d.ellipse((540 - r, 590 - r, 540 + r, 590 + r), fill=CREAM, outline=INK, width=7)
            fr.d.ellipse((540 - r * .9, 590 - r * .9, 540 + r * .9, 590 + r * .9), outline=GOLD, width=5)
            if k > .9: drawsk(fr, "chariot_mini", t, t0 + 1.0, .6)
        if p > .55:
            write(fr, t, t0 + (L.t1 - t0) * .55, "धृतराष्ट्र", (250, 1010), HF(54, "y"), INK, dur=.4, stroke=5)
            write(fr, t, t0 + (L.t1 - t0) * .62, "संजय", (800, 1010), HF(54, "y"), INK, dur=.3, stroke=5)
    elif tag == "karma":
        write(fr, t, t0 + .1, "गीता का सार", (540, 340), HF(92, "y"), RED, dur=.55)
        k = eback(prog(t, t0 + .2, .35))
        if k > 0:
            fr.d.rounded_rectangle((540 - 400 * k, 470, 540 + 400 * k, 470 + 440 * k), 30, fill=CREAM, outline=INK, width=6)
        if k > .9:
            a = prog(t, t0 + (L.t1 - t0) * .3, .4)
            if a > 0:
                tick(fr.d, 230, 590, a); fr.text((310, 590), "कर्म करो", HF(84, "y"), GRN, anchor="lm")
            b = prog(t, t0 + (L.t1 - t0) * .55, .4)
            if b > 0:
                cross(fr.d, 230, 780, b); fr.text((310, 760), "फल की चिंता", HF(70, "y"), RED, anchor="lm"); fr.text((310, 840), "मत करो", HF(70, "y"), RED, anchor="lm")
    elif tag == "rise":
        glow(fr, 540, 600, 380 * prog(t, t0, .6), (250, 200, 90), 150)
        drawsk(fr, "ar_rise", t, t0 - 3, .1)
        kb = eback(prog(t, t0 + .3, .6))
        draw_bow(fr.d, 740, 640 - 140 * kb, 420, ang=-90 + 10 * (1 - kb), k=1.0, string=True)
        write(fr, t, t0 + .1, "मोह टूटा!", (540, 340), HF(96, "y"), RED, dur=.5)
        if p > .5: write(fr, t, mid, "धनुष फिर उठा", (500, 1010), HF(84, "y"), INK, dur=.5, stroke=6)
    elif tag == "date":
        k = eback(prog(t, t0 + .1, .35))
        fr.d.rounded_rectangle((200, 420, 880, 420 + 520 * k), 26, fill=CREAM, outline=INK, width=6)
        fr.d.rectangle((200, 420, 880, 500), fill=RED, outline=INK, width=6)
        for x in (300, 780): fr.d.ellipse((x - 16, 400, x + 16, 432), fill=GOLD, outline=INK, width=4)
        if k > .9:
            fr.text((540, 460), "गीता जयंती 2026", HF(54, "b"), CREAM, anchor="mm")
            fr.text((540, 560), "मार्गशीर्ष शुक्ल एकादशी", HF(54, "b"), INK, anchor="mm")
            if p > .4:
                fr.text((540, 680), "रविवार", HF(80, "y"), IND, anchor="mm")
                fr.text((540, 800), "20 दिसंबर", HF(110, "y"), RED, anchor="mm")
                fr.text((540, 895), "(मोक्षदा एकादशी)", HF(46, "b"), INK, anchor="mm")

PREVIEW_STYLE = dict(fg=CREAM, hi=GOLDL, bg=(43, 27, 18, 230), fontfile=HFP("b"), size=56, lh=70, maxchars=26)

def build(out):
    A.STYLES["katha"] = dict(bpm=70, prog=[50, 48, 53, 50], q=[0, 7, 12, 15], lead="pluck", drums="soft")
    R = Reel(NAME, "katha", LN.KATHA6, tone="warm", seed=13)
    R.cap_style.update(PREVIEW_STYLE); R.nat_speed = float(os.environ.get("NAT_SPEED", "1.15"))
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="फ़ैसले वाले दोस्त को भेजो", icon="send", at=round(dur * .38, 2), bg=RED, fg=CREAM, fontfile=HFP("b"))
    R.cta = dict(at=R.T("cta"), icon="send", head="ये कहानी भेजो", body="उस दोस्त को जो\nबड़े फ़ैसले में\nउलझा है…", bg=CREAM, acc=RED, fg=INK,
                 fontfile=HFP("b"), until=R.T("loop") - .05)
    tags = ["war", "chariot", "family", "drop", "gita", "sun", "chain", "sanjay", "karma", "rise", "date", "cta", "loop"]
    stills = sorted([.4, 1.2] + [R.T(x) + .9 for x in tags] + [R.line(x).t1 - .2 for x in ("war", "family", "drop", "gita", "chain", "sanjay", "karma", "date")]
                    + [R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
