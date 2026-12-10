"""Dev Katha · Ep 5 · "Ek bachcha zinda Yamraj ke darwaze par" (Nachiketa, Katha Upanishad) — STYLE: Kalamkari Ink (approved 9 Nov 2026).
Copies the Ep 1-4 look: everything draws itself stroke by stroke in dark-brown ink on cream paper, flat folk fills,
quill nib on headlines, ink-bleed transitions, scalloped borders outside the safe zone. Original folk figures only.
New motifs: Yamalok gate with lamps, folk Yamraj with gada + buffalo-horn crown, boy Nachiketa with shikha, thin cows,
yagya kund, three moons (three nights), three boon-diyas, temptation pile (gold, crown, hourglass), atma flame, palm-leaf source card."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
from drawon import Sketch, ellipse_pts, bez, leaf
import lines_katha5 as LN
import audio as A
from katha_ep1 import (BGI, INK, RED, SAF, GOLD, GOLDL, IND, DIND, GRN, SKIN, CREAM, BLUE,
                       eye, head, figure, nib, write, glow, flames)
from katha_ep3 import sage

NAME = "DevKatha_Ep05_Nachiketa"
HAIR = (38, 24, 18); WOOD = (120, 70, 36); STONE = (92, 70, 66); DARK = (52, 38, 44); COW = (206, 184, 150); LEAFC = (214, 184, 120)
BUF = (60, 54, 62)

# ---------------------------------------------------------------- new folk motifs
def boy(cx, cy, s, seed=71, robe=SAF):
    """Nachiketa: small folk boy, shikha top-knot, saffron dhoti, gold armlets, no crown."""
    sk = Sketch(wobble=1.2, seed=seed)
    body = [(cx - 60 * s, cy + 80 * s), (cx + 60 * s, cy + 80 * s), (cx + 100 * s, cy + 330 * s), (cx - 100 * s, cy + 330 * s)]
    sk.shape(body, fill=robe, col=INK, w=5)
    sk.line([(cx - 60 * s, cy + 150 * s), (cx + 60 * s, cy + 150 * s)], RED, max(2, int(10 * s)))
    for lx in (cx - 40 * s, cx + 40 * s): sk.line([(lx, cy + 330 * s), (lx, cy + 400 * s)], INK, int(18 * s))
    for sx in (-1, 1):
        arm = bez((cx + sx * 56 * s, cy + 95 * s), (cx + sx * 120 * s, cy + 150 * s), (cx + sx * 115 * s, cy + 210 * s), (cx + sx * 70 * s, cy + 235 * s), 16)
        sk.line(arm, INK, int(30 * s)); sk.line(arm, SKIN, int(20 * s))
        sk.line([(cx + sx * 104 * s, cy + 128 * s), (cx + sx * 128 * s, cy + 150 * s)], GOLD, max(2, int(6 * s)))
    sk.shape(ellipse_pts(cx, cy, 56 * s, 62 * s), fill=SKIN, col=INK, w=max(2, int(5 * s)))
    sk.shape(bez((cx - 56 * s, cy - 6 * s), (cx - 50 * s, cy - 76 * s), (cx + 50 * s, cy - 76 * s), (cx + 56 * s, cy - 6 * s), 12) + [(cx, cy - 40 * s)], fill=HAIR, col=INK, w=3, cost=10)
    sk.line(bez((cx, cy - 62 * s), (cx + 10 * s, cy - 110 * s), (cx + 40 * s, cy - 110 * s), (cx + 34 * s, cy - 80 * s), 10), HAIR, max(3, int(12 * s)))   # shikha
    eye(sk, cx - 21 * s, cy, s); eye(sk, cx + 21 * s, cy, s)
    for k in range(3): sk.line([(cx - 18 * s, cy - 30 * s + k * 6 * s), (cx + 18 * s, cy - 30 * s + k * 6 * s)], (245, 245, 240), max(2, int(3 * s)))
    sk.dot(cx, cy - 22 * s, 5 * s, RED)
    sk.line(bez((cx - 12 * s, cy + 34 * s), (cx - 4 * s, cy + 40 * s), (cx + 4 * s, cy + 40 * s), (cx + 12 * s, cy + 34 * s), 6), RED, max(2, int(5 * s)))
    return sk

def yama(cx, cy, s, seed=81):
    """Folk Yamraj: indigo skin, red robe, saffron halo, fierce eyes, buffalo horns on the crown, gada (mace) in hand."""
    sk = Sketch(wobble=1.2, seed=seed)
    gx = cx + 160 * s
    sk.line([(gx, cy + 330 * s), (gx, cy - 120 * s)], WOOD, int(16 * s)); sk.line([(gx, cy + 330 * s), (gx, cy - 120 * s)], INK, max(2, int(4 * s)))
    sk.shape(ellipse_pts(gx, cy - 170 * s, 56 * s, 64 * s), fill=GOLD, col=INK, w=5)
    for k in range(-1, 2): sk.line([(gx - 50 * s, cy - 170 * s + k * 28 * s), (gx + 50 * s, cy - 170 * s + k * 28 * s)], INK, max(2, int(4 * s)))
    sk.dot(gx, cy - 240 * s, 12 * s, RED)
    for sx in (-1, 1):                                                                              # buffalo horns
        hp = bez((cx + sx * 44 * s, cy - 60 * s), (cx + sx * 120 * s, cy - 60 * s), (cx + sx * 150 * s, cy - 120 * s), (cx + sx * 120 * s, cy - 170 * s), 14)
        sk.line(hp, INK, int(30 * s)); sk.line(hp, (232, 220, 196), int(20 * s))
    fig = figure(cx, cy, s, IND, RED, halo=SAF, fierce=True, seed=seed + 1)
    sk.ops += fig.ops
    return sk

def gate(cx=540, top=430, bot=1000, w=300, seed=91):
    """Yamalok gate: dark stone arch, heavy studded wooden doors, two hanging lamps."""
    sk = Sketch(wobble=1.0, seed=seed)
    arch = [(cx - w, bot)] + bez((cx - w, top + 160), (cx - w, top - 20), (cx + w, top - 20), (cx + w, top + 160), 24) + [(cx + w, bot)]
    sk.shape(arch, fill=STONE, col=INK, w=6)
    iw = w - 60
    inner = [(cx - iw, bot)] + bez((cx - iw, top + 190), (cx - iw, top + 50), (cx + iw, top + 50), (cx + iw, top + 190), 24) + [(cx + iw, bot)]
    sk.shape(inner, fill=DARK, col=INK, w=5)
    for sx in (-1, 1):
        for row in range(5):
            for c in range(2): sk.dot(cx + sx * (60 + c * 90), top + 260 + row * 120, 9, GOLD, cost=3)
    sk.line([(cx, top + 70), (cx, bot)], INK, 5)
    for k in range(4): sk.line([(cx - w - 30, bot + 10 + k * 12), (cx + w + 30, bot + 10 + k * 12)], INK, 3)
    return sk

def cow(cx, cy, s, seed=101):
    """Old thin cow: bony body with ribs, drooping head, no milk."""
    sk = Sketch(wobble=1.4, seed=seed)
    body = bez((cx - 150 * s, cy), (cx - 120 * s, cy - 70 * s), (cx + 120 * s, cy - 70 * s), (cx + 150 * s, cy), 16) + \
        bez((cx + 150 * s, cy), (cx + 130 * s, cy + 60 * s), (cx - 130 * s, cy + 60 * s), (cx - 150 * s, cy), 16)
    sk.shape(body, fill=COW, col=INK, w=5)
    for k in range(5): sk.line(bez((cx - 60 * s + k * 30 * s, cy - 40 * s), (cx - 70 * s + k * 30 * s, cy), (cx - 60 * s + k * 30 * s, cy + 20 * s), (cx - 66 * s + k * 30 * s, cy + 36 * s), 6), INK, max(2, int(3 * s)))
    for lx in (cx - 120 * s, cx - 90 * s, cx + 90 * s, cx + 120 * s): sk.line([(lx, cy + 30 * s), (lx - 6 * s, cy + 150 * s)], INK, int(12 * s))
    hd = [(cx - 150 * s, cy - 20 * s), (cx - 230 * s, cy + 30 * s), (cx - 240 * s, cy + 80 * s), (cx - 200 * s, cy + 80 * s), (cx - 140 * s, cy + 20 * s)]
    sk.shape(hd, fill=COW, col=INK, w=5)
    sk.line(bez((cx - 175 * s, cy - 10 * s), (cx - 190 * s, cy - 50 * s), (cx - 170 * s, cy - 70 * s), (cx - 150 * s, cy - 60 * s), 8), INK, max(2, int(7 * s)))
    sk.dot(cx - 200 * s, cy + 30 * s, 5 * s, INK)
    sk.line(bez((cx + 150 * s, cy - 10 * s), (cx + 190 * s, cy + 20 * s), (cx + 185 * s, cy + 80 * s), (cx + 175 * s, cy + 110 * s), 8), INK, max(2, int(5 * s)))
    return sk

def kund(d, cx, cy, t, s=1.0):
    """Square yagya kund with stepped rim and live flames."""
    for k in range(3):
        w = (150 - k * 30) * s; h = 34 * s
        d.rectangle((cx - w, cy - k * h, cx + w, cy - k * h + h), fill=(RED, SAF, GOLD)[k], outline=INK, width=5)
    flames(d, cx, cy - 2 * 34 * s, t, n=9, r=80 * s)

def moon(d, cx, cy, r, k=1.0):
    if k <= 0: return
    r = r * k
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLDL, outline=INK, width=5)
    d.ellipse((cx - r * .45, cy - r * 1.05, cx + r * 1.5, cy + r * .95), fill=BGI.getpixel((int(cx), int(cy))))

def diya(d, cx, cy, t, lit=True, s=1.0):
    d.chord((cx - 70 * s, cy - 50 * s, cx + 70 * s, cy + 50 * s), 0, 180, fill=RED, outline=INK, width=5)
    d.line([(cx - 70 * s, cy), (cx + 70 * s, cy)], fill=INK, width=5)
    for k in range(5): d.ellipse((cx - 40 * s + k * 20 * s - 4, cy + 18 * s - 4, cx - 40 * s + k * 20 * s + 4, cy + 18 * s + 4), fill=GOLD)
    if lit:
        h = 54 * s * (1 + .12 * math.sin(t * 11 + cx))
        d.polygon(leaf(cx, cy - h * .55, h, h * .5, -90), fill=SAF, outline=INK)
        d.polygon(leaf(cx, cy - h * .45, h * .55, h * .25, -90), fill=GOLDL)

def coins(d, cx, cy, n=12):
    for i in range(n):
        row = i // 4; x = cx - 90 + (i % 4) * 60 + row * 30; y = cy - row * 34
        d.ellipse((x - 34, y - 16, x + 34, y + 16), fill=GOLD, outline=INK, width=4); d.ellipse((x - 16, y - 7, x + 16, y + 7), outline=INK, width=2)

def crown(d, cx, cy, s=1.0):
    p = [(cx - 90 * s, cy + 40 * s), (cx + 90 * s, cy + 40 * s), (cx + 100 * s, cy - 40 * s), (cx + 50 * s, cy), (cx, cy - 70 * s), (cx - 50 * s, cy), (cx - 100 * s, cy - 40 * s)]
    d.polygon(p, fill=GOLD, outline=INK); d.line(p + [p[0]], fill=INK, width=5)
    for k in (-50, 0, 50): d.ellipse((cx + k * s - 10, cy + 12 * s, cx + k * s + 10, cy + 32 * s), fill=RED, outline=INK)

def hourglass(d, cx, cy, t, s=1.0):
    d.rectangle((cx - 70 * s, cy - 110 * s, cx + 70 * s, cy - 92 * s), fill=WOOD, outline=INK, width=4)
    d.rectangle((cx - 70 * s, cy + 92 * s, cx + 70 * s, cy + 110 * s), fill=WOOD, outline=INK, width=4)
    d.polygon([(cx - 55 * s, cy - 92 * s), (cx + 55 * s, cy - 92 * s), (cx + 6 * s, cy), (cx + 55 * s, cy + 92 * s), (cx - 55 * s, cy + 92 * s), (cx - 6 * s, cy)], fill=CREAM, outline=INK)
    q = (t * .4) % 1
    d.polygon([(cx - 40 * s * (1 - q), cy - 80 * s + 70 * s * q), (cx + 40 * s * (1 - q), cy - 80 * s + 70 * s * q), (cx, cy)], fill=SAF)
    d.polygon([(cx - 50 * s, cy + 90 * s), (cx + 50 * s, cy + 90 * s), (cx, cy + 90 * s - 60 * s * q)], fill=SAF)

SK = {}
def sk(key):
    if key in SK: return SK[key]
    v = {"gate": lambda: gate(),
         "boy_gate": lambda: boy(540, 790, .42, seed=72),
         "sage_l": lambda: sage(300, 620, .72, seed=74),
         "sage_c": lambda: sage(540, 600, .9, seed=75),
         "boy_r": lambda: boy(790, 700, .62, seed=76),
         "boy_ask": lambda: boy(760, 640, .72, seed=77),
         "boy_wait": lambda: boy(540, 820, .42, seed=78),
         "yama_c": lambda: yama(540, 640, .82, seed=81),
         "yama_l": lambda: yama(300, 650, .66, seed=82),
         "boy_tempt": lambda: boy(800, 700, .6, seed=79),
         "cow1": lambda: cow(330, 760, .8, seed=101), "cow2": lambda: cow(780, 860, .7, seed=102),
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
    write(fr, t, h0, "यमराज के दरवाज़े पर!", (540, 340), HF(86, "y"), RED, dur=.6)
    drawsk(fr, "gate", t, h0 + (0 if fast else -2), .55)
    k = prog(t, h0 + .3, .35) if fast else 1
    if k > 0:
        glow(fr, 540, 820, 170 * k, (250, 200, 90), 150)
        drawsk(fr, "boy_gate", t, h0 + (.3 if fast else -2), .45)
    if t > h0 + 1.0:                                                           # pulsing ring on the boy
        q = ((t - h0) * 1.2) % 1; r = 130 + 60 * q
        fr.d.ellipse((540 - r, 860 - r, 540 + r, 860 + r), outline=RED, width=max(2, int(10 * (1 - q))))

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); t0 = L.t0; D = min(2.2, (L.t1 - t0) * .75)
    p = (t - t0) / max(.1, L.t1 - t0)
    if tag == "hook":
        hook_frame(fr, t, R.T("hook"), True)
    elif tag in ("cta", "loop"):
        hook_frame(fr, t, t0 - 2, False)
    elif tag == "yagya":
        drawsk(fr, "sage_l", t, t0, D * .6, True)
        kund(fr.d, 760, 900, t, s=.95)
        glow(fr, 760, 800, 200 * prog(t, t0 + .2, .5), (250, 170, 60), 120)
        write(fr, t, t0 + .2, "ऋषि वाजश्रवा", (540, 340), HF(84, "y"), RED, dur=.6)
        if p > .5: write(fr, t, t0 + (L.t1 - t0) * .5, "सब कुछ दान!", (520, 1010), HF(84, "y"), INK, dur=.6, stroke=6)
    elif tag == "cows":
        drawsk(fr, "cow1", t, t0, D * .5); drawsk(fr, "cow2", t, t0 + .3, D * .5)
        write(fr, t, t0 + .2, "बूढ़ी, कमज़ोर गायें", (540, 340), HF(80, "y"), INK, dur=.6)
        if p > .5: card(fr, t, t0 + (L.t1 - t0) * .5, (560, 430, 960, 640), ["दूध तक", "नहीं!"], RED, 66)
    elif tag == "ask":
        drawsk(fr, "sage_l", t, t0 - 3, .1); drawsk(fr, "boy_ask", t, t0, D * .5, True)
        write(fr, t, t0 + .2, "मुझे किसे दोगे?", (540, 340), HF(88, "y"), RED, dur=.6)
        for i in range(3):                                                    # 1x 2x 3x question marks
            ti = t0 + (L.t1 - t0) * (.5 + i * .15)
            k = eback(prog(t, ti, .3))
            if k > 0: fr.text((360 + i * 180, 1000), "?", HF(int(120 * k) + 1, "y"), RED, anchor="mm")
    elif tag == "anger":
        drawsk(fr, "sage_c", t, t0, .5)
        sh = 6 * math.sin(t * 40) * (1 - prog(t, t0 + .3, 1.2))
        if t > t0 + .3:
            for i in range(6):                                                # anger strokes around the head
                a = -math.pi / 2 + (i - 2.5) * .45; r0, r1 = 150, 210
                fr.d.line([(540 + sh + r0 * math.cos(a), 600 + r0 * math.sin(a)), (540 + sh + r1 * math.cos(a), 600 + r1 * math.sin(a))], fill=RED, width=10)
        write(fr, t, t0 + .3, "मृत्यु को दिया!", (540 + sh, 1010), HF(96, "y"), RED, dur=.6, stroke=6)
    elif tag == "wait":
        drawsk(fr, "gate", t, t0, .8)
        drawsk(fr, "boy_wait", t, t0 + .4, .6)
        if p <= .7: write(fr, t, t0 + .2, "यमलोक", (540, 340), HF(92, "y"), RED, dur=.5)
        tm = t0 + (L.t1 - t0) * .45
        for i in range(3):                                                    # three nights = three moons
            moon(fr.d, 180 + i * 0 + 0, 470 + i * 170, 52, eback(prog(t, tm + i * .45, .35)))
        if t > tm:
            for i in range(3):
                if t > tm + i * .45 + .3: fr.text((180, 470 + i * 170), str(i + 1), HF(44, "b"), INK, anchor="mm")
            if p > .7: write(fr, t, t0 + (L.t1 - t0) * .7, "3 रात, भूखा-प्यासा", (540, 340), HF(80, "y"), RED, dur=.5)
    elif tag == "yama":
        k = prog(t, t0, .4); glow(fr, 540, 640, 380 * k, (200, 90, 60), 120)
        drawsk(fr, "yama_c", t, t0, D * .7, True)
        write(fr, t, t0 + .2, "यमराज", (540, 330), HF(92, "y"), RED, dur=.5)
        if p > .45: write(fr, t, t0 + (L.t1 - t0) * .45, "3 वरदान माँगो!", (510, 1010), HF(84, "y"), INK, dur=.6, stroke=6)
    elif tag == "boons":
        drawsk(fr, "yama_l", t, t0 - 3, .1)
        mid = t0 + (L.t1 - t0) * .48
        diya(fr.d, 700, 520, t, lit=t > t0 + .3, s=1.0)
        fr.text((830, 520), "1", HF(70, "y"), RED, anchor="mm") if t > t0 + .3 else None
        if t > t0 + .3: write(fr, t, t0 + .3, "पिता शांत", (700, 640), HF(62, "y"), INK, dur=.5)
        diya(fr.d, 700, 800, t, lit=t > mid, s=1.0)
        if t > mid:
            fr.text((830, 800), "2", HF(70, "y"), RED, anchor="mm")
            write(fr, t, mid, "स्वर्ग की अग्नि", (680, 920), HF(62, "y"), INK, dur=.5)
        write(fr, t, t0, "वरदान", (540, 340), HF(92, "y"), RED, dur=.5)
    elif tag == "third":
        diya(fr.d, 540, 760, t, lit=True, s=1.6)
        glow(fr, 540, 700, 220 * prog(t, t0 + .2, .5), (250, 200, 90), 130)
        fr.text((540, 560), "3", HF(150, "y"), RED, anchor="mm")
        write(fr, t, t0 + .2, "मृत्यु के बाद…", (540, 340), HF(88, "y"), INK, dur=.6)
        if p > .45: write(fr, t, t0 + (L.t1 - t0) * .45, "क्या होता है?", (520, 1010), HF(92, "y"), RED, dur=.5, stroke=6)
    elif tag == "tempt":
        mid = t0 + (L.t1 - t0) * .55
        if t < mid:
            coins(fr.d, 300, 640)
            if t > t0 + .5: crown(fr.d, 560, 600, 1.0)
            if t > t0 + 1.0: hourglass(fr.d, 820, 620, t, 1.0)
            write(fr, t, t0 + .1, "सोना, राज्य, उम्र…", (540, 340), HF(84, "y"), INK, dur=.6)
            for i in range(6):
                q = ((t - t0) * .8 + i * .17) % 1; x = 200 + i * 130; y = 820 - 60 * q
                fr.d.polygon([(x, y - 14), (x + 8, y), (x, y + 14), (x - 8, y)], fill=GOLDL, outline=INK)
        else:
            k = eout(prog(t, mid, .5))
            coins(fr.d, 300 - 140 * k, 640 + 120 * k, n=8); crown(fr.d, 330, 840 - 60 * (1 - k), .7)
            drawsk(fr, "boy_tempt", t, mid, .6)
            write(fr, t, mid + .1, "आप ही रखिए!", (540, 340), HF(92, "y"), RED, dur=.6)
    elif tag == "atma":
        k = prog(t, t0, .6)
        glow(fr, 540, 680, 330 * k, (250, 210, 120), 150)
        sk_ = Sketch(wobble=1.0, seed=111)
        sk_.line(ellipse_pts(540, 700, 230, 230), INK, 5); sk_.draw(fr.d, prog(t, t0, 1.0))
        h = 160 * (1 + .08 * math.sin(t * 9))
        if t > t0 + .4:
            fr.d.polygon(leaf(540, 700 - h * .3, h, h * .5, -90), fill=SAF, outline=INK)
            fr.d.polygon(leaf(540, 700 - h * .2, h * .55, h * .26, -90), fill=GOLDL)
        write(fr, t, t0 + .2, "आत्मा का ज्ञान", (540, 340), HF(88, "y"), RED, dur=.6)
        if p > .5: write(fr, t, t0 + (L.t1 - t0) * .5, "न जन्म, न मृत्यु", (520, 1010), HF(80, "y"), INK, dur=.6, stroke=6)
    elif tag == "date":
        k = eback(prog(t, t0 + .1, .35))
        for i in range(3):                                                    # palm-leaf manuscript stack
            y = 760 + i * 70
            fr.d.rounded_rectangle((180, y, 900, y + 56), 24, fill=LEAFC, outline=INK, width=4)
            fr.d.ellipse((520, y + 18, 540, y + 38), fill=INK)
            for j in range(3): fr.d.line([(220, y + 14 + j * 12), (500, y + 14 + j * 12)], fill=WOOD, width=3); fr.d.line([(560, y + 14 + j * 12), (860, y + 14 + j * 12)], fill=WOOD, width=3)
        fr.d.rounded_rectangle((220, 420, 860, 420 + 300 * k), 26, fill=CREAM, outline=INK, width=6)
        fr.d.rectangle((220, 420, 860, 490), fill=RED, outline=INK, width=6)
        if k > .9:
            fr.text((540, 456), "ये संवाद कहाँ है?", HF(50, "b"), CREAM, anchor="mm")
            if p > .25:
                fr.text((540, 570), "कठोपनिषद", HF(96, "y"), RED, anchor="mm")
                fr.text((540, 665), "(कृष्ण यजुर्वेद)", HF(52, "b"), INK, anchor="mm")

PREVIEW_STYLE = dict(fg=CREAM, hi=GOLDL, bg=(43, 27, 18, 230), fontfile=HFP("b"), size=56, lh=70, maxchars=26)

def build(out):
    A.STYLES["katha"] = dict(bpm=70, prog=[50, 48, 53, 50], q=[0, 7, 12, 15], lead="pluck", drums="soft")
    R = Reel(NAME, "katha", LN.KATHA5, tone="warm", seed=11)
    R.cap_style.update(PREVIEW_STYLE); R.nat_speed = float(os.environ.get("NAT_SPEED", "1.15"))
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="सवाली दोस्त को भेजो", icon="send", at=round(dur * .38, 2), bg=RED, fg=CREAM, fontfile=HFP("b"))
    R.cta = dict(at=R.T("cta"), icon="send", head="ये कहानी भेजो", body="उस दोस्त को जो\nसवाल पूछना\nनहीं छोड़ता…", bg=CREAM, acc=RED, fg=INK,
                 fontfile=HFP("b"), until=R.T("loop") - .05)
    tags = ["yagya", "cows", "ask", "anger", "wait", "yama", "boons", "third", "tempt", "atma", "date", "cta", "loop"]
    stills = sorted([.4, 1.2] + [R.T(x) + .9 for x in tags] + [R.line(x).t1 - .2 for x in ("cows", "ask", "wait", "boons", "tempt", "atma", "date")]
                    + [R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
