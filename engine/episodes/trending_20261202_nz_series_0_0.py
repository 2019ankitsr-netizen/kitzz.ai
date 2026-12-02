"""Trending Today · Fan Buzz (Reel A) · Wed 2 Dec 2026 · "720 रन… 418 का पीछा… फिर भी 0-0?" — Pop Comic (Hindi-first).
NZ v India 2-Test series ended 0-0 on Tue 1 Dec 2026 (Sky Sports, Express Tribune/AFP, AIR News 1 Dec; Google Trends India
1 Dec: "New Zealand national cricket team" 500+):
- 1st Test, Wellington (19-23 Nov): India 720/9 d, still a draw (our 24 Nov research: highest Test total in NZ)
- 2nd Test, Christchurch: India set a record 418 to win (highest successful Test chase = 418/7, WI v Aus 2003), reached 150/1
  (Rahul 62*, Padikkal 59*, 107-run stand) when rain ended play; only ~13 overs (13.4) possible on day 5.
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No player faces, no BCCI/NZC/ICC/broadcaster logos: drawn bat, ball, stumps, rain cloud, scoreboard; names as text only.
Usage: python3 episodes/trending_20261202_nz_series_0_0.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.3"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "भारत ने सात सौ बीस रन बनाए, फिर भी, ज़ीरो ज़ीरो?",
         "720 रन बनाए… फिर भी सीरीज़ 0-0?", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। सात सौ बीस रन, फिर भी, ड्रॉ।", "1. वेलिंगटन: 720 रन, फिर भी ड्रॉ", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। टारगेट, चार सौ अठारह। जीतते, तो वर्ल्ड रिकॉर्ड की बराबरी!",
         "2. टारगेट 418 = World Record बराबरी!", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। एक सौ पचास पर एक, फिर बारिश! सिर्फ़ तेरह ओवर।",
         "3. 150/1… फिर बारिश! सिर्फ़ 13 ओवर", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो कहता है, बारिश ना होती, तो जीत जाते।",
         "क्रिकेट दोस्त को भेजो: 'बारिश ना होती तो…'", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "सात सौ बीस रन, फिर भी, ज़ीरो ज़ीरो?", "720 रन… फिर भी 0-0?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# lilac halftone comic page (new vs 24 Nov yellow / 26 Nov sky-blue / 28 Nov mint / 30 Nov orange)
PAGE, DOT = (196, 170, 255), (172, 142, 240)
YEL, RED, CYAN, INK, WHITE = (255, 214, 0), (230, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE = (255, 120, 160), (40, 170, 90), (175, 175, 182), (60, 110, 230)
POINTS = [("1", "720 रन, फिर भी ड्रॉ", YEL), ("2", "418 = World Record", CYAN), ("3", "150/1… फिर बारिश", PINK)]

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

def ball(d, x, y, r=14, col=RED):
    d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline=INK, width=4)
    d.arc((x - r * .6, y - r, x + r * .6, y + r), 250, 290, fill=WHITE, width=2)

def stumps(d, x, y, h=170):
    for i in range(3):
        d.rectangle((x + i * 34, y, x + i * 34 + 18, y + h), fill=(235, 205, 150), outline=INK, width=4)
    d.rectangle((x - 4, y - 10, x + 90, y + 2), fill=(235, 205, 150), outline=INK, width=3)

def cloud(d, cx, cy, s=1.0, t=0.0, rain=True):
    for dx, dy, r in ((-90, 10, 70), (-20, -30, 90), (70, 0, 75), (0, 30, 80)):
        d.ellipse((cx + (dx - r) * s + 8, cy + (dy - r) * s + 10, cx + (dx + r) * s + 8, cy + (dy + r) * s + 10), fill=INK)
    for dx, dy, r in ((-90, 10, 70), (-20, -30, 90), (70, 0, 75), (0, 30, 80)):
        d.ellipse((cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s), fill=(120, 130, 150), outline=INK, width=6)
    if rain:
        for i in range(9):
            x = cx - 150 * s + i * 38 * s; ph = (t * 900 + i * 53) % 140
            y = cy + 90 * s + ph
            d.line((x, y, x - 10, y + 34), fill=BLUE, width=7)

def header(fr, d, idx):
    d.rectangle((90, 288, 480, 346), fill=INK); fr.text((108, 292), "TRENDING TODAY", F("xb", 38), YEL)
    if idx:
        d.rounded_rectangle((760, 284, 1000, 346), 18, fill=WHITE, outline=INK, width=4)
        fr.text((880, 315), f"{idx}/3", BK(46), INK, anchor="mm")

def compact(fr, d, upto, y0=380):
    """persistent numbered list: one row per point already made (stays while the next builds)"""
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

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    idx = {"p1": 1, "nudge": 1, "p2": 2, "p3": 3, "cta": 3}.get(tag, 0)
    header(fr, d, idx)
    if tag in ("hook", "loop"):
        h0 = 0.0 if tag == "hook" else t0
        burst(d, 300, 560, 220, YEL, eback((t - h0) / .3), rot=t * .3)
        fx.count_up(fr, t, h0 + .02, 720, (150, 470), size=160, col=RED, dur=.35, font=BK)
        if t > h0 + .25: fr.text((230, 640), "रन", HB(80), INK)
        if t > h0 + .4:
            k = eback((t - h0 - .4) / .3)
            panel(d, (590, 400, 590 + 310 * min(1, k), 720), WHITE)
            if k > .8:
                fr.text((745, 470), "सीरीज़", HB(56), INK, anchor="mm")
                fr.text((745, 610), "0-0", BK(150), RED, anchor="mm")
        fx.verdict_pill(fr, t, h0 + .65, "फिर भी 0-0?", (100, 830), size=86, bg=RED, fg=WHITE, font=HB)
        if t > h0 + 1.1:
            stumps(d, 760, 830, 150); cloud(d, 700, 760, .55, t, rain=False)
    elif tag == "p1":
        dy = bigcard(fr, d, t, t0, 0, y0=380, y1=1040)
        fr.text((260, 400 + dy), "वेलिंगटन टेस्ट", HB(64), INK)
        if dy < 5:
            fx.count_up(fr, t, t0 + .3, 720, (130, 520), size=210, col=RED, dur=.5, fmt="{}/9", font=BK)
            if t > t0 + 1.0: fr.text((140, 770), "पारी घोषित (d)", HB(52), INK)
            if t > t0 + 1.4:
                fx.verdict_pill(fr, t, t0 + 1.4, "फिर भी ड्रॉ!", (130, 880), size=72, bg=INK, fg=YEL, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "720 रन, फिर भी ड्रॉ", HB(56), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040)
        fr.text((260, 500 + dy), "क्राइस्टचर्च: टारगेट", HB(58), INK)
        if dy < 5:
            fx.count_up(fr, t, t0 + .3, 418, (140, 600), size=200, col=BLUE, dur=.5, font=BK)
            if t > t0 + 1.2:
                panel(d, (560, 620, 880, 790), YEL)
                fr.text((720, 668), "World", BK(52), INK, anchor="mm"); fr.text((720, 740), "Record", BK(52), INK, anchor="mm")
            if t > t0 + 1.8:
                fx.verdict_pill(fr, t, t0 + 1.8, "जीतते = बराबरी!", (130, 890), size=66, bg=RED, fg=WHITE, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "स्कोर:", HB(58), INK)
        if dy < 5:
            fr.text((440, 560), "150/1", BK(110), GREEN)
            if t > t0 + 1.0:
                cloud(d, 330, 790, .8, t, rain=True)
            if t > t0 + 1.6:
                panel(d, (560, 720, 880, 1000), YEL)
                fr.text((720, 790), "आख़िरी दिन", HB(46), INK, anchor="mm")
                fx.count_up(fr, t, t0 + 1.6, 13, (650, 820), size=110, col=RED, dur=.3, font=BK)
                fr.text((720, 965), "ओवर", HB(46), INK, anchor="mm")
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव कर लो: 720 · 418 · 13 ओवर"; f = HB(50); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 390), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "क्रिकेट दोस्त को भेजो", HB(60), RED)
        fr.text((120, 870 + dy), "जो कहता है: 'बारिश", HB(54), INK)
        fr.text((120, 940 + dy), "ना होती तो जीत जाते'", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 830 + dy, 850 + wob, 830 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 830 + dy), (845 + wob, 804 + dy), (845 + wob, 856 + dy)], fill=RED)

R = Reel("Trending_20261202", "swiss", LINES, tone="bright", seed=1212, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 214, 0), bg=(18, 18, 24, 230), font="xb", who_fg=(255, 214, 0),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 214, 0), fg=(18, 18, 24), fontfile=FB)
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
