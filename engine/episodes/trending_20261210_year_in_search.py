"""Trending Today · Fan Buzz (Reel A) · Thu 10 Dec 2026 · "India का No. 1 Google ट्रेंड? IPL नहीं!" — Breaking Board (Hindi-first).
Google India Year in Search 2026 (released 9 Dec 2026; Beebom 9 Dec 2026, Storyboard18, Republic World, Deccan Herald):
- Overall trending top 10: 1 "Gold rate today", 2 IPL, 3 WPL, 4 FIFA World Cup, 5 NPCI, 6 "Silver rate today",
  7 T20 World Cup, 8 "67", 9 Google Gemini, 10 Claude
- "67 meme" is No. 1 in the memes list; Gemini fell from No. 2 (2025) to No. 9
- The list ranks TRENDING searches (biggest rise in interest), not most-searched -> script says "ट्रेंड".
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No Google logo/colours-as-brand, no app UI, no faces: a generic drawn search bar, rank tiles, coin, doodle bot; names as text.
Usage: python3 episodes/trending_20261210_year_in_search.py OUT_DIR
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
    Line(V, "इंडिया का नंबर वन गूगल ट्रेंड? आई पी एल नहीं!", "India का No. 1 Google ट्रेंड? IPL नहीं!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। नंबर वन पर, गोल्ड रेट टुडे! सिल्वर रेट भी, टॉप टेन में।",
         "1. No. 1: 'Gold rate today' · Silver भी Top 10 में!", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। आठवें नंबर पर, सिर्फ़ एक नंबर। सिक्स सेवन! एक मीम!", "2. No. 8 पर सिर्फ़ '67' · एक मीम!", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। ए आई भी टॉप टेन में। नौवें पर जेमिनी, दसवें पर क्लॉड!",
         "3. AI भी Top 10 में: No. 9 Gemini, No. 10 Claude!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो हर बात पर, सिक्स सेवन बोलता है!",
         "उस दोस्त को भेजो जो हर बात पर '67' बोलता है!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "तो, इंडिया का नंबर वन ट्रेंड?", "तो India का No. 1 ट्रेंड…?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

NAVY, GRID, INK, WHITE = (14, 12, 40), (30, 26, 70), (10, 10, 26), (255, 255, 255)
RED, YEL, CYAN, PINK, GREEN, GREY, ORNG = (232, 44, 52), (255, 206, 40), (70, 205, 240), (255, 110, 170), (60, 210, 120), (110, 110, 150), (255, 150, 40)
GOLD, SILV = (240, 186, 50), (200, 204, 220)
CARD = (30, 28, 72)
POINTS = [("1", "No. 1: Gold rate today", YEL), ("2", "No. 8: '67' (मीम!)", PINK), ("3", "No. 9-10: Gemini, Claude", CYAN)]

def base():
    im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=GRID, width=2)
    for y in range(0, H, 60): d.line((0, y, W, y), fill=GRID, width=2)
    for i, x in enumerate(range(40, W, 70)):  # rising "trend" bars, background only (outside safe zone)
        h = 40 + i * 14
        d.rectangle((x, 1720 - h, x + 40, 1720), fill=(36, 30, 86))
    return im
BASE = base()

def header(fr, d, t, idx):
    d.rectangle((80, 284, 600, 346), fill=RED)
    if int(t / .5) % 2 == 0: d.ellipse((98, 302, 124, 328), fill=WHITE)
    fr.text((140, 287), "TRENDING · सर्च 2026", HB(44), WHITE)
    if idx:
        d.rounded_rectangle((770, 284, 1000, 346), 18, fill=WHITE)
        fr.text((885, 315), f"{idx}/3", BK(46), INK, anchor="mm")

def search_bar(fr, d, t, t0, x, y, w, txt, speed=.05):
    """generic drawn search bar (no brand) that types txt"""
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + 100), 50, fill=(4, 4, 16))
    d.rounded_rectangle((x, y, x + w, y + 92), 46, fill=WHITE, outline=CYAN, width=5)
    d.ellipse((x + 30, y + 24, x + 70, y + 64), outline=INK, width=7); d.line((x + 64, y + 58, x + 84, y + 78), fill=INK, width=8)
    n = max(0, int((t - t0) / speed)); s = txt[:n]
    fr.text((x + 110, y + 14), s, HB(52), INK)
    if int(t / .3) % 2 == 0 and n < len(txt) + 8:
        cx = x + 112 + d.textlength(s, font=HB(52)); d.rectangle((cx, y + 22, cx + 5, y + 72), fill=INK)

def coin(d, cx, cy, r, col, t=0.0):
    sq = abs(math.cos(t * 3))
    rx = max(8, r * sq)
    d.ellipse((cx - rx + 6, cy - r + 8, cx + rx + 6, cy + r + 8), fill=(4, 4, 16))
    d.ellipse((cx - rx, cy - r, cx + rx, cy + r), fill=col, outline=INK, width=5)
    if sq > .5: d.text((cx, cy + 4), "₹", font=BK(int(r * 1.1)), fill=INK, anchor="mm")

def bot(d, cx, cy, s, col, t=0.0):
    bob = math.sin(t * 7) * 6 * s
    d.line((cx, cy - 110 * s + bob, cx, cy - 70 * s + bob), fill=WHITE, width=int(6 * s))
    d.ellipse((cx - 14 * s, cy - 128 * s + bob, cx + 14 * s, cy - 100 * s + bob), fill=YEL)
    d.rounded_rectangle((cx - 80 * s, cy - 70 * s + bob, cx + 80 * s, cy + 50 * s + bob), 30 * s, fill=col, outline=WHITE, width=int(5 * s))
    blink = int(t * 2) % 5 == 0
    for sx in (-1, 1):
        ex = cx + sx * 34 * s
        if blink: d.line((ex - 14 * s, cy - 12 * s + bob, ex + 14 * s, cy - 12 * s + bob), fill=INK, width=int(6 * s))
        else: d.ellipse((ex - 14 * s, cy - 26 * s + bob, ex + 14 * s, cy + 2 * s + bob), fill=INK)
    d.arc((cx - 30 * s, cy - 6 * s + bob, cx + 30 * s, cy + 30 * s + bob), 20, 160, fill=INK, width=int(5 * s))

def rank_tile(fr, d, x, y, txt, col, w=150, h=150):
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 18, fill=(4, 4, 16))
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=(236, 236, 246))
    d.rectangle((x, y, x + w, y + 30), fill=col)
    fr.text((x + w / 2, y + h / 2 + 15), txt, BK(int(h * .42)), INK, anchor="mm")

def compact(fr, d, upto, y0=376):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 70
        d.rounded_rectangle((90, y, 900, y + 62), 16, fill=CARD, outline=col, width=3)
        d.ellipse((102, y + 6, 152, y + 56), fill=col); fr.text((127, y + 31), n, BK(34), INK, anchor="mm")
        fr.text((172, y + 2), txt, HB(46), WHITE)

def bigcard(fr, d, t, t0, i, y0, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35))
    dy = (1 - k) * 160
    d.rounded_rectangle((98, y0 + dy + 10, 908, y1 + dy + 10), 34, fill=(4, 4, 16))
    d.rounded_rectangle((90, y0 + dy, 900, y1 + dy), 34, fill=CARD, outline=col, width=6)
    d.ellipse((115, y0 + dy + 22, 225, y0 + dy + 132), fill=col)
    fr.text((170, y0 + dy + 77), n, BK(84), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    fx.words_in(fr, t, h0, ["India", "का"], (100, 380), size=90, col=WHITE, gap=.06, font=HB)
    fx.slam_word(fr, t, h0 + .05, "No. 1", (100, 470), size=210, col=YEL, font=BK)
    if t > h0 + .3: fr.text((640, 520), "Google", HB(80), WHITE); fr.text((640, 610), "ट्रेंड?", HB(80), WHITE)
    fx.verdict_pill(fr, t, h0 + .55, "IPL नहीं!", (100, 730), size=110, bg=RED, fg=WHITE, font=HB)
    if t > h0 + .4:
        k = eback(min(1, (t - h0 - .4) / .35))
        coin(d, 760, 960, 90 * max(.1, k), GOLD, t)
    if loop:
        fx.verdict_pill(fr, t, h0 + .4, "Gold · 67 · AI", (100, 900), size=64, bg=YEL, fg=INK, font=HB)
    elif t > h0 + 1.0:
        fr.text((110, 900), "Year in Search 2026", BK(48), CYAN)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    idx = {"p1": 1, "nudge": 1, "p2": 2, "p3": 3, "cta": 3}.get(tag, 0)
    header(fr, d, t, idx)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "p1":
        dy = bigcard(fr, d, t, t0, 0, y0=380, y1=1040)
        fr.text((250, 405 + dy), "साल का No. 1 ट्रेंड", HB(56), WHITE)
        if dy < 5:
            a = t - t0 - .15
            n = max(1, 10 - int(a / .06)) if a > 0 else 10
            rank_tile(fr, d, 130, 540, str(n), YEL if n == 1 else GREY, w=170, h=170)
            search_bar(fr, d, t, t0 + .5, 330, 580, 560, "gold rate today", speed=.045)
            if t > t0 + 1.4:
                coin(d, 230, 880, 80, GOLD, t); coin(d, 420, 880, 64, SILV, t + .5)
                fx.verdict_pill(fr, t, t0 + 1.6, "Silver: No. 6", (520, 830), size=60, bg=WHITE, fg=INK, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        d.rounded_rectangle((90, 470, 900, 1040), 34, fill=CARD, outline=GREY, width=4)
        for j in range(3):
            y = 510 + j * 160; ok = j == 0
            d.ellipse((120, y, 230, y + 110), fill=POINTS[j][2] if ok else GREY)
            fr.text((175, y + 55), str(j + 1), BK(60), INK, anchor="mm")
            if ok: fr.text((260, y + 22), "Gold rate today", HB(58), WHITE)
            else: d.rounded_rectangle((260, y + 36, 260 + 460 + int(50 * math.sin(t * 6 + j)), y + 76), 20, fill=(56, 52, 110))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=470, y1=1040)
        fr.text((250, 495 + dy), "No. 8 पर सिर्फ़…", HB(60), WHITE)
        if dy < 5:
            rank_tile(fr, d, 130, 620, "8", PINK, w=150, h=150)
            wob = math.sin(t * 9) * 4
            if t > t0 + .5:
                fx.slam_word(fr, t, t0 + .5, "67", (330 + wob, 580), size=260, col=PINK, font=BK)
            if t > t0 + 1.3:
                fx.verdict_pill(fr, t, t0 + 1.3, "एक मीम!", (130, 900), size=80, bg=YEL, fg=INK, font=HB)
                fr.text((470, 920), "Memes: No. 1", HB(54), WHITE)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=540, y1=1040)
        fr.text((250, 565 + dy), "AI भी Top 10 में", HB(58), WHITE)
        if dy < 5:
            for j, (num, name, col) in enumerate((("9", "Gemini", CYAN), ("10", "Claude", ORNG))):
                a = t - t0 - .3 - j * .5
                if a < 0: continue
                k = eback(min(1, a / .3)); x = 130 + j * 390
                rank_tile(fr, d, x, 690 + (1 - k) * 40, num, col, w=130, h=130)
                if k > .9: fr.text((x + 150, 720), name, BK(54), col)
                bot(d, x + 240, 940, .62, col, t + j)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: Gold #1 · 67 #8 · AI #9-10"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=YEL, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        d.rounded_rectangle((98, 760 + dy + 10, 908, 1040 + dy + 10), 30, fill=(4, 4, 16))
        d.rounded_rectangle((90, 760 + dy, 900, 1040 + dy), 30, fill=WHITE, outline=RED, width=6)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(56), RED)
        fr.text((120, 870 + dy), "जो हर बात पर", HB(54), INK)
        fr.text((120, 940 + dy), "'67' बोलता है!", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 980 + dy, 850 + wob, 980 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 980 + dy), (845 + wob, 954 + dy), (845 + wob, 1006 + dy)], fill=RED)

R = Reel("Trending_20261210", "swiss", LINES, tone="bright", seed=1210, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 206, 40), bg=(10, 10, 26, 230), font="xb", who_fg=(255, 206, 40),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 206, 40), fg=(10, 10, 26), fontfile=FB)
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
