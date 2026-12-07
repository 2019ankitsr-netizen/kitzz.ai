"""Trending Today · Fan Buzz (Reel A) · Mon 7 Dec 2026 · "Big Bash League… India में? पहली बार!" — Pop Comic (Hindi-first).
KFC BBL|16 season opener: Melbourne Renegades (home) vs Perth Scorchers, Sat 12 Dec 2026, MA Chidambaram Stadium (Chepauk),
Chennai, 2:40 PM IST; capacity 38,000, sell-out targeted (cricket.com.au; Wisden "Explained").
- first BBL fixture ever played outside Australia (cricket.com.au, Wisden); BBL|16 = 16th season, so after 15 seasons at home
- BBL TV audiences in India last summer were 50% higher than for the Ashes Tests (cricket.com.au)
- announced by PMs Albanese and Modi at the MCG on 10 Jul 2026 (Wisden) - not stated in the reel (no politicians)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No player faces, no team/league logos, kits or broadcaster marks: drawn generic ball, stumps, stadium; names as text only.
Usage: python3 episodes/trending_20261207_bbl_chennai.py OUT_DIR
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
    Line(V, "ऑस्ट्रेलिया की लीग, पर मैच, इंडिया में? पहली बार!",
         "Australia की League… मैच India में? पहली बार!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। बारह दिसंबर, चेन्नई का चेपॉक। दोपहर, दो बजकर चालीस।",
         "1. 12 दिसंबर · Chennai · 2:40 PM", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। पंद्रह सीज़न, सिर्फ़ ऑस्ट्रेलिया में। अब पहली बार, बाहर!",
         "2. 15 सीज़न बाद, पहली बार Australia से बाहर", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। इंडिया में, बिग बैश के दर्शक, एशेज़ से, पचास परसेंट ज़्यादा!",
         "3. India में BBL दर्शक, Ashes से 50% ज़्यादा!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "चेन्नई वाले, क्रिकेट दोस्त को भेजो!",
         "Chennai वाले क्रिकेट दोस्त को भेजो!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "ऑस्ट्रेलिया की लीग, इंडिया में?", "Australia की League… India में?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# sunny orange halftone comic page (new vs 4 Dec mint / 2 Dec lilac)
PAGE, DOT = (255, 196, 120), (245, 176, 96)
YEL, RED, CYAN, INK, WHITE = (255, 222, 30), (225, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, PURPLE = (255, 120, 160), (40, 170, 90), (175, 175, 182), (60, 110, 230), (150, 90, 220)
POINTS = [("1", "12 दिसंबर · Chennai · 2:40", YEL), ("2", "पहली बार Australia से बाहर", CYAN), ("3", "India: Ashes से 50% ज़्यादा", PINK)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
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

def ball(d, cx, cy, r, rot=0.0):
    """generic red cricket ball with seam"""
    d.ellipse((cx - r + 8, cy - r + 10, cx + r + 8, cy + r + 10), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RED, outline=INK, width=6)
    for off in (-.12, .12):
        pts = []
        for i in range(21):
            a = -math.pi / 2 + i * math.pi / 20
            x = cx + r * off * 3 * math.cos(rot) + r * .35 * math.cos(a) * math.sin(rot + 1.2)
            y = cy + r * .9 * math.sin(a)
            pts.append((x + r * off * 2, y))
        d.line(pts, fill=WHITE, width=5)

def stumps(d, cx, by, s=1.0):
    for i in (-1, 0, 1):
        x = cx + i * 34 * s
        d.rectangle((x - 9 * s, by - 190 * s, x + 9 * s, by), fill=(250, 235, 200), outline=INK, width=5)
    d.rectangle((cx - 50 * s, by - 200 * s, cx + 50 * s, by - 188 * s), fill=(250, 235, 200), outline=INK, width=4)

def stadium(d, x0, y0, x1, y1):
    """flat stadium bowl: stands + green field"""
    d.ellipse((x0 + 10, y0 + 12, x1 + 10, y1 + 12), fill=INK)
    d.ellipse((x0, y0, x1, y1), fill=(120, 120, 150), outline=INK, width=6)
    m = 50; d.ellipse((x0 + m, y0 + m * .6, x1 - m, y1 - m * .6), fill=GREEN, outline=INK, width=5)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rectangle((cx - 14, cy - 40, cx + 14, cy + 40), fill=(230, 210, 160), outline=INK, width=3)

def map_pin(d, cx, cy, s, col=RED):
    d.polygon([(cx - 40 * s, cy - 20 * s), (cx, cy + 60 * s), (cx + 40 * s, cy - 20 * s)], fill=col, outline=INK)
    d.ellipse((cx - 45 * s, cy - 85 * s, cx + 45 * s, cy + 5 * s), fill=col, outline=INK, width=5)
    d.ellipse((cx - 16 * s, cy - 56 * s, cx + 16 * s, cy - 24 * s), fill=WHITE, outline=INK, width=3)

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
    burst(d, 300, 600, 220, YEL, eback((t - h0) / .3), rot=t * .3)
    fx.slam_word(fr, t, h0 + .02, "BBL", (175, 470), size=150, col=RED)
    if t > h0 + .2:
        d.rounded_rectangle((140, 690, 470, 776), 20, fill=WHITE, outline=INK, width=5)
        fr.text((305, 731), "India में?!", HB(60), INK, anchor="mm")
    if t > h0 + .35:
        k = eback((t - h0 - .35) / .3)
        panel(d, (590, 400, 590 + 310 * min(1, k), 760), WHITE)
        if k > .8:
            fr.text((745, 445), "पहली बार", HB(50), INK, anchor="mm")
            ball(d, 745, 580, 80, rot=t * 3)
            fr.text((745, 710), "12 दिसंबर", HB(48), RED, anchor="mm")
    if loop:
        fx.verdict_pill(fr, t, h0 + .2, "12 दिसंबर · Chennai", (100, 870), size=70, bg=INK, fg=YEL, font=HB)
    else:
        fx.verdict_pill(fr, t, h0 + .6, "Australia से बाहर पहली बार!", (100, 870), size=62, bg=RED, fg=WHITE, font=HB)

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
        fr.text((260, 400 + dy), "सीज़न का पहला मैच", HB(58), INK)
        if dy < 5:
            fx.count_up(fr, t, t0 + .2, 12, (140, 500), size=190, col=RED, dur=.3, font=BK)
            if t > t0 + .45: fr.text((370, 560), "दिसंबर", HB(80), INK)
            if t > t0 + .9:
                stadium(d, 520, 690, 880, 900)
                map_pin(d, 700, 700, .7)
                fr.text((140, 720), "Chennai", BK(64), INK); fr.text((140, 800), "(Chepauk)", HB(48), INK)
            if t > t0 + 1.6:
                fx.verdict_pill(fr, t, t0 + 1.6, "दोपहर 2:40 · 38,000 सीटें", (120, 920), size=56, bg=INK, fg=YEL, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "12 दिसंबर · Chennai", HB(56), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040)
        fr.text((260, 500 + dy), "Big Bash League", BK(56), INK)
        if dy < 5:
            fx.count_up(fr, t, t0 + .2, 15, (140, 590), size=170, col=BLUE, dur=.4, font=BK)
            if t > t0 + .5: fr.text((350, 625), "सीज़न: सिर्फ़ Australia", HB(52), INK)
            if t > t0 + 1.4:
                d.line((340, 830, 600, 830), fill=INK, width=10)
                d.polygon([(630, 830), (595, 805), (595, 855)], fill=INK)
                fr.text((140, 790), "16वाँ", HB(60), INK)
                burst(d, 760, 830, 120, YEL, eback((t - t0 - 1.4) / .3), n=12, rot=t * .4)
                fr.text((760, 830), "India", BK(52), RED, anchor="mm")
            if t > t0 + 2.0:
                fx.verdict_pill(fr, t, t0 + 2.0, "पहली बार बाहर!", (130, 900), size=64, bg=RED, fg=WHITE, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "India में TV दर्शक", HB(56), INK)
        if dy < 5 and t > t0 + .3:
            # bar compare: Ashes 100 vs BBL 150
            base_y = 990; u = 2.0
            for j, (lab, v, col) in enumerate((("Ashes", 100, GREY), ("BBL", 150, RED))):
                x = 180 + j * 230; k = eout((t - t0 - .3 - j * .3) / .5)
                if k > 0:
                    d.rectangle((x + 8, base_y - v * u * k + 10, x + 168, base_y + 10), fill=INK)
                    d.rectangle((x, base_y - v * u * k, x + 160, base_y), fill=col, outline=INK, width=6)
                fr.text((x + 80, base_y - 36), lab, BK(40), WHITE if j else INK, anchor="mm")
            if t > t0 + 1.2:
                fx.count_up(fr, t, t0 + 1.2, 50, (575, 720), size=110, col=RED, dur=.35, fmt="+{}%", font=BK)
                fr.text((600, 870), "ज़्यादा!", HB(64), INK)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 12 दिसंबर · 2:40 PM · Chennai"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "Chennai वाले दोस्त को भेजो", HB(54), RED)
        fr.text((120, 870 + dy), "जो हर मैच में स्टेडियम", HB(54), INK)
        fr.text((120, 940 + dy), "पहुँच जाता है!", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 950 + dy, 850 + wob, 950 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 950 + dy), (845 + wob, 924 + dy), (845 + wob, 976 + dy)], fill=RED)

R = Reel("Trending_20261207", "xray", LINES, tone="bright", seed=1207, tail=.35)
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
    st = [0.2, 0.5, 0.9, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.2 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
