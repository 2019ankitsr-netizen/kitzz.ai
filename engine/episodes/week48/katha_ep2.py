"""Dev Katha · Ep 2 · "Ekadashi asal mein ek Devi hain?" (Utpanna Ekadashi) — STYLE: Kalamkari Ink (approved 9 Nov 2026).
Copies the Ep 1 look: everything draws itself stroke by stroke in dark-brown ink on cream paper, flat folk fills,
quill nib on headlines, ink-bleed transitions, scalloped borders outside the safe zone. Original folk figures only.
Legend per the Utpanna Ekadashi vrat katha (phrased "कथा के अनुसार / मान्यता है").
Utpanna Ekadashi: Friday 4 Dec 2026 (Drik Panchang + Astrotalk, checked 30 Nov 2026)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
from drawon import Sketch, ellipse_pts, bez, leaf
import lines_katha2 as LN
import audio as A
from katha_ep1 import (BGI, INK, RED, SAF, GOLD, GOLDL, IND, DIND, GRN, SKIN, CREAM, BLUE,
                       eye, head, figure, nib, write, glow, flames)

NAME = "DevKatha_Ep02_UtpannaEkadashi"
DGRN = (46, 84, 52); PINK = (214, 96, 120); SKY = (236, 214, 168)

# ---------------------------------------------------------------- new folk motifs
def devi_head(sk, cx, cy, s, skin=SKIN, closed=False):
    """Devi: long dark hair behind, crown, big earrings, bindi, nath."""
    sk.shape([(cx - 70 * s, cy - 40 * s), (cx + 70 * s, cy - 40 * s), (cx + 95 * s, cy + 170 * s), (cx - 95 * s, cy + 170 * s)], fill=INK, col=INK, w=4)
    sk.shape(ellipse_pts(cx, cy, 54 * s, 62 * s), fill=skin, col=INK, w=max(2, int(5 * s)))
    cr = [(cx - 50 * s, cy - 44 * s), (cx + 50 * s, cy - 44 * s), (cx + 40 * s, cy - 120 * s), (cx + 18 * s, cy - 100 * s),
          (cx, cy - 165 * s), (cx - 18 * s, cy - 100 * s), (cx - 40 * s, cy - 120 * s)]
    sk.shape(cr, fill=GOLD, col=INK, w=max(2, int(5 * s)))
    for k in range(3): sk.dot(cx - 22 * s + k * 22 * s, cy - 66 * s, 6 * s, RED)
    if closed:
        for sx in (-1, 1): sk.line(bez((cx + sx * 36 * s, cy), (cx + sx * 28 * s, cy + 10 * s), (cx + sx * 14 * s, cy + 10 * s), (cx + sx * 6 * s, cy), 8), INK, max(2, int(5 * s)))
    else:
        eye(sk, cx - 22 * s, cy - 2 * s, s); eye(sk, cx + 22 * s, cy - 2 * s, s)
    sk.dot(cx, cy - 30 * s, 8 * s, RED)                                             # bindi
    for sx in (-1, 1): sk.shape(ellipse_pts(cx + sx * 58 * s, cy + 30 * s, 12 * s, 18 * s), fill=GOLD, col=INK, w=3, cost=8)
    sk.line(bez((cx - 12 * s, cy + 38 * s), (cx - 4 * s, cy + 46 * s), (cx + 4 * s, cy + 46 * s), (cx + 12 * s, cy + 38 * s), 6), RED, max(2, int(5 * s)))

def devi(cx, cy, s, seed=11, weapon=True):
    sk = Sketch(wobble=1.2, seed=seed)
    for i in range(20):                                                              # flame aura
        a = i / 20 * 2 * math.pi; r = 160 * s
        sk.shape(leaf(cx + r * math.cos(a), cy - 10 * s + r * math.sin(a), 74 * s, 34 * s, math.degrees(a)), fill=SAF if i % 2 else GOLD, col=INK, w=3, cost=8)
    sk.shape(ellipse_pts(cx, cy - 10 * s, 125 * s, 125 * s), fill=GOLDL, col=INK, w=4)
    body = [(cx - 66 * s, cy + 80 * s), (cx + 66 * s, cy + 80 * s), (cx + 140 * s, cy + 370 * s), (cx - 140 * s, cy + 370 * s)]
    sk.shape(body, fill=RED, col=INK, w=5)
    sk.shape([(cx - 66 * s, cy + 80 * s), (cx + 20 * s, cy + 80 * s), (cx + 120 * s, cy + 300 * s), (cx + 60 * s, cy + 320 * s)], fill=SAF, col=INK, w=4)   # pallu
    for k in range(6): sk.dot(cx - 115 * s + k * 46 * s, cy + 350 * s, 8 * s, GOLD)
    for sx in (-1, 1):
        arm = bez((cx + sx * 62 * s, cy + 95 * s), (cx + sx * 150 * s, cy + 140 * s), (cx + sx * 160 * s, cy + 60 * s), (cx + sx * 150 * s, cy + 10 * s), 16)
        sk.line(arm, INK, int(30 * s)); sk.line(arm, SKIN, int(20 * s))
        for b in range(3): sk.line([(cx + sx * 140 * s, cy + (55 + b * 12) * s), (cx + sx * 165 * s, cy + (52 + b * 12) * s)], GOLD, max(2, int(6 * s)))
    if weapon:                                                                       # khadga (sword) raised in right hand
        x, y = cx + 150 * s, cy + 10 * s
        sk.shape([(x - 10 * s, y), (x + 10 * s, y), (x + 14 * s, y - 230 * s), (x, y - 265 * s), (x - 14 * s, y - 230 * s)], fill=(225, 225, 215), col=INK, w=4)
        sk.line([(x - 34 * s, y - 4 * s), (x + 34 * s, y - 4 * s)], GOLD, int(12 * s))
        x2 = cx - 150 * s                                                            # lotus in left hand
        for a in (-40, 0, 40): sk.shape(leaf(x2 + a * .6 * s, y - 40 * s, 70 * s, 30 * s, 90 + a), fill=PINK, col=INK, w=3, cost=8)
    devi_head(sk, cx, cy, s)
    return sk

def horns(sk, cx, cy, s):
    for sx in (-1, 1):
        sk.shape(bez((cx + sx * 40 * s, cy - 40 * s), (cx + sx * 90 * s, cy - 90 * s), (cx + sx * 100 * s, cy - 150 * s), (cx + sx * 70 * s, cy - 190 * s), 12)
                 + bez((cx + sx * 70 * s, cy - 190 * s), (cx + sx * 75 * s, cy - 130 * s), (cx + sx * 50 * s, cy - 90 * s), (cx + sx * 20 * s, cy - 60 * s), 12),
                 fill=(240, 232, 210), col=INK, w=4)

def mura(cx, cy, s, seed=21, club=True):
    sk = Sketch(wobble=1.4, seed=seed); skin = DGRN
    body = [(cx - 95 * s, cy + 80 * s), (cx + 95 * s, cy + 80 * s), (cx + 150 * s, cy + 360 * s), (cx - 150 * s, cy + 360 * s)]
    sk.shape(body, fill=DIND, col=INK, w=6)
    sk.shape([(cx - 118 * s, cy + 230 * s), (cx + 118 * s, cy + 230 * s), (cx + 124 * s, cy + 262 * s), (cx - 124 * s, cy + 262 * s)], fill=SAF, col=INK, w=4)   # belt
    for k in range(5): sk.dot(cx - 96 * s + k * 48 * s, cy + 246 * s, 7 * s, RED)
    for sx in (-1, 1):
        arm = bez((cx + sx * 90 * s, cy + 100 * s), (cx + sx * 170 * s, cy + 150 * s), (cx + sx * 175 * s, cy + 230 * s), (cx + sx * 120 * s, cy + 260 * s), 16)
        sk.line(arm, INK, int(40 * s)); sk.line(arm, skin, int(28 * s))
    if club:
        x = cx + 175 * s
        sk.shape([(x - 14 * s, cy + 290 * s), (x + 14 * s, cy + 290 * s), (x + 40 * s, cy - 60 * s), (x - 40 * s, cy - 60 * s)], fill=(120, 72, 40), col=INK, w=5)
        for k in range(4): sk.dot(x - 20 * s + (k % 2) * 40 * s, cy - 20 * s + k * 40 * s, 8 * s, GOLD)
    horns(sk, cx, cy, s)
    sk.shape(ellipse_pts(cx, cy, 66 * s, 70 * s), fill=skin, col=INK, w=max(2, int(6 * s)))
    for sx in (-1, 1):
        sk.line([(cx + sx * 40 * s, cy - 34 * s), (cx + sx * 10 * s, cy - 18 * s)], INK, max(2, int(9 * s)))
        eye(sk, cx + sx * 26 * s, cy - 2 * s, s, fierce=True)
    sk.shape([(cx - 34 * s, cy + 30 * s), (cx + 34 * s, cy + 30 * s), (cx + 24 * s, cy + 50 * s), (cx - 24 * s, cy + 50 * s)], fill=RED, col=INK, w=4)
    for sx in (-1, 1): sk.shape([(cx + sx * 26 * s, cy + 30 * s), (cx + sx * 20 * s, cy + 58 * s), (cx + sx * 14 * s, cy + 30 * s)], fill=(250, 250, 240), col=INK, w=2, cost=6)
    return sk

def vishnu(cx, cy, s, seed=4, closed=False, chakra=True):
    sk = figure(cx, cy, s, BLUE, (226, 178, 52), halo=GOLDL, seed=seed)
    if closed:                                                                       # cover open eyes with closed lids
        for sx in (-1, 1):
            sk.shape(leaf(cx + sx * 22 * s, cy - 2 * s, 44 * s, 22 * s, 0), fill=BLUE, col=BLUE, w=2, cost=4)
            sk.line(bez((cx + sx * 40 * s, cy - 2 * s), (cx + sx * 30 * s, cy + 10 * s), (cx + sx * 14 * s, cy + 10 * s), (cx + sx * 4 * s, cy - 2 * s), 8), INK, max(2, int(5 * s)))
    if chakra:
        x, y = cx - 150 * s, cy + 40 * s
        sk.shape(ellipse_pts(x, y, 48 * s, 48 * s), fill=GOLD, col=INK, w=4)
        for i in range(8):
            a = i / 8 * 2 * math.pi; sk.line([(x, y), (x + 44 * s * math.cos(a), y + 44 * s * math.sin(a))], INK, 3)
        sk.dot(x, y, 10 * s, RED)
    return sk

def shiva(cx, cy, s, seed=31):
    sk = figure(cx, cy, s, (150, 170, 190), (120, 84, 52), halo=(220, 228, 236), trishul=True, seed=seed)
    sk.shape(ellipse_pts(cx + 30 * s, cy - 150 * s, 26 * s, 12 * s, 200, 340), col=(250, 250, 240), w=max(2, int(8 * s)), fill=None)   # moon
    return sk

def cave(seed=41):
    sk = Sketch(wobble=1.0, seed=seed)
    sk.shape([(70, 1080), (160, 560), (330, 380), (540, 300), (760, 390), (920, 560), (1010, 1080)], fill=(168, 136, 98), col=INK, w=6)
    sk.shape([(240, 1080), (260, 760), (380, 580), (540, 530), (700, 580), (820, 760), (840, 1080)], fill=(60, 44, 34), col=INK, w=6)
    for (x, y) in ((160, 640), (900, 650), (230, 900), (870, 920)):
        sk.line(bez((x - 30, y), (x - 10, y - 20), (x + 10, y - 20), (x + 30, y), 8), INK, 4)
    for x in (110, 960):                                                             # Himalayan snow caps
        sk.shape([(x - 60, 560 if x < 500 else 560), (x, 470), (x + 60, 560)], fill=(250, 250, 245), col=INK, w=4, cost=10)
    sk.shape([(470, 300), (540, 240), (610, 300)], fill=(250, 250, 245), col=INK, w=4, cost=10)
    for k in range(3): sk.line([(90, 1090 + k * 16), (990, 1090 + k * 16)], INK, 3)
    return sk

def stars_moon(d, t, cx=840, cy=380):
    """Ekadashi moon: a waning moon (11th tithi) with a few twinkling stars."""
    d.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=(250, 244, 222), outline=INK, width=5)
    d.ellipse((cx - 30, cy - 78, cx + 110, cy + 62), fill=SKY)
    for i, (x, y) in enumerate(((200, 330), (300, 420), (650, 320), (980, 450))):
        r = 10 + 4 * math.sin(t * 6 + i)
        d.polygon([(x, y - r * 2), (x + r * .6, y), (x, y + r * 2), (x - r * .6, y)], fill=GOLD, outline=INK)

def thali(d, t, cx=540, cy=760):
    d.ellipse((cx - 300, cy - 70, cx + 300, cy + 90), fill=GOLD, outline=INK, width=6)
    d.ellipse((cx - 250, cy - 45, cx + 250, cy + 65), fill=GOLDL, outline=INK, width=4)
    d.chord((cx - 56, cy - 30, cx + 56, cy + 34), 0, 180, fill=RED, outline=INK, width=4)      # diya
    d.polygon(leaf(cx, cy - 34, 64 * (1 + .15 * math.sin(t * 14)), 28, 90), fill=SAF, outline=INK)
    for i, (x, y) in enumerate(((cx - 180, cy + 10), (cx - 120, cy + 30), (cx + 140, cy + 20), (cx + 200, cy - 5))):
        d.ellipse((x - 26, y - 22, x + 26, y + 22), fill=(SAF, RED, (230, 200, 70), GRN)[i], outline=INK, width=3)
    for a in range(5):                                                               # tulsi sprig
        d.polygon(leaf(cx - 60 + a * 30, cy - 70 - (a % 2) * 16, 40, 18, 60 + a * 15), fill=GRN, outline=INK)

SK = {}
def sk(key):
    if key in SK: return SK[key]
    v = {"mura_big": lambda: mura(540, 640, 1.05),
         "shiva": lambda: shiva(300, 640, .72),
         "vishnu_r": lambda: vishnu(790, 640, .72, chakra=False),
         "vishnu_w": lambda: vishnu(290, 660, .72),
         "mura_w": lambda: mura(800, 660, .74, seed=22),
         "cave": lambda: cave(),
         "vishnu_sleep": lambda: vishnu(540, 760, .62, closed=True, chakra=False, seed=5),
         "devi_big": lambda: devi(540, 690, 1.0),
         "devi_l": lambda: devi(330, 700, .72, seed=12),
         "vishnu_name": lambda: vishnu(780, 700, .68, seed=6, chakra=True),
         "devi_name": lambda: devi(300, 700, .68, seed=13, weapon=False),
         }[key]()
    SK[key] = v; return v

def drawsk(fr, key, t, t0, dur, tipnib=False):
    tip = sk(key).draw(fr.d, prog(t, t0, dur))
    if tipnib and prog(t, t0, dur) < 1: nib(fr.d, tip, t)

def dim(fr, a=150, col=(30, 20, 30)):
    ov = Image.new("RGBA", (W, H), col + (a,)); fr.img = Image.alpha_composite(fr.img.convert("RGBA"), ov).convert("RGB"); fr.d = ImageDraw.Draw(fr.img)

def scene(fr, t, R):
    compose(fr, t, R, draw, trans="ink", TR=.42, same=lambda a, b: {"cta": "hook", "loop": "hook"}.get(a, a) == {"cta": "hook", "loop": "hook"}.get(b, b))

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); t0 = L.t0; D = min(2.2, (L.t1 - t0) * .75)
    if tag in ("hook", "cta", "loop"):
        h0 = R.T("hook") if tag == "hook" else t0 - 2
        write(fr, t, h0, "एकादशी = देवी?", (540, 395), HF(100, "y"), RED, dur=.6)
        k = prog(t, h0 + .1, .4)
        if k > 0: glow(fr, 540, 760, 330 * k, (240, 170, 60), 130)
        drawsk(fr, "devi_big", t, h0, .9 if tag == "hook" else .01)
        if tag == "hook" and t > h0 + 1.6:                                           # "11" tithi marker
            fr.d.ellipse((800, 470, 960, 630), fill=CREAM, outline=INK, width=6); fr.text((880, 552), "11", HF(96, "y"), RED, anchor="mm")
    elif tag == "mura":
        k = prog(t, t0, D)
        if k > .2: glow(fr, 540, 650, 360 * k, (90, 40, 40), 120)
        drawsk(fr, "mura_big", t, t0, D, True)
        write(fr, t, t0 + D * .7, "मुर दैत्य", (540, 975), HF(96, "y"), RED, dur=.6, stroke=6)
        for i in range(3):                                                           # devas fleeing (tiny haloes flying off)
            tt = t0 + D * .5 + i * .25
            if t > tt:
                a = (t - tt) * 260; x, y = 160 + i * 40 - a * .6, 330 + i * 70 - a * .2
                if x > 70: fr.d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=GOLDL, outline=INK, width=4); fr.d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=SKIN, outline=INK, width=3)
    elif tag == "gods":
        drawsk(fr, "shiva", t, t0, D * .8, True); drawsk(fr, "vishnu_r", t, t0 + D * .5, D * .8)
        if t > t0 + D * .7:
            k = eout(prog(t, t0 + D * .7, .6)); x1 = 430 + 230 * k
            fr.d.line((430, 560, x1, 560), fill=RED, width=14)
            if k > .95: fr.d.polygon([(x1 + 10, 560), (x1 - 34, 530), (x1 - 34, 590)], fill=RED, outline=INK)
        write(fr, t, t0 + D * .9, "जाओ, विष्णु के पास", (540, 975), HF(70, "y"), INK, dur=.8, stroke=6)
    elif tag == "war":
        drawsk(fr, "vishnu_w", t, t0, D * .7, True); drawsk(fr, "mura_w", t, t0 + .2, D * .7)
        if t > t0 + D * .6:
            ph = (t * 5) % 1; cx, cy = 545, 620
            for i in range(12):
                a = i / 12 * 2 * math.pi + t; r1, r2 = 30 + 40 * ph, 90 + 70 * ph
                fr.d.line((cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + r2 * math.cos(a), cy + r2 * math.sin(a)), fill=(SAF, GOLD)[i % 2], width=8)
        if t > t0 + D * .8:
            write(fr, t, t0 + D * .8, "हज़ारों साल", (540, 975), HF(88, "y"), RED, dur=.6, stroke=6)
    elif tag in ("cave", "sneak"):
        if tag == "cave": drawsk(fr, "cave", t, t0, D * .6)
        else: sk("cave").draw(fr.d, 1)
        stars_moon(fr.d, t)
        if tag == "cave": drawsk(fr, "vishnu_sleep", t, t0 + D * .4, D * .7)
        else: sk("vishnu_sleep").draw(fr.d, 1)
        for i in range(3):                                                           # sleep breath rings (no text "Z")
            ph = ((t - t0) * .7 + i / 3) % 1
            r = 40 + 120 * ph; fr.d.ellipse((540 - r, 560 - r * .4, 540 + r, 560 + r * .4), outline=GOLDL, width=max(1, int(6 * (1 - ph))))
        if tag == "cave":
            write(fr, t, t0 + D * .8, "योग-निद्रा", (540, 975), HF(92, "y"), CREAM, dur=.6, stroke=8, scol=INK)
        else:
            dim(fr, int(120 * prog(t, t0, .6)))
            k = eout(prog(t, t0 + .2, (L.t1 - t0) * .8)); mx = lerp(1180, 800, k)
            m = mura(mx, 720, .6, seed=23); m.draw(fr.d, 1)
            if k > .3:
                for i in range(2): fr.d.ellipse((mx - 16 + i * 32 - 9, 718 - 9, mx - 16 + i * 32 + 9, 718 + 9), fill=(255, 60, 40))
    elif tag == "devi":
        sk("vishnu_sleep").draw(fr.d, 1) if t < t0 + .3 else None
        k = prog(t, t0, D)
        glow(fr, 540, 700, 480 * k, (255, 200, 90), 170)
        for i in range(24):                                                          # light rays
            a = i / 24 * 2 * math.pi + t * .4; r1, r2 = 200 * k, 520 * k
            fr.d.line((540 + r1 * math.cos(a), 700 + r1 * math.sin(a), 540 + r2 * math.cos(a), 700 + r2 * math.sin(a)), fill=GOLDL, width=6)
        drawsk(fr, "devi_big", t, t0 + .2, D, True)
    elif tag == "slay":
        ph = prog(t, t0, (L.t1 - t0))
        drawsk(fr, "devi_l", t, t0 - 5, .1)
        for i in range(4):                                                           # hunkar sound rings
            q = ((t - t0) * 1.4 + i / 4) % 1
            r = 120 + 520 * q; fr.d.arc((330 - r * .3, 560 - r, 330 + r * 1.3, 560 + r), -50, 50, fill=(SAF, RED)[i % 2], width=max(2, int(14 * (1 - q))))
        if ph < .75:
            mo = mura(820, 700, .55 * (1 - .5 * ph), seed=24, club=False)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); mo.draw(ImageDraw.Draw(lay), 1)
            a = lay.getchannel("A").point(lambda v: int(v * max(0, 1 - ph / .75)))
            lay.putalpha(a); fr.img = Image.alpha_composite(fr.img.convert("RGBA"), lay).convert("RGB"); fr.d = ImageDraw.Draw(fr.img)
        else:
            for i in range(14):
                a = i / 14 * 2 * math.pi; fr.d.ellipse((820 + 150 * math.cos(a) - 8, 720 + 150 * math.sin(a) - 8, 820 + 150 * math.cos(a) + 8, 720 + 150 * math.sin(a) + 8), fill=GOLD)
        write(fr, t, t0 + .5, "हुंकार!", (540, 975), HF(100, "y"), RED, dur=.5, stroke=6)
    elif tag == "name":
        drawsk(fr, "devi_name", t, t0, D * .6); drawsk(fr, "vishnu_name", t, t0 + .3, D * .6, True)
        p = (t - t0) / max(.1, L.t1 - t0)
        if p > .55:
            fr.d.rounded_rectangle((170, 940, 870, 1050), 30, fill=RED, outline=INK, width=6)
            write(fr, t, t0 + (L.t1 - t0) * .55, "नाम: एकादशी", (520, 992), HF(80, "y"), CREAM, dur=.9)
    elif tag == "boon":
        stars_moon(fr.d, t, 860, 400)
        k = prog(t, t0, .6)
        if k > 0: glow(fr, 540, 760, 360 * k, (250, 190, 80), 120)
        thali(fr.d, t)
        write(fr, t, t0 + .4, "व्रत का वरदान", (540, 975), HF(88, "y"), RED, dur=.8, stroke=6)
    elif tag == "date":
        sk("devi_l").draw(fr.d, 1)
        p = (t - t0) / max(.1, L.t1 - t0)
        k = eback(prog(t, t0 + .2, .35))
        box = (520, 410, 960, 410 + 520 * k)
        fr.d.rounded_rectangle(box, 26, fill=CREAM, outline=INK, width=6)
        fr.d.rectangle((520, 410, 960, 480), fill=RED, outline=INK, width=6)
        if k > .9:
            fr.text((740, 446), "उत्पन्ना एकादशी", HF(48, "b"), CREAM, anchor="mm")
            if p > .35:
                fr.text((740, 580), "शुक्रवार", HF(72, "y"), INK, anchor="mm")
                fr.text((740, 700), "4 दिसंबर", HF(88, "y"), RED, anchor="mm")
                fr.text((740, 820), "2026", HF(56, "b"), INK, anchor="mm")

def build(out):
    A.STYLES["katha"] = dict(bpm=72, prog=[50, 50, 53, 48], q=[0, 7, 12, 14], lead="pluck", drums="soft")
    R = Reel(NAME, "katha", LN.KATHA2, tone="warm", seed=5)
    R.cap_style.update(PREVIEW_STYLE); R.nat_speed = 1.15
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="व्रत वाले दोस्त को भेजो", icon="send", at=round(dur * .38, 2), bg=RED, fg=CREAM, fontfile=HFP("b"))
    R.cta = dict(at=R.T("cta"), icon="send", head="ये कहानी भेजो", body="एकादशी व्रत वाले\nदोस्त को… और पूछो:\nएकादशी कौन हैं?", bg=CREAM, acc=RED, fg=INK,
                 fontfile=HFP("b"), until=R.T("loop") - .05)
    tags = ["mura", "war", "cave", "sneak", "devi", "slay", "name", "boon", "date", "cta", "loop"]
    stills = sorted([.4, 1.2] + [R.T(x) + .9 for x in tags] + [R.line(x).t1 - .2 for x in ("war", "sneak", "slay", "name", "date")]
                    + [R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

PREVIEW_STYLE = dict(fg=CREAM, hi=GOLDL, bg=(43, 27, 18, 230), fontfile=HFP("b"), size=56, lh=70, maxchars=26)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
