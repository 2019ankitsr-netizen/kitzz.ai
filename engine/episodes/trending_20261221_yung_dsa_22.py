"""Trending Today · Fan Buzz (Reel A) · Mon 21 Dec 2026 · posts 6:13 PM IST · "22 साल का रैपर, Bigg Boss विनर!" — Pop Comic (Hindi-first).
Bigg Boss 20 (Hindi) grand finale, Sun 20 Dec 2026 (Colors TV / JioHotstar 9 PM):
- Winner Yung DSA (Harsh Vijay Machare), rapper, 22; Rs 50 lakh + trophy (Zee News English live blog; IANS via The Hawk;
  BestMediaInfo 21 Dec 2026 00:28 IST)
- IANS (The Hawk): "youngest-ever Bigg Boss winner"; WION: "perhaps the youngest winner" -> said as "रिपोर्ट्स", with a "?" on screen
- Season's first captain (WION; BestMediaInfo)
- Final: beat singer Qazi Touqeer (1st runner-up), who won Fame Gurukul 21 years earlier (WION); Scout OP 3rd (Zee News, WION)
- MC Stan won Bigg Boss 16 (2023): earlier rapper winner (BestMediaInfo)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No contestant/host faces or likeness, no show logo/eye, no channel/app logos: drawn generic trophy, mic, captain badge; names as text only.
Usage: python3 episodes/trending_20261221_yung_dsa_22.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.4"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "बाईस साल का रैपर, बिग बॉस विनर! सबसे यंग?",
         "22 साल का रैपर, Bigg Boss विनर! सबसे यंग?", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। पचास लाख, और ट्रॉफी। सीज़न का, पहला कैप्टन भी।",
         "1. ₹50 लाख + ट्रॉफी · सीज़न का पहला कैप्टन", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। हराया, काज़ी तौक़ीर को। इक्कीस साल पहले के, फ़ेम गुरुकुल विनर।",
         "2. फ़िनाले में हराया Qazi Touqeer को · 21 साल पहले Fame Gurukul विनर", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। दूसरी बार, रैपर जीता! पहले, एम सी स्टैन।",
         "3. दूसरी बार रैपर जीता! पहले BB16 में MC Stan", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस गेमर दोस्त को भेजो, जो स्काउट ओ पी को, वोट कर रहा था!",
         "उस गेमर दोस्त को भेजो जो Scout OP को वोट कर रहा था!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "बाईस साल, और ट्रॉफी उसकी! सबसे यंग?", "22 साल, और ट्रॉफी उसकी! सबसे यंग?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# teal halftone comic page (new vs 19 Dec lilac / 17 Dec lemon / 15 Dec coral / 13 Dec navy)
PAGE, DOT = (200, 238, 230), (176, 224, 212)
YEL, RED, CYAN, INK, WHITE = (255, 222, 30), (225, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, GOLD, PURP = (255, 120, 160), (40, 170, 90), (175, 175, 182), (60, 110, 230), (245, 185, 40), (120, 70, 200)
ORNG = (255, 160, 70)
POINTS = [("1", "₹50 लाख + पहला कैप्टन", YEL), ("2", "फ़िनाले: Qazi को हराया", PINK), ("3", "दूसरी बार रैपर विनर", ORNG)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    # stage floor + spotlights below the safe zone (background only)
    d.rectangle((0, 1700, W, H), fill=(20, 80, 80))
    for x in range(0, W, 90): d.rectangle((x, 1700, x + 45, H), fill=(26, 96, 96))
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

def trophy(d, cx, cy, s=1.0):
    cup = [(cx - 90 * s, cy - 120 * s), (cx + 90 * s, cy - 120 * s), (cx + 70 * s, cy + 10 * s), (cx + 20 * s, cy + 50 * s),
           (cx - 20 * s, cy + 50 * s), (cx - 70 * s, cy + 10 * s)]
    d.polygon([(x + 8, y + 10) for x, y in cup], fill=INK)
    d.arc((cx - 140 * s, cy - 110 * s, cx - 40 * s, cy - 10 * s), 90, 270, fill=INK, width=int(14 * s))
    d.arc((cx + 40 * s, cy - 110 * s, cx + 140 * s, cy - 10 * s), 270, 90, fill=INK, width=int(14 * s))
    d.polygon(cup, fill=GOLD, outline=INK, width=6)
    d.rectangle((cx - 16 * s, cy + 50 * s, cx + 16 * s, cy + 100 * s), fill=GOLD, outline=INK, width=5)
    d.rectangle((cx - 70 * s, cy + 100 * s, cx + 70 * s, cy + 140 * s), fill=(150, 90, 40), outline=INK, width=6)
    d.polygon([(cx - 40 * s, cy - 100 * s), (cx - 20 * s, cy - 100 * s), (cx - 35 * s, cy - 10 * s), (cx - 50 * s, cy - 10 * s)], fill=(255, 230, 140))

def tv(fr, d, box, txt=None, col=CYAN, size=80):
    x0, y0, x1, y1 = box; cx = (x0 + x1) / 2
    d.line((cx - 60, y0 - 70, cx, y0 - 5), fill=INK, width=8); d.line((cx + 60, y0 - 70, cx, y0 - 5), fill=INK, width=8)
    panel(d, box, (50, 50, 70))
    d.rectangle((x0 + 24, y0 + 24, x1 - 24, y1 - 24), fill=col, outline=INK, width=5)
    d.rectangle((cx - 80, y1 + 12, cx + 80, y1 + 34), fill=INK)
    if txt: fr.text((cx, (y0 + y1) / 2), txt, BK(size), INK, anchor="mm")

def clock(fr, d, cx, cy, r, hh, mm, t, col=WHITE):
    d.ellipse((cx - r + 8, cy - r + 10, cx + r + 8, cy + r + 10), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=8)
    for i in range(12):
        a = i * math.pi / 6; d.line((cx + .82 * r * math.cos(a), cy + .82 * r * math.sin(a), cx + .92 * r * math.cos(a), cy + .92 * r * math.sin(a)), fill=INK, width=5)
    ah = (hh % 12 + mm / 60) / 12 * 2 * math.pi - math.pi / 2; am = mm / 60 * 2 * math.pi - math.pi / 2
    d.line((cx, cy, cx + .5 * r * math.cos(ah), cy + .5 * r * math.sin(ah)), fill=INK, width=12)
    d.line((cx, cy, cx + .78 * r * math.cos(am), cy + .78 * r * math.sin(am)), fill=RED, width=8)
    d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=INK)

def mic(d, cx, cy, s=1.0, col=(90, 90, 110)):
    d.rounded_rectangle((cx - 50 * s + 8, cy - 130 * s + 10, cx + 50 * s + 8, cy + 10 * s + 10), int(50 * s), fill=INK)
    d.rounded_rectangle((cx - 50 * s, cy - 130 * s, cx + 50 * s, cy + 10 * s), int(50 * s), fill=col, outline=INK, width=6)
    for yy in range(int(cy - 110 * s), int(cy), int(22 * s)):
        d.line((cx - 38 * s, yy, cx + 38 * s, yy), fill=(140, 140, 160), width=3)
    d.arc((cx - 80 * s, cy - 70 * s, cx + 80 * s, cy + 60 * s), 0, 180, fill=INK, width=int(10 * s))
    d.rectangle((cx - 10 * s, cy + 60 * s, cx + 10 * s, cy + 130 * s), fill=INK)
    d.rectangle((cx - 60 * s, cy + 125 * s, cx + 60 * s, cy + 145 * s), fill=INK)

def star(d, cx, cy, r, col):
    pts = [(cx + (r if i % 2 == 0 else r * .45) * math.cos(-math.pi / 2 + i * math.pi / 5),
            cy + (r if i % 2 == 0 else r * .45) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]
    d.polygon([(x + 6, y + 8) for x, y in pts], fill=INK); d.polygon(pts, fill=col, outline=INK, width=5)

def plate(fr, d, x, y, w, txt, col, sub=None):
    d.rounded_rectangle((x + 7, y + 8, x + w + 7, y + 98), 20, fill=INK)
    d.rounded_rectangle((x, y, x + w, y + 90), 20, fill=col, outline=INK, width=5)
    fr.text((x + w / 2, y + 45), txt, F("xb", 46), INK, anchor="mm")
    if sub: fr.text((x + w / 2, y + 128), sub, HB(40), INK, anchor="mm")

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
    burst(d, 300, 600, 240, YEL, eback((t - h0) / .3), rot=t * .3)
    fx.count_up(fr, t, h0 + .02, 22, (190, 480), size=230, col=RED, dur=.4, font=BK)
    if t > h0 + .25: fr.text((300, 805), "साल का रैपर", HB(62), INK, anchor="mm", stroke=6, stroke_fill=WHITE)
    if t > h0 + .2:
        k = eback(min(1, (t - h0 - .2) / .3))
        if k > .3: trophy(d, 760, 560, .95 * min(1, k))
    if t > h0 + .35:
        k = eback(min(1, (t - h0 - .35) / .3))
        if k > .3: mic(d, 640, 690, .55 * min(1, k))
    if loop:
        fx.verdict_pill(fr, t, h0 + .2, "ट्रॉफी उसकी! सबसे यंग?", (150, 885), size=60, bg=INK, fg=YEL, font=HB)
    else:
        fx.verdict_pill(fr, t, h0 + .45, "Bigg Boss 20 विनर!", (150, 885), size=64, bg=RED, fg=WHITE, font=HB)
        if t > h0 + 1.0: fr.text((170, 995), "सबसे यंग विनर? (रिपोर्ट्स)", HB(50), INK)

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
        fr.text((260, 400 + dy), "इनाम + बोनस", HB(58), INK)
        if dy < 5:
            burst(d, 330, 680, 150, YEL, eback((t - t0 - .15) / .3), n=12, rot=t * .3)
            if t > t0 + .15: fr.text((172, 640), "₹", HB(110), RED, anchor="mm", stroke=5, stroke_fill=WHITE)
            fx.count_up(fr, t, t0 + .15, 50, (245, 590), size=150, col=RED, dur=.45, font=BK)
            if t > t0 + .5: fr.text((330, 790), "लाख", HB(60), INK, anchor="mm", stroke=5, stroke_fill=WHITE)
            if t > t0 + .6: trophy(d, 720, 660, .8)
            if t > t0 + 1.6:
                k = eback(min(1, (t - t0 - 1.6) / .3))
                star(d, 250, 940, 55 * max(.3, k), YEL)
                fx.verdict_pill(fr, t, t0 + 1.6, "सीज़न का पहला कैप्टन", (330, 900), size=50, bg=INK, fg=YEL, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "₹50 लाख + कैप्टन", HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040)
        fr.text((260, 500 + dy), "फ़िनाले की टक्कर", HB(56), INK)
        if dy < 5:
            if t > t0 + .2:
                k = eback(min(1, (t - t0 - .2) / .3)); plate(fr, d, 130 - (1 - k) * 300, 620, 320, "Yung DSA", YEL, "विनर")
            if t > t0 + .45:
                burst(d, 500, 665, 70, RED, eback((t - t0 - .45) / .3), n=10)
                fr.text((500, 665), "VS", BK(56), WHITE, anchor="mm")
            if t > t0 + .6:
                k = eback(min(1, (t - t0 - .6) / .3)); plate(fr, d, 560 + (1 - k) * 300, 620, 320, "Qazi Touqeer", PINK, "रनर-अप")
            if t > t0 + 1.7:
                fx.verdict_pill(fr, t, t0 + 1.7, "Fame Gurukul विनर · 21 साल पहले", (130, 860), size=44, bg=INK, fg=YEL, font=HB)
            if t > t0 + 2.4: fr.text((150, 950), "3rd: Scout OP (गेमर)", HB(48), INK)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "रैपर vs बाकी सब", HB(56), INK)
        if dy < 5:
            k = eback(min(1, (t - t0 - .1) / .3))
            if k > .3: mic(d, 230, 820, .75 * min(1, k), col=(200, 80, 60))
            if t > t0 + .5:
                kk = eback(min(1, (t - t0 - .5) / .3)); x = 380 + (1 - kk) * 300
                d.rounded_rectangle((x + 6, 707, x + 506, 787), 18, fill=INK)
                d.rounded_rectangle((x, 700, x + 500, 780), 18, fill=WHITE, outline=INK, width=5)
                fr.text((x + 24, 740), "BB16 → MC Stan", F("xb", 44), INK, anchor="lm")
            if t > t0 + 1.3:
                kk = eback(min(1, (t - t0 - 1.3) / .3)); x = 380 + (1 - kk) * 300
                d.rounded_rectangle((x + 6, 817, x + 506, 897), 18, fill=INK)
                d.rounded_rectangle((x, 810, x + 500, 890), 18, fill=YEL, outline=INK, width=5)
                fr.text((x + 24, 850), "BB20 → Yung DSA", F("xb", 44), INK, anchor="lm")
            if t > t0 + 2.0:
                fx.verdict_pill(fr, t, t0 + 2.0, "रैपर नंबर 2!", (420, 925), size=56, bg=RED, fg=WHITE, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 22 साल · ₹50 लाख · रैपर #2"; f = HB(44); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 393), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस गेमर दोस्त को भेजो", HB(54), RED)
        fr.text((120, 870 + dy), "जो Scout OP को", HB(52), INK)
        fr.text((120, 940 + dy), "वोट कर रहा था!", HB(52), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 960 + dy, 850 + wob, 960 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 960 + dy), (845 + wob, 934 + dy), (845 + wob, 986 + dy)], fill=RED)

R = Reel("Trending_20261221", "xray", LINES, tone="bright", seed=1221, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 222, 30), bg=(14, 60, 60, 230), font="xb", who_fg=(255, 222, 30),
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
