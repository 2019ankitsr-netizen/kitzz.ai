"""Dev Katha · Ep 7 · "Brahma, Vishnu, Mahesh ko baccha kisne bana diya?" (Datta Jayanti, Wed 23 Dec 2026) — STYLE: Kalamkari Ink (approved 9 Nov 2026).
Copies the Ep 1-6 look: everything draws itself stroke by stroke in dark-brown ink on cream paper, flat folk fills,
quill nib on headlines, ink-bleed transitions, scalloped borders outside the safe zone. Original folk figures only.
New motifs: thatched ashram hut under a banyan, three wandering sadhus, the condition scroll, kamandalu with water arcs,
three folk babies (swaddled, tilak marks), a swinging wooden palna with lullaby notes, three devis (white / red / green),
the boon scroll, six-armed three-headed Dattatreya with a cow and four dogs, and a Datta Jayanti calendar card."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
from drawon import Sketch, ellipse_pts, bez, leaf
import lines_katha7 as LN
import audio as A
from katha_ep1 import (BGI, INK, RED, SAF, GOLD, GOLDL, IND, DIND, GRN, SKIN, CREAM, BLUE,
                       eye, head, figure, nib, write, glow, dog)
from katha_ep3 import sage
from katha_ep4 import devi

NAME = "DevKatha_Ep07_DattaJayanti"
WOOD = (120, 70, 36); ASH = (206, 204, 212); WHITE = (245, 245, 240); THATCH = (196, 150, 70); WATER = (92, 150, 200)
COWC = (248, 242, 228); HAIR = (38, 24, 18); PINKC = (236, 170, 160)

# ---------------------------------------------------------------- new folk motifs
def hut(cx=560, base=900, seed=81):
    """Thatched ashram hut with a banyan tree on the left."""
    sk = Sketch(wobble=1.0, seed=seed)
    tx = cx - 330
    sk.shape([(tx - 26, base), (tx - 18, base - 280), (tx + 18, base - 280), (tx + 26, base)], fill=WOOD, col=INK, w=5)
    for (dx, dy, r) in ((-90, -300, 100), (60, -330, 105), (-10, -390, 100), (110, -260, 72), (-150, -240, 64)):
        sk.shape(ellipse_pts(tx + dx, base + dy, r, r * .8), fill=GRN, col=INK, w=4)
    for i in range(4):
        x = tx - 80 + i * 50; sk.line([(x, base - 240), (x + 6, base - 110)], WOOD, 4)        # aerial roots
    sk.shape([(cx - 170, base), (cx - 170, base - 190), (cx + 170, base - 190), (cx + 170, base)], fill=GOLDL, col=INK, w=5)
    sk.shape([(cx - 230, base - 170), (cx, base - 370), (cx + 230, base - 170)], fill=THATCH, col=INK, w=6)
    for k in range(7): sk.line([(cx - 180 + k * 60, base - 180), (cx - 60 + k * 20, base - 320)], WOOD, 3)
    sk.shape([(cx - 50, base), (cx - 50, base - 120), (cx + 50, base - 120), (cx + 50, base)], fill=WOOD, col=INK, w=4)
    for k in range(6): sk.dot(cx - 130 + k * 52, base - 150, 9, RED, cost=3)
    sk.line([(70, base + 10), (1010, base + 10)], INK, 5)
    return sk

def sadhu(cx, cy, s, skin, seed, mark=RED):
    """Wandering sadhu: saffron robe, white beard, staff, rudraksha, a coloured tilak (mark)."""
    sk = figure(cx, cy, s, skin, SAF, halo=None, seed=seed, beard=True)
    sk.line([(cx - 150 * s, cy + 360 * s), (cx - 150 * s, cy - 90 * s)], WOOD, max(3, int(12 * s)))
    pts = bez((cx - 50 * s, cy + 80 * s), (cx - 30 * s, cy + 170 * s), (cx + 30 * s, cy + 170 * s), (cx + 50 * s, cy + 80 * s), 10)
    for x, y in pts: sk.dot(x, y, 7 * s, WOOD, cost=2)
    sk.line([(cx, cy - 40 * s), (cx, cy - 18 * s)], mark, max(3, int(10 * s)))
    return sk

def kamandalu(sk, cx, cy, s):
    sk.shape(ellipse_pts(cx, cy, 70 * s, 60 * s), fill=GOLD, col=INK, w=5)
    sk.shape([(cx - 26 * s, cy - 56 * s), (cx + 26 * s, cy - 56 * s), (cx + 20 * s, cy - 84 * s), (cx - 20 * s, cy - 84 * s)], fill=GOLD, col=INK, w=4)
    sk.line(bez((cx + 60 * s, cy - 10 * s), (cx + 100 * s, cy - 20 * s), (cx + 120 * s, cy - 60 * s), (cx + 130 * s, cy - 80 * s), 10), INK, max(3, int(12 * s)))
    sk.line(bez((cx - 40 * s, cy - 80 * s), (cx - 40 * s, cy - 150 * s), (cx + 40 * s, cy - 150 * s), (cx + 40 * s, cy - 80 * s), 12), INK, max(2, int(6 * s)))
    sk.line([(cx - 64 * s, cy), (cx + 64 * s, cy)], RED, max(2, int(6 * s)))

def baby(cx, cy, s, skin, cloth, mark, seed, crescent=False):
    """Folk baby: round head with a curl, big eyes, tilak mark, swaddled in coloured cloth with gold dots."""
    sk = Sketch(wobble=1.0, seed=seed)
    sw = bez((cx - 70 * s, cy + 40 * s), (cx - 90 * s, cy + 170 * s), (cx - 40 * s, cy + 230 * s), (cx, cy + 232 * s), 12) + \
        bez((cx, cy + 232 * s), (cx + 40 * s, cy + 230 * s), (cx + 90 * s, cy + 170 * s), (cx + 70 * s, cy + 40 * s), 12)
    sk.shape(sw, fill=cloth, col=INK, w=max(2, int(5 * s)))
    for k in range(4): sk.dot(cx - 36 * s + k * 24 * s, cy + 130 * s + (k % 2) * 30 * s, 7 * s, GOLD, cost=2)
    sk.shape(ellipse_pts(cx, cy, 64 * s, 60 * s), fill=skin, col=INK, w=max(2, int(5 * s)))
    sk.line(bez((cx - 6 * s, cy - 58 * s), (cx + 10 * s, cy - 84 * s), (cx + 34 * s, cy - 70 * s), (cx + 22 * s, cy - 56 * s), 10), HAIR, max(2, int(8 * s)))
    for sx in (-1, 1):
        sk.shape(ellipse_pts(cx + sx * 22 * s, cy + 2 * s, 13 * s, 15 * s), fill=(255, 250, 240), col=INK, w=max(2, int(3 * s)), cost=4)
        sk.dot(cx + sx * 22 * s, cy + 4 * s, 7 * s, INK, cost=2)
        sk.dot(cx + sx * 40 * s, cy + 26 * s, 9 * s, PINKC, cost=2)
    sk.line([(cx, cy - 40 * s), (cx, cy - 22 * s)], mark, max(2, int(7 * s)))
    if crescent: sk.line(ellipse_pts(cx - 30 * s, cy - 52 * s, 16 * s, 12 * s, 200, 340, n=10), WHITE, max(2, int(6 * s)))
    sk.line(bez((cx - 12 * s, cy + 30 * s), (cx - 4 * s, cy + 38 * s), (cx + 4 * s, cy + 38 * s), (cx + 12 * s, cy + 30 * s), 6), RED, max(2, int(5 * s)))
    return sk

BABIES = ((SKIN, RED, RED, False), (BLUE, GOLD, (240, 240, 240), False), (ASH, IND, RED, True))

def cow(cx, cy, s, seed=91):
    """White folk cow facing right, red-gold saddle cloth, small hump and curved horns."""
    sk = Sketch(wobble=1.0, seed=seed)
    sk.shape(ellipse_pts(cx, cy, 150 * s, 80 * s), fill=COWC, col=INK, w=5)
    sk.shape(ellipse_pts(cx + 70 * s, cy - 70 * s, 40 * s, 24 * s), fill=COWC, col=INK, w=4, cost=10)
    sk.shape([(cx + 130 * s, cy - 40 * s), (cx + 210 * s, cy - 90 * s), (cx + 240 * s, cy - 40 * s), (cx + 200 * s, cy + 10 * s)], fill=COWC, col=INK, w=5)
    for sx in (-1, 1): sk.line(bez((cx + 205 * s, cy - 85 * s), (cx + (205 + sx * 20) * s, cy - 130 * s), (cx + (210 + sx * 40) * s, cy - 140 * s), (cx + (215 + sx * 45) * s, cy - 120 * s), 8), INK, max(2, int(8 * s)))
    sk.dot(cx + 215 * s, cy - 60 * s, 7 * s, INK)
    sk.shape([(cx - 70 * s, cy - 70 * s), (cx + 40 * s, cy - 70 * s), (cx + 50 * s, cy + 30 * s), (cx - 80 * s, cy + 30 * s)], fill=RED, col=INK, w=4)
    for k in range(4): sk.dot(cx - 50 * s + k * 30 * s, cy + 10 * s, 6 * s, GOLD, cost=2)
    for lx in (-110, -70, 70, 110): sk.line([(cx + lx * s, cy + 60 * s), (cx + lx * s, cy + 160 * s)], INK, max(3, int(14 * s)))
    sk.line(bez((cx - 150 * s, cy - 10 * s), (cx - 190 * s, cy + 20 * s), (cx - 185 * s, cy + 90 * s), (cx - 175 * s, cy + 110 * s), 8), INK, max(2, int(6 * s)))
    return sk

def datta(cx, cy, s, seed=101):
    """Dattatreya: three heads, saffron robe, gold halo, six arms holding trishul, chakra, shankha, kamandalu, damaru and mala."""
    sk = figure(cx, cy, s, SKIN, SAF, halo=GOLDL, heads=3, beard=False, trishul=True, seed=seed)
    for sx in (-1, 1):
        for j, (ex, ey) in enumerate(((175, 40), (190, 150))):
            arm = bez((cx + sx * 66 * s, cy + 100 * s), (cx + sx * 120 * s, cy + (80 + j * 40) * s), (cx + sx * (ex - 30) * s, cy + ey * s), (cx + sx * ex * s, cy + (ey - 20) * s), 14)
            sk.line(arm, INK, int(28 * s)); sk.line(arm, SKIN, int(18 * s))
            hx, hy = cx + sx * ex * s, cy + (ey - 40) * s
            if sx < 0 and j == 0:                                  # chakra
                sk.shape(ellipse_pts(hx, hy, 34 * s, 34 * s), fill=GOLD, col=INK, w=4, cost=8)
                for i in range(6):
                    a = i / 6 * 2 * math.pi; sk.line([(hx, hy), (hx + 30 * s * math.cos(a), hy + 30 * s * math.sin(a))], INK, max(2, int(4 * s)))
            elif sx < 0:                                           # shankha
                sk.shape(leaf(hx, hy, 70 * s, 34 * s, 20), fill=WHITE, col=INK, w=4, cost=8)
            elif j == 0:                                           # damaru
                sk.shape([(hx - 24 * s, hy - 30 * s), (hx + 24 * s, hy - 30 * s), (hx - 24 * s, hy + 30 * s), (hx + 24 * s, hy + 30 * s)], fill=RED, col=INK, w=4, cost=8)
            else:                                                  # mala
                for i in range(10):
                    a = i / 10 * 2 * math.pi; sk.dot(hx + 26 * s * math.cos(a), hy + 26 * s * math.sin(a), 6 * s, WOOD, cost=2)
    kamandalu(sk, cx - 70 * s, cy + 300 * s, .7 * s)
    return sk

def scroll(fr, t, t0, box, lines_, cols, size=62):
    """Palm-leaf / paper scroll that unrolls from the left, with two wooden rods."""
    x0, y0, x1, y1 = box; k = eout(prog(t, t0, .45))
    if k <= 0: return
    xe = x0 + (x1 - x0) * k
    fr.d.rectangle((x0, y0, xe, y1), fill=(236, 214, 160), outline=INK, width=5)
    for x in (x0, xe): fr.d.rounded_rectangle((x - 16, y0 - 22, x + 16, y1 + 22), 10, fill=WOOD, outline=INK, width=4)
    if k > .95:
        n = len(lines_)
        for i, (s_, c_) in enumerate(zip(lines_, cols)):
            fr.text(((x0 + x1) / 2, (y0 + y1) / 2 + (i - (n - 1) / 2) * size * 1.3), s_, HF(size, "y"), c_, anchor="mm")

def notes(fr, t, t0, x, y):
    for i in range(4):
        q = ((t - t0) * .45 + i * .25) % 1
        nx = x + 60 * math.sin(i * 1.9 + q * 4) + i * 90; ny = y - 190 * q
        fr.d.ellipse((nx - 16, ny - 12, nx + 16, ny + 12), fill=IND, outline=INK, width=2)
        fr.d.line([(nx + 14, ny), (nx + 14, ny - 52)], fill=INK, width=5)
        fr.d.line([(nx + 14, ny - 52), (nx + 36, ny - 40)], fill=INK, width=5)

SK = {}
def sk(key):
    if key in SK: return SK[key]
    def babyset(y, s, base_seed):
        out = Sketch(wobble=1.0, seed=base_seed)
        for i, (skn, cloth, mark, cres) in enumerate(BABIES):
            out.ops += baby(300 + i * 240, y, s, skn, cloth, mark, base_seed + i, cres).ops
        return out
    def deityset():
        out = Sketch(wobble=1.0, seed=7)
        out.ops += figure(250, 600, .5, SKIN, RED, heads=3, beard=True, seed=111).ops
        out.ops += figure(540, 600, .5, BLUE, GOLD, seed=112).ops
        out.ops += figure(830, 600, .5, ASH, DIND, trishul=True, seed=113).ops
        return out
    def devis():
        out = Sketch(wobble=1.0, seed=8)
        for i, robe in enumerate((WHITE, RED, GRN)): out.ops += devi(250 + i * 290, 600, .55, seed=121 + i, robe=robe).ops
        return out
    def dogs():
        out = Sketch(wobble=1.0, seed=9)
        for i, (x, y) in enumerate(((720, 930), (800, 900), (860, 960), (760, 990))): out.ops += dog(x, y - 130, .26).ops
        return out
    v = {"babies_hook": lambda: babyset(640, .95, 131),
         "babies": lambda: babyset(620, 1.0, 141),
         "babies_cradle": lambda: babyset(190, .62, 151),
         "hut": lambda: hut(),
         "atri": lambda: sage(300, 640, .5, seed=161),
         "anasuya": lambda: devi(800, 600, .58, seed=162, robe=SAF),
         "anasuya_c": lambda: devi(320, 620, .66, seed=163, robe=SAF),
         "sadhus": lambda: (lambda o: [o.ops.extend(sadhu(250 + i * 290, 600, .52, skn, 171 + i, mk).ops) for i, (skn, mk) in enumerate(((SKIN, RED), (BLUE, GOLD), (ASH, WHITE)))] and o)(Sketch(wobble=1.0, seed=6)),
         "sadhus_r": lambda: (lambda o: [o.ops.extend(sadhu(620 + i * 140, 680, .3, skn, 181 + i, mk).ops) for i, (skn, mk) in enumerate(((SKIN, RED), (BLUE, GOLD), (ASH, WHITE)))] and o)(Sketch(wobble=1.0, seed=6)),
         "deities": deityset,
         "devis": devis,
         "datta": lambda: datta(540, 560, .62),
         "cow": lambda: cow(230, 850, .62),
         "dogs": dogs,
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
    write(fr, t, h0, "ब्रह्मा · विष्णु · महेश", (540, 340), HF(80, "y"), RED, dur=.55)
    k = prog(t, h0 + .1, .4) if fast else 1
    glow(fr, 540, 720, 320 * k, (250, 200, 90), 140)
    drawsk(fr, "babies_hook", t, h0 + (.1 if fast else -2), .7)
    if t > h0 + (.75 if fast else -2):
        write(fr, t, h0 + .75 if fast else h0 - 2, "बच्चा किसने बनाया?", (520, 1010), HF(84, "y"), RED, dur=.45, stroke=6)
    if t > h0 + 1.2:                                                           # gentle pulse ring
        q = ((t - h0) * 1.1) % 1; r = 300 + 60 * q
        fr.d.ellipse((540 - r, 720 - r, 540 + r, 720 + r), outline=SAF, width=max(2, int(9 * (1 - q))))

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); t0 = L.t0; D = min(2.2, (L.t1 - t0) * .75)
    p = (t - t0) / max(.1, L.t1 - t0); mid = t0 + (L.t1 - t0) * .5
    if tag == "hook":
        hook_frame(fr, t, R.T("hook"), True)
    elif tag in ("cta", "loop"):
        hook_frame(fr, t, t0 - 2, False)
    elif tag == "ashram":
        drawsk(fr, "hut", t, t0, D * .5, True)
        drawsk(fr, "anasuya", t, t0 + D * .4, D * .5)
        write(fr, t, t0 + .1, "माता अनसूया", (540, 340), HF(96, "y"), RED, dur=.6)
        if p > .5: write(fr, t, mid, "तप की शक्ति", (480, 1010), HF(84, "y"), INK, dur=.5, stroke=6)
    elif tag == "sadhu":
        drawsk(fr, "sadhus", t, t0, D * .8, True)
        write(fr, t, t0 + .1, "तीन साधु!", (540, 340), HF(96, "y"), RED, dur=.5)
        for i, lab in enumerate(("ब्रह्मा", "विष्णु", "महेश")):
            ti = t0 + (L.t1 - t0) * (.35 + i * .15)
            if t > ti: write(fr, t, ti, lab, (250 + i * 290, 1010), HF(62, "y"), (RED, IND, DIND)[i], dur=.35, stroke=5)
    elif tag == "shart":
        write(fr, t, t0 + .1, "कठिन शर्त", (540, 340), HF(100, "y"), RED, dur=.55)
        scroll(fr, t, t0 + .2, (170, 520, 910, 860), ["भिक्षा दो…", "पर एक शर्त!"], [INK, RED], 76)
        if p > .55:
            r = 70 * eback(prog(t, t0 + (L.t1 - t0) * .55, .3))
            fr.d.ellipse((790 - r, 860 - r, 790 + r, 860 + r), fill=RED, outline=INK, width=5)      # wax seal
            if r > 60: fr.d.ellipse((790 - 40, 860 - 40, 790 + 40, 860 + 40), outline=GOLD, width=5)
    elif tag == "jal":
        drawsk(fr, "anasuya_c", t, t0 - 3, .1)
        drawsk(fr, "sadhus_r", t, t0, D * .5)
        s_ = Sketch(wobble=0, seed=1); kamandalu(s_, 520, 860, .8); s_.draw(fr.d, 1)
        k = prog(t, t0 + .5, 1.2)
        if k > 0:
            for j in range(9):
                q = (k * 1.4 - j * .06)
                if q <= 0: continue
                q = min(q, 1); tx = 620 + (j % 3) * 140; x = lerp(620, tx, q); y = 790 - 260 * math.sin(math.pi * q * .9) + 120 * q
                fr.d.ellipse((x - 11, y - 15, x + 11, y + 15), fill=WATER, outline=INK, width=2)
        write(fr, t, t0 + .1, "कमंडल का जल", (540, 340), HF(96, "y"), IND, dur=.55)
    elif tag == "babies":
        glow(fr, 540, 700, 420 * prog(t, t0, .5), (250, 210, 120), 150)
        for i in range(12):                                                    # sparkle burst
            a = i / 12 * 2 * math.pi; rr_ = 300 + 40 * math.sin(t * 6 + i)
            if t > t0 + .1: fr.d.line([(540 + rr_ * math.cos(a), 700 + rr_ * math.sin(a)), (540 + (rr_ + 40) * math.cos(a), 700 + (rr_ + 40) * math.sin(a))], fill=GOLD, width=6)
        drawsk(fr, "babies", t, t0, .9)
        write(fr, t, t0 + .1, "पल भर में…", (540, 340), HF(90, "y"), INK, dur=.45)
        if p > .35: write(fr, t, t0 + (L.t1 - t0) * .35, "बच्चे बन गए!", (520, 1010), HF(96, "y"), RED, dur=.5, stroke=6)
    elif tag == "cradle":
        write(fr, t, t0 + .1, "लोरी…", (540, 340), HF(100, "y"), IND, dur=.45)
        k = prog(t, t0, .6)
        fr.d.line([(140, 470), (940, 470)], fill=WOOD, width=18)
        ang = 4 * math.sin((t - t0) * 2.4)
        lay = Image.new("RGBA", (W, 700), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        for x in (220, 860): ld.line([(x, 0), (x, 240)], fill=INK, width=6)
        ld.rounded_rectangle((170, 220, 910, 430), 40, fill=WOOD, outline=INK, width=6)
        ld.rounded_rectangle((200, 250, 880, 300), 20, fill=GOLD, outline=INK, width=4)
        for i in range(8): ld.ellipse((210 + i * 85, 380, 240 + i * 85, 410), fill=RED, outline=INK, width=2)
        sk("babies_cradle").draw(ld, 1)
        lay = lay.rotate(ang, resample=Image.BICUBIC, center=(540, 0))
        if k > 0:
            lay.putalpha(lay.getchannel("A").point(lambda v: int(v * k)))
            base = fr.img.convert("RGBA"); base.alpha_composite(lay, (0, 470)); fr.img = base.convert("RGB"); fr.d = ImageDraw.Draw(fr.img)
        if t > t0 + .5: notes(fr, t, t0, 330, 640)
        if p > .5: write(fr, t, mid, "दूध · पालना", (480, 985), HF(70, "y"), INK, dur=.5, stroke=6)
    elif tag == "devis":
        drawsk(fr, "devis", t, t0, D * .8, True)
        write(fr, t, t0 + .1, "तीनों देवियाँ", (540, 340), HF(96, "y"), RED, dur=.55)
        for i, lab in enumerate(("सरस्वती", "लक्ष्मी", "पार्वती")):
            ti = t0 + (L.t1 - t0) * (.3 + i * .14)
            if t > ti: write(fr, t, ti, lab, (250 + i * 290, 1010), HF(58, "y"), (IND, RED, GRN)[i], dur=.35, stroke=5)
    elif tag == "plea":
        drawsk(fr, "devis", t, t0 - 3, .1)
        write(fr, t, t0 + .1, "विनती", (540, 340), HF(100, "y"), INK, dur=.45)
        if p > .3: card(fr, t, t0 + (L.t1 - t0) * .3, (150, 930, 890, 1050), ["हमारे पति लौटा दो!"], RED, 64)
    elif tag == "boon":
        glow(fr, 540, 640, 460 * prog(t, t0, .6), (250, 200, 90), 150)
        drawsk(fr, "deities", t, t0, D * .7)
        write(fr, t, t0 + .1, "वरदान", (540, 340), HF(100, "y"), RED, dur=.45)
        if p > .5: scroll(fr, t, mid, (170, 940, 900, 1050), ["पुत्र बनकर आएँगे"], [RED], 64)
    elif tag == "datta":
        glow(fr, 540, 560, 420 * prog(t, t0, .5), (250, 200, 90), 150)
        drawsk(fr, "datta", t, t0, D * .7, True)
        drawsk(fr, "cow", t, t0 + D * .5, D * .4); drawsk(fr, "dogs", t, t0 + D * .6, D * .4)
        write(fr, t, t0 + .1, "भगवान दत्तात्रेय", (540, 340), HF(92, "y"), RED, dur=.6)
        if p > .55: card(fr, t, t0 + (L.t1 - t0) * .55, (330, 972, 810, 1050), ["3 मुख · 6 हाथ"], INK, 54)
    elif tag == "date":
        k = eback(prog(t, t0 + .1, .35))
        fr.d.rounded_rectangle((200, 420, 880, 420 + 520 * k), 26, fill=CREAM, outline=INK, width=6)
        fr.d.rectangle((200, 420, 880, 500), fill=RED, outline=INK, width=6)
        for x in (300, 780): fr.d.ellipse((x - 16, 400, x + 16, 432), fill=GOLD, outline=INK, width=4)
        if k > .9:
            fr.text((540, 460), "दत्त जयंती 2026", HF(54, "b"), CREAM, anchor="mm")
            fr.text((540, 560), "मार्गशीर्ष पूर्णिमा", HF(56, "b"), INK, anchor="mm")
            if p > .4:
                fr.text((540, 680), "बुधवार", HF(80, "y"), IND, anchor="mm")
                fr.text((540, 800), "23 दिसंबर", HF(110, "y"), RED, anchor="mm")
                r = 34; fr.d.ellipse((540 - r, 895 - r, 540 + r, 895 + r), fill=WHITE, outline=INK, width=4)     # full moon

PREVIEW_STYLE = dict(fg=CREAM, hi=GOLDL, bg=(43, 27, 18, 230), fontfile=HFP("b"), size=56, lh=70, maxchars=26)

def build(out):
    A.STYLES["katha"] = dict(bpm=70, prog=[50, 48, 53, 50], q=[0, 7, 12, 15], lead="pluck", drums="soft")
    R = Reel(NAME, "katha", LN.KATHA7, tone="warm", seed=14)
    R.cap_style.update(PREVIEW_STYLE); R.nat_speed = float(os.environ.get("NAT_SPEED", "1.2"))
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="मम्मी वाले दोस्त को भेजो", icon="send", at=round(dur * .38, 2), bg=RED, fg=CREAM, fontfile=HFP("b"))
    R.cta = dict(at=R.T("cta"), icon="send", head="ये कहानी भेजो", body="उस दोस्त को जिसकी\nमम्मी के आगे किसी\nकी नहीं चलती…", bg=CREAM, acc=RED, fg=INK,
                 fontfile=HFP("b"), until=R.T("loop") - .05)
    tags = ["ashram", "sadhu", "shart", "jal", "babies", "cradle", "devis", "boon", "datta", "date", "cta", "loop"]
    stills = sorted([.4, 1.2] + [R.T(x) + .9 for x in tags] + [R.line(x).t1 - .2 for x in ("ashram", "sadhu", "jal", "babies", "cradle", "devis", "boon", "datta", "date")]
                    + [R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
