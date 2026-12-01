"""Trending Today · Fan Buzz (Reel A) · Tue 1 Dec 2026 · "GTA 6 का एल्बम No. 1? पहली बार किसी GAME का!" — Breaking Board (Hindi-first).
"Grand Theft Auto VI: The Album" debuted at No. 1 on the Billboard 200 (announced 29-30 Nov 2026; Billboard, Rolling Stone, PC Gamer,
Game Informer 30 Nov, Wccftech 30 Nov citing Luminate, week ending 26 Nov 2026):
- first game soundtrack ever to top the Billboard 200 (previous best game-soundtrack peak: No. 26, BTS World, 2019)
- 165,000 equivalent units: 85,000 album sales (57,000 vinyl), 78,000 SEA = 80.79 million on-demand streams, 2,000 TEA
- vinyl week = best ever for a multi-artist soundtrack since Luminate tracking began (1991)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No logos, cover art, characters or music from the game: drawn chart ladder, vinyl disc, sound bars; names as plain text only.
Usage: python3 episodes/trending_20261201_gta6_album_no1.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.2"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FY = "/home/claude/gfonts/ofl/yatraone/YatraOne-Regular.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def YO(s): return ImageFont.truetype(FY, s)

LINES = [
    Line(V, "जी टी ए सिक्स का एल्बम, नंबर वन! किसी गेम का, पहली बार!",
         "GTA 6 का एल्बम No. 1! पहली बार किसी GAME का", lang="hi", tag="hook", sfx="hit", gap=.15),
    Line(V, "एक। पहले किसी गेम का बेस्ट था, छब्बीस। अब, नंबर वन।",
         "1. पहले GAME का best: 26 · अब No. 1", lang="hi", tag="p1", sfx="pop", gap=.15),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। एक हफ़्ते में, आठ करोड़ स्ट्रीम।", "2. 1 हफ़्ते में 8 करोड़+ स्ट्रीम", lang="hi", tag="p2", sfx="pop", gap=.15),
    Line(V, "तीन। सत्तावन हज़ार, विनाइल रिकॉर्ड बिके!",
         "3. 57,000 विनाइल रिकॉर्ड बिके!", lang="hi", tag="p3", sfx="hit", gap=.15),
    Line(V, "उस गेमर दोस्त को भेजो, जो सबसे पहले, रेडियो बदलता है।",
         "उस गेमर दोस्त को भेजो जो पहले रेडियो बदलता है", lang="hi", tag="cta", sfx="pop", gap=.15),
    Line(V, "गेम का एल्बम, नंबर वन?", "GAME का एल्बम… No. 1?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

NAVY, GRID, INK, WHITE = (10, 16, 34), (20, 30, 56), (10, 14, 26), (255, 255, 255)
RED, YEL, CYAN, PINK, GREEN, GREY = (230, 40, 55), (255, 206, 40), (60, 205, 240), (255, 95, 170), (60, 210, 120), (120, 130, 155)
POINTS = [("1", "पहली बार GAME का No. 1", YEL), ("2", "1 हफ़्ते में 8 करोड़+ स्ट्रीम", CYAN), ("3", "57,000 विनाइल बिके", PINK)]

def base():
    im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=GRID, width=2)
    for y in range(0, H, 60): d.line((0, y, W, y), fill=GRID, width=2)
    return im
BASE = base()

def header(fr, d, t, idx):
    d.rectangle((80, 284, 600, 346), fill=RED)
    if int(t / .5) % 2 == 0: d.ellipse((98, 302, 124, 328), fill=WHITE)
    fr.text((140, 287), "BREAKING · TRENDING", F("black", 40), WHITE)
    if idx:
        d.rounded_rectangle((760, 284, 1000, 346), 18, fill=WHITE)
        fr.text((880, 315), f"{idx}/3", F("black", 46), INK, anchor="mm")

def flap(fr, d, t, t0, text, x, y, cw=96, ch=150, size=118, col=INK, stagger=.05):
    """split-flap tiles: each char rolls through random digits then settles"""
    r = random.Random(int(t * 30) + x)
    for i, c in enumerate(text):
        a = t - t0 - i * stagger
        if a < 0: continue
        ch_ = c if (a > .3 or not c.isdigit()) else str(r.randint(0, 9))
        bx = x + i * (cw + 10)
        d.rounded_rectangle((bx, y, bx + cw, y + ch), 12, fill=(235, 238, 245))
        d.line((bx, y + ch / 2, bx + cw, y + ch / 2), fill=(170, 176, 190), width=3)
        fr.text((bx + cw / 2, y + ch / 2), ch_, F("black", size), col, anchor="mm")

def ladder(fr, d, t, t0, x=110, y0=420, n=8, hi_k=0.0):
    """chart ladder: rank rows; a gold bar climbs from 26 to 1"""
    for i in range(n):
        y = y0 + i * 52
        d.rounded_rectangle((x, y, x + 380, y + 44), 10, fill=(30, 42, 72))
        fr.text((x + 40, y + 22), str([1, 2, 3, 4, 5, 10, 20, 26][i]), F("black", 34), GREY, anchor="mm")
    # climbing marker
    pos = (n - 1) * (1 - eout(hi_k))
    y = y0 + pos * 52
    d.rounded_rectangle((x - 6, y - 6, x + 386, y + 50), 12, fill=YEL, outline=WHITE, width=3)
    fr.text((x + 200, y + 22), "GAME" if hi_k < .98 else "GAME · No. 1", F("black", 34), INK, anchor="mm")

def vinyl(d, cx, cy, r, ang, col=PINK):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(18, 18, 22), outline=(60, 60, 70), width=4)
    for k in (.85, .72, .6):
        d.arc((cx - r * k, cy - r * k, cx + r * k, cy + r * k), 0, 360, fill=(45, 45, 55), width=3)
    d.ellipse((cx - r * .32, cy - r * .32, cx + r * .32, cy + r * .32), fill=col)
    d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=NAVY)
    a = ang; d.line((cx + r * .4 * math.cos(a), cy + r * .4 * math.sin(a), cx + r * .9 * math.cos(a), cy + r * .9 * math.sin(a)), fill=(110, 110, 125), width=4)

def bars(d, t, x, y, w=380, h=170, n=12, col=CYAN):
    bw = w / n
    for i in range(n):
        v = .25 + .75 * abs(math.sin(t * 7 + i * 1.3) * math.sin(t * 3.1 + i * .7))
        d.rounded_rectangle((x + i * bw + 4, y + h * (1 - v), x + (i + 1) * bw - 4, y + h), 6, fill=col)

def compact(fr, d, upto, y0=380, active=None):
    """persistent numbered list (top), one row per point already made"""
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 74
        d.rounded_rectangle((90, y, 900, y + 64), 16, fill=(24, 34, 62), outline=col, width=3)
        d.ellipse((102, y + 6, 154, y + 58), fill=col); fr.text((128, y + 32), n, F("black", 36), INK, anchor="mm")
        fr.text((172, y + 2), txt, HB(48), WHITE)

def bigcard(fr, d, t, t0, i, y0=620, y1=1030):
    """active point: big numbered card that springs in"""
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35))
    dy = (1 - k) * 160
    d.rounded_rectangle((90 + 8, y0 + dy + 10, 900 + 8, y1 + dy + 10), 34, fill=(4, 8, 18))
    d.rounded_rectangle((90, y0 + dy, 900, y1 + dy), 34, fill=(22, 32, 60), outline=col, width=6)
    d.ellipse((115, y0 + dy + 25, 235, y0 + dy + 145), fill=col)
    fr.text((175, y0 + dy + 85), n, F("black", 90), INK, anchor="mm")
    return dy

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    idx = {"p1": 1, "nudge": 1, "p2": 2, "p3": 3, "cta": 3, "loop": 0}.get(tag, 0)
    header(fr, d, t, idx)
    if tag in ("hook", "loop"):
        h0 = 0.0 if tag == "hook" else t0
        fx.words_in(fr, t, h0, ["GTA 6", "का", "एल्बम"], (100, 380), size=84, col=WHITE, gap=.07, font=HB)
        # rank counts down 200 -> 1 on split-flap tiles
        a = t - h0 - .05
        if a >= 0:
            rank = 1 if a > .55 else max(1, int(200 - eout(a / .55) * 199))
            fr.text((110, 520), "No.", F("black", 110), YEL)
            punch = 1 + .2 * max(0, 1 - (a - .55) / .2) if a > .55 else 1
            fr.text((330, 470 - (punch - 1) * 60), str(rank), F("black", int(250 * punch)), YEL if rank == 1 else WHITE)
        fx.verdict_pill(fr, t, h0 + .6, "पहली बार किसी GAME का!", (100, 790), size=60, bg=RED, fg=WHITE, font=HB)
        if t > h0 + 1.0:
            vinyl(d, 790, 610, 120, t * 4)
        if t > h0 + 1.2:
            d.rounded_rectangle((100, 920, 100 + 600 * eout((t - h0 - 1.2) / .3), 1010), 20, fill=WHITE)
            if t > h0 + 1.4: fr.text((125, 925), "Billboard 200 · USA", F("black", 54), INK)
    elif tag == "p1":
        dy = bigcard(fr, d, t, t0, 0)
        fr.text((260, 640 + dy), "पहली बार GAME का", HB(62), WHITE)
        fr.text((260, 715 + dy), "एल्बम No. 1", HB(62), YEL)
        if dy < 5:
            k = (t - t0 - .9) / 1.6
            # mini ladder 26 -> 1 inside the card
            for j, rk in enumerate((26, 10, 1)):
                y = 820 + j * 58 if j < 2 else 820 + 2 * 58
            fr.text((130, 830), "पहले best:", HB(54), GREY)
            fr.text((420, 820), "26", F("black", 80), GREY)
            if t > t0 + 1.0: fx.strike(d, t, t0 + 1.0, (410, 870), (540, 870))
            if t > t0 + 1.5:
                d.line((570, 865, 650, 865), fill=WHITE, width=8); d.polygon([(675, 865), (648, 846), (648, 884)], fill=WHITE)
                fr.text((690, 815), "1", F("black", 96), YEL)
    elif tag == "nudge":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0 - 1, 1) if False else 0
        d.rounded_rectangle((90, 620, 900, 1030), 34, fill=(22, 32, 60), outline=GREY, width=4)
        for j in range(3):
            y = 660 + j * 120; ok = j == 0
            d.ellipse((120, y, 200, y + 80), fill=POINTS[j][2] if ok else (50, 60, 90))
            fr.text((160, y + 40), str(j + 1), F("black", 52), INK if ok else GREY, anchor="mm")
            if ok: fr.text((230, y + 8), "पहली बार No. 1", HB(54), WHITE)
            else: d.rounded_rectangle((230, y + 22, 230 + 480 + int(40 * math.sin(t * 6 + j)), y + 58), 18, fill=(50, 60, 90))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1)
        fr.text((260, 650 + dy), "सिर्फ़ 1 हफ़्ते में", HB(58), WHITE)
        if dy < 5:
            fx.count_up(fr, t, t0 + .4, 8, (130, 740), size=150, col=CYAN, dur=.6, fmt="{} करोड़+", font=HB)
            bars(d, t, 470, 900, w=400, h=100, col=CYAN)
            fr.text((130, 930), "स्ट्रीम", HB(60), WHITE)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2)
        fr.text((260, 650 + dy), "विनाइल रिकॉर्ड बिके", HB(58), WHITE)
        if dy < 5:
            fx.count_up(fr, t, t0 + .3, 57000, (130, 750), size=130, col=PINK, dur=.7, fmt="{:,}", font=lambda s: F("black", s))
            vinyl(d, 740, 900, 105, t * 5)
            if t > t0 + 1.8:
                d.rounded_rectangle((130, 930, 560, 1010), 20, fill=PINK); fr.text((150, 936), "रिकॉर्ड प्लेट!", HB(56), INK)
    elif tag == "cta":
        compact(fr, d, 3, y0=480)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        d.rounded_rectangle((90, 380, 640, 464), 42, fill=bg, outline=YEL, width=4)
        icon(d, "save", 140, 422, 24, fg); fr.text((180, 386), "सेव कर लो: 3 रिकॉर्ड", HB(50), fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        d.rounded_rectangle((90, 720 + dy, 900, 1030 + dy), 34, fill=WHITE)
        icon(d, "send", 160, 800 + dy, 44, RED)
        fr.text((230, 750 + dy), "गेमर दोस्त को भेजो", HB(62), RED)
        fr.text((130, 850 + dy), "जो सबसे पहले", HB(54), INK)
        fr.text((130, 920 + dy), "रेडियो बदलता है", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((760 + wob, 800 + dy, 860 + wob, 800 + dy), fill=RED, width=12)
        d.polygon([(890 + wob, 800 + dy), (855 + wob, 774 + dy), (855 + wob, 826 + dy)], fill=RED)
        fr.box((90, 720 + dy, 900, 1030 + dy), "send card")

R = Reel("Trending_20261201", "xray", LINES, tone="bright", seed=1201, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 206, 40), bg=(6, 10, 22, 230), font="xb", who_fg=(255, 206, 40),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 206, 40), fg=(10, 14, 26), fontfile=FB)
    R.cta = None
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "nudge at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.7, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T("p3") + 2.2, R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
