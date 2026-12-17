"""Trending Today · Fan Buzz (Reel A) · Thu 17 Dec 2026 · posts 6:13 PM IST · "39 की उम्र में 179!" — Pop Comic (Hindi-first).
India v Sri Lanka, 2nd ODI, M Chinnaswamy Stadium, Bengaluru, Wed 16 Dec 2026:
- Rohit Sharma 179 off 122 balls (16 fours, 11 sixes); India 397/8, Sri Lanka 301 all out -> India won by 96 runs, series 1-1
  (Mumbai Indians match report; ap7am 16 Dec 2026; Cricinfo match report headline "Rohit 179 makes it 1-1")
- 37th ODI hundred; 9th ODI 150-plus score = most ever; next best David Warner 7 (NewsX 16 Dec 2026; Mumbai Indians)
- Oldest to score an ODI 150: 39 years 230 days; previous Chris Gayle 39 years 159 days v England, 2019 (NewsX; ANI headline)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No player faces/likeness, no BCCI/team/sponsor marks: drawn generic bat, ball, scoreboard, bar chart; names as text only.
Usage: python3 episodes/trending_20261217_rohit_179.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.5"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "उनतालीस की उम्र में, एक सौ उन्यासी! गेल का रिकॉर्ड गया!",
         "39 की उम्र में 179! Gayle का रिकॉर्ड गया!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। नौवीं बार, डेढ़ सौ प्लस। वर्ल्ड रिकॉर्ड!",
         "1. 9वीं बार 150+ · World Record!", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। सबसे उम्रदराज़, वनडे डेढ़ सौ। उनतालीस साल, दो सौ तीस दिन।",
         "2. सबसे उम्रदराज़ ODI 150 · 39 साल 230 दिन", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। ग्यारह छक्के! इंडिया, छियानवे रन से जीता।",
         "3. 11 छक्के, 122 गेंद · India 96 रन से जीता", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस क्रिकेट वाले दोस्त को भेजो, जो कहता था, उम्र हो गई!",
         "उस क्रिकेट वाले दोस्त को भेजो जो कहता था 'उम्र हो गई'!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "उम्र? उनतालीस। स्कोर? एक सौ उन्यासी!", "उम्र? 39 · स्कोर? 179!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# pale lemon halftone comic page (new vs 15 Dec coral / 13 Dec navy / 11 Dec lime / 9 Dec sky-blue)
PAGE, DOT = (252, 242, 176), (242, 226, 140)
YEL, RED, CYAN, INK, WHITE = (255, 222, 30), (225, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, WOOD = (255, 120, 160), (40, 170, 90), (175, 175, 182), (60, 110, 230), (226, 180, 110)
POINTS = [("1", "9वीं बार 150+: World Record", YEL), ("2", "सबसे उम्रदराज़ ODI 150", PINK), ("3", "11 छक्के, 96 रन से जीत", CYAN)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    d.rectangle((0, 1720, W, H), fill=(110, 180, 90))
    for x in range(0, W, 60): d.rectangle((x, 1720, x + 30, H), fill=(96, 166, 78))
    d.rectangle((420, 1720, 660, H), fill=(214, 190, 140))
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

def bat(d, cx, cy, s=1.0, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def P(pts): return [(cx + (x * ca - y * sa) * s, cy + (x * sa + y * ca) * s) for x, y in pts]
    blade = P([(-34, -110), (34, -110), (38, 120), (0, 135), (-38, 120)])
    handle = P([(-12, -200), (12, -200), (12, -110), (-12, -110)])
    d.polygon([(x + 8, y + 10) for x, y in blade], fill=INK)
    d.polygon(handle, fill=(40, 40, 50), outline=INK)
    d.polygon(blade, fill=WOOD, outline=INK, width=max(3, int(6 * s)))

def ball(d, cx, cy, r, col=RED):
    d.ellipse((cx - r + 5, cy - r + 6, cx + r + 5, cy + r + 6), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=max(3, int(r / 8)))
    d.arc((cx - r * .5, cy - r, cx + r * 1.5, cy + r), 120, 240, fill=WHITE, width=max(2, int(r / 10)))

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
        fr.text((176, y + 4), txt, HB(50), INK)

def bigcard(fr, d, t, t0, i, y0=640, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    panel(d, (90, y0 + dy, 900, y1 + dy), WHITE)
    burst(d, 165, y0 + dy + 80, 70, col, 1, n=10)
    fr.text((165, y0 + dy + 80), n, BK(80), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    burst(d, 330, 620, 250, YEL, eback((t - h0) / .3), rot=t * .3)
    fx.count_up(fr, t, h0 + .02, 179, (150, 500), size=200, col=RED, dur=.4, font=BK)
    if t > h0 + .3: fr.text((330, 760), "रन", HB(64), INK, anchor="mm")
    if t > h0 + .2:
        k = eback((t - h0 - .2) / .3)
        panel(d, (620, 400, 620 + 280 * min(1, k), 760), WHITE)
        if k > .8:
            fr.text((760, 450), "उम्र", HB(60), INK, anchor="mm")
            fr.text((760, 590), "39", BK(150), BLUE, anchor="mm")
            fr.text((760, 710), "साल", HB(56), INK, anchor="mm")
    swing = math.sin(min(1, max(0, t - h0 - .5) / .4) * math.pi) * .9
    bat(d, 250, 1000, .5, ang=.6 - swing)
    if loop:
        fx.verdict_pill(fr, t, h0 + .2, "उम्र बस नंबर है!", (380, 900), size=60, bg=INK, fg=YEL, font=HB)
    else:
        fx.verdict_pill(fr, t, h0 + .5, "Gayle का रिकॉर्ड गया!", (330, 880), size=58, bg=RED, fg=WHITE, font=HB)
        if t > h0 + .9: fr.text((380, 975), "रोहित शर्मा · बेंगलुरु", HB(50), INK)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    idx = {"p1": 1, "nudge": 1, "p2": 2, "p3": 3, "cta": 3}.get(tag, 0)
    header(fr, d, idx)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "p1":
        dy = bigcard(fr, d, t, t0, 0, y0=380, y1=1040)
        fr.text((260, 400 + dy), "सबसे ज़्यादा 150+", HB(58), INK)
        if dy < 5:
            # bar chart: Rohit 9 vs next best 7
            rows = [("रोहित", 9, RED), ("वॉर्नर", 7, GREY), ("तेंदुलकर", 5, GREY)]
            for j, (nm, v, col) in enumerate(rows):
                ts = t0 + .3 + j * .35
                if t < ts: continue
                k = eout(min(1, (t - ts) / .45)); y = 560 + j * 105
                fr.text((120, y + 6), nm, HB(48), INK)
                bw = 52 * v * k
                d.rectangle((340 + 6, y + 8, 340 + bw + 6, y + 78), fill=INK)
                d.rectangle((340, y, 340 + bw, y + 70), fill=col, outline=INK, width=5)
                if k > .95: fr.text((350 + bw + 16, y + 35), str(v), BK(60), INK, anchor="lm")
            if t > t0 + 1.6:
                fx.verdict_pill(fr, t, t0 + 1.6, "World Record!", (130, 900), size=64, bg=INK, fg=YEL, font=lambda s: F("xb", s))
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "9वीं बार 150+", HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040)
        fr.text((260, 500 + dy), "सबसे उम्रदराज़ 150", HB(56), INK)
        if dy < 5:
            if t > t0 + .3:
                burst(d, 300, 740, 130, PINK, eback((t - t0 - .3) / .3), n=12, rot=t * .3)
                fr.text((300, 715), "39", BK(110), INK, anchor="mm")
                fr.text((300, 790), "साल", HB(44), INK, anchor="mm")
                fr.text((300, 890), "+ 230 दिन", HB(52), INK, anchor="mm")
            if t > t0 + 1.0:
                fr.text((520, 640), "पहले: Gayle", HB(44), INK)
                fr.text((520, 700), "39", BK(64), GREY); fr.text((615, 706), "साल", HB(52), GREY)
                fr.text((520, 780), "159 दिन", HB(48), GREY)
                fx.strike(d, t, t0 + 1.4, (510, 830), (820, 660), col=RED, width=12)
            if t > t0 + 2.0:
                fx.verdict_pill(fr, t, t0 + 2.0, "उम्र बस नंबर है!", (130, 940), size=56, bg=INK, fg=YEL, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "11 छक्के, 122 गेंद", HB(56), INK)
        if dy < 5:
            for g in range(11):
                tg = t0 + .2 + g * .08
                if t < tg: continue
                k = eback(min(1, (t - tg) / .2))
                row, col_ = divmod(g, 6)
                x = 160 + col_ * 100; y = 720 + row * 95
                ball(d, x, y, 38 * k, RED)
                if k > .9: fr.text((x, y), "6", BK(38), WHITE, anchor="mm")
            if t > t0 + 1.4:
                fx.verdict_pill(fr, t, t0 + 1.4, "397 vs 301 · जीत 96 से", (130, 920), size=52, bg=RED, fg=WHITE, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 179 · 9वीं बार 150+ · 39 साल"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "क्रिकेट वाले दोस्त को भेजो", HB(52), RED)
        fr.text((120, 870 + dy), "जो कहता था", HB(54), INK)
        fr.text((120, 940 + dy), "'उम्र हो गई'!", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 950 + dy, 850 + wob, 950 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 950 + dy), (845 + wob, 924 + dy), (845 + wob, 976 + dy)], fill=RED)

R = Reel("Trending_20261217", "story", LINES, tone="bright", seed=1217, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 222, 30), bg=(18, 18, 24, 230), font="xb", who_fg=(255, 222, 30),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 222, 30), fg=(18, 18, 24), fontfile=FB)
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
