"""Dev Katha · Ep 10 · "Ghar se nikaala gaya chor rajkumar ... raja ban gaya?" (Saphala Ekadashi) — STYLE: Kalamkari Ink (approved 9 Nov 2026).
Copies the Ep 1-9 look: everything draws itself stroke by stroke in dark-brown ink on cream paper, flat folk fills,
quill nib on headlines, ink-bleed transitions, scalloped borders outside the safe zone. Original folk figures only.
New motifs: a big folk Peepal tree with heart-shaped drip-tip leaves and buttress roots, a crown riding a Peepal leaf (hook),
flying gold coins, King Mahishmana pointing the way out, frost-blue night with drawn snowflakes and wind curls, a noon sun with
falling fruits, a fruit offering heaped at the Peepal's roots, upvas / jagran tick chips, and a crown descending back onto the prince."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageChops
from kit import *                      # noqa: F401,F403
from drawon import Sketch, ellipse_pts, bez, leaf
import lines_katha10 as LN
import audio as A
from katha_ep1 import (BGI, INK, RED, SAF, GOLD, GOLDL, IND, DIND, GRN, SKIN, CREAM, BLUE,
                       eye, head, figure, nib, write, glow)
from katha_ep4 import king
from katha_ep5 import moon, crown
from katha_ep6 import sun, tick
from katha_ep7 import card, WOOD, WHITE
from katha_ep8 import boy
from katha_ep9 import throne, prince, vishnu, conch, chakra, star_poly, TRUNK, LEAFG, NIGHT

NAME = "DevKatha_Ep10_SaphalaEkadashi"
FROST = (120, 160, 210); FRUIT = [(214, 70, 40), (236, 150, 40), (200, 170, 40), (170, 60, 90)]

# ---------------------------------------------------------------- new folk motifs
def peepal_leaf(cx, cy, L, ang):
    """Heart-shaped Peepal leaf with the long drip tip, pointing along ang (degrees)."""
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    loc = []
    for i in range(25):                                    # local frame: base at (0,0), tip at (L,0)
        u = i / 24; th = math.pi * u
        r = .5 * L * (1 - .15 * math.cos(th)); x = .42 * L - .42 * L * math.cos(th) * .95
        loc.append((x, r * math.sin(th) * .9))
    pts = [(0, 0)] + loc[1:] + [(L * 1.15, 0)] + [(x, -y) for x, y in reversed(loc[1:])]
    return [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]

def peepal(cx, base, s, seed=601, n=14):
    sk_ = Sketch(wobble=1.0, seed=seed)
    trunk = [(cx - 70 * s, base), (cx - 30 * s, base - 30 * s), (cx - 34 * s, base - 300 * s), (cx + 34 * s, base - 300 * s),
             (cx + 30 * s, base - 30 * s), (cx + 70 * s, base)]
    sk_.shape(trunk, fill=TRUNK, col=INK, w=5)
    for sx in (-1, 1):                                                                   # buttress roots + branches
        sk_.line(bez((cx + sx * 20 * s, base - 40 * s), (cx + sx * 60 * s, base - 10 * s), (cx + sx * 110 * s, base), (cx + sx * 150 * s, base + 6 * s), 10), INK, max(3, int(8 * s)))
        sk_.line(bez((cx, base - 260 * s), (cx + sx * 80 * s, base - 320 * s), (cx + sx * 160 * s, base - 360 * s), (cx + sx * 220 * s, base - 380 * s), 10), TRUNK, max(3, int(18 * s)))
    sk_.shape(ellipse_pts(cx, base - 470 * s, 300 * s, 210 * s), fill=LEAFG, col=INK, w=5)
    import random; rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi); rr_ = math.sqrt(rnd.uniform(.05, 1))
        x = cx + 250 * s * rr_ * math.cos(a); y = base - 470 * s + 170 * s * rr_ * math.sin(a)
        sk_.shape(peepal_leaf(x, y, 70 * s, rnd.uniform(40, 140)), fill=GRN if i % 2 else (110, 170, 70), col=INK, w=3, cost=6)
    return sk_

def thief(cx, cy, s, seed):
    return boy(cx, cy, s, seed, sad=True)

def fruit(d, x, y, r, col):
    d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline=INK, width=4)
    d.line([(x, y - r), (x + 4, y - r - 14)], fill=INK, width=4)
    d.polygon(leaf(x + 14, y - r - 8, 22, 10, -30), fill=GRN, outline=INK)

def snowflake(d, x, y, r, rot):
    for i in range(3):
        a = rot + i * math.pi / 3
        d.line([(x - r * math.cos(a), y - r * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a))], fill=WHITE, width=4)
    d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=WHITE)

def wind(d, t, y, x0, k):
    q = (t * .7 + y / 300) % 1; xs = x0 + 500 * q
    pts = [(xs + i * 18, y + 14 * math.sin(i * .7 + t * 3)) for i in range(12)]
    d.line(pts, fill=WHITE, width=5)

def coin(d, x, y, r=26):
    d.ellipse((x - r, y - r * .55, x + r, y + r * .55), fill=GOLD, outline=INK, width=4)
    d.ellipse((x - r * .45, y - r * .25, x + r * .45, y + r * .25), outline=INK, width=2)

SK = {}
def sk(key):
    if key in SK: return SK[key]
    def combo(*parts):
        out = Sketch(wobble=1.0, seed=3)
        for p in parts: out.ops += p.ops
        return out
    v = {"king": lambda: combo(throne(380, 900, .75, 611), king(380, 610, .52, IND, 612), prince(800, 690, .55, 613)),
         "wicked": lambda: prince(540, 600, .78, 621),
         "exile": lambda: combo(throne(760, 900, .7, 631), king(760, 620, .5, IND, 632)),
         "peepal": lambda: combo(peepal(640, 985, .8, 641), thief(450, 790, .4, 642)),
         "cold": lambda: thief(540, 600, .75, 651),
         "fruits_tree": lambda: peepal(380, 1000, .8, 661, n=10),
         "fruits_boy": lambda: thief(800, 690, .5, 662),
         "offer": lambda: combo(peepal(540, 985, .8, 671), boy(840, 730, .42, 672)),
         "boon": lambda: combo(vishnu(400, 580, .55, 681), prince(830, 730, .42, 682)),
         }[key]()
    SK[key] = v; return v

def drawsk(fr, key, t, t0, dur, tipnib=False):
    tip = sk(key).draw(fr.d, prog(t, t0, dur))
    if tipnib and prog(t, t0, dur) < 1: nib(fr.d, tip, t)

def scene(fr, t, R):
    grp = {"cta": "hook", "loop": "hook"}
    compose(fr, t, R, draw, trans="ink", TR=.42, same=lambda a, b: grp.get(a, a) == grp.get(b, b))

def hook_frame(fr, t, h0, fast):
    write(fr, t, h0, "चोर राजकुमार", (540, 340), HF(96, "y"), RED, dur=.45)
    k = eback(prog(t, h0 + .05, .45)) if fast else 1
    if k > 0:
        glow(fr, 540, 690, 260 * k, (250, 210, 120), 120)
        fr.d.polygon(peepal_leaf(540, 900 - 40 * (1 - k), 330 * k, -90), fill=GRN, outline=INK)
        fr.d.line([(540, 900), (540, 900 - 330 * k * 1.05)], fill=INK, width=4)
        for sx in (-1, 1):
            for j in range(4): fr.d.line([(540, 860 - j * 70 * k), (540 + sx * 110 * k, 820 - j * 70 * k - 30)], fill=INK, width=3)
        bob = 8 * math.sin(t * 5)
        if t > h0 + (.35 if fast else -3): crown(fr.d, 540, 560 + bob, 1.05 * eback(prog(t, h0 + .35, .35)) if fast else 1.05)
        moon(fr.d, 870, 450, 50, k)
    if t > h0 + (.8 if fast else -3):
        write(fr, t, h0 + .8 if fast else h0 - 3, "राजा कैसे बना?", (490, 1005), HF(84, "y"), RED, dur=.4, stroke=6)

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); t0 = L.t0; D = min(2.2, (L.t1 - t0) * .75)
    p = (t - t0) / max(.1, L.t1 - t0); mid = t0 + (L.t1 - t0) * .5
    if tag == "hook":
        hook_frame(fr, t, R.T("hook"), True)
    elif tag in ("cta", "loop"):
        hook_frame(fr, t, t0 - 3, False)
    elif tag == "king":
        drawsk(fr, "king", t, t0, D * .9, True)
        write(fr, t, t0 + .1, "चंपावती", (540, 340), HF(100, "y"), RED, dur=.55)
        if p > .55: card(fr, t, t0 + (L.t1 - t0) * .55, (560, 950, 900, 1045), ["लुंपक"], RED, 70)
    elif tag == "wicked":
        drawsk(fr, "wicked", t, t0 - 3, .1)
        write(fr, t, t0 + .1, "धन उड़ाया!", (540, 340), HF(100, "y"), RED, dur=.5)
        for i in range(10):                                                         # coins flying out of his hands
            q = ((t - t0) * .8 + i / 10) % 1; sx = -1 if i % 2 else 1; a = .3 + (i % 5) * .25
            x = 540 + sx * (90 + 360 * q * math.cos(a)); y = 760 - 330 * q * math.sin(a) + 260 * q * q
            if 90 < x < 990 and 420 < y < 940: coin(fr.d, x, y)
        if p > .55: card(fr, t, t0 + (L.t1 - t0) * .55, (130, 950, 890, 1045), ["देवताओं का अपमान"], IND, 60)
    elif tag == "exile":
        drawsk(fr, "exile", t, t0, D * .7, True)
        write(fr, t, t0 + .1, "राज्य से बाहर!", (540, 340), HF(96, "y"), RED, dur=.5)
        q = clamp((p - .25) / .6)
        arm = [(690, 700), (560, 650)]; fr.d.line(arm, fill=INK, width=26); fr.d.line(arm, fill=SKIN, width=16)
        fr.d.polygon([(560, 640), (520, 650), (560, 662)], fill=SKIN, outline=INK)
        bx = lerp(470, 200, q)
        boy(bx, 720, .5, 633, sad=True).draw(fr.d, 1)
        for i in range(3): fr.d.line([(bx + 90 + i * 30, 760 + i * 25), (bx + 150 + i * 30, 760 + i * 25)], fill=RED, width=6)
        if p > .5: write(fr, t, t0 + (L.t1 - t0) * .5, "देश निकाला!", (480, 1005), HF(88, "y"), RED, dur=.4, stroke=6)
    elif tag == "peepal":
        moon(fr.d, 190, 470, 60, prog(t, t0, .4))
        drawsk(fr, "peepal", t, t0, D * .85, True)
        write(fr, t, t0 + .1, "पुराना पीपल", (540, 340), HF(96, "y"), GRN, dur=.55)
        if p > .55:
            for i in range(5):                                                       # sneaking footprints toward the city
                if p > .55 + i * .06: fr.d.ellipse((390 - i * 60 - 12, 1018 - (i % 2) * 14 - 8, 390 - i * 60 + 12, 1018 - (i % 2) * 14 + 8), fill=INK)
            card(fr, t, t0 + (L.t1 - t0) * .62, (90, 885, 395, 975), ["रात को चोरी"], RED, 50)
    elif tag == "cold":
        ov = Image.new("RGB", (W, H), FROST); fr.img = Image.blend(fr.img, ov, .35 * prog(t, t0, .5)); fr.d = ImageDraw.Draw(fr.img)
        drawsk(fr, "cold", t, t0, D * .7, True)
        write(fr, t, t0 + .1, "पौष की ठंड", (540, 340), HF(100, "y"), IND, dur=.5)
        for i in range(14):
            q = ((t - t0) * .25 + i / 14) % 1
            snowflake(fr.d, 110 + (i * 137) % 860, 420 + 520 * q, 14 + (i % 3) * 5, t * 1.5 + i)
        for y in (520, 640, 760): wind(fr.d, t, y, 100, 1)
        if p < .6:
            amp = 6; fr.img = ImageChops.offset(fr.img, int(amp * math.sin(t * 55)), 0); fr.d = ImageDraw.Draw(fr.img)
        else:
            dk = clamp((p - .6) / .3); fr.img = Image.blend(fr.img, Image.new("RGB", (W, H), (30, 30, 50)), .35 * dk); fr.d = ImageDraw.Draw(fr.img)
            write(fr, t, t0 + (L.t1 - t0) * .62, "बेहोश!", (470, 1005), HF(92, "y"), RED, dur=.35, stroke=6)
    elif tag == "fruits":
        sun_k = prog(t, t0, .6)
        if sun_k > 0: sun(820, 470, 80, 691).draw(fr.d, sun_k)
        drawsk(fr, "fruits_tree", t, t0, D * .6)
        drawsk(fr, "fruits_boy", t, t0 + .3, D * .5)
        write(fr, t, t0 + .1, "एकादशी", (540, 340), HF(104, "y"), SAF, dur=.5)
        if p > .4:
            for i in range(6):                                                       # fruits drop from the canopy
                ti = t0 + (L.t1 - t0) * (.4 + i * .07)
                if t < ti: continue
                q = clamp((t - ti) / .5); x = 220 + i * 55; y = lerp(600, 935 - (i % 2) * 22, q * q)
                fruit(fr.d, x, y, 24, FRUIT[i % 4])
            card(fr, t, t0 + (L.t1 - t0) * .7, (560, 950, 900, 1045), ["गिरे हुए फल"], RED, 56)
    elif tag == "offer":
        moon(fr.d, 180, 460, 50, 1)
        drawsk(fr, "offer", t, t0, D * .8, True)
        write(fr, t, t0 + .1, "हे हरि!", (540, 340), HF(104, "y"), IND, dur=.45)
        for i in range(7):                                                           # fruit heap at the roots
            x = 450 + (i % 4) * 46 + (i // 4) * 23; y = 975 - (i // 4) * 40
            if p > .2 + i * .03: fruit(fr.d, x, y, 22, FRUIT[i % 4])
        for i in range(3):                                                           # tears
            q = ((t - t0) * .9 + i / 3) % 1
            fr.d.ellipse((822 - 6, 745 + 50 * q - 9, 822 + 6, 745 + 50 * q + 9), fill=BLUE)
        if p > .45: card(fr, t, t0 + (L.t1 - t0) * .45, (85, 885, 420, 975), ["ये आप ही लो!"], RED, 48)
    elif tag == "boon":
        glow(fr, 400, 600, 440 * prog(t, t0, .5), (180, 200, 250), 170)
        drawsk(fr, "boon", t, t0 + .05, D * .7)
        if p > .25:
            chakra(fr.d, 400 + 190 * .55 + 10, 580 - 50 * .55 - 40, 34, t)
            conch(fr.d, 400 - 190 * .55 - 20, 580 - 50 * .55 - 30, 28, 0)
        write(fr, t, t0 + .1, "अनजाने में व्रत", (540, 340), HF(86, "y"), IND, dur=.5)
        for i, lbl in enumerate(("उपवास", "जागरण")):
            ts = t0 + (L.t1 - t0) * (.12 + i * .12)
            if t > ts:
                card(fr, t, ts, (640, 410 + i * 90, 920, 485 + i * 90), [lbl], GRN, 52)
        if p > .55:
            q = eback(prog(t, t0 + (L.t1 - t0) * .55, .6)); cy_ = lerp(450, 650, clamp(q))
            crown(fr.d, 830, cy_, .5)
            write(fr, t, t0 + (L.t1 - t0) * .62, "राज्य वापस!", (470, 1005), HF(90, "y"), RED, dur=.45, stroke=6)
    elif tag == "date":
        k = eback(prog(t, t0 + .1, .35))
        fr.d.rounded_rectangle((200, 420, 880, 420 + 540 * k), 26, fill=CREAM, outline=INK, width=6)
        fr.d.rectangle((200, 420, 880, 500), fill=GRN, outline=INK, width=6)
        for x in (300, 780): fr.d.ellipse((x - 16, 400, x + 16, 432), fill=GOLD, outline=INK, width=4)
        if k > .9:
            fr.text((540, 460), "सफला एकादशी 2027", HF(54, "b"), CREAM, anchor="mm")
            fr.text((540, 560), "पौष कृष्ण एकादशी", HF(56, "b"), INK, anchor="mm")
            if p > .4:
                fr.text((540, 680), "रविवार", HF(80, "y"), IND, anchor="mm")
                fr.text((540, 800), "3 जनवरी", HF(110, "y"), RED, anchor="mm")
                for i in range(3): fruit(fr.d, 470 + i * 70, 905, 22, FRUIT[i])

PREVIEW_STYLE = dict(fg=CREAM, hi=GOLDL, bg=(43, 27, 18, 230), fontfile=HFP("b"), size=56, lh=70, maxchars=26)

def build(out):
    A.STYLES["katha"] = dict(bpm=70, prog=[50, 46, 48, 50], q=[0, 7, 12, 14], lead="pluck", drums="soft")
    R = Reel(NAME, "katha", LN.KATHA10, tone="warm", seed=17)
    R.cap_style.update(PREVIEW_STYLE); R.nat_speed = float(os.environ.get("NAT_SPEED", "1.3"))
    dur = R.build_audio(f"{out}/cache")
    if os.environ.get("VOICE_ONLY"): return R, None
    R.nudge = dict(text="संकल्प वाले दोस्त को भेजो", icon="send", at=round(dur * .38, 2), bg=RED, fg=CREAM, fontfile=HFP("b"))
    R.cta = dict(at=R.T("cta"), icon="send", head="ये कहानी भेजो", body="उस दोस्त को\nजो हर नए साल\nनई शुरुआत करता है…", bg=CREAM, acc=RED, fg=INK,
                 fontfile=HFP("b"), until=R.T("loop") - .05)
    tags = ["king", "wicked", "exile", "peepal", "cold", "fruits", "offer", "boon", "date", "cta", "loop"]
    stills = sorted([.4, 1.2] + [R.T(x) + .9 for x in tags] + [R.line(x).t1 - .2 for x in tags[:9]]
                    + [R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    if path: print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
    else: print("voice done", round(R.dur, 1), "s")
