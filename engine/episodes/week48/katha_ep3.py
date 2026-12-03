"""Dev Katha · Ep 3 · "Ganesh ji ne apna hi daant kyon toda?" (Ekadanta) — STYLE: Kalamkari Ink (approved 9 Nov 2026).
Copies the Ep 1/2 look: everything draws itself stroke by stroke in dark-brown ink on cream paper, flat folk fills,
quill nib on headlines, ink-bleed transitions, scalloped borders outside the safe zone. Original folk figures only.
Legend per the Mahabharata-scribe tradition (phrased "कथा के अनुसार / मान्यता है").
Next Vinayaka Chaturthi: Sunday 13 Dec 2026 (Drik Panchang + HinduTone, checked 3 Dec 2026)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
from drawon import Sketch, ellipse_pts, bez, leaf
import lines_katha3 as LN
import audio as A
from katha_ep1 import (BGI, INK, RED, SAF, GOLD, GOLDL, IND, DIND, GRN, SKIN, CREAM, BLUE,
                       eye, head, figure, nib, write, glow, flames)

NAME = "DevKatha_Ep03_GaneshKaTootaDaant"
GSK = (232, 150, 96); PINK = (214, 96, 120); IVORY = (250, 246, 230); LEAFC = (214, 184, 120); VSK = (150, 104, 70); YEL = (236, 190, 60)

# ---------------------------------------------------------------- new folk motifs
def tusk(sk, x, y, s, sx, broken=False):
    """One tusk; sx = -1 viewer-left, +1 viewer-right. Broken = short jagged stub."""
    if broken:
        sk.shape([(x - 10 * s, y), (x + 10 * s, y), (x + 8 * s + sx * 4 * s, y + 18 * s), (x + sx * 2 * s, y + 12 * s), (x - 8 * s, y + 20 * s)], fill=IVORY, col=INK, w=max(2, int(4 * s)), cost=8)
    else:
        sk.shape(bez((x - 10 * s, y), (x - 10 * s + sx * 6 * s, y + 40 * s), (x + sx * 30 * s, y + 70 * s), (x + sx * 46 * s, y + 64 * s), 10)
                 + bez((x + sx * 46 * s, y + 64 * s), (x + sx * 20 * s, y + 46 * s), (x + 10 * s, y + 30 * s), (x + 10 * s, y), 10),
                 fill=IVORY, col=INK, w=max(2, int(4 * s)), cost=10)

def ganesha(cx, cy, s, seed=7, broken=True, pen=False, modak=True):
    """Folk Ganesha: big fan ears, curling trunk, crown, round belly, yellow dhoti. Broken tusk on HIS right (viewer-left)."""
    sk = Sketch(wobble=1.2, seed=seed)
    sk.shape(ellipse_pts(cx, cy - 10 * s, 160 * s, 160 * s), fill=GOLDL, col=INK, w=4)                  # halo
    body = [(cx - 80 * s, cy + 90 * s), (cx + 80 * s, cy + 90 * s), (cx + 140 * s, cy + 360 * s), (cx - 140 * s, cy + 360 * s)]
    sk.shape(body, fill=GSK, col=INK, w=5)
    sk.shape(ellipse_pts(cx, cy + 225 * s, 105 * s, 92 * s), fill=GSK, col=INK, w=4)                     # belly
    sk.shape([(cx - 135 * s, cy + 280 * s), (cx + 135 * s, cy + 280 * s), (cx + 146 * s, cy + 362 * s), (cx - 146 * s, cy + 362 * s)], fill=YEL, col=INK, w=4)  # dhoti
    for k in range(6): sk.dot(cx - 110 * s + k * 44 * s, cy + 340 * s, 7 * s, RED)
    sk.line(bez((cx - 70 * s, cy + 110 * s), (cx - 20 * s, cy + 200 * s), (cx + 40 * s, cy + 250 * s), (cx + 100 * s, cy + 280 * s), 14), GOLD, max(2, int(8 * s)))  # janeu
    for sx in (-1, 1):
        arm = bez((cx + sx * 76 * s, cy + 105 * s), (cx + sx * 160 * s, cy + 150 * s), (cx + sx * 160 * s, cy + 220 * s), (cx + sx * 115 * s, cy + 250 * s), 16)
        sk.line(arm, INK, int(36 * s)); sk.line(arm, GSK, int(25 * s))
        for b in range(2): sk.line([(cx + sx * 150 * s, cy + (195 + b * 14) * s), (cx + sx * 172 * s, cy + (192 + b * 14) * s)], GOLD, max(2, int(6 * s)))
    if modak:                                                                                       # modak in left hand (viewer-left)
        x, y = cx - 112 * s, cy + 250 * s
        sk.shape([(x - 26 * s, y + 18 * s), (x + 26 * s, y + 18 * s), (x, y - 34 * s)], fill=CREAM, col=INK, w=3, cost=8)
        for k in (-1, 0, 1): sk.line([(x + k * 12 * s, y + 18 * s), (x, y - 30 * s)], INK, 2)
    for sx in (-1, 1):                                                                              # ears
        sk.shape(ellipse_pts(cx + sx * 100 * s, cy + 10 * s, 62 * s, 88 * s), fill=GSK, col=INK, w=max(2, int(5 * s)))
        sk.shape(ellipse_pts(cx + sx * 104 * s, cy + 14 * s, 38 * s, 60 * s), fill=PINK, col=INK, w=3, cost=10)
    sk.shape(ellipse_pts(cx, cy, 74 * s, 78 * s), fill=GSK, col=INK, w=max(2, int(5 * s)))           # head
    cr = [(cx - 54 * s, cy - 52 * s), (cx + 54 * s, cy - 52 * s), (cx + 34 * s, cy - 150 * s), (cx, cy - 190 * s), (cx - 34 * s, cy - 150 * s)]
    sk.shape(cr, fill=GOLD, col=INK, w=max(2, int(5 * s)))
    for k in range(3): sk.dot(cx - 22 * s + k * 22 * s, cy - 90 * s, 7 * s, RED)
    sk.shape([(cx - 14 * s, cy - 50 * s), (cx + 14 * s, cy - 50 * s), (cx, cy - 20 * s)], fill=RED, col=INK, w=2, cost=6)   # tilak
    eye(sk, cx - 32 * s, cy - 10 * s, s * .8); eye(sk, cx + 32 * s, cy - 10 * s, s * .8)
    tusk(sk, cx - 52 * s, cy + 40 * s, s * 1.15, -1, broken=broken)
    tusk(sk, cx + 52 * s, cy + 40 * s, s * 1.15, +1)
    trunk = bez((cx, cy + 20 * s), (cx - 6 * s, cy + 110 * s), (cx - 40 * s, cy + 160 * s), (cx + 10 * s, cy + 190 * s), 18) + \
            bez((cx + 10 * s, cy + 190 * s), (cx + 50 * s, cy + 200 * s), (cx + 60 * s, cy + 160 * s), (cx + 36 * s, cy + 150 * s), 10)
    sk.line(trunk, INK, int(44 * s)); sk.line(trunk, GSK, int(32 * s))
    for k in range(4): sk.line([(cx - 12 * s - k * 4 * s, cy + 60 * s + k * 24 * s), (cx + 10 * s - k * 4 * s, cy + 60 * s + k * 24 * s)], INK, 2)
    if pen: tusk_pen(sk, cx + 140 * s, cy + 215 * s, s * 1.3)
    return sk

def tusk_pen(sk, x, y, s):
    """The broken tusk held as a pen: ivory shaft, gold band, ink tip pointing down-left."""
    sk.shape([(x - 12 * s, y - 120 * s), (x + 12 * s, y - 126 * s), (x + 10 * s, y + 10 * s), (x - 18 * s, y + 46 * s), (x - 10 * s, y + 6 * s)], fill=IVORY, col=INK, w=4, cost=10)
    sk.line([(x - 12 * s, y - 40 * s), (x + 12 * s, y - 42 * s)], GOLD, max(2, int(8 * s)))
    sk.dot(x - 18 * s, y + 46 * s, 6 * s, INK)

def sage(cx, cy, s, seed=17):
    """Ved Vyasa: dark-skinned rishi, tall jata bun, long white beard, ochre robe, rudraksha mala."""
    sk = Sketch(wobble=1.2, seed=seed)
    sk.shape(ellipse_pts(cx, cy - 20 * s, 120 * s, 120 * s), fill=(236, 220, 170), col=INK, w=4)
    body = [(cx - 70 * s, cy + 80 * s), (cx + 70 * s, cy + 80 * s), (cx + 125 * s, cy + 360 * s), (cx - 125 * s, cy + 360 * s)]
    sk.shape(body, fill=SAF, col=INK, w=5)
    sk.shape([(cx - 70 * s, cy + 80 * s), (cx - 10 * s, cy + 80 * s), (cx + 110 * s, cy + 330 * s), (cx + 60 * s, cy + 350 * s)], fill=RED, col=INK, w=4)  # uttariya
    for sx in (-1, 1):
        arm = bez((cx + sx * 66 * s, cy + 95 * s), (cx + sx * 140 * s, cy + 150 * s), (cx + sx * 135 * s, cy + 220 * s), (cx + sx * 80 * s, cy + 245 * s), 16)
        sk.line(arm, INK, int(32 * s)); sk.line(arm, VSK, int(22 * s))
    sk.shape(ellipse_pts(cx, cy - 92 * s, 40 * s, 52 * s), fill=(70, 46, 30), col=INK, w=4)            # jata bun
    sk.line([(cx - 40 * s, cy - 92 * s), (cx + 40 * s, cy - 92 * s)], GOLD, max(2, int(6 * s)))
    sk.shape(ellipse_pts(cx, cy, 56 * s, 64 * s), fill=VSK, col=INK, w=max(2, int(5 * s)))
    sk.shape([(cx - 50 * s, cy + 22 * s), (cx + 50 * s, cy + 22 * s), (cx + 30 * s, cy + 120 * s), (cx, cy + 150 * s), (cx - 30 * s, cy + 120 * s)], fill=(245, 245, 240), col=INK, w=4)  # beard
    eye(sk, cx - 22 * s, cy - 6 * s, s); eye(sk, cx + 22 * s, cy - 6 * s, s)
    for k in range(3): sk.line([(cx - 26 * s, cy - 40 * s + k * 7 * s), (cx + 26 * s, cy - 40 * s + k * 7 * s)], (245, 245, 240), max(2, int(3 * s)))   # tripundra-like ash lines
    for i in range(11):                                                                              # mala
        a = math.pi * (.15 + .7 * i / 10); sk.dot(cx + 62 * s * math.cos(a), cy + 120 * s + 70 * s * math.sin(a) * .7, 7 * s, (120, 60, 40), cost=4)
    return sk

def palm_leaves(d, t, t0, n_done, x0=250, y0=880, w=580):
    """A stack of written palm-leaf (bhojpatra) folios; the top one fills with lines of 'script'."""
    for i in range(min(n_done, 6)):
        y = y0 + 8 - i * 9
        d.rounded_rectangle((x0, y, x0 + w, y + 54), 22, fill=LEAFC, outline=INK, width=4)
    y = y0 - 60
    d.rounded_rectangle((x0, y, x0 + w, y + 64), 24, fill=(232, 208, 150), outline=INK, width=4)
    d.ellipse((x0 + w / 2 - 8, y + 24, x0 + w / 2 + 8, y + 40), outline=INK, width=3)
    k = ((t - t0) * 1.3) % 1 if t > t0 else 0
    for r in range(2):
        L = (w - 80) * min(1, max(0, k * 2 - r))
        if L > 0:
            yy = y + 20 + r * 24
            pts = [(x0 + 40 + j * 6, yy + 4 * math.sin(j * 1.7)) for j in range(int(L / 6))]
            if len(pts) > 1: d.line(pts, fill=INK, width=3)
    return (x0 + 40 + (w - 80) * min(1, max(0, k * 2 - (1 if k > .5 else 0))), y + 24 + (24 if k > .5 else 0))

def reed_pen(d, cx, cy, ang, L=260, col=(150, 100, 50)):
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); px, py = -uy, ux
    p = [(cx - ux * L / 2 + px * 12, cy - uy * L / 2 + py * 12), (cx + ux * L / 2 + px * 12, cy + uy * L / 2 + py * 12),
         (cx + ux * L / 2 - px * 12, cy + uy * L / 2 - py * 12), (cx - ux * L / 2 - px * 12, cy - uy * L / 2 - py * 12)]
    d.polygon(p, fill=col, outline=INK); d.line([p[0], p[1]], fill=INK, width=5); d.line([p[2], p[3]], fill=INK, width=5)

SK = {}
def sk(key):
    if key in SK: return SK[key]
    v = {"gan_big": lambda: ganesha(540, 690, 1.0),
         "gan_pen": lambda: ganesha(540, 690, 1.0, seed=8, pen=True),
         "gan_l": lambda: ganesha(300, 640, .66, seed=9, broken=False),
         "gan_lb": lambda: ganesha(300, 640, .66, seed=10, broken=True),
         "gan_write": lambda: ganesha(320, 560, .58, seed=11, broken=False, modak=False),
         "gan_date": lambda: ganesha(300, 700, .66, seed=12, broken=True),
         "vyasa_big": lambda: sage(540, 640, 1.0),
         "vyasa_l": lambda: sage(300, 640, .72, seed=18),
         "vyasa_r": lambda: sage(790, 640, .72, seed=19),
         "vyasa_w": lambda: sage(800, 560, .58, seed=20),
         "brahma_r": lambda: figure(790, 660, .66, SKIN, RED, heads=5, beard=True, seed=2),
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

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); t0 = L.t0; D = min(2.2, (L.t1 - t0) * .75)
    if tag in ("hook", "cta", "loop"):
        h0 = R.T("hook") if tag == "hook" else t0 - 2
        write(fr, t, h0, "दाँत क्यों तोड़ा?", (540, 392), HF(96, "y"), RED, dur=.6)
        k = prog(t, h0 + .1, .4)
        if k > 0: glow(fr, 540, 760, 330 * k, (240, 170, 60), 130)
        drawsk(fr, "gan_big", t, h0, .9 if tag == "hook" else .01)
        if t > h0 + 1.0:                                                             # pulsing ring on the broken tusk
            q = ((t - h0) * 1.2) % 1; r = 40 + 50 * q
            fr.d.ellipse((488 - r, 742 - r, 488 + r, 742 + r), outline=RED, width=max(2, int(10 * (1 - q))))
    elif tag == "epic":
        drawsk(fr, "vyasa_big", t, t0, D, True)
        for i in range(5):                                                           # shlokas rising like ink leaves
            tt = t0 + D * .5 + i * .22
            if t > tt:
                q = min(1, (t - tt) / 1.2); x = 200 + i * 170; y = 600 - 160 * q
                fr.d.rounded_rectangle((x - 70, y - 20, x + 70, y + 20), 16, fill=LEAFC, outline=INK, width=3)
                fr.d.line((x - 50, y, x + 50 * (q * 2 - 1), y), fill=INK, width=3)
        write(fr, t, t0 + D * .7, "1 लाख श्लोक", (540, 1010), HF(92, "y"), RED, dur=.7, stroke=6)
    elif tag == "who":
        drawsk(fr, "vyasa_l", t, t0, D * .7, True); drawsk(fr, "brahma_r", t, t0 + D * .4, D * .7)
        write(fr, t, t0 + .3, "लिखेगा कौन?", (540, 330), HF(80, "y"), INK, dur=.6)
        p = (t - t0) / max(.1, L.t1 - t0)
        if p > .6:
            k = eback(prog(t, t0 + (L.t1 - t0) * .6, .35))
            fr.d.rounded_rectangle((540 - 230 * k, 960 - 55 * k, 540 + 230 * k, 960 + 55 * k), 30, fill=RED, outline=INK, width=6)
            if k > .85: fr.text((540, 958), "गणेश जी!", HF(76, "y"), CREAM, anchor="mm")
    elif tag == "shart1":
        drawsk(fr, "gan_l", t, t0, D * .7, True)
        card(fr, t, t0 + D * .5, (600, 420, 960, 700), ["शर्त 1", "रुके, तो", "लिखना बंद!"], RED, 60)
        write(fr, t, t0 + D * .9, "बिना रुके बोलो", (540, 1010), HF(76, "y"), INK, dur=.7, stroke=6)
    elif tag == "shart2":
        drawsk(fr, "vyasa_r", t, t0, D * .7, True)
        card(fr, t, t0 + D * .5, (120, 420, 480, 700), ["शर्त 2", "हर श्लोक", "समझकर!"], IND, 60)
        write(fr, t, t0 + D * .9, "समझकर लिखो", (540, 1010), HF(76, "y"), INK, dur=.7, stroke=6)
    elif tag == "likh":
        drawsk(fr, "gan_write", t, t0, D * .6); drawsk(fr, "vyasa_w", t, t0 + .2, D * .6)
        n = int(max(0, t - t0) * 2.5)
        tip = palm_leaves(fr.d, t, t0 + D * .5, n, 250, 1000, 580)
        if t > t0 + D * .5: reed_pen(fr.d, tip[0] + 40, tip[1] - 70, -60, 180)
        p = (t - t0) / max(.1, L.t1 - t0)
        if p > .55:                                                                  # thought puff over Ganesha: a hard verse
            k = eback(prog(t, t0 + (L.t1 - t0) * .55, .3))
            for i, (x, y, r) in enumerate(((410, 330, 16), (450, 300, 24))):
                fr.d.ellipse((x - r * k, y - r * k, x + r * k, y + r * k), fill=CREAM, outline=INK, width=4)
            fr.d.rounded_rectangle((300 - 0, 300 - 30 * k - 30, 300 + 0, 300), 1, fill=None) if False else None
            card(fr, t, t0 + (L.t1 - t0) * .6, (480, 300, 860, 420), ["कठिन श्लोक!"], RED, 56)
    elif tag == "break":
        k = prog(t, t0 + .5, .2)
        if k <= 0:
            reed_pen(fr.d, 540, 640, -55, 520)
        else:
            off = 60 * eout(k)                                                       # two halves fly apart
            reed_pen(fr.d, 540 - 70 - off, 640 + 100 + off * .4, -55 - 20 * k, 250)
            reed_pen(fr.d, 540 + 70 + off, 640 - 100 - off * .4, -55 + 25 * k, 250)
            for i in range(14):                                                      # ink splatter
                a = i / 14 * 2 * math.pi + .3; r = 60 + 160 * eout(k) * (1 + .3 * (i % 3))
                rr_ = 10 + 8 * (i % 3); x, y = 540 + r * math.cos(a), 640 + r * math.sin(a)
                fr.d.ellipse((x - rr_, y - rr_, x + rr_, y + rr_), fill=INK)
            write(fr, t, t0 + .9, "कलम टूटी!", (540, 1010), HF(100, "y"), RED, dur=.5, stroke=6)
    elif tag == "tusk":
        p = (t - t0) / max(.1, L.t1 - t0)
        key = "gan_big" if p < .45 else "gan_pen"
        sk(key).draw(fr.d, 1) if t > t0 + .6 or key == "gan_pen" else drawsk(fr, "gan_big", t, t0, .6)
        if p > .35:
            k = prog(t, t0 + (L.t1 - t0) * .35, .5)
            glow(fr, 668, 880, 150 * k, (255, 220, 120), 160)
            sk("gan_pen").draw(fr.d, 1) if p >= .45 else None
        if p > .5: write(fr, t, t0 + (L.t1 - t0) * .5, "दाँत = कलम", (540, 392), HF(88, "y"), RED, dur=.7)
    elif tag == "ekdant":
        k = prog(t, t0, .6)
        glow(fr, 540, 700, 420 * k, (250, 190, 80), 120)
        sk("gan_pen").draw(fr.d, 1)
        write(fr, t, t0 + .3, "एकदंत", (540, 392), HF(120, "y"), RED, dur=.7)
    elif tag == "date":
        sk("gan_date").draw(fr.d, 1)
        p = (t - t0) / max(.1, L.t1 - t0)
        k = eback(prog(t, t0 + .2, .35))
        fr.d.rounded_rectangle((520, 410, 960, 410 + 520 * k), 26, fill=CREAM, outline=INK, width=6)
        fr.d.rectangle((520, 410, 960, 480), fill=RED, outline=INK, width=6)
        if k > .9:
            fr.text((740, 446), "विनायक चतुर्थी", HF(50, "b"), CREAM, anchor="mm")
            if p > .3:
                fr.text((740, 580), "रविवार", HF(72, "y"), INK, anchor="mm")
                fr.text((740, 700), "13 दिसंबर", HF(84, "y"), RED, anchor="mm")
                fr.text((740, 820), "2026", HF(56, "b"), INK, anchor="mm")

PREVIEW_STYLE = dict(fg=CREAM, hi=GOLDL, bg=(43, 27, 18, 230), fontfile=HFP("b"), size=56, lh=70, maxchars=26)

def build(out):
    A.STYLES["katha"] = dict(bpm=72, prog=[50, 50, 53, 48], q=[0, 7, 12, 14], lead="pluck", drums="soft")
    R = Reel(NAME, "katha", LN.KATHA3, tone="warm", seed=7)
    R.cap_style.update(PREVIEW_STYLE); R.nat_speed = 1.15
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="नोट्स वाले दोस्त को भेजो", icon="send", at=round(dur * .38, 2), bg=RED, fg=CREAM, fontfile=HFP("b"))
    R.cta = dict(at=R.T("cta"), icon="send", head="ये कहानी भेजो", body="सबसे तेज़ नोट्स\nवाले दोस्त को…\nऔर पूछो: दाँत क्यों?", bg=CREAM, acc=RED, fg=INK,
                 fontfile=HFP("b"), until=R.T("loop") - .05)
    tags = ["epic", "who", "shart1", "shart2", "likh", "break", "tusk", "ekdant", "date", "cta", "loop"]
    stills = sorted([.4, 1.2] + [R.T(x) + .9 for x in tags] + [R.line(x).t1 - .2 for x in ("who", "likh", "break", "tusk", "date")]
                    + [R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
