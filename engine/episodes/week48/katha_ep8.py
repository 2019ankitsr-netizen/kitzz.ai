"""Dev Katha · Ep 8 · "Yamraj ka paash ek 16 saal ke bachche par fail kyon hua?" (Markandeya) — STYLE: Kalamkari Ink (approved 9 Nov 2026).
Copies the Ep 1-7 look: everything draws itself stroke by stroke in dark-brown ink on cream paper, flat folk fills,
quill nib on headlines, ink-bleed transitions, scalloped borders outside the safe zone. Original folk figures only.
New motifs: Shivling with bel leaves and tripundra, the young rishi-boy Markandeya (jata bun, saffron dhoti, rudraksha),
the two-path choice cards, a folk hourglass with "16", Yama on his dark buffalo with the golden noose (pasha), the noose
looping round boy + linga, fierce Kalantaka Shiva rising from the linga in a ring of flames, and a Mahamrityunjaya mantra card."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
from drawon import Sketch, ellipse_pts, bez, leaf
import lines_katha8 as LN
import audio as A
from katha_ep1 import (BGI, INK, RED, SAF, GOLD, GOLDL, IND, DIND, GRN, SKIN, CREAM, BLUE,
                       eye, head, figure, nib, write, glow)
from katha_ep3 import sage
from katha_ep4 import devi
from katha_ep7 import baby, scroll, card, WOOD, ASH, WHITE, HAIR

NAME = "DevKatha_Ep08_Markandeya"
STONE = (70, 66, 74); BUFF = (58, 52, 60); YAMA = (54, 98, 78); ROPE = (214, 160, 40); SAND = (226, 186, 110); BEL = (70, 130, 60)

# ---------------------------------------------------------------- new folk motifs
def shivling(cx=640, base=930, s=1.0, seed=201):
    """Shivling on a yoni-peetha: dark stone, white tripundra, red dot, bel leaves and a small marigold string."""
    sk = Sketch(wobble=1.0, seed=seed)
    sk.shape(ellipse_pts(cx, base - 20 * s, 210 * s, 58 * s), fill=STONE, col=INK, w=5)                        # peetha
    sk.shape([(cx + 180 * s, base - 40 * s), (cx + 300 * s, base - 30 * s), (cx + 300 * s, base), (cx + 180 * s, base + 10 * s)], fill=STONE, col=INK, w=5)  # spout
    sk.shape([(cx - 200 * s, base - 10 * s), (cx + 200 * s, base - 10 * s), (cx + 200 * s, base + 40 * s), (cx - 200 * s, base + 40 * s)], fill=STONE, col=INK, w=5)
    lg = bez((cx - 95 * s, base - 40 * s), (cx - 100 * s, base - 260 * s), (cx - 40 * s, base - 330 * s), (cx, base - 330 * s), 18) + \
        bez((cx, base - 330 * s), (cx + 40 * s, base - 330 * s), (cx + 100 * s, base - 260 * s), (cx + 95 * s, base - 40 * s), 18)
    sk.shape(lg, fill=STONE, col=INK, w=6)
    for k in range(3): sk.line([(cx - 70 * s, base - 230 * s + k * 22 * s), (cx + 70 * s, base - 230 * s + k * 22 * s)], WHITE, max(2, int(9 * s)))
    sk.dot(cx, base - 175 * s, 13 * s, RED)
    for i, (dx, ang) in enumerate(((-60, 200), (0, 270), (60, 340))):                                         # bel leaves on top
        sk.shape(leaf(cx + dx * s * .6, base - 330 * s - 26 * s, 60 * s, 22 * s, ang), fill=BEL, col=INK, w=3, cost=6)
    for i in range(9): sk.dot(cx - 160 * s + i * 40 * s, base + 15 * s, 11 * s, SAF if i % 2 else GOLD, cost=2)
    return sk

def boy(cx, cy, s, seed=211, hug=False, sad=False):
    """Young Markandeya: round face, jata bun with rudraksha, ash tilak, saffron dhoti, bare chest with a sacred thread."""
    sk = Sketch(wobble=1.1, seed=seed)
    body = [(cx - 60 * s, cy + 70 * s), (cx + 60 * s, cy + 70 * s), (cx + 80 * s, cy + 220 * s), (cx - 80 * s, cy + 220 * s)]
    sk.shape(body, fill=SKIN, col=INK, w=5)
    sk.shape([(cx - 82 * s, cy + 210 * s), (cx + 82 * s, cy + 210 * s), (cx + 115 * s, cy + 360 * s), (cx - 115 * s, cy + 360 * s)], fill=SAF, col=INK, w=5)
    sk.line([(cx - 82 * s, cy + 214 * s), (cx + 82 * s, cy + 214 * s)], RED, max(2, int(10 * s)))
    sk.line([(cx - 50 * s, cy + 80 * s), (cx + 60 * s, cy + 210 * s)], WHITE, max(2, int(5 * s)))              # janeu
    for i in range(9):
        a = math.pi * (.18 + .64 * i / 8); sk.dot(cx + 52 * s * math.cos(a), cy + 70 * s + 52 * s * math.sin(a) * .8, 6 * s, WOOD, cost=2)
    for sx in (-1, 1):
        if hug and sx > 0:
            arm = bez((cx + 55 * s, cy + 95 * s), (cx + 140 * s, cy + 90 * s), (cx + 210 * s, cy + 110 * s), (cx + 250 * s, cy + 150 * s), 14)
        elif hug:
            arm = bez((cx - 55 * s, cy + 95 * s), (cx + 20 * s, cy + 170 * s), (cx + 140 * s, cy + 190 * s), (cx + 230 * s, cy + 190 * s), 14)
        else:
            arm = bez((cx + sx * 58 * s, cy + 90 * s), (cx + sx * 110 * s, cy + 140 * s), (cx + sx * 70 * s, cy + 200 * s), (cx + sx * 10 * s, cy + 190 * s), 14)
        sk.line(arm, INK, int(28 * s)); sk.line(arm, SKIN, int(18 * s))
    sk.shape(ellipse_pts(cx, cy - 78 * s, 34 * s, 40 * s), fill=HAIR, col=INK, w=4)                            # jata bun
    sk.line([(cx - 32 * s, cy - 74 * s), (cx + 32 * s, cy - 74 * s)], WOOD, max(2, int(6 * s)))
    sk.shape(ellipse_pts(cx, cy, 52 * s, 58 * s), fill=SKIN, col=INK, w=max(2, int(5 * s)))
    for k in range(3): sk.line([(cx - 24 * s, cy - 36 * s + k * 7 * s), (cx + 24 * s, cy - 36 * s + k * 7 * s)], WHITE, max(2, int(3 * s)))
    sk.dot(cx, cy - 22 * s, 5 * s, RED)
    eye(sk, cx - 20 * s, cy + 2 * s, s * .9); eye(sk, cx + 20 * s, cy + 2 * s, s * .9)
    if sad: sk.line(bez((cx - 12 * s, cy + 40 * s), (cx - 4 * s, cy + 34 * s), (cx + 4 * s, cy + 34 * s), (cx + 12 * s, cy + 40 * s), 6), RED, max(2, int(5 * s)))
    else: sk.line(bez((cx - 12 * s, cy + 34 * s), (cx - 4 * s, cy + 40 * s), (cx + 4 * s, cy + 40 * s), (cx + 12 * s, cy + 34 * s), 6), RED, max(2, int(5 * s)))
    return sk

def buffalo(cx, cy, s, seed=221):
    """Yama's dark buffalo facing right: heavy body, wide curved horns, red-gold saddle cloth, bell on the neck."""
    sk = Sketch(wobble=1.0, seed=seed)
    sk.shape(ellipse_pts(cx, cy, 170 * s, 90 * s), fill=BUFF, col=INK, w=5)
    sk.shape([(cx + 140 * s, cy - 60 * s), (cx + 240 * s, cy - 70 * s), (cx + 270 * s, cy - 10 * s), (cx + 230 * s, cy + 40 * s), (cx + 150 * s, cy + 30 * s)], fill=BUFF, col=INK, w=5)
    for sx in (-1, 1):
        sk.line(bez((cx + 220 * s, cy - 66 * s), (cx + (220 + sx * 70) * s, cy - 110 * s), (cx + (220 + sx * 100) * s, cy - 90 * s), (cx + (220 + sx * 90) * s, cy - 50 * s), 10), INK, max(3, int(14 * s)))
        sk.line(bez((cx + 220 * s, cy - 66 * s), (cx + (220 + sx * 70) * s, cy - 110 * s), (cx + (220 + sx * 100) * s, cy - 90 * s), (cx + (220 + sx * 90) * s, cy - 50 * s), 10), ASH, max(2, int(7 * s)))
    sk.dot(cx + 245 * s, cy - 30 * s, 8 * s, RED)
    sk.shape([(cx - 90 * s, cy - 80 * s), (cx + 60 * s, cy - 80 * s), (cx + 70 * s, cy + 30 * s), (cx - 100 * s, cy + 30 * s)], fill=RED, col=INK, w=4)
    for k in range(5): sk.dot(cx - 70 * s + k * 32 * s, cy + 10 * s, 6 * s, GOLD, cost=2)
    sk.shape(ellipse_pts(cx + 170 * s, cy + 50 * s, 16 * s, 18 * s), fill=GOLD, col=INK, w=3, cost=6)
    for lx in (-120, -80, 80, 120): sk.line([(cx + lx * s, cy + 70 * s), (cx + lx * s, cy + 180 * s)], INK, max(3, int(18 * s)))
    sk.line(bez((cx - 170 * s, cy - 10 * s), (cx - 210 * s, cy + 20 * s), (cx - 205 * s, cy + 90 * s), (cx - 195 * s, cy + 110 * s), 8), INK, max(2, int(6 * s)))
    return sk

def yama(cx, cy, s, seed=231):
    """Yama: dark-green skin, red robe, fierce eyes, mace in the left hand, golden noose coiled in the right."""
    sk = figure(cx, cy, s, YAMA, RED, halo=DIND, fierce=True, seed=seed)
    x = cx - 150 * s
    sk.line([(x, cy + 320 * s), (x, cy - 40 * s)], INK, max(3, int(14 * s)))                                   # mace
    sk.shape(ellipse_pts(x, cy - 80 * s, 46 * s, 52 * s), fill=GOLD, col=INK, w=4, cost=8)
    sk.line(ellipse_pts(cx + 150 * s, cy + 230 * s, 50 * s, 40 * s), ROPE, max(3, int(10 * s)))                 # noose coil
    sk.line(ellipse_pts(cx + 150 * s, cy + 230 * s, 34 * s, 26 * s), ROPE, max(3, int(10 * s)))
    return sk

def kalantaka(cx, cy, s, seed=241):
    """Kalantaka Shiva: ash-blue skin, flames, fierce eyes, trishul, moon and snake."""
    sk = figure(cx, cy, s, ASH, DIND, halo=SAF, fierce=True, flames=True, trishul=True, seed=seed)
    sk.line(ellipse_pts(cx - 30 * s, cy - 120 * s, 22 * s, 14 * s, 200, 340, n=10), WHITE, max(2, int(8 * s)))
    sk.line(bez((cx - 60 * s, cy + 70 * s), (cx - 30 * s, cy + 110 * s), (cx + 30 * s, cy + 110 * s), (cx + 60 * s, cy + 70 * s), 12), GRN, max(3, int(12 * s)))
    return sk

def hourglass(fr, t, t0, cx=540, cy=700, k=1.0):
    """Folk hourglass in a wooden frame; sand falls from top to bottom over the line."""
    d = fr.d; h = 260 * k; w = 170 * k
    if k <= 0: return
    q = clamp((t - t0) / 3.5)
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
    fr.text((cx, cy + h * .62), "16", HF(int(110 * k), "y"), RED, anchor="mm")

def noose(fr, t, t0, sx, sy, ex, ey, rx, ry, dur=.8, snap=False):
    """Golden rope flies from (sx,sy) and opens into a loop around (ex,ey)."""
    k = prog(t, t0, dur)
    if k <= 0: return
    d = fr.d
    n = 40; pts = []
    for i in range(n + 1):
        u = i / n * min(1, k * 1.4)
        x = lerp(sx, ex + rx, u); y = lerp(sy, ey, u) - 140 * math.sin(math.pi * u)
        pts.append((x, y))
    d.line(pts, fill=INK, width=14); d.line(pts, fill=ROPE, width=8)
    lk = clamp((k - .55) / .45)
    if lk > 0:
        a1 = 360 * lk; box = (ex - rx, ey - ry, ex + rx, ey + ry)
        d.arc(box, 0, a1, fill=INK, width=14); d.arc(box, 0, a1, fill=ROPE, width=8)

SK = {}
def sk(key):
    if key in SK: return SK[key]
    def combo(*parts):
        out = Sketch(wobble=1.0, seed=3)
        for p in parts: out.ops += p.ops
        return out
    v = {"hook": lambda: combo(shivling(640, 900, .95, 251), boy(380, 530, .95, 252, hug=True)),
         "parents": lambda: combo(sage(320, 600, .55, seed=261), devi(760, 600, .58, seed=262, robe=GRN)),
         "baby": lambda: baby(540, 600, 1.35, SKIN, SAF, WHITE, 271),
         "boy_sad": lambda: boy(250, 640, .62, 281, sad=True),
         "jaap": lambda: combo(shivling(660, 930, .9, 291), boy(330, 600, .85, 292)),
         "yama": lambda: combo(buffalo(470, 900, .9, 301), yama(460, 610, .58, 302)),
         "hug": lambda: combo(shivling(640, 900, .95, 311), boy(380, 530, .95, 312, hug=True)),
         "yama_s": lambda: combo(yama(220, 620, .38, 321)),
         "shiva": lambda: kalantaka(640, 520, .62, 331),
         "linga_s": lambda: shivling(640, 900, .52, 341),
         "boy_boon": lambda: boy(540, 600, 1.0, 351),
         }[key]()
    SK[key] = v; return v

def drawsk(fr, key, t, t0, dur, tipnib=False):
    tip = sk(key).draw(fr.d, prog(t, t0, dur))
    if tipnib and prog(t, t0, dur) < 1: nib(fr.d, tip, t)

def scene(fr, t, R):
    grp = {"cta": "hook", "loop": "hook"}
    compose(fr, t, R, draw, trans="ink", TR=.42, same=lambda a, b: grp.get(a, a) == grp.get(b, b))

def hook_frame(fr, t, h0, fast):
    write(fr, t, h0, "यमराज का पाश", (540, 340), HF(96, "y"), RED, dur=.5)
    k = prog(t, h0 + .1, .4) if fast else 1
    glow(fr, 600, 720, 330 * k, (250, 200, 90), 130)
    drawsk(fr, "hook", t, h0 + (.1 if fast else -3), .7)
    noose(fr, t, h0 + (.5 if fast else -3), 1000, 440, 540, 730, 260, 120, .7)
    if t > h0 + (.75 if fast else -3):
        write(fr, t, h0 + .75 if fast else h0 - 3, "फेल क्यों हुआ?", (500, 1010), HF(88, "y"), RED, dur=.45, stroke=6)

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); t0 = L.t0; D = min(2.2, (L.t1 - t0) * .75)
    p = (t - t0) / max(.1, L.t1 - t0); mid = t0 + (L.t1 - t0) * .5
    if tag == "hook":
        hook_frame(fr, t, R.T("hook"), True)
    elif tag in ("cta", "loop"):
        hook_frame(fr, t, t0 - 3, False)
    elif tag == "tapas":
        drawsk(fr, "parents", t, t0, D * .8, True)
        write(fr, t, t0 + .1, "ऋषि मृकंडु", (540, 340), HF(96, "y"), RED, dur=.6)
        for i in range(5):                                                       # small havan fire between them
            a = -math.pi / 2 + (i - 2) * .4; h = 50 * (1 + .25 * math.sin(t * 12 + i))
            fr.d.polygon(leaf(540 + math.cos(a) * 25, 880 + math.sin(a) * 25, h, h * .45, math.degrees(a)), fill=RED if i % 2 else SAF, outline=INK)
        fr.d.rectangle((470, 890, 610, 930), fill=WOOD, outline=INK, width=4)
        if p > .5: write(fr, t, mid, "शिव जी का तप", (480, 1010), HF(80, "y"), INK, dur=.5, stroke=6)
    elif tag == "choice":
        write(fr, t, t0 + .1, "शिव का सवाल", (540, 340), HF(96, "y"), RED, dur=.55)
        card(fr, t, t0 + .3, (90, 470, 520, 880), ["लंबी उम्र", "पर", "साधारण"], IND, 62)
        if p > .4: card(fr, t, t0 + (L.t1 - t0) * .42, (560, 470, 990, 880), ["गुणी पुत्र", "पर आयु", "सिर्फ़ 16"], RED, 62)
        if p > .2:
            fr.text((540, 960), "या", HF(80, "y"), INK, anchor="mm")
    elif tag == "birth":
        glow(fr, 540, 680, 380 * prog(t, t0, .5), (250, 210, 120), 150)
        drawsk(fr, "baby", t, t0, D * .7)
        write(fr, t, t0 + .1, "मार्कण्डेय", (540, 340), HF(104, "y"), RED, dur=.55)
        if p > .5: write(fr, t, mid, "गुणी पुत्र", (500, 1010), HF(84, "y"), INK, dur=.45, stroke=6)
    elif tag == "sixteen":
        drawsk(fr, "boy_sad", t, t0, D * .5)
        hourglass(fr, t, t0 + .3, 700, 690, eback(prog(t, t0 + .2, .35)))
        write(fr, t, t0 + .1, "सोलहवाँ साल", (540, 340), HF(96, "y"), RED, dur=.55)
    elif tag == "jaap":
        glow(fr, 660, 700, 300 * prog(t, t0, .6), (250, 210, 120), 120)
        drawsk(fr, "jaap", t, t0, D * .8, True)
        write(fr, t, t0 + .1, "ॐ नमः शिवाय", (540, 340), HF(96, "y"), IND, dur=.6)
        for i in range(3):                                                       # rising Om chant marks
            q = ((t - t0) * .5 + i / 3) % 1
            fr.text((420 + i * 70, 520 - 160 * q), "ॐ", HF(54, "y"), SAF, anchor="mm")
        if p > .55: write(fr, t, t0 + (L.t1 - t0) * .55, "दिन-रात जाप", (480, 1010), HF(80, "y"), INK, dur=.5, stroke=6)
    elif tag == "yama":
        fr.img = Image.blend(fr.img, Image.new("RGB", (W, H), (60, 40, 50)), .18 * prog(t, t0, .4)); fr.d = ImageDraw.Draw(fr.img)
        drawsk(fr, "yama", t, t0, D * .8, True)
        write(fr, t, t0 + .1, "यमराज!", (540, 340), HF(110, "y"), RED, dur=.45)
    elif tag == "paash":
        drawsk(fr, "hug", t, t0, .6)
        write(fr, t, t0 + .1, "पाश फेंका!", (540, 340), HF(100, "y"), RED, dur=.5)
        noose(fr, t, t0 + (L.t1 - t0) * .4, 1000, 440, 540, 730, 260, 120, .9)
        if p > .7: write(fr, t, t0 + (L.t1 - t0) * .7, "शिवलिंग पर भी!", (470, 1010), HF(80, "y"), RED, dur=.45, stroke=6)
    elif tag == "shiva":
        glow(fr, 640, 600, 460 * prog(t, t0, .5), (250, 170, 80), 170)
        drawsk(fr, "linga_s", t, t0 - 3, .1)
        drawsk(fr, "shiva", t, t0 + .1, D * .8)
        drawsk(fr, "yama_s", t, t0 - 3, .1)
        write(fr, t, t0 + .1, "शिव प्रकट!", (390, 340), HF(100, "y"), RED, dur=.5)
        if p > .6: card(fr, t, t0 + (L.t1 - t0) * .6, (230, 945, 750, 1040), ["कालांतक"], RED, 70)
    elif tag == "boon":
        glow(fr, 540, 680, 440 * prog(t, t0, .6), (250, 210, 110), 160)
        for i in range(12):
            a = i / 12 * 2 * math.pi + t * .4; rr_ = 330
            fr.d.line([(540 + rr_ * math.cos(a), 700 + rr_ * math.sin(a)), (540 + (rr_ + 40) * math.cos(a), 700 + (rr_ + 40) * math.sin(a))], fill=GOLD, width=6)
        drawsk(fr, "boy_boon", t, t0, D * .7, True)
        write(fr, t, t0 + .1, "चिरंजीवी!", (540, 340), HF(104, "y"), RED, dur=.5)
        if p > .45: card(fr, t, t0 + (L.t1 - t0) * .45, (240, 960, 760, 1050), ["हमेशा 16 साल"], INK, 60)
    elif tag == "date":
        k = eback(prog(t, t0 + .1, .35))
        fr.d.rounded_rectangle((150, 420, 930, 420 + 560 * k), 26, fill=CREAM, outline=INK, width=6)
        fr.d.rectangle((150, 420, 930, 510), fill=RED, outline=INK, width=6)
        for x in (260, 820): fr.d.ellipse((x - 16, 400, x + 16, 432), fill=GOLD, outline=INK, width=4)
        if k > .9:
            fr.text((540, 465), "महामृत्युंजय मंत्र", HF(58, "b"), CREAM, anchor="mm")
            if p > .35:
                fr.text((540, 600), "ॐ त्र्यम्बकं यजामहे", HF(70, "y"), IND, anchor="mm")
                fr.text((540, 700), "सुगन्धिं पुष्टिवर्धनम्", HF(62, "y"), INK, anchor="mm")
                fr.text((540, 840), "मार्कण्डेय की कथा", HF(58, "b"), RED, anchor="mm")

PREVIEW_STYLE = dict(fg=CREAM, hi=GOLDL, bg=(43, 27, 18, 230), fontfile=HFP("b"), size=56, lh=70, maxchars=26)

def build(out):
    A.STYLES["katha"] = dict(bpm=70, prog=[50, 48, 53, 50], q=[0, 7, 12, 15], lead="pluck", drums="soft")
    R = Reel(NAME, "katha", LN.KATHA8, tone="warm", seed=15)
    R.cap_style.update(PREVIEW_STYLE); R.nat_speed = float(os.environ.get("NAT_SPEED", "1.2"))
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="बच निकलने वाले को भेजो", icon="send", at=round(dur * .38, 2), bg=RED, fg=CREAM, fontfile=HFP("b"))
    R.cta = dict(at=R.T("cta"), icon="send", head="ये कहानी भेजो", body="उस दोस्त को जो हर\nबार आख़िरी मिनट पर\nबच निकलता है…", bg=CREAM, acc=RED, fg=INK,
                 fontfile=HFP("b"), until=R.T("loop") - .05)
    tags = ["tapas", "choice", "birth", "sixteen", "jaap", "yama", "paash", "shiva", "boon", "date", "cta", "loop"]
    stills = sorted([.4, 1.2] + [R.T(x) + .9 for x in tags] + [R.line(x).t1 - .2 for x in ("tapas", "choice", "birth", "sixteen", "jaap", "yama", "paash", "shiva", "boon", "date")]
                    + [R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
