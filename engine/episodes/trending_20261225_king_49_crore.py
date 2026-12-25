"""Trending Today · Fan Buzz (Reel A) · Fri 25 Dec 2026 · posts 6:13 PM IST · "King: पहले दिन ₹49 करोड़! फिर भी No. 3?" — Pop Comic (Hindi-first).
King (dir. Siddharth Anand) opened Thu 24 Dec 2026 in Hindi, Tamil, Telugu.
Facts (verified):
- Day 1 India net ~Rs 48.5-49.25 cr all languages (Sacnilk quick page 48.50 cr, 10:03 PM IST 24 Dec; Sacnilk early estimate
  49.25 cr, 10:59 PM IST, "3rd biggest opening of SRK's career, behind Jawan and Pathaan"); trade forecast 45-55 cr
  (ETV Bharat 23 Dec; Business Standard 24 Dec 50-55 cr)
- Worldwide gross Day 1 ~Rs 98 cr (Sacnilk: India gross 58.15 + overseas 40.00 = 98.15 cr)
- Jawan (2023) Day 1 Rs 75 cr net, Pathaan (2023) Rs 57 cr net (Sacnilk comparison table)
- Day 2 = Christmas holiday; Day 2 advance booking already Rs 25.13 cr gross by 10 PM IST 24 Dec (Sacnilk)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
Original drawings only: generic crown, tickets, film reel, popcorn, podium bars, Christmas tree, globe. No poster/key art,
no faces, no stills, no logos.
Usage: python3 episodes/trending_20261225_king_49_crore.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.47"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "शाहरुख़ की किंग, पहले दिन, उनचास करोड़! फिर भी, नंबर तीन?",
         "King: पहले दिन ₹49 करोड़! फिर भी No. 3?", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। इंडिया में, क़रीब उनचास करोड़। दुनिया भर में, लगभग अट्ठानवे करोड़!",
         "1. India में ~₹49 करोड़ · दुनिया भर में ~₹98 करोड़", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। आगे कौन? जवान, पचहत्तर करोड़। पठान, सत्तावन करोड़।",
         "2. आगे कौन? Jawan ₹75 करोड़ · Pathaan ₹57 करोड़", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। आज क्रिसमस की छुट्टी! दूसरे दिन की, एडवांस बुकिंग ही, पच्चीस करोड़!",
         "3. आज Christmas! Day 2 की एडवांस बुकिंग ही ₹25 करोड़", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस फ़ैन दोस्त को भेजो, जो कहता है, किंग ने सब तोड़ दिया!",
         "उस फ़ैन दोस्त को भेजो जो कहता है King ने सब तोड़ दिया!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "तो, उनचास करोड़, फिर भी नंबर तीन?", "तो, ₹49 करोड़… फिर भी No. 3?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# saffron-cream halftone comic page (vs 23 Dec ice blue / 21 Dec teal / 19 Dec lilac)
PAGE, DOT = (255, 238, 205), (250, 214, 165)
YEL, RED, CYAN, INK, WHITE = (255, 210, 30), (225, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, ORNG, PURP, GOLD = (255, 120, 160), (40, 150, 80), (175, 175, 182), (60, 110, 230), (255, 150, 40), (120, 70, 200), (245, 185, 40)
POINTS = [("1", "India में ~₹49 करोड़", YEL), ("2", "आगे: Jawan 75 · Pathaan 57", PINK), ("3", "आज Christmas: Day 2?", GREEN)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    # cinema curtain hems outside the safe zone (background only)
    for x in range(0, W, 90):
        d.pieslice((x - 10, -60, x + 100, 200), 0, 180, fill=(190, 30, 45))
    d.rectangle((0, 1700, W, H), fill=(190, 30, 45))
    return im
BASE = base()

def burst(d, cx, cy, r, col, k=1.0, n=14, rot=0.0):
    if k <= 0: return
    pts = []
    for i in range(n * 2):
        a = rot + i * math.pi / n; rr = r * k * (1 if i % 2 == 0 else .68)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon([(x + 10, y + 12) for x, y in pts], fill=INK)
    d.polygon(pts, fill=col, outline=INK, width=7)

def panel(d, box, col=WHITE):
    x0, y0, x1, y1 = box
    d.rectangle((x0 + 10, y0 + 12, x1 + 10, y1 + 12), fill=INK)
    d.rectangle((x0, y0, x1, y1), fill=col, outline=INK, width=7)

def crown(d, cx, cy, s=1.0, k=1.0):
    if k <= 0: return
    s *= k; w, h = 220 * s, 150 * s
    pts = [(cx - w / 2, cy + h / 2), (cx - w / 2, cy - h / 3), (cx - w / 4, cy + h / 10), (cx, cy - h / 2),
           (cx + w / 4, cy + h / 10), (cx + w / 2, cy - h / 3), (cx + w / 2, cy + h / 2)]
    d.polygon([(x + 8, y + 10) for x, y in pts], fill=INK)
    d.polygon(pts, fill=GOLD, outline=INK, width=6)
    d.rectangle((cx - w / 2, cy + h / 2 - 30 * s, cx + w / 2, cy + h / 2), fill=(230, 160, 30), outline=INK, width=5)
    for px, py in ((cx - w / 2, cy - h / 3), (cx, cy - h / 2), (cx + w / 2, cy - h / 3)):
        d.ellipse((px - 14 * s, py - 14 * s, px + 14 * s, py + 14 * s), fill=RED, outline=INK, width=4)

def ticket(d, x, y, s=1.0, rot=0, col=YEL):
    im = Image.new("RGBA", (int(240 * s) + 20, int(120 * s) + 20), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.rounded_rectangle((10, 10, 10 + 240 * s, 10 + 120 * s), int(14 * s), fill=col, outline=INK, width=5)
    for j in range(5): dd.ellipse((10 + 170 * s - 6, 18 + j * 22 * s, 10 + 170 * s + 6, 30 + j * 22 * s), fill=INK)
    dd.text((10 + 85 * s, 10 + 60 * s), "TICKET", font=BK(int(34 * s)), fill=INK, anchor="mm")
    im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    return im

def tree(d, cx, by, s=1.0, t=0.0):
    for i, (w, h) in enumerate(((260, 150), (210, 130), (150, 110))):
        y0 = by - 120 * s - i * 95 * s
        pts = [(cx - w / 2 * s, y0), (cx, y0 - h * s), (cx + w / 2 * s, y0)]
        d.polygon([(x + 8, y + 10) for x, y in pts], fill=INK)
        d.polygon(pts, fill=GREEN, outline=INK, width=6)
    d.rectangle((cx - 25 * s, by - 120 * s, cx + 25 * s, by - 60 * s), fill=(130, 80, 40), outline=INK, width=5)
    for j, (dx, dy) in enumerate(((-70, -150), (60, -170), (-30, -250), (40, -270), (0, -350), (-80, -190))):
        on = (int(t * 4) + j) % 2 == 0
        d.ellipse((cx + dx * s - 13, by + dy * s - 13, cx + dx * s + 13, by + dy * s + 13), fill=(YEL if on else RED), outline=INK, width=3)
    star = [(cx + 34 * s * math.cos(-math.pi / 2 + i * math.pi / 5) * (1 if i % 2 == 0 else .45),
             by - 430 * s + 34 * s * math.sin(-math.pi / 2 + i * math.pi / 5) * (1 if i % 2 == 0 else .45)) for i in range(10)]
    d.polygon(star, fill=YEL, outline=INK, width=4)

def globe(d, cx, cy, r):
    d.ellipse((cx - r + 8, cy - r + 10, cx + r + 8, cy + r + 10), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(120, 190, 240), outline=INK, width=6)
    d.ellipse((cx - r * .45, cy - r, cx + r * .45, cy + r), outline=INK, width=4)
    d.line((cx - r, cy, cx + r, cy), fill=INK, width=4)
    d.polygon([(cx - r * .6, cy - r * .5), (cx - r * .1, cy - r * .6), (cx, cy - r * .1), (cx - r * .5, cy + r * .1)], fill=GREEN, outline=INK)
    d.polygon([(cx + r * .2, cy + r * .2), (cx + r * .7, cy + r * .1), (cx + r * .5, cy + r * .6)], fill=GREEN, outline=INK)

def header(fr, d, idx):
    d.rectangle((90, 288, 480, 346), fill=INK); fr.text((108, 292), "TRENDING TODAY", F("xb", 38), YEL)
    if idx:
        d.rounded_rectangle((760, 284, 900, 346), 18, fill=WHITE, outline=INK, width=4)
        fr.text((830, 315), f"{idx}/3", BK(46), INK, anchor="mm")

def compact(fr, d, upto, y0=380):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 78
        d.rectangle((96, y + 7, 906, y + 75), fill=INK)
        d.rectangle((90, y, 900, y + 68), fill=WHITE, outline=INK, width=5)
        d.ellipse((102, y + 6, 158, y + 62), fill=col, outline=INK, width=4); fr.text((130, y + 34), n, BK(36), INK, anchor="mm")
        fr.text((176, y + 4), txt, HB(48), INK)

def bigcard(fr, d, t, t0, i, y0=640, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    panel(d, (90, y0 + dy, 900, y1 + dy), WHITE)
    burst(d, 165, y0 + dy + 80, 70, col, 1, n=10)
    fr.text((165, y0 + dy + 80), n, BK(80), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    panel(d, (90, 380, 900, 1040), (255, 250, 235))
    burst(d, 330, 640, 230, YEL, eback((t - h0) / .3), rot=t * .3)
    crown(d, 720, 560, 1.0, eback((t - h0 - .1) / .3))
    if t > h0 + .02: fr.text((150, 560), "₹", HB(130), RED, stroke=6, stroke_fill=WHITE)
    fx.count_up(fr, t, h0 + .02, 49, (240, 520), size=200, col=RED, dur=.4, font=BK)
    if t > h0 + .3: fr.text((170, 760), "करोड़, पहले दिन!", HB(64), INK, stroke=7, stroke_fill=WHITE)
    if t > h0 + .3: fr.text((720, 680), "King", BK(64), INK, anchor="mm", stroke=6, stroke_fill=WHITE)
    fx.verdict_pill(fr, t, h0 + .5, "फिर भी No. 3?", (130, 890), size=80, bg=(INK if loop else RED), fg=(YEL if loop else WHITE), font=HB)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    idx = {"p1": 1, "nudge": 1, "p2": 2, "p3": 3, "cta": 3}.get(tag, 0)
    header(fr, d, idx)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "p1":
        dy = bigcard(fr, d, t, t0, 0, y0=380, y1=1040)
        fr.text((260, 400 + dy), "पहला दिन, India", HB(56), INK)
        if dy < 5:
            for j, (x, y, r) in enumerate(((560, 500, -12), (680, 560, 10), (600, 640, -4))):
                if t > t0 + .1 + j * .12:
                    im = ticket(d, x, y, .8, r); fr.img.paste(im, (x, y), im)
            fr.d = d = ImageDraw.Draw(fr.img)
            fr.text((120, 520), "₹49", BK(150), RED, stroke=6, stroke_fill=WHITE)
            fr.text((130, 690), "करोड़ (नेट)", HB(56), INK)
            if t > t0 + dur * .5:
                k = eback(min(1, (t - t0 - dur * .5) / .3))
                globe(d, 220, 880, 80 * k)
                if k > .6:
                    fr.text((330, 820), "दुनिया भर:", HB(50), INK)
                    fr.text((330, 880), "~₹98", BK(68), BLUE); fr.text((520, 892), "करोड़", HB(56), BLUE)
            if t > t0 + .5: fr.text((560, 770), "शुरुआती अनुमान", HB(40), GREY)
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "~₹49 करोड़", HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040)
        fr.text((260, 500 + dy), "आगे कौन?", HB(60), INK)
        if dy < 5:
            bars = [("Jawan", 75, GOLD, "1"), ("Pathaan", 57, (200, 200, 210), "2"), ("King", 49, ORNG, "3")]
            for j, (nm, v, col, rk) in enumerate(bars):
                a = t - t0 - .2 - j * .25
                if a < 0: continue
                k = eout(min(1, a / .4)); x = 150 + j * 250; top = 1000 - v * 4.2 * k
                d.rectangle((x + 8, top + 10, x + 190 + 8, 1010), fill=INK)
                d.rectangle((x, top, x + 190, 1000), fill=col, outline=INK, width=6)
                fr.text((x + 95, top + 50), rk, BK(70), INK, anchor="mm")
                if k > .8:
                    fr.text((x + 95, top - 40), f"₹{v}", BK(56), RED if nm == "King" else INK, anchor="mm", stroke=4, stroke_fill=WHITE)
                    fr.text((x + 95, 960), nm, HB(42), INK, anchor="mm")
            if t > t0 + dur * .7:
                burst(d, 790, 610, 70, RED, eback((t - t0 - dur * .7) / .3), n=10)
                fr.text((790, 610), "No.3", BK(40), WHITE, anchor="mm")
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "आज Christmas!", HB(58), INK)
        if dy < 5:
            tree(d, 250, 1020, .8, t)
            if t > t0 + .4:
                kk = eback(min(1, (t - t0 - .4) / .3)); x = 470 + (1 - kk) * 300
                d.rounded_rectangle((x + 6, 707, x + 416, 787), 18, fill=INK)
                d.rounded_rectangle((x, 700, x + 410, 780), 18, fill=YEL, outline=INK, width=5)
                fr.text((x + 24, 740), "Day 2 एडवांस", HB(48), INK, anchor="lm")
            if t > t0 + .7:
                fr.text((470, 800), "₹", HB(110), RED, stroke=5, stroke_fill=WHITE)
                fx.count_up(fr, t, t0 + .7, 25, (550, 790), size=130, col=RED, dur=.4, font=BK)
                if t > t0 + 1.0: fr.text((730, 860), "करोड़", HB(52), INK)
            if t > t0 + dur * .65:
                fx.verdict_pill(fr, t, t0 + dur * .65, "छुट्टी में धमाका?", (470, 960), size=46, bg=RED, fg=WHITE, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: Jawan 75 · Pathaan 57 · King 49"; f = HB(42); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 395), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस फ़ैन दोस्त को भेजो", HB(54), RED)
        fr.text((120, 870 + dy), "जो कहता है King ने", HB(52), INK)
        fr.text((120, 940 + dy), "सब तोड़ दिया!", HB(52), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 960 + dy, 850 + wob, 960 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 960 + dy), (845 + wob, 934 + dy), (845 + wob, 986 + dy)], fill=RED)

R = Reel("Trending_20261225", "festive", LINES, tone="bright", seed=1225, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 30), bg=(110, 16, 28, 230), font="xb", who_fg=(255, 210, 30),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 210, 30), fg=(18, 18, 24), fontfile=FB)
    R.cta = None
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "nudge at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.2, 0.5, 0.9, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.4 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
