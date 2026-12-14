"""AI Khabar · Ep 4 · "Ek sawal = 2 minute TV" — STYLE: Birthday Pop family (halftone purple, kinetic count-up numbers,
calendar flip, bar comparison, family sticker cards; whip / zoom / slide-up cuts). Hero visual: a retro TV with a
running timer, fed by a chat bubble through a plug wire; water drop + teaspoon. No logos, no real faces.
Facts: OpenAI per-query energy/water report, 9 Dec 2026 (AFP/Khaleej Times, ThePrint, Windows Report, Fox Business, 10 Dec):
average 2.9 Wh (~2 min TV), median 0.33 Wh (~15 s TV), on-site water avg 0.97 ml (~1/5 teaspoon)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
import lines_khabar4 as LN
from fx import words_in
from khabar_ep2 import face

NAME = "AIKhabar_Ep4_EkSawal2MinuteTV"
YEL = (255, 214, 40); PINK = (255, 92, 140); CYAN = (80, 220, 255); RED = (235, 40, 60); WHITE = (255, 255, 255); INK = (25, 12, 40)
GRN = (120, 235, 140); PURP = (70, 40, 110); ORG = (255, 140, 40); BLUE = (60, 150, 255)
BGI = halftone()

def header(fr):
    fr.d.rounded_rectangle((65, 286, 585, 340), 27, fill=RED, outline=INK, width=4)
    fr.text((88, 291), "AI KHABAR · 60 SEC MEIN", F("black", 36), WHITE)
    fr.d.rounded_rectangle((600, 286, 730, 340), 27, fill=YEL, outline=INK, width=4)
    fr.text((622, 291), "EP 4", F("black", 36), INK)

def dcount(fr, t, t0, value, xy, size, col, dec=1, suffix="", dur=.8, anchor="mm"):
    """Decimal count-up with a landing punch."""
    a = t - t0
    if a < 0: return
    n = value if a >= dur else eout(a / dur) * value
    land = a - dur; punch = 1 + .18 * max(0, 1 - land / .2) if land > 0 else 1
    fr.text(xy, f"{n:.{dec}f}{suffix}", F("black", int(size * punch)), col, anchor=anchor, stroke=8, stroke_fill=INK)

def tv(fr, cx, cy, t, s=1.0, secs=None, on=True):
    """Retro TV with antenna; screen shows a running timer (secs = seconds shown)."""
    d = fr.d; w, h = 360 * s, 270 * s
    x0, y0 = cx - w / 2, cy - h / 2
    for sx in (-1, 1):
        d.line([(cx, y0 + 4), (cx + sx * 80 * s, y0 - 80 * s)], fill=INK, width=max(3, int(7 * s)))
        circ(d, cx + sx * 80 * s, y0 - 80 * s, 11 * s, PINK, w=3)
    shadowed(fr, (x0, y0, x0 + w, y0 + h), int(36 * s), ORG, outline=INK, w=6); d = fr.d
    scr = (x0 + 24 * s, y0 + 24 * s, x0 + w - 90 * s, y0 + h - 24 * s)
    d.rounded_rectangle(scr, int(24 * s), fill=(30, 60, 90) if on else (40, 30, 50), outline=INK, width=5)
    for i in range(2): circ(d, x0 + w - 48 * s, y0 + 80 * s + i * 80 * s, 18 * s, YEL, w=3)
    for sx in (-1, 1): d.rectangle((cx + sx * w * .3 - 14 * s, y0 + h, cx + sx * w * .3 + 14 * s, y0 + h + 30 * s), fill=INK)
    if on and secs is not None:
        m, sec = int(secs // 60), int(secs % 60)
        scx, scy = (scr[0] + scr[2]) / 2, (scr[1] + scr[3]) / 2
        fr.text((scx, scy), f"{m}:{sec:02d}", F("black", int(84 * s)), GRN, anchor="mm")
    return scr

def chatq(fr, cx, cy, s=1.0, col=WHITE):
    """Chat bubble with a question mark (generic, no logo)."""
    bubble(fr, (cx - 110 * s, cy - 80 * s, cx + 110 * s, cy + 70 * s), col, [(cx - 60 * s, cy + 66 * s), (cx - 90 * s, cy + 115 * s), (cx - 20 * s, cy + 66 * s)])
    fr.text((cx, cy - 6 * s), "?", F("black", int(120 * s)), INK, anchor="mm")

def bolt(d, cx, cy, s, col=YEL):
    pts = [(0, -60), (-28, 8), (-4, 8), (-16, 60), (30, -14), (6, -14), (18, -60)]
    d.polygon([(cx + x * s, cy + y * s) for x, y in pts], fill=col, outline=INK)

def drop(d, cx, cy, r, col=BLUE):
    d.polygon([(cx, cy - r * 1.7), (cx - r * .86, cy - r * .5), (cx + r * .86, cy - r * .5)], fill=col)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=5)
    d.ellipse((cx - r * .5, cy - r * .45, cx - r * .2, cy - r * .1), fill=WHITE)

def scene(fr, t, R):
    compose(fr, t, R, draw, trans={"launch": "whip", "avg": "zoom", "median": "slide_up", "water": "whip", "heavy": "zoom",
                                   "q": "slide_up", "riya": "whip", "rule": "zoom", "cta": "iris", "loop": "whip"})

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); d = fr.d; header(fr); t0 = L.t0
    if tag in ("hook", "loop"):
        a = t - t0
        k = eback(prog(t, t0, .3))
        chatq(fr, 230, 520, s=max(.2, k))
        fr.text((420, 500), "=", F("black", 120), WHITE, anchor="mm", stroke=8, stroke_fill=INK)
        tv(fr, 720, 530, t, s=.85, secs=min(120, max(0, a) / .7 * 120)); d = fr.d
        if a > .35:
            kk = eback(prog(t, t0 + .35, .3))
            d.rounded_rectangle((100, 720 + (1 - kk) * 40, 960, 840 + (1 - kk) * 40), 60, fill=YEL, outline=INK, width=6)
            fr.text((530, 780 + (1 - kk) * 40), "2 MINUTE TV", F("black", 82), INK, anchor="mm")
        words_in(fr, t, t0 + .6, ["JITNI", "BIJLI!"], (220, 870), size=76, col=CYAN)
        if a > .8: bolt(d, 780, 920, 1.0 * eback(prog(t, t0 + .8, .3)))
    elif tag == "cta":
        tv(fr, 540, 520, t, s=.9, secs=120)
    elif tag == "launch":
        k = eback(prog(t, t0, .4)); cx, top, bot = 540, 380, 860
        hh = (bot - top) * k
        shadowed(fr, (240, top, 840, top + hh), 30, WHITE, outline=INK, w=7); d = fr.d
        if k > .6:
            d.rounded_rectangle((240, top, 840, top + 120), 30, fill=RED, outline=INK, width=7); d.rectangle((247, top + 92, 833, top + 120), fill=RED)
            fr.text((cx, top + 60), "DECEMBER", F("black", 60), WHITE, anchor="mm")
            fr.text((cx, top + 270), "9", F("black", 230), INK, anchor="mm")
            fr.text((cx, top + 420), "2026", F("black", 64), RED, anchor="mm")
            for i in range(2): d.ellipse((350 + i * 340, top - 20, 390 + i * 340, top + 20), fill=INK)
        if t > t0 + (L.t1 - t0) * .35:
            kk = eout(prog(t, t0 + (L.t1 - t0) * .35, .3)); oy = (1 - kk) * 40
            d.rounded_rectangle((110, 890 + oy, 900, 980 + oy), 45, fill=INK)
            fr.text((505, 935 + oy), "1 sawal = kitni bijli?", F("black", 56), YEL, anchor="mm")
            d.rounded_rectangle((250, 1000 + oy, 770, 1055 + oy), 27, fill=CYAN, outline=INK, width=4)
            fr.text((510, 1027 + oy), "aur kitna paani?", F("black", 38), INK, anchor="mm")
    elif tag == "avg":
        d.rounded_rectangle((260, 380, 820, 470), 45, fill=WHITE, outline=INK, width=6)
        fr.text((540, 425), "AVERAGE SAWAL", F("black", 56), INK, anchor="mm")
        dcount(fr, t, t0 + .2, 2.9, (480, 600), 170, YEL, dec=1)
        fr.text((700, 620), "Wh", F("black", 90), WHITE, anchor="lm", stroke=6, stroke_fill=INK)
        bolt(fr.d, 210, 600, 1.1)
        a = t - t0
        tv(fr, 540, 900, t, s=.7, secs=min(125, max(0, a - .5) / 1.2 * 125)); d = fr.d
        if a > 1.4:
            kk = eback(prog(t, t0 + 1.4, .3))
            d.rounded_rectangle((690, 1000, 690 + 200 * kk, 1060), 30, fill=GRN, outline=INK, width=4)
            if kk > .8: fr.text((790, 1030), "2 min+", F("black", 40), INK, anchor="mm")
    elif tag == "median":
        d.rounded_rectangle((200, 380, 880, 470), 45, fill=YEL, outline=INK, width=6)
        fr.text((540, 425), "CHHOTA vs AVERAGE", F("black", 56), INK, anchor="mm")
        p = eout(prog(t, t0 + .3, .9)); full = 560
        rows = [("Chhota sawal", .33, "0.33 Wh", "~15 sec", GRN), ("Average", 2.9, "2.9 Wh", "2 min+", PINK)]
        for i, (lab, v, num, tvt, col) in enumerate(rows):
            y = 540 + i * 230
            fr.text((100, y), lab, F("black", 52), WHITE, anchor="lm", stroke=5, stroke_fill=INK)
            wbar = max(30, full * (v / 2.9) * p)
            d.rounded_rectangle((100, y + 50, 100 + wbar, y + 140), 30, fill=col, outline=INK, width=6)
            if p > .9:
                fr.text((100 + wbar + 20, y + 95), num, F("black", 54), WHITE, anchor="lm", stroke=5, stroke_fill=INK)
                fr.text((100 + wbar + 20, y + 158), "TV " + tvt, F("black", 36), YEL, anchor="lm", stroke=4, stroke_fill=INK)
        fr.text((540, 1020), "Source: OpenAI, 9 Dec 2026", F("sb", 28), (200, 190, 230), anchor="mm")
    elif tag == "water":
        k = eback(prog(t, t0, .4))
        drop(d, 290, 700, 95 * max(.2, k))
        # teaspoon: bowl + handle, a fifth filled
        d.line([(560, 700), (930, 560)], fill=(200, 200, 215), width=26); d.line([(560, 700), (930, 560)], fill=INK, width=4)
        d.ellipse((440, 640, 640, 760), fill=(220, 220, 235), outline=INK, width=6)
        if t > t0 + .6:
            kk = eout(prog(t, t0 + .6, .5))
            d.ellipse((540 - 40 * kk, 700 - 22 * kk, 540 + 40 * kk, 700 + 22 * kk), fill=BLUE)
        d.rounded_rectangle((150, 400, 930, 490), 45, fill=WHITE, outline=INK, width=6)
        fr.text((540, 445), "DATA CENTRE KA PAANI", F("black", 52), INK, anchor="mm")
        if t > t0 + .9:
            kk = eback(prog(t, t0 + .9, .3))
            fr.text((540, 860), "< 1 ml", F("black", int(130 * max(.3, kk))), CYAN, anchor="mm", stroke=8, stroke_fill=INK)
            fr.text((540, 970), "chammach ka 1/5", F("black", 56), WHITE, anchor="mm", stroke=5, stroke_fill=INK)
        fr.text((540, 1040), "(average · bijli banane ka paani alag)", F("sb", 32), (210, 200, 235), anchor="mm")
    elif tag == "heavy":
        d.rounded_rectangle((240, 380, 840, 470), 45, fill=RED, outline=INK, width=6)
        fr.text((540, 425), "BHAARI KAAM", F("black", 60), WHITE, anchor="mm")
        items = [("Lamba code", "</>", CYAN), ("Badi files", "▤", YEL)]
        for i, (lab, ic, col) in enumerate(items):
            ts = t0 + .2 + i * .35
            if t < ts: continue
            s = eback(prog(t, ts, .3)); y = 520 + i * 180; ox = (1 - s) * 120
            shadowed(fr, (100 + ox, y, 640 + ox, y + 140), 40, col, outline=INK, w=6); d = fr.d
            circ(d, 175 + ox, y + 70, 48, INK, w=4); fr.text((175 + ox, y + 70), "</>" if i == 0 else "[ ]", F("black", 38), WHITE, anchor="mm")
            fr.text((250 + ox, y + 70), lab, F("black", 52), INK, anchor="lm")
        if t > t0 + 1.1:
            for j in range(5):
                if t > t0 + 1.1 + j * .12: bolt(fr.d, 740 + (j % 2) * 110, 560 + j * 85, .8)
            kk = eback(prog(t, t0 + 1.1, .3))
            fr.text((450, 960), "kai guna zyada!", F("black", int(72 * max(.3, kk))), YEL, anchor="mm", stroke=7, stroke_fill=INK)
    elif tag == "q":
        k = eback(prog(t, t0, .4)); cx = 540
        d.polygon([(cx - 280 * k, 640), (cx, 420 + (1 - k) * 80), (cx + 280 * k, 640)], fill=PINK, outline=INK)
        d.rectangle((cx - 230 * k, 640, cx + 230 * k, 900), fill=(255, 240, 220), outline=INK, width=7)
        for i in range(4):
            on = t > t0 + .35 + i * .25; x = cx - 180 + (i % 2) * 230; y = 670 + (i // 2) * 110
            if k > .8: d.rectangle((x, y, x + 130, y + 90), fill=YEL if on else (90, 70, 120), outline=INK, width=5)
        fr.text((540, 990), "Aapke ghar ke liye?", F("black", 70), WHITE, anchor="mm", stroke=6, stroke_fill=INK)
    elif tag == "riya":
        k = eback(prog(t, t0, .35)); p = (t - t0) / max(.1, L.t1 - t0)
        shadowed(fr, (80, 380, 470, 740), 44, YEL, outline=INK, w=7); d = fr.d
        face(d, 275, 530, 105 * max(.3, k), "riya")
        d.rounded_rectangle((185, 665, 365, 720), 27, fill=INK); fr.text((275, 693), "RIYA", F("black", 36), WHITE, anchor="mm")
        chatq(fr, 720, 500, s=.8); d = fr.d
        fr.text((720, 650), "1x = halka", F("black", 48), GRN, anchor="mm", stroke=5, stroke_fill=INK)
        if p > .35:
            n = min(10, int((p - .35) / .4 * 10) + 1)
            for i in range(10):
                x = 120 + (i % 5) * 150; y = 800 + (i // 5) * 100
                if i < n: bolt(d, x + 40, y + 40, .65, YEL)
                else: circ(d, x + 40, y + 40, 26, PURP, w=3)
            fr.text((838, 900), f"{n}x", F("black", 64), RED if n == 10 else WHITE, anchor="mm", stroke=6, stroke_fill=INK)
    elif tag == "rule":
        k = eout(prog(t, t0, .35))
        d.rectangle((65, 380 - (1 - k) * 80, 1015, 480 - (1 - k) * 80), fill=RED); fr.text((540, 430 - (1 - k) * 80), "EK NIYAM APNAO", F("black", 62), WHITE, anchor="mm")
        steps = [("1", "Pehli baar mein hi", YEL), ("2", "Poori baat saaf likho", PINK), ("3", "Kam retry, behtar jawab", GRN)]
        dur = max(.1, L.t1 - t0)
        for i, (n, txt, col) in enumerate(steps):
            ts = t0 + dur * (.08 + i * .27)
            if t < ts: continue
            s = eback(prog(t, ts, .3)); y = 520 + i * 165; ox = (1 - s) * 120
            shadowed(fr, (100 + ox, y, 900 + ox, y + 140), 40, col, outline=INK, w=6); d = fr.d
            circ(d, 175 + ox, y + 70, 48, INK, w=4); fr.text((175 + ox, y + 70), n, F("black", 56), WHITE, anchor="mm")
            fr.text((250 + ox, y + 70), txt, F("black", 48), INK, anchor="lm")

def build(out):
    R = Reel(NAME, "festive", LN.KHABAR4, tone="bright", seed=11)
    R.cap_style.update(fg=WHITE, hi=YEL, bg=(25, 12, 40, 235))
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="Family group mein bhejo", icon="send", at=round(dur * .38, 2), bg=YEL, fg=INK)
    R.cta = dict(at=R.T("cta"), icon="send", head="Family group", body="mein bhejo… aur\nbatao: din mein\nkitne sawal?", bg=WHITE, acc=RED, fg=INK, until=R.T("loop") - .05)
    stills = sorted([.3, .9] + [R.T(x) + .8 for x in ["launch", "avg", "median", "water", "heavy", "q", "riya", "rule", "cta", "loop"]]
                    + [R.line("avg").t1 - .2, R.line("rule").t1 - .2, R.line("riya").t1 - .2, R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
