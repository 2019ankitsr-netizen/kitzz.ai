"""Dev Katha · Ep 11 · "Ganga dharti par utrin, to Shiv ne unhe jataon mein kyon rok liya?" (Ganga Avataran / Bhagirath, card: Gangasagar
on Makar Sankranti) — STYLE: Kalamkari Ink (approved 9 Nov 2026). Copies the Ep 1-10 look: everything draws itself stroke by stroke in
dark-brown ink on cream paper, flat folk fills, quill nib on headlines, ink-bleed transitions, scalloped borders outside the safe zone.
Original folk figures only. New motifs: Shiva with a fan of matted jata coils that catch a falling river ribbon, wave-curl river bands,
an Ashvamedha horse with a pennant, Indra leading it into a dark Patala, a cross-section of earth layers with rows of tiny diggers and
spades, Kapil Muni's opening eyes with a ring of fire, grey ash mounds with smoke curls, three fading crowned generations under an
hourglass, Bhagirath on one leg in tapasya, a four-faced Brahma with a lotus, a flood wave tipping little huts, and Bhagirath's chariot
leading the river to the sea while freed souls rise as lights."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageChops
from kit import *                      # noqa: F401,F403
from drawon import Sketch, ellipse_pts, bez, leaf
import lines_katha11 as LN
import audio as A
from katha_ep1 import (BGI, INK, RED, SAF, GOLD, GOLDL, IND, DIND, GRN, SKIN, CREAM, BLUE,
                       eye, head, figure, nib, write, glow, flames)
from katha_ep2 import shiva
from katha_ep4 import king
from katha_ep5 import moon, crown
from katha_ep6 import horse, chariot, cross, HORSE
from katha_ep7 import card, sadhu, hut, WOOD, WHITE, ASH, WATER
from katha_ep8 import SAND
from katha_ep9 import NIGHT, star_poly

NAME = "DevKatha_Ep11_GangaBhagirath"
HAIR = (66, 40, 26); EARTH = [(196, 150, 96), (170, 120, 74), (140, 96, 60)]; PATALA = (40, 30, 46); LOTUS = (226, 120, 140)
WAVE = (60, 120, 190); FOAM = (236, 244, 250)

# ---------------------------------------------------------------- new folk motifs
def jata(cx, cy, s, seed=701):
    """Fan of matted locks above Shiva's head: thick brown coils, each ending in a little spiral."""
    sk_ = Sketch(wobble=1.0, seed=seed)
    for i in range(9):
        a = math.radians(200 + i * 17.5); L = (230 + 40 * (i % 2)) * s
        x1, y1 = cx + L * math.cos(a), cy - 120 * s + L * math.sin(a) * .8
        pts = bez((cx, cy - 120 * s), (cx + .4 * L * math.cos(a) - 30 * s, cy - 120 * s + .5 * L * math.sin(a)),
                  (cx + .8 * L * math.cos(a) + 30 * s, cy - 120 * s + .7 * L * math.sin(a)), (x1, y1), 14)
        sk_.line(pts, INK, max(3, int(30 * s))); sk_.line(pts, HAIR, max(2, int(20 * s)))
        sk_.shape(ellipse_pts(x1, y1, 24 * s, 24 * s), fill=HAIR, col=INK, w=4, cost=5)
    return sk_

def river(d, path, w, t, col=WAVE, curls=True):
    """Wavy river band along a polyline path (list of (x,y)), with white wave curls drifting along it."""
    if len(path) < 2: return
    left, right = [], []
    for i, (x, y) in enumerate(path):
        x2, y2 = path[min(i + 1, len(path) - 1)]; x0, y0 = path[max(i - 1, 0)]
        dx, dy = x2 - x0, y2 - y0; n = math.hypot(dx, dy) or 1
        ww = w * (1 + .12 * math.sin(i * .9 + t * 4))
        left.append((x - dy / n * ww / 2, y + dx / n * ww / 2)); right.append((x + dy / n * ww / 2, y - dx / n * ww / 2))
    d.polygon(left + right[::-1], fill=col, outline=INK)
    d.line(left, fill=INK, width=4); d.line(right, fill=INK, width=4)
    if curls:
        for i in range(1, len(path) - 1, 2):
            x, y = path[i]; ph = t * 5 + i
            d.arc((x - w * .22, y - w * .14, x + w * .22, y + w * .14), 180 + 40 * math.sin(ph), 360, fill=FOAM, width=4)

def fall_path(x0, y0, x1, y1, n=18, sway=40, t=0):
    return [(lerp(x0, x1, i / (n - 1)) + sway * math.sin(i * .6 + t * 3), lerp(y0, y1, i / (n - 1))) for i in range(n)]

def ash_mound(d, x, y, r, t, k=1.0):
    if k <= 0: return
    d.pieslice((x - r, y - r * .8 * k, x + r, y + r * .8 * k), 180, 360, fill=ASH, outline=INK, width=4)
    for j in range(3):                                                        # smoke curls
        q = ((t * .5 + j / 3 + x / 900) % 1)
        yy = y - r * .8 * k - 20 - 140 * q
        d.arc((x - 20 + 16 * math.sin(q * 6 + j), yy - 16, x + 20 + 16 * math.sin(q * 6 + j), yy + 16), 0, 230, fill=(150, 146, 150), width=4)

def digger(d, x, y, s, t, ph):
    d.ellipse((x - 14 * s, y - 50 * s, x + 14 * s, y - 22 * s), fill=SKIN, outline=INK, width=3)
    d.polygon([(x - 18 * s, y - 20 * s), (x + 18 * s, y - 20 * s), (x + 24 * s, y + 20 * s), (x - 24 * s, y + 20 * s)], fill=RED, outline=INK)
    a = .6 * math.sin(t * 8 + ph)
    hx, hy = x + 30 * s * math.cos(a), y + 30 * s * math.sin(a)
    d.line([(x + 10 * s, y - 10 * s), (hx, hy)], fill=INK, width=max(2, int(5 * s)))
    d.polygon([(hx - 8 * s, hy), (hx + 8 * s, hy), (hx, hy + 16 * s)], fill=GOLD, outline=INK)

def earth_layers(d, y0, k):
    for i, c in enumerate(EARTH):
        yy = y0 + i * 120 * k
        d.rectangle((70, yy, 1010, yy + 120 * k), fill=c, outline=INK, width=4)
        for j in range(8): d.ellipse((110 + j * 115 + (i % 2) * 50 - 8, yy + 50 * k - 6, 110 + j * 115 + (i % 2) * 50 + 8, yy + 50 * k + 6), fill=INK)

def pennant_horse(sk_, cx, cy, s, flip=1):
    horse(sk_, cx, cy, s, flip)
    px = cx + 10 * s
    sk_.line([(px, cy - 50 * s), (px, cy - 230 * s)], WOOD, max(3, int(8 * s)))
    sk_.shape([(px, cy - 230 * s), (px + 110 * s, cy - 200 * s), (px, cy - 170 * s)], fill=SAF, col=INK, w=4)

def brahma(cx, cy, s, seed=731):
    sk_ = figure(cx, cy, s, (236, 196, 120), RED, halo=GOLDL, heads=3, beard=True, seed=seed)
    for i in range(8):                                                        # lotus seat
        a = math.radians(200 + i * 20)
        sk_.shape(leaf(cx + 120 * s * math.cos(a) * 1.4, cy + 380 * s + 40 * s * math.sin(a), 90 * s, 34 * s, math.degrees(a)), fill=LOTUS, col=INK, w=3, cost=6)
    return sk_

def bhagirath(cx, cy, s, seed=741):
    sk_ = sadhu(cx, cy, s, SKIN, seed, mark=RED)
    for sx in (-1, 1):                                                        # arms raised, palms joined above the head
        arm = [(cx + sx * 60 * s, cy + 100 * s), (cx + sx * 70 * s, cy - 120 * s), (cx, cy - 230 * s)]
        sk_.line(arm, INK, int(30 * s)); sk_.line(arm, SKIN, int(20 * s))
    return sk_

def hourglass(fr, t, t0, cx=540, cy=700, k=1.0):
    """Folk hourglass in a wooden frame (Ep 8 shape, no label); sand runs over 3.5 s."""
    d = fr.d; h = 260 * k; w = 170 * k; q = clamp((t - t0) / 3.5)
    d.rectangle((cx - w - 20, cy - h - 30, cx + w + 20, cy - h), fill=WOOD, outline=INK, width=5)
    d.rectangle((cx - w - 20, cy + h, cx + w + 20, cy + h + 30), fill=WOOD, outline=INK, width=5)
    for x in (cx - w - 6, cx + w + 6): d.line([(x, cy - h), (x, cy + h)], fill=WOOD, width=14)
    top = [(cx - w, cy - h), (cx + w, cy - h), (cx + 14, cy - 6), (cx - 14, cy - 6)]
    bot = [(cx - 14, cy + 6), (cx + 14, cy + 6), (cx + w, cy + h), (cx - w, cy + h)]
    d.polygon(top, fill=(250, 244, 226)); d.polygon(bot, fill=(250, 244, 226))
    st = h * (1 - q) * .8; tw = w * (st / h)
    if st > 4: d.polygon([(cx - tw, cy - st), (cx + tw, cy - st), (cx + 10, cy - 8), (cx - 10, cy - 8)], fill=SAND)
    bh = h * q * .7
    if bh > 4: d.polygon([(cx - w * .95, cy + h), (cx + w * .95, cy + h), (cx + w * .3, cy + h - bh), (cx - w * .3, cy + h - bh)], fill=SAND)
    if q < 1: d.line([(cx, cy), (cx, cy + h - bh)], fill=SAND, width=5)
    d.line(top + [top[0]], fill=INK, width=6); d.line(bot + [bot[0]], fill=INK, width=6)

def pour_in(d, t, k, ty):
    """Sky river pouring from the top-left corner into the top of the jata (ty = jata top y)."""
    n = 14; path = [(lerp(110, 520, i / (n - 1)) + 10 * math.sin(i + t * 3), lerp(400, ty, (i / (n - 1)) ** .7)) for i in range(int(2 + (n - 2) * k))]
    river(d, path, 70, t)

def pour_out(d, t, k, sy):
    """One gentle stream leaving the outer coil and running down to the ground on the right."""
    n = 12; m = int(2 + (n - 2) * k)
    path = [(lerp(735, 900, i / (n - 1)) + 12 * math.sin(i * .8 + t * 3), lerp(sy, 960, i / (n - 1))) for i in range(m)]
    river(d, path, 36, t, curls=False)

def soul(d, x, y, r, t, i):
    a = .5 + .5 * math.sin(t * 6 + i)
    d.polygon(star_poly(x, y, r * (1 + .25 * a), r * .45, 6, t + i), fill=GOLDL, outline=INK)

def little_hut(d, x, base, s, ang):
    pts = [(-40, 0), (40, 0), (40, -50), (0, -90), (-40, -50)]
    ca, sa = math.cos(ang), math.sin(ang)
    P = [(x + px * s * ca - py * s * sa, base + px * s * sa + py * s * ca) for px, py in pts]
    d.polygon(P, fill=(214, 170, 90), outline=INK)

SK = {}
def sk(key):
    if key in SK: return SK[key]
    def combo(*parts):
        out = Sketch(wobble=1.0, seed=3)
        for p in parts: out.ops += p.ops
        return out
    def ph(cx, cy, s, flip=1, seed=1):
        o = Sketch(wobble=1.0, seed=seed); pennant_horse(o, cx, cy, s, flip); return o
    v = {"shiva_h": lambda: combo(jata(540, 640, .7), shiva(540, 640, .7, 702)),
         "sagar": lambda: combo(king(330, 600, .55, IND, 711), ph(760, 830, .9, 1, 712)),
         "indra": lambda: figure(330, 590, .5, SKIN, GOLD, halo=GOLDL, seed=721),
         "muni": lambda: sadhu(760, 700, .45, SKIN, 722),
         "muni_big": lambda: sadhu(540, 610, .72, SKIN, 751),
         "brahma": lambda: brahma(770, 560, .48),
         "bhag": lambda: bhagirath(300, 640, .5),
         "shiva_j": lambda: combo(jata(540, 690, .75, 761), shiva(540, 690, .75, 762)),
         "chariot": lambda: chariot(560, 800, .8, 771),
         }[key]()
    SK[key] = v; return v

def drawsk(fr, key, t, t0, dur, tipnib=False):
    tip = sk(key).draw(fr.d, prog(t, t0, dur))
    if tipnib and prog(t, t0, dur) < 1: nib(fr.d, tip, t)

def scene(fr, t, R):
    grp = {"cta": "hook", "loop": "hook"}
    compose(fr, t, R, draw, trans="ink", TR=.42, same=lambda a, b: grp.get(a, a) == grp.get(b, b))

def hook_frame(fr, t, h0, fast):
    write(fr, t, h0, "गंगा को रोका?", (540, 340), HF(96, "y"), IND, dur=.45)
    k = eback(prog(t, h0 + .05, .45)) if fast else 1
    if k > 0:
        glow(fr, 540, 560, 300 * k, (190, 215, 245), 130)
        sk("shiva_h").draw(fr.d, 1 if not fast else clamp(.45 + prog(t, h0, .6)))
        pour_in(fr.d, t, k, 470)
        for i in range(3):                                                    # water spiralling inside the coils
            a = t * 2 + i * 2.1
            fr.d.arc((540 - 170 + 30 * i, 470 - 40, 540 + 170 - 30 * i, 470 + 40), math.degrees(a), math.degrees(a) + 120, fill=WAVE, width=8)
        pour_out(fr.d, t, k, 500)
    if t > h0 + (.8 if fast else -3):
        write(fr, t, h0 + .8 if fast else h0 - 3, "जटाओं में क्यों?", (490, 1005), HF(84, "y"), RED, dur=.4, stroke=6)

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); t0 = L.t0; D = min(2.2, (L.t1 - t0) * .75)
    p = (t - t0) / max(.1, L.t1 - t0)
    if tag == "hook":
        hook_frame(fr, t, R.T("hook"), True)
    elif tag in ("cta", "loop"):
        hook_frame(fr, t, t0 - 3, False)
    elif tag == "sagar":
        drawsk(fr, "sagar", t, t0, D * .9, True)
        write(fr, t, t0 + .1, "राजा सगर", (540, 340), HF(100, "y"), RED, dur=.5)
        if p > .55: card(fr, t, t0 + (L.t1 - t0) * .55, (110, 950, 560, 1045), ["अश्वमेध यज्ञ"], RED, 58)
    elif tag == "horse":
        q = clamp((p - .1) / .7)
        fr.d.rectangle((70, 760, 1010, 1050), fill=PATALA)                    # dark Patala below the ground line
        fr.d.line([(70, 760), (1010, 760)], fill=INK, width=6)
        drawsk(fr, "muni", t, t0 - 3, .1)
        write(fr, t, t0 + .1, "घोड़ा चोरी!", (540, 340), HF(100, "y"), RED, dur=.5)
        hx, hy = lerp(220, 560, q), lerp(620, 900, q)
        o = Sketch(wobble=1.0, seed=713); pennant_horse(o, hx, hy, .55, -1); o.draw(fr.d, 1)
        ix, iy = hx - 150, hy - 200
        figure(ix, iy, .32, SKIN, GOLD, halo=GOLDL, seed=721).draw(fr.d, 1)
        fr.d.line([(ix + 40, iy + 70), (hx - 40, hy - 60)], fill=INK, width=5)    # rein
        if p > .6: card(fr, t, t0 + (L.t1 - t0) * .6, (600, 420, 930, 505), ["कपिल मुनि"], IND, 50)
    elif tag == "sons":
        k = prog(t, t0, .5)
        earth_layers(fr.d, 560, k)
        write(fr, t, t0 + .1, "60,000 बेटे", (540, 340), HF(100, "y"), RED, dur=.5)
        n = int(12 * clamp(p * 2))
        for i in range(n):
            row = i // 6; x = 150 + (i % 6) * 140 + row * 60; y = 520 + row * 150 + 100 * clamp(p)
            digger(fr.d, x, y, 1.1, t, i)
        if p > .55: card(fr, t, t0 + (L.t1 - t0) * .6, (110, 950, 640, 1045), ["मुनि को चोर समझा!"], RED, 52)
    elif tag == "ash":
        k = prog(t, t0, .35)
        if k > 0: glow(fr, 540, 600, 420 * k, (250, 150, 80), 150)
        flames(fr.d, 540, 600, t, n=9, r=int(230 * max(k, .01)))
        drawsk(fr, "muni_big", t, t0 - 3, .1)
        for sx in (-1, 1):                                                    # fiery gaze lines
            if p > .2: fr.d.line([(540 + sx * 18, 610), (540 + sx * 380, 880)], fill=RED, width=8)
        write(fr, t, t0 + .1, "आँखें खुलीं!", (540, 340), HF(100, "y"), RED, dur=.45)
        for i in range(5): ash_mound(fr.d, 150 + i * 195, 960, 70, t, prog(t, t0 + (L.t1 - t0) * (.35 + i * .06), .3))
        if p > .7: write(fr, t, t0 + (L.t1 - t0) * .7, "राख!", (470, 1010), HF(92, "y"), INK, dur=.3, stroke=6)
    elif tag == "gens":
        write(fr, t, t0 + .1, "पीढ़ियाँ बीतीं", (540, 340), HF(96, "y"), IND, dur=.5)
        hourglass(fr, t, t0, 760, 650, .8)
        for i in range(3):
            ts = t0 + (L.t1 - t0) * (.25 + i * .15)
            if t < ts: continue
            x = 160 + i * 150; o = Sketch(wobble=1.0, seed=780 + i); head(o, x, 900, .5, SKIN, beard=i > 0); o.draw(fr.d, prog(t, ts, .5))
            cross(fr.d, x + 50, 860, prog(t, ts + .4, .3))
        if p > .15: card(fr, t, t0 + (L.t1 - t0) * .15, (80, 450, 500, 530), ["गंगा जल चाहिए"], WAVE, 50)
    elif tag == "tapas":
        drawsk(fr, "bhag", t, t0, D * .6, True)
        write(fr, t, t0 + .1, "भगीरथ", (540, 340), HF(104, "y"), SAF, dur=.45)
        crown(fr.d, 300, 545, .55)
        if p > .35:
            glow(fr, 770, 640, 300 * prog(t, t0 + (L.t1 - t0) * .35, .5), (250, 220, 150), 140)
            drawsk(fr, "brahma", t, t0 + (L.t1 - t0) * .35, D * .5)
        if p > .65: card(fr, t, t0 + (L.t1 - t0) * .65, (110, 950, 520, 1045), ["वरदान!"], RED, 64)
    elif tag == "force":
        q = clamp(p * 1.3)
        fr.d.rectangle((70, 900, 1010, 1050), fill=EARTH[0], outline=INK, width=4)
        for i in range(5): little_hut(fr.d, 160 + i * 190, 900, 1.0, -.5 * clamp((q - .3 - i * .08) * 3))
        path = [(lerp(70, 1010, j / 15), 430 + 40 * math.sin(j * .8 + t * 6) + 300 * q * (j / 15)) for j in range(16)]
        river(fr.d, path, 260 * q + 40, t)
        write(fr, t, t0 + .1, "इतना वेग!", (540, 340), HF(100, "y"), IND, dur=.45, stroke=6)
        if p < .85: fr.img = ImageChops.offset(fr.img, int(7 * math.sin(t * 50)), int(4 * math.cos(t * 43))); fr.d = ImageDraw.Draw(fr.img)
        if p > .6: write(fr, t, t0 + (L.t1 - t0) * .6, "धरती बह जाती!", (480, 1005), HF(80, "y"), RED, dur=.4, stroke=6)
    elif tag == "jata":
        glow(fr, 540, 600, 380 * prog(t, t0, .5), (200, 220, 250), 150)
        drawsk(fr, "shiva_j", t, t0, D * .6)
        write(fr, t, t0 + .1, "शिव की जटा", (540, 340), HF(100, "y"), IND, dur=.45)
        if p > .3:
            k = prog(t, t0 + (L.t1 - t0) * .3, .4)
            pour_in(fr.d, t, k, 520)
            for i in range(4):
                a = t * 2.4 + i * 1.6
                fr.d.arc((540 - 200 + 25 * i, 500 - 50, 540 + 200 - 25 * i, 500 + 50), math.degrees(a), math.degrees(a) + 110, fill=WAVE, width=9)
        if p > .6:
            k = prog(t, t0 + (L.t1 - t0) * .6, .6)
            pour_out(fr.d, t, k, 540)
            card(fr, t, t0 + (L.t1 - t0) * .62, (100, 950, 560, 1045), ["एक धीमी धारा"], WAVE, 56)
    elif tag == "sea":
        q = clamp(p * 1.2)
        for j in range(4):                                                    # sea waves on the right
            y = 880 + j * 40
            fr.d.rectangle((760, y - 20, 1010, y + 20), fill=WAVE)
            for x in range(770, 1000, 60): fr.d.arc((x, y - 22, x + 60, y + 18), 180, 360, fill=FOAM, width=4)
        cx = lerp(360, 560, q)
        river(fr.d, [(lerp(70, 800, j / 13), 975 - 20 * math.sin(j * .7 + t * 3)) for j in range(int(3 + 11 * q))], 70, t)
        o = chariot(cx, 800, .8, 771); o.draw(fr.d, 1 if p > .05 else prog(t, t0, .2))
        write(fr, t, t0 + .1, "सागर तक!", (540, 340), HF(100, "y"), WAVE, dur=.45)
        if p > .5:
            for i in range(10):
                tq = (t - t0 - (L.t1 - t0) * .5) * .5 + i / 10
                soul(fr.d, 790 + (i * 53) % 200, 860 - 380 * (tq % 1), 16, t, i)
            card(fr, t, t0 + (L.t1 - t0) * .55, (110, 420, 470, 505), ["मुक्ति मिली"], RED, 52)
    elif tag == "date":
        k = eback(prog(t, t0 + .1, .35))
        fr.d.rounded_rectangle((200, 420, 880, 420 + 540 * k), 26, fill=CREAM, outline=INK, width=6)
        fr.d.rectangle((200, 420, 880, 500), fill=WAVE, outline=INK, width=6)
        for x in (300, 780): fr.d.ellipse((x - 16, 400, x + 16, 432), fill=GOLD, outline=INK, width=4)
        if k > .9:
            fr.text((540, 460), "गंगासागर स्नान", HF(54, "b"), CREAM, anchor="mm")
            fr.text((540, 560), "मकर संक्रांति 2027", HF(56, "b"), INK, anchor="mm")
            if p > .4:
                fr.text((540, 680), "शुक्रवार", HF(80, "y"), IND, anchor="mm")
                fr.text((540, 800), "15 जनवरी", HF(110, "y"), RED, anchor="mm")
                for j in range(2):
                    y = 895 + j * 26
                    for x in range(250, 830, 58): fr.d.arc((x, y - 14, x + 58, y + 14), 180, 360, fill=WAVE, width=5)

PREVIEW_STYLE = dict(fg=CREAM, hi=GOLDL, bg=(43, 27, 18, 230), fontfile=HFP("b"), size=56, lh=70, maxchars=26)

def build(out):
    A.STYLES["katha"] = dict(bpm=68, prog=[48, 45, 50, 48], q=[0, 7, 12, 14], lead="pluck", drums="soft")
    R = Reel(NAME, "katha", LN.KATHA11, tone="warm", seed=19, tail=.3)
    R.cap_style.update(PREVIEW_STYLE); R.nat_speed = float(os.environ.get("NAT_SPEED", "1.3"))
    dur = R.build_audio(f"{out}/cache")
    if os.environ.get("VOICE_ONLY"): return R, None
    R.nudge = dict(text="ज़िद्दी दोस्त को भेजो", icon="send", at=round(dur * .38, 2), bg=RED, fg=CREAM, fontfile=HFP("b"))
    R.cta = dict(at=R.T("cta"), icon="send", head="ये कहानी भेजो", body="उस दोस्त को\nजो कोई काम\nबीच में नहीं छोड़ता…", bg=CREAM, acc=RED, fg=INK,
                 fontfile=HFP("b"), until=R.T("loop") - .05)
    tags = ["sagar", "horse", "sons", "ash", "gens", "tapas", "force", "jata", "sea", "date", "cta", "loop"]
    stills = sorted([.4, 1.2] + [R.T(x) + .9 for x in tags] + [R.line(x).t1 - .2 for x in tags[:10]]
                    + [R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    if path: print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
    else: print("voice done", round(R.dur, 1), "s")
