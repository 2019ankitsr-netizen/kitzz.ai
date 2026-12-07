"""AI Khabar · Ep 3 · "Papa ka naam, nakli call" — STYLE: Birthday Pop family (halftone purple, kinetic count-up numbers,
calendar flip, bar comparison, family sticker cards; whip / zoom / slide-up cuts). Hero visual: incoming-call phone that
gets a "nakli ho sakti hai" warning. No logos, no real faces.
Facts: Google security blog (1 Dec 2026) + Deccan Herald (2 Dec) + Outlook Money (3 Dec): fake call detection expands to
India in December 2026; >1 million suspected fake calls flagged since June; Android 12+."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from kit import *                      # noqa: F401,F403
import lines_khabar3 as LN
from fx import words_in
from khabar_ep2 import face, counter, FAM as FAM2

NAME = "AIKhabar_Ep3_NakliCallPakdo"
YEL = (255, 214, 40); PINK = (255, 92, 140); CYAN = (80, 220, 255); RED = (235, 40, 60); WHITE = (255, 255, 255); INK = (25, 12, 40)
GRN = (120, 235, 140); PURP = (70, 40, 110)
BGI = halftone()

def header(fr):
    fr.d.rounded_rectangle((65, 286, 585, 340), 27, fill=RED, outline=INK, width=4)
    fr.text((88, 291), "AI KHABAR · 60 SEC MEIN", F("black", 36), WHITE)
    fr.d.rounded_rectangle((600, 286, 730, 340), 27, fill=YEL, outline=INK, width=4)
    fr.text((622, 291), "EP 3", F("black", 36), INK)

def phone(fr, cx, top, t, name="PAPA", who="papa", state="ring", s=1.0, shake=0.0):
    """Incoming-call phone. state: ring | warn | safe."""
    d = fr.d; w, h = 300 * s, 560 * s
    dx = math.sin(t * 40) * 9 * shake
    x0, x1 = cx - w / 2 + dx, cx + w / 2 + dx
    shadowed(fr, (x0, top, x1, top + h), int(44 * s), INK, outline=INK, w=6); d = fr.d
    scr = (x0 + 16 * s, top + 26 * s, x1 - 16 * s, top + h - 26 * s)
    d.rounded_rectangle(scr, int(30 * s), fill=(40, 26, 66) if state != "warn" else (90, 20, 40))
    d.rounded_rectangle((cx - 40 * s + dx, top + 10 * s, cx + 40 * s + dx, top + 20 * s), 5, fill=(70, 60, 90))
    ccx = cx + dx
    fr.text((ccx, top + 80 * s), "Incoming call", F("xb", int(26 * s)), (200, 190, 230), anchor="mm")
    for k in range(3):   # ring pulses
        a = ((t * 1.4 + k / 3) % 1)
        r = 70 * s + 60 * s * a; col = tuple(int(c * (1 - a) + 40 * a) for c in (YEL if state != "safe" else GRN))
        d.ellipse((ccx - r, top + 210 * s - r, ccx + r, top + 210 * s + r), outline=col, width=max(2, int(5 * s * (1 - a))))
    face(d, ccx, top + 210 * s, 66 * s, who)
    fr.text((ccx, top + 320 * s), name, F("black", int(52 * s)), WHITE, anchor="mm")
    if state == "warn":
        d.rounded_rectangle((x0 + 26 * s, top + 360 * s, x1 - 26 * s, top + 440 * s), int(18 * s), fill=YEL, outline=INK, width=4)
        fr.text((ccx, top + 386 * s), "Nakli call", F("black", int(30 * s)), INK, anchor="mm")
        fr.text((ccx, top + 418 * s), "ho sakti hai!", F("black", int(26 * s)), INK, anchor="mm")
    for sx, col in ((-1, RED), (1, (60, 200, 90))):
        bx = ccx + sx * 75 * s; by = top + 490 * s
        d.ellipse((bx - 32 * s, by - 32 * s, bx + 32 * s, by + 32 * s), fill=col, outline=INK, width=4)

def mask(d, cx, cy, r):
    """Faceless scammer: hood + dark mask."""
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(50, 50, 60), outline=INK, width=6)
    d.ellipse((cx - r * .7, cy - r * .55, cx + r * .7, cy + r * .75), fill=(20, 20, 26))
    for sx in (-1, 1): d.ellipse((cx + sx * r * .3 - r * .12, cy - r * .02, cx + sx * r * .3 + r * .12, cy + r * .16), fill=WHITE)

def scene(fr, t, R):
    compose(fr, t, R, draw, trans={"launch": "whip", "how": "slide_up", "million": "zoom", "phone": "whip", "q": "slide_up",
                                   "dadaji": "whip", "warn": "zoom", "rule": "zoom", "cta": "iris", "loop": "whip"})

def draw(fr, tag, t, L, R):
    fr.img = BGI.copy(); fr.d = ImageDraw.Draw(fr.img); d = fr.d; header(fr); t0 = L.t0
    if tag in ("hook", "loop"):
        a = t - t0
        counter(fr, t, t0, 10, (250, 500), 300, YEL, dur=.45)
        if a > .45: fr.text((420, 440), "LAKH+", F("black", 120), WHITE, anchor="lm", stroke=8, stroke_fill=INK)
        words_in(fr, t, t0 + .5, ["FARZI", "CALLS"], (430, 560), size=72, col=CYAN)
        phone(fr, 340, 630, t, "PAPA", "papa", "ring", s=.75, shake=1.0 if a > .3 else 0); d = fr.d
        if a > .9:
            k = eback(prog(t, t0 + .9, .35))
            circ(d, 730, 780, 120 * max(.2, k), PINK, w=6)
            mask(d, 730, 780, 90 * max(.2, k))
            d.rounded_rectangle((600, 920, 860, 980), 30, fill=RED, outline=INK, width=4)
            fr.text((730, 950), "ASLI KAUN?", F("black", 36), WHITE, anchor="mm")
    elif tag == "cta":
        phone(fr, 540, 400, t, "PAPA", "papa", "warn", s=.85); d = fr.d
    elif tag == "launch":
        k = eback(prog(t, t0, .4)); cx, top, bot = 540, 380, 860
        hh = (bot - top) * k
        shadowed(fr, (240, top, 840, top + hh), 30, WHITE, outline=INK, w=7); d = fr.d
        if k > .6:
            d.rounded_rectangle((240, top, 840, top + 120), 30, fill=RED, outline=INK, width=7); d.rectangle((247, top + 92, 833, top + 120), fill=RED)
            fr.text((cx, top + 60), "DECEMBER", F("black", 60), WHITE, anchor="mm")
            fr.text((cx, top + 270), "1", F("black", 230), INK, anchor="mm")
            fr.text((cx, top + 420), "2026", F("black", 64), RED, anchor="mm")
            for i in range(2): d.ellipse((350 + i * 340, top - 20, 390 + i * 340, top + 20), fill=INK)
        if t > t0 + (L.t1 - t0) * .35:
            kk = eout(prog(t, t0 + (L.t1 - t0) * .35, .3)); oy = (1 - kk) * 40
            d.rounded_rectangle((110, 900 + oy, 900, 990 + oy), 45, fill=INK)
            fr.text((505, 945 + oy), "Fake Call Detection", F("black", 56), YEL, anchor="mm")
            d.rounded_rectangle((300, 1010 + oy, 720, 1060 + oy), 25, fill=GRN, outline=INK, width=4)
            fr.text((510, 1035 + oy), "ab INDIA mein", F("black", 34), INK, anchor="mm")
    elif tag == "how":
        p = (t - t0) / max(.1, L.t1 - t0)
        # left: asli Papa phone · right: scammer pretending · centre: Dadaji's phone checks
        k = eback(prog(t, t0, .35))
        shadowed(fr, (80, 390, 470, 640), 36, CYAN, outline=INK, w=6); d = fr.d
        face(d, 190, 500, 70 * max(.3, k), "papa"); fr.text((370, 470), "ASLI", F("black", 44), INK, anchor="mm"); fr.text((370, 530), "Papa", F("black", 40), INK, anchor="mm")
        shadowed(fr, (530, 390, 920, 640), 36, PINK, outline=INK, w=6); d = fr.d
        mask(d, 640, 500, 70 * max(.3, k)); fr.text((815, 470), "NAKLI", F("black", 44), INK, anchor="mm"); fr.text((815, 530), "\"Papa\"", F("black", 40), INK, anchor="mm")
        # arrows to the check box
        kk = eout(prog(t, t0 + .5, .5))
        d.line([(275, 650), (275 + (420 - 275) * kk, 650 + (760 - 650) * kk)], fill=WHITE, width=10)
        d.line([(725, 650), (725 - (725 - 600) * kk, 650 + (760 - 650) * kk)], fill=WHITE, width=10)
        d.rounded_rectangle((200, 770, 820, 870), 50, fill=YEL, outline=INK, width=6)
        fr.text((510, 820), "Sach mein usi phone se?", F("black", 46), INK, anchor="mm")
        if p > .62:
            s = eback(prog(t, t0 + (L.t1 - t0) * .62, .3))
            circ(d, 275, 950, 48 * s, GRN, w=5)
            if s > .7: d.line([(250, 950), (268, 970), (302, 930)], fill=INK, width=10)
            circ(d, 725, 950, 48 * s, RED, w=5)
            if s > .7:
                d.line([(705, 930), (745, 970)], fill=WHITE, width=10); d.line([(745, 930), (705, 970)], fill=WHITE, width=10)
    elif tag == "million":
        d.rounded_rectangle((180, 380, 900, 470), 45, fill=WHITE, outline=INK, width=6)
        fr.text((540, 425), "June se ab tak · duniya bhar", F("black", 48), INK, anchor="mm")
        counter(fr, t, t0 + .3, 1000000, (540, 600), 160, YEL, suffix="+")
        fr.text((540, 740), "nakli calls pakdi gayi", F("black", 62), WHITE, anchor="mm", stroke=6, stroke_fill=INK)
        # phones flipping to red X, one by one
        for i in range(10):
            x = 130 + (i % 5) * 160; y = 810 + (i // 5) * 115
            on = t > t0 + .5 + i * .12
            d.rounded_rectangle((x, y, x + 70, y + 100), 14, fill=RED if on else PURP, outline=INK, width=4)
            if on:
                d.line([(x + 20, y + 32), (x + 50, y + 68)], fill=WHITE, width=7); d.line([(x + 50, y + 32), (x + 20, y + 68)], fill=WHITE, width=7)
        fr.text((900, 1050), "Source: Google, 1 Dec 2026", F("sb", 26), (200, 190, 230), anchor="ra")
    elif tag == "phone":
        k = eback(prog(t, t0, .4))
        d.rounded_rectangle((260, 380, 820, 470), 45, fill=YEL, outline=INK, width=6)
        fr.text((540, 425), "SHART BAS EK", F("black", 60), INK, anchor="mm")
        shadowed(fr, (380, 510 + (1 - k) * 60, 700, 1020), 48, INK, outline=INK, w=6); d = fr.d
        d.rounded_rectangle((398, 535, 682, 995), 32, fill=(40, 26, 66))
        if k > .5:
            fr.text((540, 690), "ANDROID", F("black", 54), GRN, anchor="mm")
            counter(fr, t, t0 + .3, 12, (540, 810), 150, WHITE, dur=.5)
            fr.text((540, 920), "ya naya", F("black", 50), YEL, anchor="mm")
    elif tag == "q":
        k = eback(prog(t, t0, .4)); cx = 540
        d.polygon([(cx - 280 * k, 640), (cx, 420 + (1 - k) * 80), (cx + 280 * k, 640)], fill=PINK, outline=INK)
        d.rectangle((cx - 230 * k, 640, cx + 230 * k, 900), fill=(255, 240, 220), outline=INK, width=7)
        for i in range(4):
            on = t > t0 + .35 + i * .25; x = cx - 180 + (i % 2) * 230; y = 670 + (i // 2) * 110
            if k > .8: d.rectangle((x, y, x + 130, y + 90), fill=YEL if on else (90, 70, 120), outline=INK, width=5)
        fr.text((540, 990), "Aapke ghar ke liye?", F("black", 70), WHITE, anchor="mm", stroke=6, stroke_fill=INK)
    elif tag == "dadaji":
        k = eback(prog(t, t0, .35)); p = (t - t0) / max(.1, L.t1 - t0)
        shadowed(fr, (80, 380, 500, 760), 44, (150, 255, 150), outline=INK, w=7); d = fr.d
        face(d, 290, 540, 110 * max(.3, k), "dadaji")
        d.rounded_rectangle((180, 680, 400, 735), 27, fill=INK); fr.text((290, 708), "DADAJI", F("black", 36), WHITE, anchor="mm")
        phone(fr, 730, 380, t, "PAPA", "papa", "ring", s=.82, shake=1.0); d = fr.d
        if p > .55:
            kk = prog(t, t0 + (L.t1 - t0) * .55, .6)
            bubble(fr, (90, 880, 900, 1010), WHITE, [(700, 880), (740, 850), (760, 890)]); d = fr.d
            fr.text((495, 945), type_on("\"Beta, jaldi paise bhejo!\"", kk), F("black", 52), RED, anchor="mm")
    elif tag == "warn":
        phone(fr, 380, 390, t, "PAPA", "papa", "warn", s=1.0); d = fr.d
        k = eback(prog(t, t0 + .3, .35)); cx, cy = 790, 560
        d.polygon([(cx, cy - 110 * k), (cx + 120 * k, cy + 95 * k), (cx - 120 * k, cy + 95 * k)], fill=YEL, outline=INK)
        if k > .7: fr.text((cx, cy + 25), "!", F("black", 140), INK, anchor="mm")
        if t > t0 + .8:
            fr.text((790, 740), "Phone", F("black", 56), WHITE, anchor="mm", stroke=6, stroke_fill=INK)
            fr.text((790, 810), "batayega", F("black", 56), WHITE, anchor="mm", stroke=6, stroke_fill=INK)
    elif tag == "rule":
        k = eout(prog(t, t0, .35))
        d.rectangle((65, 380 - (1 - k) * 80, 1015, 480 - (1 - k) * 80), fill=RED); fr.text((540, 430 - (1 - k) * 80), "EK NIYAM KHUD APNAO", F("black", 62), WHITE, anchor="mm")
        steps = [("1", "Paise ki baat?", YEL), ("2", "Call kaato", PINK), ("3", "Saved number pe\nkhud call karo", GRN)]
        dur = max(.1, L.t1 - t0)
        for i, (n, txt, col) in enumerate(steps):
            ts = t0 + dur * (.08 + i * .27)
            if t < ts: continue
            s = eback(prog(t, ts, .3)); y = 520 + i * 165; ox = (1 - s) * 120
            shadowed(fr, (100 + ox, y, 900 + ox, y + 140), 40, col, outline=INK, w=6); d = fr.d
            circ(d, 175 + ox, y + 70, 48, INK, w=4); fr.text((175 + ox, y + 70), n, F("black", 56), WHITE, anchor="mm")
            fr.text((250 + ox, y + 70), txt, F("black", 48 if "\n" not in txt else 42), INK, anchor="lm", spacing=4)

def build(out):
    R = Reel(NAME, "festive", LN.KHABAR3, tone="bright", seed=9)
    R.cap_style.update(fg=WHITE, hi=YEL, bg=(25, 12, 40, 235))
    dur = R.build_audio(f"{out}/cache")
    R.nudge = dict(text="Family group mein bhejo", icon="send", at=round(dur * .38, 2), bg=YEL, fg=INK)
    R.cta = dict(at=R.T("cta"), icon="send", head="Family group", body="mein bhejo… aur aaj\nghar ka code-word\ntay karo!", bg=WHITE, acc=RED, fg=INK, until=R.T("loop") - .05)
    stills = sorted([.3, .9] + [R.T(x) + .8 for x in ["launch", "how", "million", "phone", "q", "dadaji", "warn", "rule", "cta", "loop"]]
                    + [R.line("how").t1 - .2, R.line("rule").t1 - .2, R.line("dadaji").t1 - .2, R.nudge["at"] + 1.0, dur - .2])
    return R, R.render(scene, out, stills=stills)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out48"
    R, path = build(out)
    print(path, round(R.dur, 1), "s", "violations:", len(R.violations), R.violations[:15])
