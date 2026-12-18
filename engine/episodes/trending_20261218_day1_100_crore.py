"""Trending Today · Fan Buzz (Reel A) · Fri 18 Dec 2026 · posts 6:13 PM IST · Breaking Board (Hindi-first).
"Hollywood ने पहले दिन ₹100 करोड़ पार किए! पर No. 1 अब भी Pushpa 2" — Avengers: Doomsday India opening day, Thu 17 Dec 2026.
Facts (Sacnilk records page 17 Dec 2026; ETV Bharat 17 Dec 2026 8:47 PM; Filmibeat 17 Dec 2026 7:46 PM; early estimates):
- First Hollywood film to cross Rs 100 crore net on opening day in India (ETV Bharat; Sacnilk ~Rs 118-126 cr net all languages)
- English version net ~Rs 63-70 cr (No. 1 English opening ever) vs Hindi ~Rs 36-41 cr; Tamil ~7 cr, Telugu ~4-5 cr
- Pushpa 2: The Rule still holds the India day-1 record: Rs 164.25 cr net. Passed Dhurandhar 2 (~102.5 cr), KGF 2 (~116 cr).
Figures shown rounded and "100+" so the reel stays true when final numbers land.
No posters, key art, characters, studio logos or faces: drawn ticket, popcorn, bar chart, cinema board; titles as plain text.
Usage: python3 episodes/trending_20261218_day1_100_crore.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.45"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "हॉलीवुड ने, पहले दिन, सौ करोड़ पार! पर नंबर वन? अब भी पुष्पा टू!",
         "पहले दिन ₹100 करोड़ पार! पर No. 1? अब भी Pushpa 2!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। एवेंजर्स डूम्सडे, इंडिया में, पहले दिन सौ करोड़ पार करने वाली, पहली हॉलीवुड फ़िल्म!",
         "1. Avengers: Doomsday · पहली Hollywood फ़िल्म, Day 1 ₹100 करोड़+", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, पूरी लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। इंग्लिश वर्ज़न, साठ करोड़ से ज़्यादा। हिंदी, करीब चालीस!",
         "2. English ₹60 करोड़+ · Hindi ~₹40 करोड़", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। पुष्पा टू का, एक सौ चौंसठ करोड़, अब भी नहीं टूटा!",
         "3. Pushpa 2 का ₹164 करोड़ अब भी No. 1", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस मार्वल वाले दोस्त को भेजो, जो बोला था, पुष्पा का रिकॉर्ड गया!",
         "उस Marvel वाले दोस्त को भेजो जो बोला था 'Pushpa का रिकॉर्ड गया!'", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "सौ करोड़ पार, पर नंबर वन? पुष्पा!", "₹100 करोड़ पार… पर No. 1? Pushpa!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# deep cinema maroon board (new vs 14 Dec navy board)
BG, GRID, INK, WHITE = (40, 8, 18), (62, 18, 32), (10, 4, 8), (255, 255, 255)
RED, YEL, CYAN, PINK, GREEN, GREY, ORNG = (232, 44, 52), (255, 206, 40), (70, 205, 240), (255, 110, 170), (60, 210, 120), (130, 110, 120), (255, 150, 40)
CARD, SEAT = (70, 20, 36), (90, 16, 30)
POINTS = [("1", "पहली Hollywood: Day 1 ₹100 Cr+", YEL), ("2", "English 60+ · Hindi ~40", CYAN), ("3", "Pushpa 2: ₹164 Cr, अब भी No. 1", RED)]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=GRID, width=2)
    for y in range(0, H, 60): d.line((0, y, W, y), fill=GRID, width=2)
    # marquee bulbs on top band + seat rows at bottom, background only
    for x in range(30, W, 70): d.ellipse((x, 120, x + 26, 146), fill=(255, 220, 120))
    for r in range(4):
        y = 1420 + r * 110
        for x in range(-40 + (r % 2) * 60, W, 120):
            d.rounded_rectangle((x, y, x + 100, y + 90), 26, fill=SEAT)
    return im
BASE = base()

def header(fr, d, t, idx):
    d.rectangle((80, 284, 640, 346), fill=RED)
    if int(t / .5) % 2 == 0: d.ellipse((98, 302, 124, 328), fill=WHITE)
    fr.text((140, 287), "TRENDING · बॉक्स ऑफिस", HB(44), WHITE)
    if idx:
        d.rounded_rectangle((770, 284, 1000, 346), 18, fill=WHITE)
        fr.text((885, 315), f"{idx}/3", BK(46), INK, anchor="mm")

def ticket(d, fr, x, y, s=1.0, ang=0.0, col=YEL):
    w, h = 300 * s, 140 * s
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 14, fill=INK)
    d.rounded_rectangle((x, y, x + w, y + h), 14, fill=col, outline=INK, width=4)
    d.ellipse((x + w * .7 - 14, y - 14, x + w * .7 + 14, y + 14), fill=BG)
    d.ellipse((x + w * .7 - 14, y + h - 14, x + w * .7 + 14, y + h + 14), fill=BG)
    for k in range(6): d.line((x + w * .7, y + 20 + k * 18 * s, x + w * .7, y + 30 + k * 18 * s), fill=INK, width=3)
    fr.text((x + w * .35, y + h / 2), "DAY 1", BK(int(44 * s)), INK, anchor="mm")

def popcorn(d, x, y, s=1.0, t=0.0):
    for i in range(7):
        a = i * .9 + t * 2; px = x + 30 * s + (i % 4) * 34 * s; py = y - 20 * s - (i // 4) * 30 * s + math.sin(a) * 4
        d.ellipse((px - 22 * s, py - 22 * s, px + 22 * s, py + 22 * s), fill=(255, 245, 210), outline=INK, width=3)
    d.polygon([(x, y), (x + 170 * s, y), (x + 145 * s, y + 200 * s), (x + 25 * s, y + 200 * s)], fill=WHITE, outline=INK)
    for k in range(3): d.polygon([(x + (15 + k * 55) * s, y), (x + (45 + k * 55) * s, y), (x + (40 + k * 45) * s, y + 200 * s), (x + (28 + k * 45) * s, y + 200 * s)], fill=RED)

def bars(fr, d, t, t0, rows, x0=120, y0=540, maxv=170, wmax=620, step=105, hi=None):
    for j, (nm, v, col, lab) in enumerate(rows):
        a = t - t0 - .2 - j * .18
        if a < 0: continue
        k = eout(min(1, a / .45)); y = y0 + j * step
        fr.text((x0, y - 4), nm, HB(48), WHITE)
        d.rounded_rectangle((x0, y + 52, x0 + wmax, y + 92), 14, fill=(60, 30, 40))
        d.rounded_rectangle((x0, y + 52, x0 + max(30, wmax * v / maxv * k), y + 92), 14, fill=col)
        fr.text((x0 + wmax + 16, y + 44), lab, BK(46), col)
        if hi == j and k > .95:
            d.rounded_rectangle((x0 - 14, y - 6, x0 + wmax + 160, y + 100), 18, outline=YEL, width=5)

def compact(fr, d, upto, y0=376):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 70
        d.rounded_rectangle((90, y, 900, y + 62), 16, fill=CARD, outline=col, width=3)
        d.ellipse((102, y + 6, 152, y + 56), fill=col); fr.text((127, y + 31), n, BK(34), INK, anchor="mm")
        fr.text((172, y + 2), txt, HB(46), WHITE)

def bigcard(fr, d, t, t0, i, y0, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35))
    dy = (1 - k) * 160
    d.rounded_rectangle((98, y0 + dy + 10, 908, y1 + dy + 10), 34, fill=(2, 6, 8))
    d.rounded_rectangle((90, y0 + dy, 900, y1 + dy), 34, fill=CARD, outline=col, width=6)
    d.ellipse((115, y0 + dy + 22, 225, y0 + dy + 132), fill=col)
    fr.text((170, y0 + dy + 77), n, BK(84), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    fx.words_in(fr, t, h0, ["Hollywood,", "पहले", "दिन"], (100, 372), size=80, col=WHITE, gap=.06, font=HB)
    fx.count_up(fr, t, h0 + .1, 100, (100, 470), size=210, col=YEL, dur=.4, fmt="₹{}", font=BK)
    xe = 100 + fr.d.textlength("₹100", font=BK(210)) + 30
    if t > h0 + .45: fr.text((xe, 560), "करोड़ पार!", HB(80), WHITE)
    fx.verdict_pill(fr, t, h0 + .6, "पर No. 1? Pushpa 2!", (100, 740), size=84, bg=RED, fg=WHITE, font=HB)
    if t > h0 + .5:
        k = eback(min(1, (t - h0 - .5) / .35))
        ticket(d, fr, 120, 900 + (1 - k) * 80, .9)
        popcorn(d, 560, 950 + (1 - k) * 80, .55, t)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    idx = {"p1": 1, "nudge": 1, "p2": 2, "p3": 3, "cta": 3}.get(tag, 0)
    header(fr, d, t, idx)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "p1":
        dy = bigcard(fr, d, t, t0, 0, y0=380, y1=1040)
        fr.text((250, 405 + dy), "पहली Hollywood फ़िल्म", HB(58), WHITE)
        if dy < 5:
            fx.count_up(fr, t, t0 + .3, 100, (130, 520), size=190, col=YEL, dur=.4, fmt="₹{}+", font=BK)
            if t > t0 + .6: fr.text((130, 730), "करोड़ · Day 1 · India", HB(60), WHITE)
            ticket(d, fr, 130, 840, .8); popcorn(d, 560, 880, .5, t)
    elif tag == "nudge":
        compact(fr, d, 1)
        d.rounded_rectangle((90, 470, 900, 1040), 34, fill=CARD, outline=GREY, width=4)
        for j in range(3):
            y = 510 + j * 160; ok = j == 0
            d.ellipse((120, y, 230, y + 110), fill=POINTS[j][2] if ok else GREY)
            fr.text((175, y + 55), str(j + 1), BK(60), INK, anchor="mm")
            if ok: fr.text((260, y + 22), "₹100 Cr+", HB(58), WHITE)
            else: d.rounded_rectangle((260, y + 36, 260 + 460 + int(50 * math.sin(t * 6 + j)), y + 76), 20, fill=(100, 50, 66))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=470, y1=1040)
        fr.text((250, 495 + dy), "किस भाषा में कितना?", HB(58), WHITE)
        if dy < 5:
            bars(fr, d, t, t0, [("English", 65, CYAN, "60+"), ("हिंदी", 40, ORNG, "~40"), ("तमिल + तेलुगु", 12, PINK, "~12")],
                 y0=610, maxv=70, wmax=560, step=125, hi=0)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=540, y1=1040)
        fr.text((250, 565 + dy), "Day 1 · India नेट (करोड़)", HB(52), WHITE)
        if dy < 5:
            bars(fr, d, t, t0, [("Pushpa 2", 164, RED, "164"), ("Avengers: Doomsday", 118, CYAN, "100+"), ("Dhurandhar 2", 102, GREY, "102")],
                 y0=670, maxv=170, wmax=520, step=118, hi=0)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 100+ · 60 vs 40 · 164"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=YEL, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        d.rounded_rectangle((98, 760 + dy + 10, 908, 1040 + dy + 10), 30, fill=INK)
        d.rounded_rectangle((90, 760 + dy, 900, 1040 + dy), 30, fill=WHITE, outline=RED, width=6)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस Marvel वाले दोस्त को", HB(52), RED)
        fr.text((120, 870 + dy), "जो बोला था:", HB(54), INK)
        fr.text((120, 940 + dy), "'Pushpa का रिकॉर्ड गया!'", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((780 + wob, 900 + dy, 850 + wob, 900 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 900 + dy), (845 + wob, 874 + dy), (845 + wob, 926 + dy)], fill=RED)

R = Reel("Trending_20261218", "xray", LINES, tone="bright", seed=1218, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 206, 40), bg=(10, 4, 8, 230), font="xb", who_fg=(255, 206, 40),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 206, 40), fg=(10, 4, 8), fontfile=FB)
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
