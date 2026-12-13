"""Trending Today · Fan Buzz (Reel A) · Sun 13 Dec 2026 · "1 घंटे में 150 टूटते तारे? आज रात!" — Pop Comic (night page, Hindi-first).
Geminid meteor shower 2026 (Business Today 30 Nov 2026 "Up to 150 meteors an hour: when to watch the Geminids from Delhi,
Mumbai and Chennai"; Time Out India Dec 2026; EarthSky):
- Peak ~7:30 PM IST on 14 Dec (14:00 UT), but the radiant (near Castor, Gemini) is barely up then in India
- Best nights: 13-14 Dec and 14-15 Dec; best time around 2 AM local (radiant near overhead in Delhi by 2 AM)
- ZHR 150 = theoretical maximum (perfect dark sky, radiant overhead); a dark site near peak: at least ~50 an hour
- Naked eye, no telescope; away from city light, lie back, 20-30 min for eyes to adjust, no phone; dress warm
- Moon: thin waxing crescent (~18% on 13 Dec), sets in the evening
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
All drawings original: night sky, stars, meteors, a faceless stick-figure on a rooftop, generic phone, clock.
Usage: python3 episodes/trending_20261213_geminids_150.py OUT_DIR
"""
import os, sys, math, random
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
    Line(V, "एक घंटे में, डेढ़ सौ टूटते तारे? आज रात, भारत के आसमान में!",
         "1 घंटे में 150 टूटते तारे? आज रात!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। आज और कल रात, जेमिनिड्स। सबसे बढ़िया, रात दो बजे के आस पास।",
         "1. Geminids: आज + कल रात · बेस्ट: रात 2 बजे", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। दूरबीन नहीं चाहिए। शहर की रोशनी से दूर, लेट जाओ, फ़ोन बंद, बीस मिनट।",
         "2. दूरबीन नहीं · अंधेरा, लेटो, फ़ोन बंद, 20 मिनट", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। डेढ़ सौ, सिर्फ़ परफ़ेक्ट आसमान में। अंधेरी जगह पर, पचास भी, कमाल है!",
         "3. 150 = परफ़ेक्ट आसमान · अंधेरे में 50 भी कमाल!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो रात भर जागता है!",
         "उस दोस्त को भेजो जो रात भर जागता है!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "तो, आज रात, कितने गिने?", "तो… आज रात कितने गिने?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# deep-night halftone comic page (new vs lime 11 Dec / sky-blue 9 Dec / orange 7 Dec / mint 4 Dec / lilac 2 Dec)
PAGE, DOT = (22, 30, 74), (34, 44, 100)
YEL, RED, CYAN, INK, WHITE = (255, 222, 30), (225, 40, 50), (40, 190, 230), (14, 14, 22), (255, 255, 255)
PINK, GREEN, GREY, PURPLE = (255, 120, 160), (40, 170, 90), (175, 175, 182), (150, 90, 220)
POINTS = [("1", "आज + कल रात · बेस्ट 2 बजे", YEL), ("2", "दूरबीन नहीं · अंधेरा · 20 मिनट", PINK), ("3", "अंधेरे में 50/घंटा भी कमाल", CYAN)]

rnd = random.Random(1213)
STARS = [(rnd.randint(0, W), rnd.randint(0, H), rnd.choice((2, 3, 3, 4)), rnd.random() * 6) for _ in range(170)]
METEORS = [(rnd.randint(150, 1050), rnd.randint(250, 900), rnd.random() * 3) for _ in range(9)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 2 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    # rooftop silhouettes at the very bottom (background only, outside the safe zone)
    xs = 0
    rr = random.Random(7)
    while xs < W:
        w = rr.randint(110, 200); h = rr.randint(120, 260)
        d.rectangle((xs, 1920 - h, xs + w, 1920), fill=(10, 12, 30))
        for wy in range(1920 - h + 30, 1900, 50):
            for wx in range(xs + 20, xs + w - 20, 40):
                if rr.random() < .25: d.rectangle((wx, wy, wx + 14, wy + 20), fill=(250, 210, 90))
        xs += w + 6
    return im
BASE = base()

def sky(d, t):
    for x, y, r, ph in STARS:
        b = .55 + .45 * math.sin(t * 3 + ph)
        c = tuple(int(150 + 105 * b) for _ in range(3))
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)

def meteor(d, x, y, k, L=260, col=WHITE, width=7):
    """streak travelling down-left; k = 0..1 progress"""
    if k <= 0 or k >= 1: return
    hx, hy = x - 380 * k, y + 220 * k
    for i in range(6):
        a = i / 6; w = max(1, int(width * (1 - a)))
        d.line((hx + L * a * .86, hy - L * a * .5, hx + L * (a + 1 / 6) * .86, hy - L * (a + 1 / 6) * .5),
               fill=tuple(int(c * (1 - a * .6) + PAGE[j] * a * .6) for j, c in enumerate(col)), width=w)
    d.ellipse((hx - width, hy - width, hx + width, hy + width), fill=YEL)

def meteor_rain(d, t, rate=1.0):
    for x, y, ph in METEORS:
        per = 1.6 / rate; k = ((t + ph) % per) / .55
        meteor(d, x, y, k)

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

def clock(fr, d, cx, cy, r, hh=2, mm=0):
    d.ellipse((cx - r + 6, cy - r + 8, cx + r + 6, cy + r + 8), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE, outline=INK, width=7)
    for i in range(12):
        a = i * math.pi / 6
        d.line((cx + (r - 18) * math.sin(a), cy - (r - 18) * math.cos(a), cx + (r - 6) * math.sin(a), cy - (r - 6) * math.cos(a)), fill=INK, width=5)
    ah = (hh % 12 + mm / 60) * math.pi / 6; am = mm * math.pi / 30
    d.line((cx, cy, cx + r * .5 * math.sin(ah), cy - r * .5 * math.cos(ah)), fill=INK, width=10)
    d.line((cx, cy, cx + r * .78 * math.sin(am), cy - r * .78 * math.cos(am)), fill=RED, width=6)
    d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=INK)

def lying(d, x, y, s=1.0):
    """faceless stick figure lying on a mat, looking up"""
    d.rounded_rectangle((x - 20, y + 20, x + 330 * s, y + 50), 14, fill=PINK, outline=INK, width=5)
    d.ellipse((x, y - 30 * s, x + 56 * s, y + 26 * s), fill=YEL, outline=INK, width=5)
    d.line((x + 56 * s, y, x + 220 * s, y + 6), fill=INK, width=12)
    d.line((x + 220 * s, y + 6, x + 300 * s, y - 20 * s, x + 320 * s, y + 14), fill=INK, width=12)
    d.line((x + 110 * s, y + 2, x + 150 * s, y - 50 * s), fill=INK, width=10)

def phone_off(d, x, y, s=1.0, t=0.0):
    w, h = 120 * s, 200 * s
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 20, fill=INK)
    d.rounded_rectangle((x, y, x + w, y + h), 20, fill=(40, 40, 52), outline=INK, width=5)
    d.rounded_rectangle((x + 10, y + 22, x + w - 10, y + h - 22), 10, fill=(10, 10, 16))
    d.line((x - 20, y - 20, x + w + 20, y + h + 20), fill=RED, width=14)

def header(fr, d, idx):
    d.rectangle((90, 288, 480, 346), fill=YEL); fr.text((108, 292), "TRENDING TODAY", F("xb", 38), INK)
    if idx:
        d.rounded_rectangle((760, 284, 1000, 346), 18, fill=WHITE, outline=INK, width=4)
        fr.text((880, 315), f"{idx}/3", BK(46), INK, anchor="mm")

def compact(fr, d, upto, y0=380):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 78
        d.rectangle((90 + 6, y + 7, 900 + 6, y + 68 + 7), fill=INK)
        d.rectangle((90, y, 900, y + 68), fill=WHITE, outline=INK, width=5)
        d.ellipse((102, y + 6, 158, y + 62), fill=col, outline=INK, width=4); fr.text((130, y + 34), n, BK(36), INK, anchor="mm")
        fr.text((176, y + 4), txt, HB(46), INK)

def bigcard(fr, d, t, t0, i, y0=640, y1=1040, col_bg=WHITE):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    panel(d, (90, y0 + dy, 900, y1 + dy), col_bg)
    burst(d, 165, y0 + dy + 80, 70, col, 1, n=10)
    fr.text((165, y0 + dy + 80), n, BK(80), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    meteor_rain(d, t, 1.6)
    burst(d, 330, 620, 230, YEL, eback((t - h0) / .3), rot=t * .3)
    fx.count_up(fr, t, h0 + .02, 150, (180, 520), size=170, col=RED, dur=.35, font=BK)
    if t > h0 + .25:
        k = eback(min(1, (t - h0 - .25) / .3))
        panel(d, (600, 420, 600 + 310 * min(1, k), 800), WHITE)
        if k > .8:
            fr.text((755, 470), "1 घंटे में", HB(56), INK, anchor="mm")
            fr.text((755, 590), "टूटते", HB(70), INK, anchor="mm")
            fr.text((755, 690), "तारे?", HB(76), RED, anchor="mm")
    if loop:
        fx.verdict_pill(fr, t, h0 + .2, "आज रात कितने गिने?", (100, 900), size=66, bg=YEL, fg=INK, font=HB)
    else:
        fx.verdict_pill(fr, t, h0 + .5, "आज रात, भारत में!", (100, 900), size=70, bg=RED, fg=WHITE, font=HB)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    sky(d, t)
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    idx = {"p1": 1, "nudge": 1, "p2": 2, "p3": 3, "cta": 3}.get(tag, 0)
    header(fr, d, idx)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "p1":
        dy = bigcard(fr, d, t, t0, 0, y0=380, y1=1040)
        fr.text((260, 400 + dy), "Geminids", BK(70), INK)
        if dy < 5:
            for j, (lab, sub) in enumerate((("13", "आज रात"), ("14", "कल रात"))):
                tg = t0 + .3 + j * .35
                if t < tg: continue
                k = eback(min(1, (t - tg) / .3)); x = 130 + j * 250
                d.rectangle((x + 6, 560 + 8, x + 210 + 6, 760 + 8), fill=INK)
                d.rectangle((x, 560 + (1 - k) * 40, x + 210, 760), fill=WHITE, outline=INK, width=6)
                d.rectangle((x, 560, x + 210, 615), fill=RED)
                fr.text((x + 105, 588), "दिसंबर", HB(34), WHITE, anchor="mm")
                fr.text((x + 105, 680), lab, BK(90), INK, anchor="mm")
                fr.text((x + 105, 800), sub, HB(46), INK, anchor="mm")
            if t > t0 + 1.4:
                clock(fr, d, 720, 680, 120, 2, 0)
            if t > t0 + 1.8:
                fx.verdict_pill(fr, t, t0 + 1.8, "बेस्ट: रात 2 बजे", (130, 880), size=60, bg=INK, fg=YEL, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "आज + कल रात", HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040, col_bg=(30, 40, 92))
        fr.text((260, 500 + dy), "दूरबीन नहीं!", HB(60), YEL)
        if dy < 5:
            for x, y, r, ph in STARS[:40]:
                xx, yy = 110 + (x % 770), 600 + (y % 200)
                d.ellipse((xx - 2, yy - 2, xx + 2, yy + 2), fill=WHITE)
            if t > t0 + .3: meteor(d, 820, 600, ((t - t0 - .3) % 1.3) / .6, L=200, width=6)
            if t > t0 + .4: lying(d, 160, 900, 1.0)
            if t > t0 + 1.2: phone_off(d, 640, 820 - 60, .8)
            if t > t0 + 1.9:
                fx.verdict_pill(fr, t, t0 + 1.9, "20 मिनट", (600, 600 + 0), size=60, bg=PINK, fg=INK, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "असली गिनती", HB(56), INK)
        if dy < 5:
            if t > t0 + .2:
                fr.text((140, 680), "150", BK(120), GREY)
                fr.text((140, 820), "परफ़ेक्ट आसमान", HB(42), INK)
                fx.strike(d, t, t0 + .7, (130, 750), (420, 750), col=RED, width=14)
            if t > t0 + 1.0:
                burst(d, 680, 770, 130, CYAN, eback((t - t0 - 1.0) / .3), n=12, rot=t * .3)
                fr.text((680, 745), "50+", BK(96), INK, anchor="mm")
                fr.text((680, 825), "एक घंटे में", HB(38), INK, anchor="mm")
            if t > t0 + 1.8:
                fx.verdict_pill(fr, t, t0 + 1.8, "फिर भी कमाल!", (140, 900), size=60, bg=RED, fg=WHITE, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 13+14 दिसंबर · रात 2 बजे"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(56), RED)
        fr.text((120, 870 + dy), "जो रात भर जागता है!", HB(56), INK)
        fr.text((120, 942 + dy), "आज कुछ काम का देखे", HB(46), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 960 + dy, 850 + wob, 960 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 960 + dy), (845 + wob, 934 + dy), (845 + wob, 986 + dy)], fill=RED)

R = Reel("Trending_20261213", "xray", LINES, tone="bright", seed=1213, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 222, 30), bg=(14, 14, 22, 230), font="xb", who_fg=(255, 222, 30),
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
