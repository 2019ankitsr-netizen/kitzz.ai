"""Trending Today · Fan Buzz (Reel A) · Sat 26 Dec 2026 · posts 6:13 PM IST · Notebook Math (Hindi-first).
"1 ओवर में 31 रन! WORLD RECORD, एक Indian के नाम!" — Shreyanka Patil, Karnataka v Tripura, Senior Women's One Day Trophy,
Sawai Mansingh Stadium, Jaipur, Fri 25 Dec 2026.
Facts (ESPNcricinfo/ESPN Africa 25 Dec 2026 "Shreyanka Patil scores the most runs in an over in women's List-A cricket";
India TV News 25 Dec 2026 "Shreyanka Patil breaks world record ... 31 runs in an over"; Zee News English 25 Dec 2026; ANI headline):
- 31 runs in the 48th over (off-spinner Annapurna Das): five consecutive sixes, then a single off the last ball
  = most runs in an over in women's List-A cricket; previous best 29 (Alana King off Fahima Khatun, BAN v AUS ODI, Mar 2024)
- Batting at No. 7 (ESPN); 124 off 59 balls (13x4, 8x6) (Zee/India TV); hundred off 53 balls (ESPN: joint-6th fastest in
  women's List A, 4th quickest by an Indian); the 4th six brought up the hundred
- Karnataka 367/8, Tripura 197/9 -> won by 170 runs; Patil also 2/41 in 10 overs, Player of the Match (ESPN)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No player face / likeness / team logos / jerseys: drawn notebook, generic bat + balls, pen sums; name as text only.
Usage: python3 episodes/trending_20261226_shreyanka_31.py OUT_DIR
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
    Line(V, "एक ओवर में, इकतीस रन! वर्ल्ड रिकॉर्ड, एक इंडियन के नाम!",
         "1 ओवर में 31 रन! एक Indian का WORLD RECORD", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। पाँच गेंद, पाँच छक्के! और आखिरी गेंद पर, एक रन।",
         "1. 5 गेंद, 5 छक्के! आखिरी गेंद: 1 रन", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, पूरी लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। श्रेयंका पाटिल, नंबर सात पर आईं, और तिरेपन गेंद में, शतक!",
         "2. No. 7 पर आईं, 53 गेंद में शतक!", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। पुराना रिकॉर्ड, उनतीस का था। और गेंद से भी, दो विकेट!",
         "3. पुराना रिकॉर्ड: 29 · गेंद से भी 2 विकेट!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस क्रिकेट वाले दोस्त को भेजो, जो कहता है, महिला क्रिकेट में, छक्के नहीं लगते!",
         "उस क्रिकेट वाले दोस्त को भेजो!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "एक ओवर में, इकतीस रन!", "1 ओवर में… 31 रन!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# ruled exam copy: pale pink paper, blue rules, double red margin, purple ink accents (differs from 20 Dec squared green notebook)
PAPER, GRID, MARGIN = (253, 245, 240), (178, 202, 232), (214, 70, 70)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (30, 30, 44), (30, 70, 170), (205, 40, 40), (25, 120, 70), (255, 228, 92), (255, 255, 255), (150, 150, 160)
PURPLE = (110, 50, 160)
SHADOW = (220, 205, 200)
POINTS = [("1", "5 गेंद, 5 छक्के + 1 रन", HL), ("2", "No. 7 · 53 गेंद में शतक", (150, 220, 255)), ("3", "पुराना 29 · + 2 विकेट", (170, 235, 170))]

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(40, H, 56): d.line((0, y, W, y), fill=GRID, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3); d.line((80, 0, 80, H), fill=MARGIN, width=2)
    r = random.Random(1226)
    for _ in range(700): x, y = r.randint(0, W), r.randint(0, H); d.point((x, y), fill=(236, 222, 214))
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

def strike(d, t, t0, x0, y0, x1, y1, col=RED, w=10, dur=.25):
    if t < t0: return
    k = eout((t - t0) / dur); d.line((x0, y0, x0 + (x1 - x0) * k, y0 + (y1 - y0) * k), fill=col, width=w)

def bat(d, x, y, s=1.0, ang=0.0, col=(222, 180, 110)):
    """generic cricket bat drawn as a rotated polygon, no brand"""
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

def over_balls(fr, d, t, t0, y, step=.22, r=52, x0=150):
    """six deliveries: 6 6 6 6 6 1, each pops in on its beat"""
    vals = [6, 6, 6, 6, 6, 1]
    for j, v in enumerate(vals):
        tj = t0 + j * step
        if t < tj: break
        k = eback(min(1, (t - tj) / .25)); cx = x0 + j * 125
        rr = r * max(.2, k)
        col = RED if v == 6 else (90, 160, 90)
        ball(d, cx, y, rr, col)
        if k > .5: fr.text((cx, y), str(v), BK(int(58 * k)), WHITE, anchor="mm")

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
    fx.count_up(fr, t, h0, 31, (100, 370), size=270, col=RED, dur=.4, font=BK)
    if t > h0 + .25: fr.text((480, 420), "रन", HB(110), INK)
    if t > h0 + .3: fr.text((480, 545), "1 ओवर में!", HB(70), PURPLE)
    underline(d, t, h0 + .35, 100, 760, 660, col=RED, w=10)
    if t > h0 + .5: fx.verdict_pill(fr, t, h0 + .5, "WORLD RECORD!", (100, 700), size=80, bg=INK, fg=HL, font=HB)
    if t > h0 + .2:
        k = eback(min(1, (t - h0 - .2) / .35))
        bat(d, 820, 560, .8 * max(.1, k), ang=.4 + math.sin(t * 5) * .06)
    if not loop and t > h0 + .9:
        fr.text((100, 850), "एक Indian के नाम!", HB(66), GREEN)
        underline(d, t, h0 + .95, 100, 640, 935, col=GREEN, w=6)
        if t > h0 + 1.3: fr.text((100, 960), "महिला List A · 25 दिसंबर", HB(48), GREY)
    if loop and t > h0 + .6:
        over_balls(fr, d, t, h0 + .6, 930, step=.12, r=46)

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
        dy = bigcard(fr, d, t, t0, 0, y0=380)
        fr.text((245, 400 + dy), "48वां ओवर", HB(64), INK)
        if dy < 5:
            over_balls(fr, d, t, t0 + .2, 600)
            if t > t0 + 1.6:
                fr.text((130, 700), "6+6+6+6+6+1", BK(84), BLUE)
                underline(d, t, t0 + 1.7, 130, 720, 805, col=RED)
            if t > t0 + 1.9:
                fx.count_up(fr, t, t0 + 1.9, 31, (140, 820), size=150, col=RED, dur=.3, font=BK)
                fr.text((360, 860), "रन!", HB(84), INK)
                pen_circle(d, t, t0 + 2.1, 250, 900, 150, 90, col=RED)
    elif tag == "nudge":
        compact(fr, d, 1)
        d.rounded_rectangle((90, 520, 900, 1040), 26, fill=WHITE, outline=INK, width=5)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            d.ellipse((120, y, 220, y + 100), fill=POINTS[j][2] if ok else (225, 225, 232), outline=INK, width=4)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "5 छक्के लगातार", HB(56), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480)
        fr.text((245, 500 + dy), "Shreyanka Patil", HB(62), INK)
        if dy < 5:
            if t > t0 + .2:
                fx.verdict_pill(fr, t, t0 + .2, "No. 7 पर बैटिंग", (130, 610), size=58, bg=PURPLE, fg=WHITE, font=HB)
            fx.count_up(fr, t, t0 + .7, 53, (130, 700), size=200, col=RED, dur=.4, font=BK)
            if t > t0 + 1.0: fr.text((400, 760), "गेंद में शतक!", HB(70), INK)
            underline(d, t, t0 + 1.1, 400, 850, 860, col=RED)
            if t > t0 + 1.6: fr.text((130, 920), "कुल 124 रन · 59 गेंद", HB(54), BLUE)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560)
        fr.text((245, 580 + dy), "रिकॉर्ड का हिसाब", HB(62), INK)
        if dy < 5:
            fr.text((130, 700), "पुराना", HB(54), GREY)
            fr.text((330, 670), "29", BK(110), GREY)
            strike(d, t, t0 + .5, 320, 760, 480, 700)
            if t > t0 + .6:
                fr.text((530, 700), "नया", HB(54), INK)
                fr.text((660, 660), "31", BK(120), RED)
                pen_circle(d, t, t0 + .7, 720, 730, 90, 70, col=RED, w=6)
            if t > t0 + 1.3:
                fx.verdict_pill(fr, t, t0 + 1.3, "गेंद से भी 2 विकेट!", (130, 860), size=62, bg=GREEN, fg=WHITE, font=HB)
                ball(d, 820, 900, 36)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (HL, INK) if blink else (INK, HL)
        txt = "सेव: 31 रन · 5 छक्के · 53 गेंद"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 393), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        d.rounded_rectangle((98, 770 + dy, 908, 1050 + dy), 26, fill=SHADOW)
        d.rounded_rectangle((90, 760 + dy, 900, 1040 + dy), 26, fill=WHITE, outline=INK, width=5)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "क्रिकेट वाले दोस्त को भेजो", HB(52), RED)
        fr.text((120, 870 + dy), "जो कहता है 'महिला क्रिकेट", HB(50), INK)
        fr.text((120, 940 + dy), "में छक्के नहीं लगते'!", HB(52), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 990 + dy, 850 + wob, 990 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 990 + dy), (845 + wob, 964 + dy), (845 + wob, 1016 + dy)], fill=RED)

R = Reel("Trending_20261226", "swiss", LINES, tone="bright", seed=1226, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 228, 92), bg=(40, 20, 60, 230), font="xb", who_fg=(255, 228, 92),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 228, 92), fg=(18, 18, 24), fontfile=FB)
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
