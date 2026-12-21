"""AI Khabar · Ep 5 · "ChatGPT ki aankhein" — STYLE: Birthday Pop family (halftone purple, kinetic count-up numbers,
calendar flip, two-column comparison, family sticker card; whip / zoom / slide-up cuts). Hero visual: a cartoon phone whose
screen is a camera viewfinder with a blinking eye and a LIVE chip. No logos, no real faces.
Facts: OpenAI GPT-Live-1.2 (announced 18 Dec 2026): live camera video + screen sharing in ChatGPT voice on iOS/Android for
Plus/Pro/Business/Enterprise; Free & Go get the Quip voice model; 15 new voices incl. Indian English; OpenAI warns it can
misread small text. Sources: Daily Star, Inside AI News, Sulat, Adgully, Emergent (18-19 Dec 2026)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
import lines_khabar5 as LN
from fx import words_in
from khabar_ep2 import face, counter

NAME = "AIKhabar_Ep5_ChatGPTKiAankhein"
YEL = (255, 214, 40); PINK = (255, 92, 140); CYAN = (80, 220, 255); RED = (235, 40, 60); WHITE = (255, 255, 255); INK = (25, 12, 40)
GRN = (120, 235, 140); PURP = (70, 40, 110); ORG = (255, 140, 40); BLUE = (60, 150, 255); GREY = (150, 140, 170)
BGI = halftone()

def header(fr):
    fr.d.rounded_rectangle((65, 286, 585, 340), 27, fill=RED, outline=INK, width=4)
    fr.text((88, 291), "AI KHABAR · 60 SEC MEIN", F("black", 36), WHITE)
    fr.d.rounded_rectangle((600, 286, 730, 340), 27, fill=YEL, outline=INK, width=4)
    fr.text((622, 291), "EP 5", F("black", 36), INK)

def eye(d, cx, cy, r, t, open_k=1.0, look=0.0):
    """Cartoon eye; open_k 0..1 (blink), look -1..1 moves the pupil sideways."""
    blink = 1.0 if (t % 2.6) > .12 else .15
    h = r * .62 * open_k * blink
    d.ellipse((cx - r, cy - h, cx + r, cy + h), fill=WHITE, outline=INK, width=6)
    if h > 8:
        px = cx + look * r * .35; pr = min(r * .42, h * .95)
        d.ellipse((px - pr, cy - pr, px + pr, cy + pr), fill=BLUE, outline=INK, width=4)
        d.ellipse((px - pr * .45, cy - pr * .45, px + pr * .45, cy + pr * .45), fill=INK)
        d.ellipse((px - pr * .55, cy - pr * .7, px - pr * .15, cy - pr * .3), fill=WHITE)

def live_chip(fr, x, y, t, s=1.0):
    d = fr.d
    d.rounded_rectangle((x, y, x + 170 * s, y + 62 * s), int(31 * s), fill=RED, outline=INK, width=4)
    if (t * 2) % 2 < 1.4: circ(d, x + 34 * s, y + 31 * s, 13 * s, WHITE, w=2)
    fr.text((x + 104 * s, y + 31 * s), "LIVE", F("black", int(38 * s)), WHITE, anchor="mm")

def phone(fr, cx, cy, t, s=1.0, body=PINK, screen=(30, 50, 80), viewfinder=True, look=0.0, open_k=1.0):
    """Cartoon phone; the screen is a camera viewfinder with an eye. Returns screen box."""
    w, h = 330 * s, 560 * s; x0, y0 = cx - w / 2, cy - h / 2
    shadowed(fr, (x0, y0, x0 + w, y0 + h), int(54 * s), body, outline=INK, w=7); d = fr.d
    scr = (x0 + 26 * s, y0 + 60 * s, x0 + w - 26 * s, y0 + h - 60 * s)
    d.rounded_rectangle(scr, int(26 * s), fill=screen, outline=INK, width=5)
    d.rounded_rectangle((cx - 50 * s, y0 + 22 * s, cx + 50 * s, y0 + 40 * s), int(9 * s), fill=INK)
    circ(d, cx, y0 + h - 30 * s, 16 * s, WHITE, w=3)
    if viewfinder:
        L = 46 * s; m = 22 * s
        for (xx, yy, dx, dy) in [(scr[0] + m, scr[1] + m, 1, 1), (scr[2] - m, scr[1] + m, -1, 1), (scr[0] + m, scr[3] - m, 1, -1), (scr[2] - m, scr[3] - m, -1, -1)]:
            d.line([(xx, yy), (xx + dx * L, yy)], fill=YEL, width=max(3, int(8 * s))); d.line([(xx, yy), (xx, yy + dy * L)], fill=YEL, width=max(3, int(8 * s)))
        scy = scr[1] + (scr[3] - scr[1]) * ((t * .6) % 1)
        d.line([(scr[0] + 10, scy), (scr[2] - 10, scy)], fill=(90, 200, 255), width=3)
        eye(d, cx, (scr[1] + scr[3]) / 2, 105 * s, t, open_k, look)
    return scr

def calendar(fr, t, t0, cx, top, day, month="DECEMBER", year="2026"):
    k = eback(prog(t, t0, .4)); bot = top + 470; hh = (bot - top) * k; d = fr.d
    shadowed(fr, (cx - 260, top, cx + 260, top + hh), 30, WHITE, outline=INK, w=7); d = fr.d
    if k > .6:
        d.rounded_rectangle((cx - 260, top, cx + 260, top + 110), 30, fill=RED, outline=INK, width=7); d.rectangle((cx - 253, top + 82, cx + 253, top + 110), fill=RED)
        fr.text((cx, top + 55), month, F("black", 56), WHITE, anchor="mm")
        a = t - t0 - .25; n = day if a > .5 else max(1, int(eout(max(0, a) / .5) * day))
        fr.text((cx, top + 260), str(n), F("black", 210), INK, anchor="mm")
        fr.text((cx, top + 410), year, F("black", 56), RED, anchor="mm")
        for i in range(2): d.ellipse((cx - 150 + i * 300 - 20, top - 20, cx - 150 + i * 300 + 20, top + 20), fill=INK)

def tick(d, cx, cy, s, col=INK):
    d.line([(cx - 26 * s, cy), (cx - 6 * s, cy + 22 * s), (cx + 30 * s, cy - 24 * s)], fill=col, width=int(12 * s), joint="curve")

def cross(d, cx, cy, s, col=RED):
    for a, b in (((-22, -22), (22, 22)), ((-22, 22), (22, -22))):
        d.line([(cx + a[0] * s, cy + a[1] * s), (cx + b[0] * s, cy + b[1] * s)], fill=col, width=int(12 * s))

def mic(d, cx, cy, s, col=CYAN):
    d.rounded_rectangle((cx - 22 * s, cy - 50 * s, cx + 22 * s, cy + 14 * s), int(22 * s), fill=col, outline=INK, width=4)
    d.arc((cx - 38 * s, cy - 30 * s, cx + 38 * s, cy + 34 * s), 0, 180, fill=INK, width=6)
    d.line([(cx, cy + 34 * s), (cx, cy + 56 * s)], fill=INK, width=6); d.line([(cx - 22 * s, cy + 56 * s), (cx + 22 * s, cy + 56 * s)], fill=INK, width=6)

def cam(d, cx, cy, s, col=YEL):
    d.rounded_rectangle((cx - 50 * s, cy - 32 * s, cx + 30 * s, cy + 32 * s), int(12 * s), fill=col, outline=INK, width=4)
    d.polygon([(cx + 30 * s, cy - 6 * s), (cx + 56 * s, cy - 26 * s), (cx + 56 * s, cy + 26 * s), (cx + 30 * s, cy + 6 * s)], fill=col, outline=INK)

def waves(d, cx, cy, t, n=5, s=1.0, col=CYAN):
    for i in range(n):
        hh = (24 + 46 * abs(math.sin(t * 7 + i * 1.3))) * s; x = cx + (i - (n - 1) / 2) * 30 * s
        d.rounded_rectangle((x - 9 * s, cy - hh, x + 9 * s, cy + hh), int(9 * s), fill=col, outline=INK, width=3)

def scene(fr, t, R):
    compose(fr, t, R, draw, trans={"launch": "whip", "uses": "zoom", "screen": "slide_up", "voices": "whip", "q": "slide_up",
                                   "plans": "zoom", "warn": "whip", "rule": "zoom", "cta": "iris", "loop": "whip"})

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); d = fr.d; header(fr); t0 = L.t0
    a = t - t0
    if tag in ("hook", "loop"):
        k = eback(prog(t, t0, .3))
        phone(fr, 300, 680, t, s=max(.25, .95 * k), open_k=eout(prog(t, t0 + .15, .35)), look=math.sin(t * 1.7) * .8); d = fr.d
        if a > .2: live_chip(fr, 120, 380, t, s=1.0)
        if a > .1:
            kk = eback(prog(t, t0 + .1, .3)); d = fr.d
            d.rounded_rectangle((520, 360, 520 + 300 * max(.2, kk), 430), 35, fill=CYAN, outline=INK, width=5)
            if kk > .7: fr.text((670, 395), "18 DEC SE", F("black", 44), INK, anchor="mm")
        if a > .35:
            kk = eback(prog(t, t0 + .35, .3)); oy = (1 - kk) * 40
            d.rounded_rectangle((520, 450 + oy, 1000, 560 + oy), 55, fill=YEL, outline=INK, width=6)
            fr.text((760, 505 + oy), "AB DEKHEGA!", F("black", 66), INK, anchor="mm")
        words_in(fr, t, t0 + .6, ["Camera", "dikhao,"], (530, 620), size=60, col=WHITE)
        words_in(fr, t, t0 + .9, ["jawab", "suno"], (530, 710), size=64, col=CYAN)
        if a > 1.0:
            kk = eback(prog(t, t0 + 1.0, .3))
            waves(d, 700, 860, t, n=6, s=max(.3, kk))
    elif tag == "cta":
        phone(fr, 540, 640, t, s=.85, look=math.sin(t * 1.7) * .8)
    elif tag == "launch":
        calendar(fr, t, t0, 540, 380, 18)
        if a > (L.t1 - t0) * .4:
            kk = eout(prog(t, t0 + (L.t1 - t0) * .4, .3)); oy = (1 - kk) * 40
            d = fr.d
            d.rounded_rectangle((110, 890 + oy, 900, 980 + oy), 45, fill=INK)
            fr.text((505, 935 + oy), "Naya voice model", F("black", 56), YEL, anchor="mm")
            d.rounded_rectangle((180, 1000 + oy, 830, 1055 + oy), 27, fill=CYAN, outline=INK, width=4)
            fr.text((505, 1027 + oy), "camera kholo → dekh ke bolega", F("black", 36), INK, anchor="mm")
    elif tag == "uses":
        d.rounded_rectangle((230, 380, 850, 470), 45, fill=WHITE, outline=INK, width=6)
        fr.text((540, 425), "CAMERA DIKHAO…", F("black", 58), INK, anchor="mm")
        items = [("Menu ka translation", "अ/A", CYAN), ("Machine ka purza", "gear", YEL), ("Furniture ke steps", "1-2-3", GRN)]
        dur = max(.1, L.t1 - t0)
        for i, (lab, ic, col) in enumerate(items):
            ts = t0 + dur * (.05 + i * .28)
            if t < ts: continue
            s = eback(prog(t, ts, .3)); y = 510 + i * 170; ox = (1 - s) * 140
            shadowed(fr, (100 + ox, y, 880 + ox, y + 140), 40, col, outline=INK, w=6); d = fr.d
            circ(d, 178 + ox, y + 70, 50, INK, w=4)
            if ic == "gear":
                for j in range(8):
                    an = j * math.pi / 4 + t
                    d.line([(178 + ox, y + 70), (178 + ox + 36 * math.cos(an), y + 70 + 36 * math.sin(an))], fill=YEL, width=12)
                circ(d, 178 + ox, y + 70, 24, YEL, w=3); circ(d, 178 + ox, y + 70, 9, INK, w=1)
            else:
                fr.text((178 + ox, y + 70), ic, HF(34) if ic.startswith("अ") else F("black", 30), WHITE, anchor="mm")
            fr.text((255 + ox, y + 70), lab, F("black", 50), INK, anchor="lm")
    elif tag == "screen":
        scr = phone(fr, 330, 690, t, s=.8, body=CYAN, screen=(240, 240, 250), viewfinder=False); d = fr.d
        for j in range(4):
            yy = scr[1] + 40 + j * 70
            d.rounded_rectangle((scr[0] + 24, yy, scr[2] - 24 - (j % 2) * 60, yy + 40), 14, fill=(200, 195, 220))
        # share arrow flowing to a helper bubble
        p = eout(prog(t, t0 + .3, .6))
        x1 = 520 + 200 * p
        d.line([(520, 690), (x1, 690)], fill=YEL, width=16)
        if p > .1: d.polygon([(x1 + 30, 690), (x1 - 6, 660), (x1 - 6, 720)], fill=YEL, outline=INK)
        if p > .9:
            kk = eback(prog(t, t0 + .9, .3))
            bubble(fr, (650, 520, 650 + 300 * kk, 650), WHITE, [(700, 646), (690, 700), (760, 646)])
            if kk > .8: fr.text((800, 585), "Madad!", F("black", 54), INK, anchor="mm")
        fr.text((540, 1000), "SCREEN SHARE", F("black", 74), YEL, anchor="mm", stroke=7, stroke_fill=INK)
    elif tag == "voices":
        counter(fr, t, t0 + .1, 15, (330, 560), 260, YEL)
        fr.text((620, 520), "nayi", F("black", 70), WHITE, anchor="lm", stroke=6, stroke_fill=INK)
        fr.text((620, 610), "aawaazein", F("black", 70), WHITE, anchor="lm", stroke=6, stroke_fill=INK)
        waves(fr.d, 540, 790, t, n=9, s=1.1, col=PINK)
        if a > (L.t1 - t0) * .45:
            kk = eback(prog(t, t0 + (L.t1 - t0) * .45, .35))
            sw = 640 * kk
            shadowed(fr, (540 - sw / 2, 900, 540 + sw / 2, 1010), 55, GRN, outline=INK, w=6)
            if kk > .8: fr.text((540, 955), "INDIAN ENGLISH", F("black", 62), INK, anchor="mm")
    elif tag == "q":
        k = eback(prog(t, t0, .4)); cx = 540
        d.polygon([(cx - 280 * k, 640), (cx, 420 + (1 - k) * 80), (cx + 280 * k, 640)], fill=PINK, outline=INK)
        d.rectangle((cx - 230 * k, 640, cx + 230 * k, 900), fill=(255, 240, 220), outline=INK, width=7)
        for i in range(4):
            on = t > t0 + .35 + i * .25; x = cx - 180 + (i % 2) * 230; y = 670 + (i // 2) * 110
            if k > .8: d.rectangle((x, y, x + 130, y + 90), fill=YEL if on else (90, 70, 120), outline=INK, width=5)
        fr.text((540, 990), "Aapke ghar ke liye?", F("black", 70), WHITE, anchor="mm", stroke=6, stroke_fill=INK)
    elif tag == "plans":
        cols = [(110, "PAID PLAN", GRN, True), (560, "FREE / GO", (255, 200, 210), False)]
        for i, (x, head, col, video) in enumerate(cols):
            ts = t0 + .1 + i * .5
            if t < ts: continue
            s = eback(prog(t, ts, .35)); oy = (1 - s) * 80
            shadowed(fr, (x, 390 + oy, x + 410, 990 + oy), 44, col, outline=INK, w=7); d = fr.d
            d.rounded_rectangle((x, 390 + oy, x + 410, 480 + oy), 44, fill=INK); d.rectangle((x, 450 + oy, x + 410, 480 + oy), fill=INK)
            fr.text((x + 205, 435 + oy), head, F("black", 50), WHITE, anchor="mm")
            mic(d, x + 110, 590 + oy, 1.0); tick(d, x + 290, 590 + oy, 1.4)
            fr.text((x + 205, 690 + oy), "Aawaaz", F("black", 46), INK, anchor="mm")
            cam(d, x + 110, 800 + oy, 1.1)
            (tick if video else cross)(d, x + 290, 800 + oy, 1.4)
            fr.text((x + 205, 900 + oy), "Video" if video else "Abhi nahi", F("black", 46), INK if video else RED, anchor="mm")
        fr.text((315, 1035), "Plus · Pro · Business", F("sb", 34), (220, 210, 240), anchor="mm")
    elif tag == "warn":
        k = eback(prog(t, t0, .35))
        shadowed(fr, (80, 380, 470, 740), 44, (150, 255, 150), outline=INK, w=7); d = fr.d
        face(d, 275, 530, 105 * max(.3, k), "dadaji")
        d.rounded_rectangle((165, 665, 385, 720), 27, fill=INK); fr.text((275, 693), "DADAJI", F("black", 36), WHITE, anchor="mm")
        # medicine strip with tiny text
        shadowed(fr, (540, 410, 960, 600), 30, (235, 235, 245), outline=INK, w=6); d = fr.d
        for j in range(4): circ(d, 600 + j * 95, 470, 30, (255, 180, 200), w=4)
        for j in range(3): d.rounded_rectangle((570, 520 + j * 22, 930 - j * 40, 532 + j * 22), 5, fill=GREY)
        # magnifier with a ? over the tiny text
        mx = 760 + 60 * math.sin(t * 2); my = 545
        circ(d, mx, my, 70, None if False else (255, 255, 255), w=8)
        d.line([(mx + 50, my + 50), (mx + 110, my + 110)], fill=INK, width=18)
        fr.text((mx, my), "?", F("black", 90), RED, anchor="mm")
        if a > (L.t1 - t0) * .35:
            kk = eback(prog(t, t0 + (L.t1 - t0) * .35, .3))
            d.rounded_rectangle((100, 800, 100 + 800 * kk, 900), 50, fill=YEL, outline=INK, width=6)
            if kk > .8: fr.text((500, 850), "Chhote akshar = galti", F("black", 54), INK, anchor="mm")
            if kk > .8: fr.text((500, 960), "(OpenAI khud kehta hai)", F("sb", 36), WHITE, anchor="mm", stroke=4, stroke_fill=INK)
    elif tag == "rule":
        k = eout(prog(t, t0, .35))
        d.rectangle((65, 380 - (1 - k) * 80, 1015, 480 - (1 - k) * 80), fill=RED); fr.text((540, 430 - (1 - k) * 80), "EK NIYAM", F("black", 66), WHITE, anchor="mm")
        steps = [("1", "Dawai khud padho", YEL), ("2", "Bill khud padho", PINK), ("3", "Bank app / OTP: NO", GRN)]
        dur = max(.1, L.t1 - t0)
        for i, (n, txt, col) in enumerate(steps):
            ts = t0 + dur * (.1 + i * .27)
            if t < ts: continue
            s = eback(prog(t, ts, .3)); y = 520 + i * 165; ox = (1 - s) * 120
            shadowed(fr, (100 + ox, y, 880 + ox, y + 140), 40, col, outline=INK, w=6); d = fr.d
            circ(d, 175 + ox, y + 70, 48, INK, w=4); fr.text((175 + ox, y + 70), n, F("black", 56), WHITE, anchor="mm")
            fr.text((250 + ox, y + 70), txt, F("black", 50), INK, anchor="lm")

def build(out):
    R = Reel(NAME, "festive", LN.KHABAR5, tone="bright", seed=11)
    R.cap_style.update(fg=WHITE, hi=YEL, bg=(25, 12, 40, 235))
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="Family group mein bhejo", icon="send", at=round(dur * .38, 2), bg=YEL, fg=INK)
    R.cta = dict(at=R.T("cta"), icon="send", head="Family group", body="mein bhejo… aur\nbatao: sabse pehle\nkya dikhaoge?", bg=WHITE, acc=RED, fg=INK, until=R.T("loop") - .05)
    stills = sorted([.3, .9, 1.4] + [R.T(x) + .8 for x in ["launch", "uses", "screen", "voices", "q", "plans", "warn", "rule", "cta", "loop"]]
                    + [R.line("uses").t1 - .2, R.line("plans").t1 - .2, R.line("rule").t1 - .2, R.line("voices").t1 - .2,
                       R.line("warn").t1 - .2, R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
