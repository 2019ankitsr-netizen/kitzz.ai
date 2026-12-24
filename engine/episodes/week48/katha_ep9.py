"""Dev Katha · Ep 9 · "Aasmaan ka wo taara jo kabhi nahi hilta, wo kaun hai?" (Dhruv) — STYLE: Kalamkari Ink (approved 9 Nov 2026).
Copies the Ep 1-8 look: everything draws itself stroke by stroke in dark-brown ink on cream paper, flat folk fills,
quill nib on headlines, ink-bleed transitions, scalloped borders outside the safe zone. Original folk figures only.
New motifs: a folk night-sky disc with star trails circling one fixed golden star, King Uttanapada on a lion-foot throne
with his two queens, the little prince Dhruv (crown, saffron dhoti), Narada with a veena, a Madhuvan tree row, the
fruit / leaf / air tapasya chips, four-armed Vishnu with conch and spinning chakra, and a Saptarishi pointer-star card."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageChops
from kit import *                      # noqa: F401,F403
from drawon import Sketch, ellipse_pts, bez, leaf
import lines_katha9 as LN
import audio as A
from katha_ep1 import (BGI, INK, RED, SAF, GOLD, GOLDL, IND, DIND, GRN, SKIN, CREAM, BLUE,
                       eye, head, figure, nib, write, glow)
from katha_ep4 import devi, king
from katha_ep7 import card, WOOD, WHITE, HAIR
from katha_ep8 import boy

NAME = "DevKatha_Ep09_Dhruv"
NIGHT = (30, 36, 70); YEL = (236, 190, 60); TRUNK = (110, 66, 36); LEAFG = (70, 130, 60); STAR = (255, 226, 120)

# ---------------------------------------------------------------- new folk motifs
def star_poly(cx, cy, R, r, n=8, rot=0.0):
    pts = []
    for i in range(n * 2):
        a = rot + i * math.pi / n - math.pi / 2; rr_ = R if i % 2 == 0 else r
        pts.append((cx + rr_ * math.cos(a), cy + rr_ * math.sin(a)))
    return pts

def sky(fr, t, cx, cy, r, k=1.0, spin=1.0):
    """Folk night-sky disc: indigo circle, golden star trails turning around one fixed star in the middle."""
    if k <= 0: return
    d = fr.d; rr_ = r * k
    d.ellipse((cx - rr_ - 10, cy - rr_ - 10, cx + rr_ + 10, cy + rr_ + 10), fill=GOLD, outline=INK, width=5)
    d.ellipse((cx - rr_, cy - rr_, cx + rr_, cy + rr_), fill=NIGHT, outline=INK, width=5)
    rot = t * 28 * spin
    for i, ring in enumerate((.32, .5, .68, .86)):
        q = ring * rr_; a0 = rot * (1 + i * .15) + i * 70
        d.arc((cx - q, cy - q, cx + q, cy + q), a0, a0 + 110 + i * 15, fill=GOLDL, width=4)
        d.arc((cx - q, cy - q, cx + q, cy + q), a0 + 180, a0 + 250, fill=(150, 160, 210), width=3)
        a = math.radians(a0 + 110 + i * 15)
        d.polygon(star_poly(cx + q * math.cos(a), cy + q * math.sin(a), 13, 5, 4), fill=WHITE)
    tw = 1 + .08 * math.sin(t * 6)
    glow(fr, cx, cy, 120 * k, (255, 220, 120), 150)
    d = fr.d
    d.polygon(star_poly(cx, cy, 62 * k * tw, 24 * k, 8), fill=STAR, outline=INK)
    d.ellipse((cx - 12 * k, cy - 12 * k, cx + 12 * k, cy + 12 * k), fill=WHITE)

def throne(cx, base, s=1.0, seed=401):
    sk_ = Sketch(wobble=1.0, seed=seed)
    sk_.shape([(cx - 150 * s, base - 330 * s), (cx + 150 * s, base - 330 * s), (cx + 170 * s, base - 120 * s), (cx - 170 * s, base - 120 * s)], fill=RED, col=INK, w=5)
    sk_.shape(ellipse_pts(cx, base - 340 * s, 150 * s, 60 * s, 180, 360, n=16), fill=GOLD, col=INK, w=5)
    sk_.shape([(cx - 200 * s, base - 130 * s), (cx + 200 * s, base - 130 * s), (cx + 200 * s, base - 60 * s), (cx - 200 * s, base - 60 * s)], fill=GOLD, col=INK, w=5)
    for sx in (-1, 1): sk_.shape(ellipse_pts(cx + sx * 170 * s, base - 30 * s, 30 * s, 34 * s), fill=GOLD, col=INK, w=4, cost=6)
    for i in range(7): sk_.dot(cx - 120 * s + i * 40 * s, base - 95 * s, 8 * s, RED, cost=2)
    return sk_

def prince(cx, cy, s, seed=411, sad=False):
    """Little Dhruv: Ep 8 boy body + a small gold crown over the bun."""
    sk_ = boy(cx, cy, s, seed, sad=sad)
    cr = [(cx - 36 * s, cy - 60 * s), (cx + 36 * s, cy - 60 * s), (cx + 30 * s, cy - 118 * s), (cx + 12 * s, cy - 92 * s),
          (cx, cy - 128 * s), (cx - 12 * s, cy - 92 * s), (cx - 30 * s, cy - 118 * s)]
    sk_.shape(cr, fill=GOLD, col=INK, w=max(2, int(4 * s)))
    sk_.dot(cx, cy - 78 * s, 6 * s, RED)
    return sk_

def narada(cx, cy, s, seed=421):
    """Narada: fair rishi, white-gold robe, top-knot, veena over the shoulder, khartal; no beard."""
    sk_ = Sketch(wobble=1.2, seed=seed)
    sk_.shape(ellipse_pts(cx, cy - 20 * s, 120 * s, 120 * s), fill=(236, 220, 170), col=INK, w=4)
    vx0, vy0, vx1, vy1 = cx - 170 * s, cy + 300 * s, cx + 150 * s, cy - 200 * s           # veena
    sk_.line([(vx0, vy0), (vx1, vy1)], WOOD, max(3, int(16 * s)))
    sk_.shape(ellipse_pts(vx0 + 20 * s, vy0 - 10 * s, 60 * s, 52 * s), fill=SAF, col=INK, w=4)
    sk_.shape(ellipse_pts(vx1 - 10 * s, vy1 + 20 * s, 40 * s, 36 * s), fill=SAF, col=INK, w=4)
    body = [(cx - 70 * s, cy + 80 * s), (cx + 70 * s, cy + 80 * s), (cx + 125 * s, cy + 360 * s), (cx - 125 * s, cy + 360 * s)]
    sk_.shape(body, fill=(246, 238, 214), col=INK, w=5)
    sk_.shape([(cx - 70 * s, cy + 80 * s), (cx - 10 * s, cy + 80 * s), (cx + 110 * s, cy + 330 * s), (cx + 60 * s, cy + 350 * s)], fill=SAF, col=INK, w=4)
    for sx in (-1, 1):
        arm = bez((cx + sx * 66 * s, cy + 95 * s), (cx + sx * 140 * s, cy + 150 * s), (cx + sx * 135 * s, cy + 220 * s), (cx + sx * 80 * s, cy + 245 * s), 16)
        sk_.line(arm, INK, int(32 * s)); sk_.line(arm, SKIN, int(22 * s))
    sk_.shape(ellipse_pts(cx, cy - 86 * s, 30 * s, 36 * s), fill=HAIR, col=INK, w=4)
    sk_.shape(ellipse_pts(cx, cy, 56 * s, 64 * s), fill=SKIN, col=INK, w=max(2, int(5 * s)))
    eye(sk_, cx - 22 * s, cy - 4 * s, s); eye(sk_, cx + 22 * s, cy - 4 * s, s)
    sk_.line([(cx, cy - 40 * s), (cx, cy - 20 * s)], RED, max(2, int(6 * s)))
    sk_.line(bez((cx - 12 * s, cy + 34 * s), (cx - 4 * s, cy + 40 * s), (cx + 4 * s, cy + 40 * s), (cx + 12 * s, cy + 34 * s), 6), RED, max(2, int(5 * s)))
    for i in range(9):
        a = math.pi * (.15 + .7 * i / 8); sk_.dot(cx + 58 * s * math.cos(a), cy + 110 * s + 60 * s * math.sin(a) * .7, 7 * s, (240, 240, 230), cost=3)
    return sk_

def tree(cx, base, s, seed):
    sk_ = Sketch(wobble=1.1, seed=seed)
    sk_.shape([(cx - 18 * s, base), (cx + 18 * s, base), (cx + 12 * s, base - 160 * s), (cx - 12 * s, base - 160 * s)], fill=TRUNK, col=INK, w=4)
    for i in range(7):
        a = -math.pi / 2 + (i - 3) * .45; r = 70 * s
        sk_.shape(leaf(cx + r * math.cos(a), base - 190 * s + r * math.sin(a) * .9, 80 * s, 34 * s, math.degrees(a)), fill=LEAFG if i % 2 else GRN, col=INK, w=3, cost=6)
    sk_.shape(ellipse_pts(cx, base - 200 * s, 40 * s, 40 * s), fill=GRN, col=INK, w=3, cost=6)
    return sk_

def vishnu(cx, cy, s, seed=431):
    """Four-armed folk Vishnu: blue skin, yellow pitambar, gold crown; upper arms hold chakra and conch (drawn in scene)."""
    sk_ = figure(cx, cy, s, BLUE, YEL, halo=GOLDL, seed=seed)
    for sx in (-1, 1):
        arm = bez((cx + sx * 66 * s, cy + 100 * s), (cx + sx * 160 * s, cy + 90 * s), (cx + sx * 190 * s, cy + 20 * s), (cx + sx * 190 * s, cy - 50 * s), 16)
        sk_.line(arm, INK, int(30 * s)); sk_.line(arm, BLUE, int(20 * s))
    for i in range(11):                                                                    # vanamala garland
        a = math.pi * (.12 + .76 * i / 10); sk_.dot(cx + 74 * s * math.cos(a), cy + 120 * s + 120 * s * math.sin(a) * .8, 10 * s, RED if i % 2 else SAF, cost=3)
    return sk_

def conch(d, cx, cy, r, ang=0):
    pts = []
    for i in range(30):
        u = i / 29; a = ang + u * 4.2; rr_ = r * (1 - .7 * u)
        pts.append((cx + rr_ * math.cos(a), cy + rr_ * math.sin(a) * .8))
    poly = [(cx - r, cy), (cx + r * .2, cy - r * .7), (cx + r * 1.3, cy - r * .15), (cx + r * 1.4, cy + r * .2), (cx + r * .2, cy + r * .7)]
    d.polygon(poly, fill=WHITE, outline=INK); d.line(pts, fill=INK, width=4)

def chakra(d, cx, cy, r, t):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD, outline=INK, width=4)
    for i in range(10):
        a = t * 6 + i * math.pi / 5
        d.polygon([(cx + r * math.cos(a), cy + r * math.sin(a)), (cx + (r + 16) * math.cos(a + .15), cy + (r + 16) * math.sin(a + .15)),
                   (cx + r * math.cos(a + .3), cy + r * math.sin(a + .3))], fill=SAF, outline=INK)
        d.line([(cx, cy), (cx + r * .9 * math.cos(a), cy + r * .9 * math.sin(a))], fill=INK, width=3)
    d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=RED, outline=INK)

def saptarishi(fr, t, t0, ox, oy, sc=1.0):
    """Big-Dipper (Saptarishi) dots drawn one by one, then a dashed pointer line to Dhruv Tara."""
    d = fr.d
    pts = [(0, 0), (60, 30), (120, 40), (180, 30), (230, 70), (300, 60), (300, -10)]
    pts = [(ox + x * sc, oy + y * sc) for x, y in pts]
    n = int(clamp((t - t0) / 1.2) * 7 + .999)
    if n > 1: d.line(pts[:n], fill=GOLDL, width=3)
    for (x, y) in pts[:n]: d.polygon(star_poly(x, y, 14, 6, 4), fill=WHITE, outline=INK)
    k = clamp((t - t0 - 1.3) / .8)
    if k > 0:
        (x0, y0), (x1, y1) = pts[4], pts[5]
        tx, ty = x1 + (x1 - x0) * 0 + 0, y1 - 210 * sc                        # pointer goes up from the two front stars
        ex, ey = lerp(x1, tx, k), lerp(y1, ty, k)
        for i in range(12):
            u0, u1 = i / 12, (i + .5) / 12
            if u0 > k: break
            d.line([(lerp(x1, tx, u0), lerp(y1, ty, u0)), (lerp(x1, tx, min(u1, k)), lerp(y1, ty, min(u1, k)))], fill=GOLDL, width=4)
        if k >= 1:
            glow(fr, tx, ty, 60, (255, 220, 120), 160); fr.d.polygon(star_poly(tx, ty, 34, 13, 8), fill=STAR, outline=INK)

SK = {}
def sk(key):
    if key in SK: return SK[key]
    def combo(*parts):
        out = Sketch(wobble=1.0, seed=3)
        for p in parts: out.ops += p.ops
        return out
    v = {"family": lambda: combo(throne(540, 820, .8, 441), king(540, 520, .55, IND, 442), devi(205, 600, .45, 443, robe=GRN), devi(875, 600, .45, 444, robe=RED)),
         "push": lambda: combo(throne(620, 820, .8, 451), king(620, 520, .55, IND, 452), devi(900, 600, .42, 453, robe=RED)),
         "dhruv_fall": lambda: prince(215, 740, .5, 461, sad=True),
         "mother": lambda: combo(devi(650, 560, .7, 481, robe=GRN), prince(300, 700, .55, 482, sad=True)),
         "narada": lambda: combo(narada(400, 580, .62, 491), prince(800, 720, .48, 492)),
         "trees": lambda: combo(*[tree(150 + i * 195, 1000, .7, 500 + i) for i in range(5)]),
         "tapas": lambda: boy(540, 600, .78, 511),
         "vishnu": lambda: combo(vishnu(560, 540, .6, 521), prince(200, 800, .38, 522)),
         }[key]()
    SK[key] = v; return v

def drawsk(fr, key, t, t0, dur, tipnib=False):
    tip = sk(key).draw(fr.d, prog(t, t0, dur))
    if tipnib and prog(t, t0, dur) < 1: nib(fr.d, tip, t)

def scene(fr, t, R):
    grp = {"cta": "hook", "loop": "hook"}
    compose(fr, t, R, draw, trans="ink", TR=.42, same=lambda a, b: grp.get(a, a) == grp.get(b, b))

def hook_frame(fr, t, h0, fast):
    write(fr, t, h0, "जो तारा कभी नहीं हिलता", (540, 340), HF(78, "y"), RED, dur=.5)
    k = eback(prog(t, h0 + .05, .45)) if fast else 1
    sky(fr, t, 540, 680, 280, k)
    if t > h0 + (.8 if fast else -3):
        write(fr, t, h0 + .8 if fast else h0 - 3, "वो कौन है?", (500, 1005), HF(84, "y"), RED, dur=.4, stroke=6)

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); t0 = L.t0; D = min(2.2, (L.t1 - t0) * .75)
    p = (t - t0) / max(.1, L.t1 - t0); mid = t0 + (L.t1 - t0) * .5
    if tag == "hook":
        hook_frame(fr, t, R.T("hook"), True)
    elif tag in ("cta", "loop"):
        hook_frame(fr, t, t0 - 3, False)
    elif tag == "family":
        drawsk(fr, "family", t, t0, D * .9, True)
        write(fr, t, t0 + .1, "राजा उत्तानपाद", (540, 340), HF(92, "y"), RED, dur=.6)
        if p > .45:
            write(fr, t, t0 + (L.t1 - t0) * .45, "सुनीति", (205, 860), HF(60, "y"), GRN, dur=.35, stroke=5)
            write(fr, t, t0 + (L.t1 - t0) * .55, "सुरुचि", (840, 860), HF(60, "y"), RED, dur=.35, stroke=5)
        if p > .75:
            hx, hy = 875, 470                                                       # small heart over Suruchi
            fr.d.polygon([(hx, hy + 28), (hx - 30, hy - 2), (hx - 22, hy - 22), (hx, hy - 10), (hx + 22, hy - 22), (hx + 30, hy - 2)], fill=RED, outline=INK)
    elif tag == "push":
        drawsk(fr, "push", t, t0 - 3, .1)
        write(fr, t, t0 + .1, "पिता की गोद", (540, 340), HF(96, "y"), RED, dur=.55)
        q = clamp((p - .45) / .25)
        if q <= 0:
            drawsk(fr, "dhruv_fall", t, t0, .6)
        else:
            sh = int(-25 * q)
            drawsk(fr, "dhruv_fall", t, t0 - 3, .1)
            for i in range(4):                                                     # pull / motion lines
                y = 700 + i * 40; fr.d.line([(330, y), (330 + 120 * q, y - 10)], fill=RED, width=8)
            fr.img = ImageChops.offset(fr.img, sh // 3, 0) if q < 1 else fr.img; fr.d = ImageDraw.Draw(fr.img)
            if p < .72: write(fr, t, t0 + (L.t1 - t0) * .5, "हटा दिया!", (480, 1010), HF(90, "y"), RED, dur=.4, stroke=6)
            else: card(fr, t, t0 + (L.t1 - t0) * .72, (130, 950, 890, 1045), ["\"भगवान से माँगो!\""], RED, 60)
    elif tag == "mother":
        glow(fr, 650, 650, 300 * prog(t, t0, .6), (250, 210, 120), 110)
        drawsk(fr, "mother", t, t0, D * .8, True)
        write(fr, t, t0 + .1, "माँ सुनीति", (540, 340), HF(100, "y"), GRN, dur=.55)
        for i in range(3):                                                         # tears
            q = ((t - t0) * .9 + i / 3) % 1
            fr.d.ellipse((282 - 6, 720 + 60 * q - 9, 282 + 6, 720 + 60 * q + 9), fill=BLUE)
        if p > .5: card(fr, t, mid, (180, 935, 860, 1040), ["विष्णु ही सहारा"], IND, 64)
    elif tag == "narada":
        drawsk(fr, "narada", t, t0, D * .85, True)
        write(fr, t, t0 + .1, "नारद मुनि", (540, 340), HF(100, "y"), RED, dur=.55)
        for i in range(3):
            q = ((t - t0) * .6 + i / 3) % 1
            nx, ny = 640 + i * 60, 560 - 150 * q                                    # drawn music notes from the veena
            fr.d.ellipse((nx - 14, ny - 10, nx + 14, ny + 10), fill=SAF, outline=INK, width=3); fr.d.line([(nx + 12, ny), (nx + 12, ny - 44)], fill=INK, width=4)
        if p > .55: card(fr, t, t0 + (L.t1 - t0) * .55, (160, 945, 880, 1045), ["लौट जाओ? नहीं!"], RED, 64)
    elif tag == "mantra":
        write(fr, t, t0 + .1, "नारद का मंत्र", (540, 340), HF(92, "y"), RED, dur=.55)
        card(fr, t, t0 + .25, (110, 440, 970, 700), ["ॐ नमो भगवते", "वासुदेवाय"], IND, 76)
        if p > .5:
            drawsk(fr, "trees", t, mid, (L.t1 - mid) * .7)
            write(fr, t, mid + .3, "मधुवन में तप", (480, 1005), HF(76, "y"), INK, dur=.5, stroke=6)
    elif tag == "tapas":
        drawsk(fr, "tapas", t, t0 - 3, .1)
        fr.d.line([(540, 878), (540, 948)], fill=INK, width=22); fr.d.line([(540, 878), (540, 948)], fill=SKIN, width=12)
        fr.d.ellipse((515, 940, 575, 962), fill=SKIN, outline=INK, width=4)
        for i, (lbl, col) in enumerate((("फल", RED), ("पत्ते", GRN), ("हवा", IND))):
            ts = t0 + (L.t1 - t0) * (.05 + i * .14)
            if t > ts: card(fr, t, ts, (110 + i * 290, 300, 380 + i * 290, 400), [lbl], col, 66)
        if p > .55:
            amp = 10 * (1 - clamp((p - .55) / .45) * .5)
            fr.img = ImageChops.offset(fr.img, int(amp * math.sin(t * 50)), int(amp * .6 * math.cos(t * 43))); fr.d = ImageDraw.Draw(fr.img)
            write(fr, t, t0 + (L.t1 - t0) * .58, "तीनों लोक काँपे!", (470, 1005), HF(80, "y"), RED, dur=.45, stroke=6)
    elif tag == "vishnu":
        glow(fr, 560, 560, 460 * prog(t, t0, .5), (180, 200, 250), 170)
        drawsk(fr, "vishnu", t, t0 + .05, D * .8)
        if p > .3:
            chakra(fr.d, 560 + 190 * .6 + 10, 540 - 50 * .6 - 40, 36, t)
            conch(fr.d, 560 - 190 * .6 - 20, 540 - 50 * .6 - 30, 30, 0)
        write(fr, t, t0 + .1, "विष्णु प्रकट!", (540, 340), HF(100, "y"), IND, dur=.5)
        if p > .6: card(fr, t, t0 + (L.t1 - t0) * .6, (330, 950, 880, 1045), ["शंख से छुआ"], IND, 64)
    elif tag == "boon":
        sky(fr, t, 540, 670, 280, eback(prog(t, t0, .5)), spin=1.6)
        write(fr, t, t0 + .1, "अटल स्थान", (540, 340), HF(100, "y"), RED, dur=.5)
        if p > .6: write(fr, t, t0 + (L.t1 - t0) * .6, "ध्रुव तारा!", (500, 1005), HF(90, "y"), RED, dur=.45, stroke=6)
    elif tag == "date":
        k = eback(prog(t, t0 + .1, .35))
        fr.d.rounded_rectangle((120, 400, 960, 400 + 620 * k), 26, fill=CREAM, outline=INK, width=6)
        fr.d.rectangle((120, 400, 960, 490), fill=IND, outline=INK, width=6)
        for x in (240, 840): fr.d.ellipse((x - 16, 380, x + 16, 412), fill=GOLD, outline=INK, width=4)
        if k > .9:
            fr.text((540, 445), "आज रात, उत्तर दिशा देखो", HF(54, "b"), CREAM, anchor="mm")
            fr.d.rounded_rectangle((170, 520, 910, 870), 20, fill=NIGHT, outline=INK, width=5)
            saptarishi(fr, t, t0 + .5, 330, 790, 1.0)
            if p > .55:
                fr.text((540, 920), "सप्तर्षि की सीध में", HF(52, "b"), INK, anchor="mm")
                fr.text((540, 980), "ध्रुव तारा", HF(60, "y"), RED, anchor="mm")

PREVIEW_STYLE = dict(fg=CREAM, hi=GOLDL, bg=(43, 27, 18, 230), fontfile=HFP("b"), size=56, lh=70, maxchars=26)

def build(out):
    A.STYLES["katha"] = dict(bpm=72, prog=[50, 53, 48, 50], q=[0, 7, 12, 14], lead="pluck", drums="soft")
    R = Reel(NAME, "katha", LN.KATHA9, tone="warm", seed=16)
    R.cap_style.update(PREVIEW_STYLE); R.nat_speed = float(os.environ.get("NAT_SPEED", "1.3"))
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="ज़िद्दी दोस्त को भेजो", icon="send", at=round(dur * .38, 2), bg=RED, fg=CREAM, fontfile=HFP("b"))
    R.cta = dict(at=R.T("cta"), icon="send", head="ये कहानी भेजो", body="उस ज़िद्दी दोस्त को\nजो कभी हार\nनहीं मानता…", bg=CREAM, acc=RED, fg=INK,
                 fontfile=HFP("b"), until=R.T("loop") - .05)
    tags = ["family", "push", "mother", "narada", "mantra", "tapas", "vishnu", "boon", "date", "cta", "loop"]
    stills = sorted([.4, 1.2] + [R.T(x) + .9 for x in tags] + [R.line(x).t1 - .2 for x in tags[:9]]
                    + [R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
