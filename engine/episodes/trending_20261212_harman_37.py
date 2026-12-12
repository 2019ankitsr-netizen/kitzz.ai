"""Trending Today · Fan Buzz (Reel A) · Sat 12 Dec 2026 · posts 6:13 PM IST · Notebook Math (Hindi-first).
"37 की उम्र में पहली Test सेंचुरी? Harmanpreet ने कर दिखाया!"
One-off women's Test, South Africa v India, St George's Park, Gqeberha (Day 2 Thu 10 Dec, Day 3 Fri 11 Dec 2026):
- Harmanpreet Kaur, 37: maiden Test hundred in her 9th Test (122* off 190 overnight, out for 131 on Day 3)
  (Deccan Herald "maiden Test ton, record stand with Richa"; ANI/MENAFN Day 3 report 11 Dec 2026; Yahoo: 37 years 277 days)
- 2nd Indian woman after Smriti Mandhana (6th overall) with centuries in all 3 international formats; 8 ODI + 1 T20I hundreds (Deccan Herald)
- 160 for the 6th wicket with Richa Ghosh (88) = India's highest 6th-wicket stand in women's Tests; old record 93,
  Sandhya Agarwal & Nilima Jogalekar v Australia, 1984 (Deccan Herald)
- India 457 all out, lead 181 (ANI/MENAFN)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No player faces/likeness, no board or sponsor marks: drawn notebook, numbers, generic bat and ball; names as text only.
Usage: python3 episodes/trending_20261212_harman_37.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.38"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "सैंतीस की उम्र में, पहली टेस्ट सेंचुरी? हरमनप्रीत ने कर दिखाया!",
         "37 की उम्र में पहली Test सेंचुरी? Harmanpreet ने कर दिखाया!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। नौवाँ टेस्ट, और एक सौ इकतीस रन!", "1. 9वाँ Test · 131 रन", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। तीनों फ़ॉर्मैट में सेंचुरी। स्मृति के बाद, सिर्फ़ दूसरी भारतीय!",
         "2. तीनों फ़ॉर्मैट में 100 · Smriti के बाद दूसरी भारतीय", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। ऋचा के साथ, एक सौ साठ रन। उन्नीस सौ चौरासी का रिकॉर्ड, टूटा!",
         "3. Richa के साथ 160 · 1984 का रिकॉर्ड टूटा", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो कहता है, महिला क्रिकेट कौन देखता है!",
         "उस दोस्त को भेजो जो कहता है: Women's cricket कौन देखता है?", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "और ये सब, सैंतीस की उम्र में?", "और ये सब… 37 की उम्र में?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# notebook: graph-paper squares (new vs 3 Dec ruled lines)
PAPER, GRID, MARGIN = (250, 250, 244), (214, 228, 222), (232, 150, 150)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (32, 30, 44), (30, 70, 170), (205, 40, 40), (30, 125, 75), (255, 228, 92), (255, 255, 255), (150, 150, 160)
POINTS = [("1", "9वाँ Test: 131 रन", HL), ("2", "3 फ़ॉर्मैट में 100", (170, 215, 255)), ("3", "160 की साझेदारी", (255, 190, 150))]

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(0, H, 46): d.line((0, y, W, y), fill=GRID, width=2)
    for x in range(0, W, 46): d.line((x, 0, x, H), fill=GRID, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    r = random.Random(1212)
    for _ in range(700): x, y = r.randint(0, W), r.randint(0, H); d.point((x, y), fill=(230, 226, 210))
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

def bat(d, x, y, s=1.0, ang=-.5):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    blade = [R(-26 * s, 0), R(26 * s, 0), R(22 * s, 230 * s), R(-22 * s, 230 * s)]
    d.polygon(blade, fill=(236, 206, 150), outline=INK)
    d.line([R(0, -90 * s), R(0, 0)], fill=INK, width=int(16 * s))

def ball(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(200, 30, 40), outline=INK, width=4)
    d.arc((cx - r * .6, cy - r, cx + r * .6, cy + r), 70, 290, fill=WHITE, width=3)

def header(fr, d, idx):
    d.rounded_rectangle((90, 288, 470, 348), 14, fill=INK); fr.text((110, 291), "TRENDING TODAY", F("xb", 38), HL)
    if idx:
        d.rounded_rectangle((760, 286, 900, 348), 18, fill=WHITE, outline=INK, width=4)
        fr.text((830, 317), f"{idx}/3", BK(44), INK, anchor="mm")

def compact(fr, d, upto, y0=380):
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

def hook_vis(fr, d, t, h0, loop=False):
    fx.count_up(fr, t, h0 + .02, 37, (110, 370), size=300, col=RED, dur=.33, font=BK)
    if t > h0 + .2: fr.text((560, 470), "की उम्र में", HB(84), INK)
    circle(d, t, h0 + .35, (70, 360, 520, 720))
    fx.verdict_pill(fr, t, h0 + .5, "पहली Test सेंचुरी!", (100, 760), size=84, bg=INK, fg=HL, font=HB)
    if t > h0 + .7:
        bat(d, 780, 620, .9, ang=-.6 + .1 * math.sin(t * 5)); ball(d, 640, 640, 26)
    if t > h0 + 1.1:
        fr.text((110, 920), "Harmanpreet Kaur · 131", BK(60), BLUE)
        underline(d, t, h0 + 1.3, 110, 800, 1005, col=BLUE, w=5)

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
        dy = bigcard(fr, d, t, t0, 0, 380)
        fr.text((240, 400 + dy), "Test नंबर 9", HB(66), INK)
        if dy < 5:
            for j in range(9):
                ts = t0 + .15 + j * .08
                if t < ts: continue
                x = 130 + j * 84; y = 530; last = j == 8
                d.rounded_rectangle((x, y, x + 70, y + 70), 12, fill=HL if last else WHITE, outline=INK, width=5)
                fr.text((x + 35, y + 35), str(j + 1), BK(40), RED if last else GREY, anchor="mm")
            if t > t0 + 1.0:
                fx.count_up(fr, t, t0 + 1.0, 131, (130, 630), size=210, col=RED, dur=.5, font=BK)
                fr.text((560, 700), "रन", HB(90), INK)
            if t > t0 + 1.6: circle(d, t, t0 + 1.6, (790, 505, 900, 625))
    elif tag == "nudge":
        compact(fr, d, 1)
        card(d, (90, 520, 900, 1040))
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            numdot(fr, d, 170, y + 50, 46, str(j + 1), POINTS[j][2] if ok else (220, 220, 226))
            if ok: fr.text((240, y + 18), "9वाँ Test: 131", HB(60), INK)
            else: d.rounded_rectangle((240, y + 30, 240 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(228, 226, 216))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, 480)
        fr.text((240, 500 + dy), "तीनों फ़ॉर्मैट में 100", HB(60), INK)
        if dy < 5:
            cols = [("ODI", "8", .2), ("T20I", "1", .5), ("Test", "1", .8)]
            for j, (lab, n, ts) in enumerate(cols):
                if t < t0 + ts: continue
                x = 130 + j * 250; k = eback(min(1, (t - t0 - ts) / .3))
                d.rounded_rectangle((x, 610, x + 220, 610 + 170 * k), 18, fill=WHITE if j < 2 else HL, outline=INK, width=5)
                if k > .9:
                    fr.text((x + 110, 650), lab, BK(48), INK, anchor="mm")
                    fr.text((x + 110, 725), n, BK(70), RED, anchor="mm")
            if t > t0 + 1.3:
                fx.verdict_pill(fr, t, t0 + 1.3, "Smriti के बाद दूसरी भारतीय", (130, 830), size=52, bg=INK, fg=HL, font=HB)
            if t > t0 + 2.0: fr.text((140, 940), "दुनिया में छठी", HB(54), BLUE)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, 560)
        fr.text((240, 580 + dy), "छठे विकेट की साझेदारी", HB(56), INK)
        if dy < 5:
            bars = [("1984", 93, GREY, .2), ("2026", 160, RED, .6)]
            for j, (yr, v, col, ts) in enumerate(bars):
                if t < t0 + ts: continue
                y = 700 + j * 120; k = eout(min(1, (t - t0 - ts) / .5))
                d.text((120, y + 10), yr, font=BK(44), fill=INK)
                d.rounded_rectangle((260, y, 260 + int(3.0 * v * k), y + 80), 16, fill=col, outline=INK, width=4)
                if k > .9: fr.text((280 + int(3.0 * v), y + 40), str(v), BK(56), col, anchor="lm")
            if t > t0 + 1.3: fx.strike(d, t, t0 + 1.3, (255, 740), (560, 740), width=10)
            if t > t0 + 1.6:
                fx.verdict_pill(fr, t, t0 + 1.6, "42 साल पुराना रिकॉर्ड टूटा", (130, 940), size=46, bg=INK, fg=HL, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (HL, INK) if blink else (INK, HL)
        txt = "सेव कर लो: 37 · 131 · 160"; f = HB(50); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 390), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        card(d, (90, 760 + dy, 900, 1040 + dy))
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(60), RED)
        fr.text((120, 870 + dy), "जो कहता है: Women's", HB(54), INK)
        fr.text((120, 940 + dy), "cricket कौन देखता है?", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 830 + dy, 850 + wob, 830 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 830 + dy), (845 + wob, 804 + dy), (845 + wob, 856 + dy)], fill=RED)

R = Reel("Trending_20261212", "story", LINES, tone="bright", seed=1212, tail=.35)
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
