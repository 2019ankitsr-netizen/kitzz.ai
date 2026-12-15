"""Trending Today · Fan Buzz (Reel A) · Tue 15 Dec 2026 · "15 साल का कप्तान, 41 गेंद में शतक!" — Pop Comic (Hindi-first).
Vijay Hazare Trophy 2026-27, Tamil Nadu v Bihar, Sanosara Cricket Ground, Rajkot, Mon 14 Dec 2026
(India TV 14 Dec 2026; CricTracker 14 Dec 2026; Khanlist "Sooryavanshi's record-breaking captaincy debut goes in vain"):
- Vaibhav Sooryavanshi (Bihar captain on List A captaincy debut): 102 off 42 balls, hundred off 41, 13 sixes, 3 fours
- Youngest men's List A captain: 15 years 262 days (previous: Mahipal Lomror, 18 years 85 days, Feb 2018)
- Tamil Nadu 422/6 (Sai Sudharsan 231); Bihar 418/8 in 50 overs -> TN won by 4 runs
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No player faces/likeness, no BCCI/team/sponsor marks: drawn generic bat, ball, armband, scoreboard; names as text only.
Usage: python3 episodes/trending_20261215_kaptaan_15.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.42"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "पंद्रह साल का कप्तान, इकतालीस गेंद में शतक!",
         "15 साल का कप्तान, 41 गेंद में शतक!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। सबसे युवा, लिस्ट ए कप्तान। पिछला रिकॉर्ड, अठारह साल का था।",
         "1. सबसे युवा List A कप्तान · पिछला रिकॉर्ड: 18 साल", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। तेरह छक्के! और चौके, सिर्फ़ तीन।",
         "2. 13 छक्के! चौके सिर्फ़ 3", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। फिर भी बिहार, चार रन से हारा। चार सौ अठारह, बनाम चार सौ बाईस।",
         "3. फिर भी हार: 418 vs 422, सिर्फ़ 4 रन!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस क्रिकेट वाले दोस्त को भेजो, जो पंद्रह में, गली का कप्तान भी नहीं बना!",
         "उस क्रिकेट वाले दोस्त को भेजो जो 15 में गली का कप्तान भी नहीं बना!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "पंद्रह साल का कप्तान, देखा?", "15 साल का कप्तान… देखा?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# pale coral halftone comic page (new vs 13 Dec navy / 11 Dec lime / 9 Dec sky-blue / 7 Dec orange)
PAGE, DOT = (250, 206, 190), (240, 186, 168)
YEL, RED, CYAN, INK, WHITE = (255, 222, 30), (225, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, WOOD = (255, 120, 160), (40, 170, 90), (175, 175, 182), (60, 110, 230), (226, 180, 110)
POINTS = [("1", "सबसे युवा कप्तान: 15 साल", YEL), ("2", "13 छक्के, सिर्फ़ 3 चौके", PINK), ("3", "फिर भी हार: 4 रन से", CYAN)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    # grass + pitch strip at the very bottom (background only, outside safe zone)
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
    """generic cricket bat, handle up, rotated by ang around (cx, cy) = blade centre"""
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

def armband(fr, d, cx, cy, s=1.0):
    d.rounded_rectangle((cx - 90 * s + 8, cy - 55 * s + 10, cx + 90 * s + 8, cy + 55 * s + 10), 20, fill=INK)
    d.rounded_rectangle((cx - 90 * s, cy - 55 * s, cx + 90 * s, cy + 55 * s), 20, fill=YEL, outline=INK, width=6)
    fr.text((cx, cy), "C", BK(int(90 * s)), INK, anchor="mm")

def header(fr, d, idx):
    d.rectangle((90, 288, 480, 346), fill=INK); fr.text((108, 292), "TRENDING TODAY", F("xb", 38), YEL)
    if idx:
        d.rounded_rectangle((760, 284, 1000, 346), 18, fill=WHITE, outline=INK, width=4)
        fr.text((880, 315), f"{idx}/3", BK(46), INK, anchor="mm")

def compact(fr, d, upto, y0=380):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 78
        d.rectangle((90 + 6, y + 7, 900 + 6, y + 68 + 7), fill=INK)
        d.rectangle((90, y, 900, y + 68), fill=WHITE, outline=INK, width=5)
        d.ellipse((102, y + 6, 158, y + 62), fill=col, outline=INK, width=4); fr.text((130, y + 34), n, BK(36), INK, anchor="mm")
        fr.text((176, y + 4), txt, HB(50), INK)

def bigcard(fr, d, t, t0, i, y0=640, y1=1040, col_bg=WHITE):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    panel(d, (90, y0 + dy, 900, y1 + dy), col_bg)
    burst(d, 165, y0 + dy + 80, 70, col, 1, n=10)
    fr.text((165, y0 + dy + 80), n, BK(80), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    burst(d, 300, 650, 230, YEL, eback((t - h0) / .3), rot=t * .3)
    fx.count_up(fr, t, h0 + .02, 15, (170, 520), size=220, col=RED, dur=.35, font=BK)
    if t > h0 + .3: fr.text((300, 800), "साल का", HB(60), INK, anchor="mm")
    if t > h0 + .35:
        armband(fr, d, 300, 915, .75 * max(.1, eback(min(1, (t - h0 - .35) / .3))))
    if t > h0 + .2:
        k = eback((t - h0 - .2) / .3)
        panel(d, (560, 400, 560 + 350 * min(1, k), 800), WHITE)
        if k > .8:
            fr.text((735, 440), "कप्तान!", HB(64), INK, anchor="mm")
            fr.text((735, 570), "41", BK(130), RED, anchor="mm")
            fr.text((735, 680), "गेंद में", HB(52), INK, anchor="mm")
            fr.text((735, 745), "शतक", HB(52), INK, anchor="mm")
    swing = math.sin(min(1, max(0, t - h0 - .5) / .4) * math.pi) * .9
    bat(d, 760, 1000, .55, ang=-.6 + swing)
    if loop:
        fx.verdict_pill(fr, t, h0 + .2, "देखा?", (100, 980), size=70, bg=INK, fg=YEL, font=HB)
    else:
        fx.verdict_pill(fr, t, h0 + .6, "वैभव सूर्यवंशी", (100, 980), size=62, bg=RED, fg=WHITE, font=HB)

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
        fr.text((260, 400 + dy), "सबसे युवा कप्तान", HB(58), INK)
        if dy < 5:
            armband(fr, d, 250, 600, 1.0)
            if t > t0 + .3:
                burst(d, 560, 640, 120, YEL, eback((t - t0 - .3) / .3), n=12, rot=t * .3)
                fr.text((560, 620), "15", BK(110), RED, anchor="mm"); fr.text((560, 690), "साल", HB(40), INK, anchor="mm")
            if t > t0 + 1.0:
                fr.text((720, 560), "पहले:", HB(44), INK)
                fr.text((720, 610), "18", BK(100), GREY)
                fx.strike(d, t, t0 + 1.4, (710, 660), (840, 620), col=RED, width=12)
            if t > t0 + 1.8:
                fx.verdict_pill(fr, t, t0 + 1.8, "List A रिकॉर्ड टूटा", (130, 860), size=60, bg=INK, fg=YEL, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), POINTS[0][1], HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040)
        fr.text((260, 500 + dy), "102 रन, 42 गेंद", HB(56), INK)
        if dy < 5:
            # 13 sixes pop in as red balls, 3 fours as blue
            for g in range(16):
                tg = t0 + .25 + g * .09
                if t < tg: continue
                k = eback(min(1, (t - tg) / .2))
                row, col_ = divmod(g, 8)
                x = 160 + col_ * 88; y = 680 + row * 100
                six = g < 13
                ball(d, x, y, 36 * k, RED if six else BLUE)
                if k > .9: fr.text((x, y), "6" if six else "4", BK(36), WHITE, anchor="mm")
            if t > t0 + 1.8:
                fx.verdict_pill(fr, t, t0 + 1.8, "13 छक्के = 78 रन", (130, 900), size=60, bg=RED, fg=WHITE, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "फिर भी हार", HB(58), INK)
        if dy < 5:
            # generic scoreboard
            d.rounded_rectangle((130, 680, 870, 880), 20, fill=(30, 40, 36), outline=INK, width=6)
            fr.text((170, 700), "तमिलनाडु", HB(46), WHITE)
            fr.text((170, 790), "बिहार", HB(46), WHITE)
            if t > t0 + .3: fx.count_up(fr, t, t0 + .3, 422, (600, 690), size=80, col=YEL, dur=.4, font=BK)
            if t > t0 + .8: fx.count_up(fr, t, t0 + .8, 418, (600, 780), size=80, col=(255, 150, 150), dur=.4, font=BK)
            if t > t0 + 1.6:
                fx.verdict_pill(fr, t, t0 + 1.6, "सिर्फ़ 4 रन!", (130, 905), size=64, bg=RED, fg=WHITE, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 15 साल · 41 गेंद · 13 छक्के"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "क्रिकेट वाले दोस्त को भेजो", HB(52), RED)
        fr.text((120, 870 + dy), "जो 15 में गली का", HB(54), INK)
        fr.text((120, 940 + dy), "कप्तान भी नहीं बना!", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 950 + dy, 850 + wob, 950 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 950 + dy), (845 + wob, 924 + dy), (845 + wob, 976 + dy)], fill=RED)

R = Reel("Trending_20261215", "xray", LINES, tone="bright", seed=1215, tail=.35)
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
