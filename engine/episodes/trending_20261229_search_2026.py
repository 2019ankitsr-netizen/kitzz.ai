"""Trending Today · Fan Buzz (Reel A) · Tue 29 Dec 2026 · posts 6:13 PM IST · "2026 में India ने सबसे ज़्यादा क्या ढूँढा? IPL नहीं!"
Pop Comic (Hindi-first). Year-end recap week: Google India Year in Search 2026.
Facts (verified, two sources each):
- Overall top trending searches India 2026: 1 Gold rate today, 2 Indian Premier League, 3 Women's Premier League,
  4 FIFA World Cup, 5 NPCI, 6 Silver rate today, 7 T20 World Cup, 8 "67", 9 Google Gemini, 10 Claude
  (Deccan Herald 9 Dec 2026; PPC Land; TechnoSports 11 Dec 2026)
- "67 meme" = no. 1 meme, "67 meaning" = no. 1 meaning query (PPC Land; Deccan Herald; TechnoSports)
- Gemini was no. 2 in the 2025 edition (PPC Land)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
Original drawings only: generic search bar + magnifier, rank ladder, coin stack, ball. No logos, no app UI, no faces.
Usage: python3 episodes/trending_20261229_search_2026.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.6"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "दो हज़ार छब्बीस में, इंडिया ने, सबसे ज़्यादा क्या ढूँढा? आई पी एल नहीं!",
         "2026 में India ने सबसे ज़्यादा क्या ढूँढा? IPL नहीं!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। नंबर वन, गोल्ड रेट टुडे! आई पी एल, दूसरे नंबर पर।",
         "1. नंबर 1: Gold rate today · IPL नंबर 2", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, पूरी लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। सिक्स सेवन! आठवें नंबर पर, जेमिनाई और क्लॉड से भी, ऊपर!",
         "2. \"67\" नंबर 8 पर, Gemini और Claude से ऊपर!", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। विमेंस प्रीमियर लीग, तीसरे नंबर पर, फ़ीफ़ा वर्ल्ड कप से, ऊपर!",
         "3. WPL नंबर 3, FIFA World Cup से ऊपर!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो हर बात पर, सिक्स सेवन बोलता है!",
         "भेजो उस दोस्त को जो हर बात पे 6-7 बोलता है!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "तो बताओ, इंडिया ने, सबसे ज़्यादा, क्या ढूँढा?", "तो… India ने सबसे ज़्यादा क्या ढूँढा?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# lilac halftone comic page, "?" hems (vs 27 Dec mint / 25 Dec saffron-cream / 23 Dec ice blue)
PAGE, DOT = (236, 226, 252), (214, 198, 244)
YEL, RED, CYAN, INK, WHITE = (255, 210, 30), (225, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, ORNG, PURP, GOLD = (255, 120, 160), (40, 150, 80), (175, 175, 182), (60, 110, 230), (255, 150, 40), (120, 70, 200), (245, 185, 40)
POINTS = [("1", "Gold rate today = नंबर 1", GOLD), ("2", "\"67\" > Gemini, Claude", PINK), ("3", "WPL > FIFA World Cup", CYAN)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    # purple hems with "?" marks outside the safe zone (background only)
    f = F("black", 70)
    for y0, y1 in ((0, 230), (1700, H)):
        d.rectangle((0, y0, W, y1), fill=PURP)
        for yy in range(y0 + 20, y1 - 40, 100):
            for xx in range(((yy // 100) % 2) * 60 + 20, W, 120):
                d.text((xx, yy), "?", font=f, fill=(150, 105, 225))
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

def searchbar(fr, d, x, y, w, txt, k=1.0):
    """generic rounded search box + magnifier, no logo"""
    if k <= 0: return
    w = w * k
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + 100), 50, fill=INK)
    d.rounded_rectangle((x, y, x + w, y + 90), 45, fill=WHITE, outline=INK, width=6)
    cx, cy = x + 52, y + 42
    d.ellipse((cx - 20, cy - 20, cx + 20, cy + 20), outline=INK, width=7)
    d.line((cx + 14, cy + 14, cx + 32, cy + 32), fill=INK, width=9)
    if k > .95 and txt: fr.text((x + 96, y + 10), txt, HB(50), INK)

def coins(d, cx, by, n=5, k=1.0):
    for i in range(int(n * k)):
        y = by - i * 26
        d.ellipse((cx - 70 + 6, y - 22 + 8, cx + 70 + 6, y + 22 + 8), fill=INK)
        d.ellipse((cx - 70, y - 22, cx + 70, y + 22), fill=GOLD, outline=INK, width=5)

def rankrow(fr, d, x, y, rank, label, col, hi=False, k=1.0, w=560):
    if k <= 0: return
    dx = (1 - eback(min(1, k))) * 300
    d.rectangle((x + dx + 8, y + 10, x + dx + w + 8, y + 90), fill=INK)
    d.rectangle((x + dx, y, x + dx + w, y + 80), fill=col if hi else WHITE, outline=INK, width=5)
    d.rectangle((x + dx, y, x + dx + 90, y + 80), fill=INK)
    fr.text((x + dx + 45, y + 40), str(rank), BK(48), YEL, anchor="mm")
    fr.text((x + dx + 110, y + 8), label, HB(50), INK)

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
    panel(d, (90, 380, 900, 1040), (255, 252, 240))
    burst(d, 330, 560, 200, YEL, eback((t - h0) / .3), rot=t * .3)
    fx.slam_word(fr, t, h0 + .02, "2026", (170, 470), size=150, col=RED, frm=260, font=BK)
    if t > h0 + .2: fr.text((170, 640), "India ने क्या ढूँढा?", HB(64), INK, stroke=6, stroke_fill=WHITE)
    searchbar(fr, d, 130, 760, 560, "IPL?", eout(min(1, max(0, (t - h0 - .25) / .3))))
    if t > h0 + .6:
        fx.strike(d, t, h0 + .6, (220, 805), (370, 805), width=14)
    fx.verdict_pill(fr, t, h0 + .7, "IPL नहीं!", (500, 900), size=72, bg=(INK if loop else RED), fg=(YEL if loop else WHITE), font=HB)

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
        fr.text((260, 400 + dy), "2026 का नंबर 1", HB(56), INK)
        if dy < 5:
            searchbar(fr, d, 130, 500, 740, "Gold rate today", eout(min(1, (t - t0 - .1) / .3)))
            coins(d, 230, 900, 6, min(1, max(0, (t - t0 - .3) / .5)))
            rankrow(fr, d, 340, 640, 1, "Gold rate", GOLD, hi=True, k=(t - t0 - .4) / .35, w=520)
            rankrow(fr, d, 340, 760, 2, "IPL", WHITE, k=(t - t0 - dur * .55) / .35, w=520)
            if t > t0 + dur * .7:
                fx.verdict_pill(fr, t, t0 + dur * .7, "सोना > क्रिकेट!", (340, 880), size=56, bg=RED, fg=WHITE, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "Gold rate today", HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040)
        fr.text((260, 500 + dy), "Meme vs AI", HB(58), INK)
        if dy < 5:
            burst(d, 250, 760, 130, PINK, eback(min(1, (t - t0 - .1) / .3)), rot=t * .4)
            fx.count_up(fr, t, t0 + .15, 67, (170, 690), size=140, col=INK, dur=.3, font=BK)
            rows = [(8, "\"67\"", PINK, True), (9, "Gemini", WHITE, False), (10, "Claude", WHITE, False)]
            for j, (rk, lb, col, hi) in enumerate(rows):
                rankrow(fr, d, 420, 620 + j * 104, rk, lb, col, hi=hi, k=(t - t0 - .4 - j * dur * .12) / .35, w=440)
            if t > t0 + dur * .72:
                fx.verdict_pill(fr, t, t0 + dur * .72, "Meme > AI!", (420, 935), size=50, bg=RED, fg=WHITE, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "Sports में उलटफेर", HB(56), INK)
        if dy < 5:
            # generic cricket ball and football
            k = eback(min(1, (t - t0 - .1) / .3))
            if k > 0:
                r = 62 * k
                d.ellipse((190 - r + 8, 760 - r + 10, 190 + r + 8, 760 + r + 10), fill=INK)
                d.ellipse((190 - r, 760 - r, 190 + r, 760 + r), fill=RED, outline=INK, width=6)
                d.arc((190 - r * .55, 760 - r, 190 + r * .55, 760 + r), 300, 60, fill=WHITE, width=5)
                d.ellipse((190 - r + 8, 900 - r + 10, 190 + r + 8, 900 + r + 10), fill=INK)
                d.ellipse((190 - r, 900 - r, 190 + r, 900 + r), fill=WHITE, outline=INK, width=6)
                d.regular_polygon((190, 900, r * .38), 5, fill=INK)
            rankrow(fr, d, 300, 700, 3, "WPL", CYAN, hi=True, k=(t - t0 - .35) / .35, w=560)
            rankrow(fr, d, 300, 820, 4, "FIFA World Cup", WHITE, k=(t - t0 - dur * .4) / .35, w=560)
            if t > t0 + dur * .7:
                fx.verdict_pill(fr, t, t0 + dur * .7, "महिला क्रिकेट आगे!", (300, 935), size=50, bg=RED, fg=WHITE, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 2026 टॉप सर्च · 1 Gold · 8 \"67\""; f = HB(42); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 395), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(54), RED)
        fr.text((120, 870 + dy), "जो हर बात पे", HB(52), INK)
        fr.text((120, 940 + dy), "\"6-7\" बोलता है!", HB(52), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 800 + dy, 850 + wob, 800 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 800 + dy), (845 + wob, 774 + dy), (845 + wob, 826 + dy)], fill=RED)

R = Reel("Trending_20261229", "xray", LINES, tone="bright", seed=1229, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 30), bg=(70, 36, 130, 230), font="xb", who_fg=(255, 210, 30),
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
