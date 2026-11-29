"""Trending Today · Fan Buzz · Sun 29 Nov 2026 · "CAT mein EK sawaal ka time? 2 minute bhi NAHI!" — Notebook Math style (Hinglish).
CAT 2026 (IIM Indore) is today, Sun 29 Nov 2026, 3 slots (8:30-10:30, 12:30-2:30, 4:30-6:30). 2.84 lakh applied; 170+ test cities;
120 minutes, 68 questions, 3 sections x 40 min (VARC / DILR / QA); total 204 marks; +3 correct, -1 wrong MCQ, no negative in TITA,
0 for unattempted. Answer key ~1-3 Dec, result ~3rd week of Dec (tentative). Source: Shiksha CAT page, updated 27 Nov 2026.
Our maths: 120 min / 68 = 1.76 min = ~106 s per question; 2.84 lakh x 2 h = 5.68 lakh hours / 8,760 h = ~65 years.
Usage: python3 episodes/trending_20261129_cat_106_second.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H
import fx

V = os.environ.get("KITZZ_VOICE_A", "parler:Rohit:news")
HAND = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"

LINES = [
    Line(V, "कैट में एक सवाल के लिए कितना टाइम? दो मिनट भी नहीं!", "CAT mein EK sawaal ka time? 2 minute bhi NAHI!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "आज कैट का दिन है। दो लाख चौरासी हज़ार लोगों ने अप्लाई किया, एक सौ सत्तर से ज़्यादा शहरों में।",
         "Aaj CAT: 2.84 LAKH ne apply kiya, 170+ shehar", lang="hi", tag="who", sfx="pop"),
    Line(V, "पेपर, एक सौ बीस मिनट। अड़सठ सवाल। तीन सेक्शन, हर सेक्शन के चालीस मिनट।",
         "120 minute · 68 sawaal · 3 section × 40 min", lang="hi", tag="format", sfx="tick"),
    Line(V, "एक सौ बीस, भाग अड़सठ। यानी एक सवाल के लिए, करीब एक सौ छह सेकंड!",
         "120 ÷ 68 = ~106 SECOND ek sawaal!", lang="hi", tag="math", sfx="hit"),
    Line(V, "ये मैथ्स सेव कर लो, अगले साल काम आएगी।", "Save karo: agle saal kaam aayegi", lang="hi", tag="save", sfx="pop"),
    Line(V, "और ट्विस्ट! सही जवाब, प्लस तीन। ग़लत, माइनस एक। छोड़ दिया, तो ज़ीरो।",
         "Twist! Sahi +3 · Galat −1 · Chhoda = 0", lang="hi", tag="twist", sfx="hit"),
    Line(V, "पर टीटा सवालों में, जहाँ ऑप्शन नहीं होते, ग़लत जवाब पर भी, कोई माइनस नहीं।",
         "TITA sawaal (no options): galat pe bhi NO minus", lang="hi", tag="tita", sfx="tick"),
    Line(V, "अब सोचो। दो लाख चौरासी हज़ार लोग, दो-दो घंटे। यानी करीब पैंसठ साल की सोच, एक ही दिन में!",
         "2.84 lakh × 2 ghante ≈ 65 SAAL ki soch, ek din mein!", lang="hi", tag="big", sfx="hit"),
    Line(V, "आंसर की, एक से तीन दिसंबर के बीच आने की उम्मीद है। रिज़ल्ट, दिसंबर के तीसरे हफ़्ते में।",
         "Answer key: ~1–3 Dec · Result: Dec ka 3rd hafta", lang="hi", tag="result", sfx="whoosh"),
    Line(V, "उस दोस्त को भेजो, जिसने आज कैट दिया, और बोल रहा है, पेपर आसान था।",
         "Us CAT wale dost ko bhejo jo bol raha \"paper easy tha\"", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "तो बताओ, एक सवाल के लिए, कितने सेकंड?", "To batao… EK sawaal ke kitne second?", lang="hi", tag="loop", gap=.05),
]

PAPER, LINE_C, MARGIN = (250, 248, 238), (190, 214, 236), (236, 150, 150)
INK, BLUE, RED, GREEN, HL = (28, 32, 48), (30, 70, 170), (210, 40, 40), (30, 130, 80), (255, 232, 90)

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(120, H, 58): d.line((0, y, W, y), fill=LINE_C, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    r = random.Random(9)
    for _ in range(900): x, y = r.randint(0, W), r.randint(0, H); d.point((x, y), fill=(232, 228, 214))
    return im
BASE = base()

def hand(s): return ImageFont.truetype(HAND, s)
def blk(s): return F("black", s)

def underline(d, t, t0, x0, x1, y, col=RED, w=8, dur=.35):
    if t < t0: return
    k = eout((t - t0) / dur); pts = [(x0 + (x1 - x0) * i / 20, y + math.sin(i * .9) * 4) for i in range(int(20 * k) + 1)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")

def stopwatch(d, cx, cy, r, frac, col=RED):
    """original hand-drawn stopwatch, sweep frac 0..1"""
    d.rectangle((cx - r * .14, cy - r * 1.32, cx + r * .14, cy - r * 1.08), fill=INK)
    d.line((cx + r * .72, cy - r * .9, cx + r * .9, cy - r * 1.08), fill=INK, width=max(4, int(r * .1)))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255), outline=INK, width=max(4, int(r * .09)))
    if frac > 0: d.pieslice((cx - r * .82, cy - r * .82, cx + r * .82, cy + r * .82), -90, -90 + 360 * frac, fill=(255, 214, 205))
    a = math.radians(-90 + 360 * frac)
    d.line((cx, cy, cx + math.cos(a) * r * .78, cy + math.sin(a) * r * .78), fill=col, width=max(4, int(r * .08)))
    d.ellipse((cx - r * .08, cy - r * .08, cx + r * .08, cy + r * .08), fill=INK)

def box(d, fr, x, y, w, h, title, sub, col):
    d.rounded_rectangle((x, y, x + w, y + h), 22, fill=(255, 255, 255), outline=col, width=6)
    fr.text((x + w / 2, y + 22), title, blk(52), col, anchor="ma"); fr.text((x + w / 2, y + 96), sub, hand(46), INK, anchor="ma")

def tag_strip(fr, d):
    d.rounded_rectangle((90, 288, 520, 344), 14, fill=INK)
    fr.text((110, 292), "TRENDING TODAY", F("xb", 38), HL)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    tag_strip(fr, d)
    if tag in ("hook", "loop"):
        h0 = t0 if tag == "loop" else 0.0
        fx.words_in(fr, t, h0, ["CAT", "mein", "EK", "sawaal?"], (100, 385), size=80, col=INK, gap=.08)
        k = eout(min(1, max(0, (t - h0 - .05) / .5)))
        stopwatch(d, 790, 690, 115, .5 * k)
        if t > h0 + .1: fr.text((100, 520), "2:00", blk(220), RED)
        fx.strike(d, t, h0 + .35, (95, 640), (560, 590), width=20)
        fx.verdict_pill(fr, t, h0 + .6, "2 MIN BHI NAHI!", (100, 820), size=88, bg=RED)
    elif tag == "who":
        fr.text((100, 370), "Aaj CAT ka din", hand(76), INK); underline(d, t, t0, 100, 600, 470)
        k = eout(min(1, max(0, (t - t0 - .2) / .8)))
        fr.text((100, 500), f"{round(2.84 * k, 2):.2f}", blk(200), BLUE); fr.text((620, 560), "LAKH", blk(100), BLUE)
        fr.text((110, 730), "ne apply kiya", hand(60), INK)
        if t > t0 + dur * .6:
            fr.text((110, 830), "170+ shehar", blk(80), RED)
            for i in range(5):
                px = 640 + i * 52; d.ellipse((px, 840, px + 34, 874), fill=RED); d.polygon([(px + 4, 866), (px + 30, 866), (px + 17, 900)], fill=RED)
    elif tag == "format":
        fr.text((100, 370), "Paper kaisa hai?", hand(76), INK); underline(d, t, t0, 100, 620, 470)
        if t > t0 + .2: fr.text((100, 500), "120 min · 68 sawaal", blk(76), INK)
        for i, (n, col) in enumerate((("VARC", BLUE), ("DILR", GREEN), ("QA", RED))):
            if t > t0 + 1.2 + i * .45: box(d, fr, 100 + i * 270, 640, 240, 170, n, "40 min", col)
        if t > t0 + dur * .8: fr.text((100, 850), "Total 204 marks", hand(56), INK)
    elif tag in ("math", "save"):
        fr.text((100, 370), "Ek sawaal ki maths", hand(76), INK); underline(d, t, t0 if tag == "math" else -9, 100, 720, 470)
        fr.text((110, 500), "120 min ÷ 68", blk(84), INK)
        kk = 1 if tag == "save" else (t - t0 - .9) / .4
        if kk > 0: fr.text((110, 610), "= 1.76 min", blk(76), BLUE)
        d.line((110, 720, 600, 720), fill=INK, width=8)
        k = 1 if tag == "save" else eout(min(1, max(0, (t - t0 - dur * .5) / .5)))
        if k > 0:
            fr.text((110, 740), f"≈ {int(round(106 * k))} sec", blk(110), RED)
        stopwatch(d, 760, 600, 110, (106 / 60) % 1 * (k if k > 0 else 0))
    elif tag in ("twist", "tita"):
        fr.text((100, 370), "Marking ka twist", hand(76), INK); underline(d, t, t0 if tag == "twist" else -9, 100, 640, 470)
        rows = [("Sahi", "+3", GREEN), ("Galat", "−1", RED), ("Chhoda", "0", INK)]
        for i, (a, b, col) in enumerate(rows):
            if tag == "twist" and t < t0 + .6 + i * 1.0: continue
            y = 500 + i * 110
            fr.text((110, y), a, blk(72), col); fr.text((470, y), b, blk(80), col)
        if tag == "tita":
            d.rounded_rectangle((100, 840, 900, 1000), 26, fill=HL, outline=INK, width=5)
            fr.text((130, 852), "TITA: galat = 0 minus", blk(58), INK)
            fr.text((130, 930), "(type karo, options nahi)", hand(46), INK)
            fx.strike(d, t, t0 + 1.4, (460, 650), (560, 600), width=14)
    elif tag == "big":
        fr.text((100, 370), "Aaj ki total soch", hand(76), INK); underline(d, t, t0, 100, 620, 470)
        fr.text((110, 500), "2,84,000 × 2 ghante", blk(70), INK)
        if t > t0 + dur * .35: fr.text((110, 600), "= 5,68,000 ghante", blk(70), BLUE)
        if t > t0 + dur * .5:
            d.line((110, 700, 820, 700), fill=INK, width=8)
            k = eout(min(1, max(0, (t - t0 - dur * .55) / .5)))
            fr.text((110, 720), f"≈ {int(round(65 * k))} SAAL!", blk(130), RED)
            fr.text((110, 890), "÷ 8,760 ghante/saal", hand(48), INK)
    elif tag == "result":
        fr.text((100, 370), "Ab kab?", hand(76), INK); underline(d, t, t0, 100, 360, 470)
        d.rounded_rectangle((100, 510, 880, 650), 24, fill=(255, 255, 255), outline=BLUE, width=6)
        fr.text((130, 530), "Answer key: ~1–3 Dec", blk(62), BLUE)
        if t > t0 + dur * .5:
            d.rounded_rectangle((100, 690, 880, 830), 24, fill=(255, 255, 255), outline=RED, width=6)
            fr.text((130, 710), "Result: Dec 3rd week", blk(62), RED)
        fr.text((110, 860), "(tentative)", hand(44), INK)
    elif tag == "cta":
        fr.text((100, 370), "\"Paper easy tha\"", hand(76), INK); underline(d, t, t0, 100, 640, 470)
        pass

for _L in LINES:
    if _L.gap > .2: _L.gap = .2
R = Reel("Trending_20261129", "xray", LINES, tone="bright", seed=33, tail=.35)
R.nat_speed = 1.2
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(20, 24, 40, 220), font="xb", who_fg=(255, 210, 60))

def setup(R):
    s = R.T("save")
    R.nudge = dict(text="Save karo: CAT time-math", icon="save", at=s, dur=4.5, bg=(255, 232, 90), fg=(20, 20, 30))
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="Bhejo!", body="Us CAT wale dost ko\njo bol raha\n\"paper easy tha\"",
                 acc=(210, 40, 40))
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
