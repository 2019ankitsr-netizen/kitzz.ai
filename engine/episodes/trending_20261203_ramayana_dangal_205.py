"""Trending Today · Fan Buzz (Reel A) · Thu 3 Dec 2026 · "₹205 करोड़ और… दंगल का रिकॉर्ड गया?" — Notebook Math (Hindi-first).
Ramayana (Part 1) worldwide box office, Day 27 (Tue 1 Dec 2026), Sacnilk via BusinessToday / DNA / Filmibeat 2 Dec 2026:
- ₹1,865.75 cr worldwide gross in 27 days (India net ₹1,044.90 cr, overseas ₹618 cr); Day 27 = ₹6.75 cr net (+23.9% vs Day 26)
- Dangal lifetime ₹2,070.30 cr (Sacnilk, BusinessToday 16 Nov 2026) -> gap ≈ ₹205 cr (IMDb News: "₹205 crore shy of Dangal")
- passed Dhurandhar 2 (₹1,813.39 cr) and Baahubali 2 (₹1,788.06 cr) -> No. 2 Indian film worldwide (Oneindia, BusinessToday 29 Nov)
- highest-grossing Indian film worldwide without a China release (BusinessToday 2 Dec; Bollywood Bubble Day 26)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No posters, key art, stills or actor faces: drawn notebook, numbers, ranking list; titles as plain text only.
Usage: python3 episodes/trending_20261203_ramayana_dangal_205.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.32"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "दो सौ पाँच करोड़! बस इतना, और दंगल का रिकॉर्ड गया?",
         "₹205 करोड़ और… दंगल का रिकॉर्ड गया?", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। रामायण, सत्ताईस दिन में, अठारह सौ पैंसठ करोड़!", "1. रामायण: 27 दिन में ₹1,865 करोड़", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। धुरंधर टू, और बाहुबली टू, दोनों पीछे। अब नंबर दो!",
         "2. दो बड़ी फ़िल्में पीछे: अब No. 2!", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। चीन रिलीज़ के बिना, सबसे बड़ी भारतीय फ़िल्म!", "3. बिना China रिलीज़: No. 1 भारतीय फ़िल्म", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो कहता है, दंगल का रिकॉर्ड, कोई नहीं तोड़ेगा।",
         "उस दोस्त को भेजो जो कहता है: 'नहीं टूटेगा'", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "बस दो सौ पाँच करोड़ और?", "बस ₹205 करोड़ और…?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

PAPER, LINE_C, MARGIN = (252, 249, 236), (204, 218, 238), (232, 150, 150)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (32, 30, 44), (30, 70, 170), (205, 40, 40), (30, 125, 75), (255, 228, 92), (255, 255, 255), (150, 150, 160)
SAFF = (240, 140, 30)
POINTS = [("1", "27 दिन: ₹1,865 करोड़", HL), ("2", "अब No. 2 भारतीय फ़िल्म", (170, 215, 255)), ("3", "बिना China: No. 1", (255, 190, 150))]

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(120, H, 58): d.line((0, y, W, y), fill=LINE_C, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    r = random.Random(1203)
    for _ in range(900): x, y = r.randint(0, W), r.randint(0, H); d.point((x, y), fill=(234, 228, 210))
    return im
BASE = base()

def underline(d, t, t0, x0, x1, y, col=RED, w=8, dur=.35):
    if t < t0: return
    k = eout((t - t0) / dur); pts = [(x0 + (x1 - x0) * i / 20, y + math.sin(i * .9) * 4) for i in range(int(20 * k) + 1)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")

def circle(d, t, t0, box, col=RED, w=7, dur=.45):
    if t < t0: return
    k = eout((t - t0) / dur); d.arc(box, -100, -100 + 370 * k, fill=col, width=w)

def card(d, box, fill=WHITE):
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + 7, y0 + 9, x1 + 7, y1 + 9), 24, fill=(214, 208, 192))
    d.rounded_rectangle(box, 24, fill=fill, outline=INK, width=6)

def numdot(fr, d, cx, cy, r, n, col):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=5)
    fr.text((cx, cy), n, BK(int(r * 1.15)), INK, anchor="mm")

def header(fr, d, idx):
    d.rounded_rectangle((90, 288, 470, 348), 14, fill=INK); fr.text((110, 291), "TRENDING TODAY", F("xb", 38), HL)
    if idx:
        d.rounded_rectangle((760, 286, 900, 348), 18, fill=WHITE, outline=INK, width=4)
        fr.text((830, 317), f"{idx}/3", BK(44), INK, anchor="mm")

def compact(fr, d, upto, y0=380):
    """persistent numbered list: one row per point already made (stays while the next builds)"""
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 78
        card(d, (90, y, 900, y + 66))
        numdot(fr, d, 128, y + 33, 26, n, col)
        fr.text((172, y + 2), txt, HB(50), INK)

def bigcard(fr, d, t, t0, i, y0, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    card(d, (90, y0 + dy, 900, y1 + dy))
    numdot(fr, d, 160, y0 + dy + 70, 48, n, col)
    return dy

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    idx = {"p1": 1, "nudge": 1, "p2": 2, "p3": 3, "cta": 3}.get(tag, 0)
    header(fr, d, idx)
    if tag in ("hook", "loop"):
        h0 = 0.0 if tag == "hook" else t0
        fx.count_up(fr, t, h0 + .02, 205, (100, 380), size=230, col=RED, dur=.33, fmt="₹{}", font=BK)
        if t > h0 + .25: fr.text((110, 640), "करोड़ और…", HB(100), INK)
        fx.verdict_pill(fr, t, h0 + .5, "दंगल का रिकॉर्ड?", (100, 790), size=84, bg=INK, fg=HL, font=HB)
        circle(d, t, h0 + .4, (70, 370, 640, 640))
        if t > h0 + 1.1:
            fr.text((110, 945), "2,070 − 1,865 = 205", BK(60), BLUE)
            underline(d, t, h0 + 1.3, 110, 760, 1030, col=BLUE, w=5)
    elif tag == "p1":
        dy = bigcard(fr, d, t, t0, 0, 380)
        fr.text((240, 400 + dy), "रामायण · 27 दिन", HB(66), INK)
        if dy < 5:
            fx.count_up(fr, t, t0 + .3, 1865, (130, 520), size=190, col=RED, dur=.6, fmt="₹{:,}", font=BK)
            if t > t0 + 1.0: fr.text((140, 760), "करोड़ · दुनिया भर में", HB(60), INK)
            if t > t0 + 1.5:
                fx.verdict_pill(fr, t, t0 + 1.5, "भारत में ₹1,045 करोड़ नेट", (130, 880), size=58, bg=INK, fg=HL, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        card(d, (90, 520, 900, 1040))
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            numdot(fr, d, 170, y + 50, 46, str(j + 1), POINTS[j][2] if ok else (220, 220, 226))
            if ok: fr.text((240, y + 18), "₹1,865 करोड़", HB(60), INK)
            else: d.rounded_rectangle((240, y + 30, 240 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(228, 226, 216))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, 480)
        fr.text((240, 500 + dy), "दुनिया भर में टॉप", HB(62), INK)
        if dy < 5:
            rows = [("1", "Dangal", "₹2,070", INK, False), ("2", "Ramayana", "₹1,865", RED, False),
                    ("", "Dhurandhar 2", "₹1,813", GREY, True), ("", "Baahubali 2", "₹1,788", GREY, True)]
            for j, (n, nm, v, col, struck) in enumerate(rows):
                at = .3 + j * .3
                if t < t0 + at: continue
                y = 610 + j * 92
                if j == 1: d.rounded_rectangle((115, y - 6, 875, y + 80), 18, fill=HL)
                fr.text((130, y), (n + "." if n else "↓"), BK(56), col)
                fr.text((215, y + 2), nm, BK(54), col)
                fr.text((870, y + 2), v, BK(54), col, anchor="ra")
                if struck: fx.strike(d, t, t0 + at + .25, (210, y + 38), (870, y + 38), width=8)
            if t > t0 + 1.8: circle(d, t, t0 + 1.8, (105, 690, 300, 800))
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, 560)
        fr.text((240, 580 + dy), "बिना China रिलीज़", HB(62), INK)
        if dy < 5:
            if t > t0 + .3:
                card(d, (140, 700, 420, 800), (238, 238, 240)); fr.text((280, 750), "China", BK(56), GREY, anchor="mm")
                fx.strike(d, t, t0 + .5, (150, 750), (410, 750), width=12)
            if t > t0 + .9:
                fx.count_up(fr, t, t0 + .9, 1, (490, 685), size=160, col=RED, dur=.2, fmt="No. {}", font=BK)
                circle(d, t, t0 + 1.2, (455, 665, 885, 905))
            if t > t0 + 1.5: fr.text((140, 930), "सबसे बड़ी भारतीय फ़िल्म", HB(58), INK)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (HL, INK) if blink else (INK, HL)
        txt = "सेव कर लो: ₹1,865 · No. 2 · ₹205"; f = HB(50); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 390), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        card(d, (90, 760 + dy, 900, 1040 + dy))
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(60), RED)
        fr.text((120, 870 + dy), "जो कहता है: 'दंगल का", HB(54), INK)
        fr.text((120, 940 + dy), "रिकॉर्ड कोई नहीं तोड़ेगा'", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 830 + dy, 850 + wob, 830 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 830 + dy), (845 + wob, 804 + dy), (845 + wob, 856 + dy)], fill=RED)

R = Reel("Trending_20261203", "xray", LINES, tone="bright", seed=1203, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 214, 0), bg=(24, 22, 36, 230), font="xb", who_fg=(255, 214, 0),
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
