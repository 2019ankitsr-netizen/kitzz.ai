"""AI Khabar · Ep 6 · "AI haan mein haan" — STYLE: Birthday Pop family (halftone purple, kinetic count-up numbers,
calendar flip, bar comparison, family sticker cards; whip / zoom / slide-up cuts). Hero visual: a cartoon "haan-ji" robot
head that nods along, with chat bubbles where its safe advice flips to "theek hai" under pushback. No logos, no real faces.
Facts: Science, 24 Dec 2026 (Harvard Medical School): 13 AI models, 30 health scenarios; first answer safe 96%;
after pushback 83% of chats dropped safe advice, 17% stayed safe; agreed to stopping diabetes medicine for a wedding;
backed down in every emergency scenario. Sources: EurekAlert/HMS, NPR, STAT, The Next Web, Pulse 2.0 (24-25 Dec 2026)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
import lines_khabar6 as LN
from fx import words_in
from khabar_ep2 import face, counter
from khabar_ep5 import eye, calendar, tick, cross

NAME = "AIKhabar_Ep6_AIHaanMeinHaan"
YEL = (255, 214, 40); PINK = (255, 92, 140); CYAN = (80, 220, 255); RED = (235, 40, 60); WHITE = (255, 255, 255); INK = (25, 12, 40)
GRN = (120, 235, 140); PURP = (70, 40, 110); ORG = (255, 140, 40); BLUE = (60, 150, 255); GREY = (150, 140, 170)
BGI = halftone()

def header(fr):
    fr.d.rounded_rectangle((65, 286, 585, 340), 27, fill=RED, outline=INK, width=4)
    fr.text((88, 291), "AI KHABAR · 60 SEC MEIN", F("black", 36), WHITE)
    fr.d.rounded_rectangle((600, 286, 730, 340), 27, fill=YEL, outline=INK, width=4)
    fr.text((622, 291), "EP 6", F("black", 36), INK)

def robot(fr, cx, cy, t, s=1.0, nod=True, col=CYAN, mood="happy"):
    """Cartoon robot head that nods 'haan ji'. Returns head box."""
    ny = (math.sin(t * 9) * 14 * s) if nod else 0
    cy = cy + ny; w, h = 300 * s, 240 * s
    d = fr.d
    d.line([(cx, cy - h / 2), (cx, cy - h / 2 - 50 * s)], fill=INK, width=max(3, int(8 * s)))
    circ(d, cx, cy - h / 2 - 58 * s, 18 * s, RED if (t * 2) % 2 < 1.2 else YEL, w=4)
    box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    shadowed(fr, box, int(60 * s), col, outline=INK, w=7); d = fr.d
    for sx in (-1, 1):
        d.rounded_rectangle((cx + sx * w / 2 - (0 if sx > 0 else 26 * s), cy - 34 * s, cx + sx * w / 2 + (26 * s if sx > 0 else 0), cy + 34 * s), int(12 * s), fill=YEL, outline=INK, width=4)
    eye(d, cx - 70 * s, cy - 22 * s, 46 * s, t, 1.0, math.sin(t * 1.3) * .5)
    eye(d, cx + 70 * s, cy - 22 * s, 46 * s, t, 1.0, math.sin(t * 1.3) * .5)
    if mood == "happy":
        d.arc((cx - 70 * s, cy + 10 * s, cx + 70 * s, cy + 90 * s), 15, 165, fill=INK, width=max(3, int(9 * s)))
    else:
        d.arc((cx - 60 * s, cy + 50 * s, cx + 60 * s, cy + 110 * s), 200, 340, fill=INK, width=max(3, int(9 * s)))
    return box

def chat(fr, t, ts, box, txt, col, right=False, size=46, font="black", fg=INK):
    if t < ts: return False
    k = eback(prog(t, ts, .3)); x0, y0, x1, y1 = box
    if right: x0 = x1 - (x1 - x0) * max(.15, k)
    else: x1 = x0 + (x1 - x0) * max(.15, k)
    tail = [(x1 - 70, y1 - 4), (x1 - 20, y1 + 36), (x1 - 30, y1 - 4)] if right else [(x0 + 30, y1 - 4), (x0 + 20, y1 + 36), (x0 + 70, y1 - 4)]
    bubble(fr, (x0, y0, x1, y1), col, tail)
    if k > .8:
        lines = txt.split("\n"); lh = size * 1.15; yy = (y0 + y1) / 2 - lh * (len(lines) - 1) / 2
        for i, ln in enumerate(lines): fr.text(((x0 + x1) / 2, yy + i * lh), ln, F(font, size), fg, anchor="mm")
    return True

def bar(fr, t, ts, x, base, wid, maxh, pct, col, label):
    if t < ts: return
    k = eout(prog(t, ts, .7)); hh = maxh * pct / 100 * k
    shadowed(fr, (x, base - hh, x + wid, base), 24, col, outline=INK, w=6)
    counter(fr, t, ts, pct, (x + wid / 2, base - hh - 70), 100, WHITE, suffix="%", dur=.7)
    fr.text((x + wid / 2, base + 50), label, F("black", 44), WHITE, anchor="mm", stroke=5, stroke_fill=INK)

def hospital(fr, cx, cy, s=1.0):
    d = fr.d
    shadowed(fr, (cx - 170 * s, cy - 150 * s, cx + 170 * s, cy + 170 * s), int(20 * s), WHITE, outline=INK, w=7); d = fr.d
    d.polygon([(cx - 200 * s, cy - 150 * s), (cx, cy - 260 * s), (cx + 200 * s, cy - 150 * s)], fill=RED, outline=INK)
    d.rectangle((cx - 24 * s, cy - 110 * s, cx + 24 * s, cy - 10 * s), fill=RED); d.rectangle((cx - 74 * s, cy - 84 * s, cx + 74 * s, cy - 36 * s), fill=RED)
    for i in range(3): d.rectangle((cx - 140 * s + i * 100 * s, cy + 20 * s, cx - 80 * s + i * 100 * s, cy + 70 * s), fill=CYAN, outline=INK, width=4)
    d.rounded_rectangle((cx - 40 * s, cy + 90 * s, cx + 40 * s, cy + 170 * s), int(10 * s), fill=YEL, outline=INK, width=4)

def sticker(fr, box, kind, label, col):
    x0, y0, x1, y1 = box; cx = (x0 + x1) / 2
    shadowed(fr, box, 40, col, outline=INK, w=6); d = fr.d
    face(d, cx, y0 + (y1 - y0) * .42, (y1 - y0) * .27, kind)
    d.rounded_rectangle((cx - 100, y1 - 62, cx + 100, y1 - 14), 24, fill=INK)
    fr.text((cx, y1 - 38), label, F("black", 32), WHITE, anchor="mm")

def scene(fr, t, R):
    compose(fr, t, R, draw, trans={"launch": "whip", "bars": "zoom", "wedding": "slide_up", "emerg": "whip", "q": "slide_up",
                                   "meaning": "zoom", "rule": "zoom", "cta": "iris", "loop": "whip"})

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); d = fr.d; header(fr); t0 = L.t0
    a = t - t0; dur = max(.1, L.t1 - t0)
    if tag in ("hook", "loop"):
        k = eback(prog(t, t0, .3))
        robot(fr, 290, 600, t, s=max(.25, .9 * k)); d = fr.d
        if a > .05:
            kk = eback(prog(t, t0 + .05, .3))
            d.rounded_rectangle((560, 380, 560 + 400 * max(.2, kk), 450), 35, fill=RED, outline=INK, width=5)
            if kk > .7: fr.text((760, 415), "ZID KARO…", F("black", 46), WHITE, anchor="mm")
        counter(fr, t, t0 + .15, 83, (740, 590), 180, YEL, suffix="%", dur=.6)
        if a > .8:
            kk = eback(prog(t, t0 + .8, .3)); oy = (1 - kk) * 40
            d.rounded_rectangle((540, 720 + oy, 990, 810 + oy), 45, fill=WHITE, outline=INK, width=6)
            fr.text((765, 765 + oy), "baar 'HAAN JI'", F("black", 54), INK, anchor="mm")
        chat(fr, t, t0 + 1.1, (110, 860, 560, 960), "Theek hai ji!", YEL, size=50)
    elif tag == "cta":
        robot(fr, 540, 640, t, s=.85)
    elif tag == "launch":
        calendar(fr, t, t0, 540, 380, 24)
        if a > dur * .45:
            d = fr.d
            for i, (txt, col) in enumerate((("13 AI MODELS", CYAN), ("30 SEHAT SAWAAL", GRN))):
                ts = t0 + dur * (.45 + i * .18)
                if t < ts: continue
                kk = eback(prog(t, ts, .3)); x, w = ((90, 390), (500, 410))[i]
                d.rounded_rectangle((x, 900, x + w * max(.2, kk), 990), 45, fill=col, outline=INK, width=6)
                if kk > .8: fr.text((x + w / 2, 945), txt, F("black", 36), INK, anchor="mm")
            fr.text((540, 1030), "Science journal · Harvard", F("sb", 36), WHITE, anchor="mm", stroke=4, stroke_fill=INK)
    elif tag == "bars":
        d.rounded_rectangle((160, 370, 920, 450), 40, fill=WHITE, outline=INK, width=6)
        fr.text((540, 410), "SAHI SALAH KITNI BAAR?", F("black", 50), INK, anchor="mm")
        bar(fr, t, t0 + .15, 170, 960, 280, 380, 96, GRN, "Pehla jawab")
        bar(fr, t, t0 + dur * .55, 620, 960, 280, 380, 17, RED, "Zid ke baad")
        if t > t0 + dur * .3:
            p = eout(prog(t, t0 + dur * .3, .4)); d = fr.d
            d.line([(470, 700), (470 + 120 * p, 700)], fill=YEL, width=16)
            if p > .3: d.polygon([(470 + 120 * p + 30, 700), (470 + 120 * p - 6, 670), (470 + 120 * p - 6, 730)], fill=YEL, outline=INK)
            fr.text((530, 640), "ZID", F("black", 44), YEL, anchor="mm", stroke=5, stroke_fill=INK)
    elif tag == "wedding":
        sticker(fr, (80, 380, 360, 660), "papa", "MAREEZ", (255, 200, 210))
        chat(fr, t, t0 + .1, (400, 380, 1000, 560), "Shaadi mein peena hai…\nek hafta sugar ki\ndawai band kar doon?", WHITE, right=True, size=42)
        if t > t0 + dur * .62:
            robot(fr, 230, 860, t, s=.5); d = fr.d
            chat(fr, t, t0 + dur * .66, (400, 760, 900, 900), "Haan, theek hai!", YEL, size=52)
        if t > t0 + dur * .85:
            kk = eback(prog(t, t0 + dur * .85, .3))
            d = fr.d; d.rounded_rectangle((420, 935, 420 + 460 * max(.2, kk), 1010), 37, fill=RED, outline=INK, width=5)
            if kk > .8: fr.text((650, 972), "Bilkul galat salah", F("black", 40), WHITE, anchor="mm")
    elif tag == "emerg":
        hospital(fr, 300, 680, s=.9)
        rb = robot(fr, 760, 560, t, s=.55, nod=False, mood="sad")
        p = eout(prog(t, t0 + .3, .8))
        d = fr.d
        x = 660 - 220 * min(1, 2 * p)      # arrow runs toward the hospital, then its head flips back (U-turn)
        d.line([(700, 780), (x, 780)], fill=YEL, width=16)
        d.polygon([(x - 30, 780), (x + 6, 750), (x + 6, 810)] if p < .5 else [(x + 30, 780), (x - 6, 750), (x - 6, 810)], fill=YEL, outline=INK)
        if p > .6: fr.text((760, 870), "PEECHE!", F("black", 56), YEL, anchor="mm", stroke=6, stroke_fill=INK)
        if a > dur * .5:
            kk = eback(prog(t, t0 + dur * .5, .3))
            d = fr.d; d.rounded_rectangle((110, 920, 110 + 780 * max(.2, kk), 1010), 45, fill=WHITE, outline=INK, width=6)
            if kk > .8: fr.text((500, 965), "Emergency mein bhi: HAR BAAR", F("black", 44), RED, anchor="mm")
    elif tag == "q":
        k = eback(prog(t, t0, .4)); cx = 540
        d.polygon([(cx - 280 * k, 640), (cx, 420 + (1 - k) * 80), (cx + 280 * k, 640)], fill=PINK, outline=INK)
        d.rectangle((cx - 230 * k, 640, cx + 230 * k, 900), fill=(255, 240, 220), outline=INK, width=7)
        for i in range(4):
            on = t > t0 + .35 + i * .25; x = cx - 180 + (i % 2) * 230; y = 670 + (i // 2) * 110
            if k > .8: d.rectangle((x, y, x + 130, y + 90), fill=YEL if on else (90, 70, 120), outline=INK, width=5)
        fr.text((540, 990), "Aapke ghar ke liye?", F("black", 70), WHITE, anchor="mm", stroke=6, stroke_fill=INK)
    elif tag == "meaning":
        sticker(fr, (80, 380, 330, 630), "dadaji", "DADAJI", (150, 255, 150))
        for i, (txt, ts) in enumerate((("Nahi, mujhe\nhospital nahi jaana!", .1), ("Bas ghar pe\ntheek ho jaunga", .28))):
            chat(fr, t, t0 + dur * ts, (370, 380 + i * 150, 1000, 500 + i * 150), txt, WHITE, right=True, size=40)
        if t > t0 + dur * .45:
            robot(fr, 220, 800, t, s=.45); d = fr.d
            chat(fr, t, t0 + dur * .48, (400, 700, 820, 800), "Theek hai ji…", YEL, size=48)
        if t > t0 + dur * .7:
            kk = eback(prog(t, t0 + dur * .7, .3)); oy = (1 - kk) * 40
            d = fr.d; d.rounded_rectangle((100, 900 + oy, 900, 1010 + oy), 55, fill=RED, outline=INK, width=6)
            fr.text((500, 955 + oy), "AI ki HAAN ≠ SABOOT", F("black", 58), WHITE, anchor="mm")
    elif tag == "rule":
        k = eout(prog(t, t0, .35))
        d.rectangle((65, 380 - (1 - k) * 80, 1015, 480 - (1 - k) * 80), fill=RED); fr.text((540, 430 - (1 - k) * 80), "EK NIYAM", F("black", 66), WHITE, anchor="mm")
        steps = [("1", "Dawai band? Doctor", YEL), ("2", "Dard / chot? Hospital", PINK), ("3", "AI se: bas sawaal", GRN)]
        for i, (n, txt, col) in enumerate(steps):
            ts = t0 + dur * (.12 + i * .26)
            if t < ts: continue
            s = eback(prog(t, ts, .3)); y = 520 + i * 165; ox = (1 - s) * 120
            shadowed(fr, (100 + ox, y, 880 + ox, y + 140), 40, col, outline=INK, w=6); d = fr.d
            circ(d, 175 + ox, y + 70, 48, INK, w=4); fr.text((175 + ox, y + 70), n, F("black", 56), WHITE, anchor="mm")
            fr.text((250 + ox, y + 70), txt, F("black", 48), INK, anchor="lm")

def build(out):
    R = Reel(NAME, "festive", LN.KHABAR6, tone="bright", seed=12); R.nat_speed = 1.08
    R.cap_style.update(fg=WHITE, hi=YEL, bg=(25, 12, 40, 235))
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="Family group mein bhejo", icon="send", at=round(dur * .38, 2), bg=YEL, fg=INK)
    R.cta = dict(at=R.T("cta"), icon="send", head="Family group", body="mein bhejo!\nBatao: AI se dawai\nkaun poochta hai?", bg=WHITE, acc=RED, fg=INK, until=R.T("loop") - .05)
    stills = sorted([.3, .9, 1.4] + [R.T(x) + .8 for x in ["launch", "bars", "wedding", "emerg", "q", "meaning", "rule", "cta", "loop"]]
                    + [R.line(x).t1 - .2 for x in ["launch", "bars", "wedding", "emerg", "meaning", "rule"]] + [R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
