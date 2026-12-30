"""Trending Today · Fan Buzz (Reel A) · Wed 30 Dec 2026 · posts 6:13 PM IST · Notebook Math (Hindi-first).
"औसत 221! एक Indian ओपनर का कमाल" — Yashasvi Jaiswal, Mumbai, Vijay Hazare Trophy 2026-27 group stage.
Facts (WION 29 Dec 2026 "Yashasvi Jaiswal equals Prithvi Shaw record, fourth hundred"; Social News XYZ/IANS 29 Dec 2026
"Jaiswal matches Shaw's record as eight teams seal quarter-final spots"; Rajasthan Royals match report):
- 137* off 136 balls (15x4, 1x6) v Haryana, KSCA Alur ground, Bengaluru, Tue 29 Dec 2026
- 4th hundred of the edition = equals Prithvi Shaw's Mumbai record for most hundreds in one VHT season
- 664 runs in 7 innings, average 221.33 (664 / 3 dismissals). Hundreds: 106* v Jharkhand, 166* v Saurashtra, 133* v Hyderabad, 137* v Haryana
- 6 hundreds in his last 9 List A innings; quarter-finals 2 and 3 Jan 2027 (Mumbai qualified from Group B)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No player face / likeness / team logos / jerseys: drawn yellow legal pad, generic bat + ball, pen sums; name as text only.
Usage: python3 episodes/trending_20261230_avg_221.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.5"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "औसत, दो सौ इक्कीस! एक इंडियन ओपनर का, कमाल!",
         "औसत 221! एक Indian ओपनर का कमाल", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। सात पारी, छह सौ चौंसठ रन। आउट हुए, सिर्फ तीन बार!",
         "1. 7 पारी, 664 रन · आउट सिर्फ 3 बार!", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, पूरी लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। यशस्वी जायसवाल के, चार शतक! कल, एक सौ सैंतीस, नॉट आउट।",
         "2. Yashasvi Jaiswal: 4 शतक! कल 137*", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। पृथ्वी शॉ के, मुंबई रिकॉर्ड की बराबरी। और दो जनवरी से, क्वार्टर फाइनल!",
         "3. Prithvi Shaw के रिकॉर्ड की बराबरी · QF 2 जनवरी से", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस क्रिकेट वाले दोस्त को भेजो, जो कहता है, जायसवाल सिर्फ टेस्ट प्लेयर है!",
         "उस क्रिकेट वाले दोस्त को भेजो!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "औसत, दो सौ इक्कीस!", "औसत… 221!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# yellow legal pad: pale yellow paper, blue-green rules, double red margin, blue ink (differs from 26 Dec pink exam copy
# and 28 Dec mint squared notebook)
PAPER, GRID, MARGIN = (255, 248, 196), (150, 196, 200), (214, 70, 70)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (28, 30, 46), (24, 70, 180), (205, 40, 40), (25, 120, 70), (255, 214, 60), (255, 255, 255), (140, 140, 150)
PURPLE = (110, 50, 160)
SHADOW = (226, 214, 160)
POINTS = [("1", "664 रन · आउट सिर्फ 3 बार", (255, 190, 120)), ("2", "4 शतक · कल 137*", (150, 220, 255)), ("3", "Shaw रिकॉर्ड = बराबर", (170, 235, 170))]

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 110), fill=(196, 60, 60))           # legal-pad binding strip (outside safe zone)
    for x in range(30, W, 60): d.ellipse((x, 40, x + 22, 62), fill=(120, 30, 30))
    for y in range(160, H, 58): d.line((0, y, W, y), fill=GRID, width=2)
    d.line((70, 110, 70, H), fill=MARGIN, width=3); d.line((80, 110, 80, H), fill=MARGIN, width=2)
    r = random.Random(1230)
    for _ in range(700): x, y = r.randint(0, W), r.randint(120, H); d.point((x, y), fill=(236, 226, 170))
    return im
BASE = base()

def underline(d, t, t0, x0, x1, y, col=RED, w=8, dur=.35):
    if t < t0: return
    k = eout((t - t0) / dur); pts = [(x0 + (x1 - x0) * i / 20, y + math.sin(i * .9) * 4) for i in range(int(20 * k) + 1)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")

def pen_circle(d, t, t0, cx, cy, rx, ry, col=RED, w=7, dur=.4):
    if t < t0: return
    k = eout((t - t0) / dur); n = int(36 * k * 1.1) + 1
    pts = [(cx + rx * math.cos(-1.9 + i * 2 * math.pi / 36) * (1 + .04 * math.sin(i)), cy + ry * math.sin(-1.9 + i * 2 * math.pi / 36)) for i in range(n)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")

def bat(d, x, y, s=1.0, ang=0.0, col=(222, 180, 110)):
    pts = [(-14, -150), (14, -150), (14, -70), (34, -55), (30, 140), (-30, 140), (-34, -55), (-14, -70)]
    ca, sa = math.cos(ang), math.sin(ang)
    P = [(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts]
    d.polygon([(a + 6, b + 8) for a, b in P], fill=SHADOW)
    d.polygon(P, fill=col, outline=INK)
    d.line(P + [P[0]], fill=INK, width=5)

def ball(d, cx, cy, r, col=RED):
    d.ellipse((cx - r + 4, cy - r + 6, cx + r + 4, cy + r + 6), fill=SHADOW)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=4)
    d.arc((cx - r * .7, cy - r, cx + r * .7, cy + r), 290, 70, fill=WHITE, width=3)

def header(fr, d, idx):
    d.rounded_rectangle((90, 288, 480, 346), 14, fill=INK); fr.text((112, 290), "TRENDING TODAY", F("xb", 38), HL)
    if idx:
        d.rounded_rectangle((770, 284, 900, 346), 18, fill=RED)
        fr.text((835, 315), f"{idx}/3", BK(46), WHITE, anchor="mm")

def compact(fr, d, upto, y0=380):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 80
        d.rounded_rectangle((96, y + 7, 906, y + 77), 16, fill=SHADOW)
        d.rounded_rectangle((90, y, 900, y + 70), 16, fill=WHITE, outline=INK, width=4)
        d.ellipse((102, y + 7, 158, y + 63), fill=col, outline=INK, width=4); fr.text((130, y + 35), n, BK(36), INK, anchor="mm")
        fr.text((176, y + 4), txt, HB(50), INK)

def bigcard(fr, d, t, t0, i, y0, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    d.rounded_rectangle((98, y0 + 10 + dy, 908, y1 + 10 + dy), 26, fill=SHADOW)
    d.rounded_rectangle((90, y0 + dy, 900, y1 + dy), 26, fill=WHITE, outline=INK, width=5)
    d.ellipse((110, y0 + 20 + dy, 220, y0 + 130 + dy), fill=col, outline=INK, width=5)
    fr.text((165, y0 + 75 + dy), n, BK(70), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    if t > h0: fr.text((100, 380), "औसत", HB(84), INK)
    fx.count_up(fr, t, h0, 221, (100, 470), size=280, col=RED, dur=.4, font=BK)
    underline(d, t, h0 + .35, 100, 640, 770, col=RED, w=10)
    if t > h0 + .2:
        k = eback(min(1, (t - h0 - .2) / .35))
        bat(d, 820, 600, .8 * max(.1, k), ang=.35 + math.sin(t * 5) * .06)
    if t > h0 + .5:
        fx.verdict_pill(fr, t, h0 + .5, "एक Indian ओपनर!", (100, 800), size=74, bg=INK, fg=HL, font=HB)
    if not loop and t > h0 + 1.0:
        fr.text((100, 950), "Vijay Hazare 2026-27", HB(52), BLUE)
    if loop and t > h0 + .6:
        fr.text((100, 950), "664 ÷ 3 = 221", BK(70), BLUE)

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
        dy = bigcard(fr, d, t, t0, 0, y0=380)
        fr.text((245, 400 + dy), "पेन से हिसाब", HB(64), INK)
        if dy < 5:
            if t > t0 + .2: fr.text((130, 560), "7 पारी", HB(64), GREY)
            fx.count_up(fr, t, t0 + .3, 664, (380, 530), size=130, col=BLUE, dur=.4, font=BK)
            if t > t0 + .6: fr.text((660, 560), "रन", HB(64), INK)
            if t > t0 + dur * .45:
                fr.text((130, 700), "÷ 3", BK(80), RED); fr.text((300, 712), "आउट", HB(66), RED)
                for j in range(3):
                    if t > t0 + dur * .45 + j * .12: ball(d, 560 + j * 95, 750, 34)
            if t > t0 + dur * .7:
                d.line((130, 830, 860, 830), fill=INK, width=6)
                fr.text((130, 850), "= 221.33", BK(100), RED)
                pen_circle(d, t, t0 + dur * .75, 370, 910, 250, 75, col=RED)
    elif tag == "nudge":
        compact(fr, d, 1)
        d.rounded_rectangle((90, 520, 900, 1040), 26, fill=WHITE, outline=INK, width=5)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            d.ellipse((120, y, 220, y + 100), fill=POINTS[j][2] if ok else (225, 225, 232), outline=INK, width=4)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "औसत 221", HB(56), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480)
        fr.text((245, 500 + dy), "Yashasvi Jaiswal", HB(62), INK)
        if dy < 5:
            scores = ["106*", "166*", "133*", "137*"]
            for j, s in enumerate(scores):
                tj = t0 + .25 + j * dur * .16
                if t < tj: break
                k = eback(min(1, (t - tj) / .25)); x = 120 + j * 195; y = 640 + (1 - k) * 40
                last = j == 3
                d.rounded_rectangle((x, y, x + 180, y + 110), 18, fill=HL if last else (240, 240, 246), outline=INK, width=4)
                fr.text((x + 90, y + 55), s, BK(54), RED if last else INK, anchor="mm")
            if t > t0 + dur * .8:
                fx.verdict_pill(fr, t, t0 + dur * .8, "कल · 136 गेंद", (130, 800), size=56, bg=PURPLE, fg=WHITE, font=HB)
                pen_circle(d, t, t0 + dur * .8, 795, 695, 105, 75, col=RED, w=6)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560)
        fr.text((245, 580 + dy), "मुंबई रिकॉर्ड", HB(62), INK)
        if dy < 5:
            fr.text((130, 700), "Shaw", HB(60), GREY); fr.text((330, 680), "4", BK(110), GREY)
            if t > t0 + .5:
                fr.text((420, 690), "=", BK(90), INK)
                fr.text((500, 700), "Jaiswal", HB(60), INK); fr.text((745, 680), "4", BK(110), RED)
                pen_circle(d, t, t0 + .6, 778, 745, 62, 62, col=RED, w=6)
            if t > t0 + dur * .6:
                fx.verdict_pill(fr, t, t0 + dur * .6, "QF: 2-3 जनवरी", (130, 880), size=62, bg=GREEN, fg=WHITE, font=HB)
                ball(d, 760, 920, 36)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (HL, INK) if blink else (INK, HL)
        txt = "सेव: औसत 221 · 4 शतक · 664 रन"; f = HB(44); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 393), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        d.rounded_rectangle((98, 770 + dy, 908, 1050 + dy), 26, fill=SHADOW)
        d.rounded_rectangle((90, 760 + dy, 900, 1040 + dy), 26, fill=WHITE, outline=INK, width=5)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "क्रिकेट वाले दोस्त को भेजो", HB(52), RED)
        fr.text((120, 870 + dy), "जो कहता है 'Jaiswal सिर्फ", HB(50), INK)
        fr.text((120, 940 + dy), "Test प्लेयर है'!", HB(52), INK)
        wob = math.sin(t * 6) * 10
        d.line((740 + wob, 990 + dy, 820 + wob, 990 + dy), fill=RED, width=12)
        d.polygon([(850 + wob, 990 + dy), (815 + wob, 964 + dy), (815 + wob, 1016 + dy)], fill=RED)

R = Reel("Trending_20261230", "swiss", LINES, tone="bright", seed=1230, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 214, 60), bg=(20, 40, 90, 230), font="xb", who_fg=(255, 214, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 214, 60), fg=(18, 18, 24), fontfile=FB)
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
