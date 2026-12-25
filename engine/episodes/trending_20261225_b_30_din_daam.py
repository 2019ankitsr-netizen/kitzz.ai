"""Trending Today · Kaam Ki Khabar (Reel B) · Fri 25 Dec 2026 · posts 3:43 PM IST · Notebook Math (Hindi).
"1 जनवरी से: नकली डिस्काउंट बंद! 30 दिन वाला नियम" — Consumer Protection (E-Commerce) (Amendment) Rules, 2026.
Facts (verified):
- Notified 9 Sep 2026 (G.S.R. 789(E)) by the Department of Consumer Affairs; in force 1 Jan 2027
  (LexComply clause-by-clause guide; upsc.help 12 Sep 2026; Geekman "New rules from January 1, 2027", 23 Dec 2026)
- A price cut must be shown with the "prior price" = the lowest price offered in the 30 days before the cut (Rule 4(13))
- Sponsored / paid listings must be clearly and prominently marked as sponsored (Rule 4(12));
  imported goods must show the country of origin (Rule 4(6))
- Grievance: acknowledged within 48 hours, resolved within one month; complainant gets a copy of the recorded complaint
- Year-end / New Year online sales are on now, so the rule lands in the middle of them (7 days to 1 Jan).
Original drawings only: legal-pad notebook, generic price tags, generic product cards, a globe, a calendar, a
document. No shopping-app names, logos or UI clones.
Usage: python3 episodes/trending_20261225_b_30_din_daam.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.38"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def blk(s): return F("black", s)

LINES = [
    Line(V, "एक जनवरी से, ऑनलाइन सेल में, नकली डिस्काउंट का खेल, बंद! तीस दिन वाला नियम।",
         "1 जनवरी से: नकली डिस्काउंट बंद! 30 दिन वाला नियम", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "मम्मी, सेल देखकर, ऑर्डर करती हो? तीन बातें, नोट करो।",
         "मम्मी, सेल देखकर ऑर्डर करती हो? 3 बातें नोट करो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। डिस्काउंट दिखाया, तो साथ में, पिछले तीस दिन का, सबसे कम दाम भी, दिखाना होगा।",
         "1. डिस्काउंट के साथ: पिछले 30 दिन का सबसे कम दाम भी", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, बाकी दो बातें आ रही हैं।", "सेव कर लो, बाकी 2 बातें आ रही हैं", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। पैसे देकर, ऊपर दिखाया गया सामान? उस पर साफ़ लिखा होगा, स्पॉन्सर्ड। और बाहर का माल, तो देश का नाम।",
         "2. पैसे वाली लिस्टिंग पर साफ़ 'Sponsored' · बाहर का माल? देश का नाम", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। शिकायत की, तो अड़तालीस घंटे में जवाब, एक महीने में हल। और शिकायत की कॉपी, आपको।",
         "3. शिकायत: 48 घंटे में जवाब · 1 महीने में हल · कॉपी आपको", lang="hi", tag="t3", sfx="pop"),
    Line(V, "तो सेल में, सिर्फ़ कटा हुआ दाम मत देखो। तीस दिन वाला दाम, देखो!",
         "सेल में सिर्फ़ कटा हुआ दाम नहीं, 30 दिन वाला दाम देखो!", lang="hi", tag="tip", sfx="hit"),
    Line(V, "मम्मी को भेजो, जो हर सेल में, कार्ट भर लेती हैं!", "मम्मी को भेजो, जो हर सेल में कार्ट भर लेती हैं!",
         lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि एक जनवरी से, तीस दिन वाला नियम!", "क्योंकि 1 जनवरी से… 30 दिन वाला नियम!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# yellow legal pad, blue rules, red margin (vs 23 Dec blue grid / 18 Dec cream ruled)
PAPER, LINE_C, MARGIN = (255, 248, 206), (170, 200, 235), (225, 90, 90)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (32, 30, 44), (30, 70, 170), (205, 40, 40), (30, 125, 75), (255, 214, 60), (255, 255, 255), (150, 150, 160)
SHADOW, TAG, PURP = (222, 212, 160), (255, 236, 236), (110, 60, 170)

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(0, H, 54): d.line((0, y, W, y), fill=LINE_C, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3); d.line((78, 0, 78, H), fill=MARGIN, width=2)
    d.rectangle((0, 0, W, 120), fill=(240, 228, 170))
    r = random.Random(1225)
    for _ in range(600): x, y = r.randint(0, W), r.randint(0, H); d.point((x, y), fill=(236, 226, 180))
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

def cross(d, t, t0, x, y, s, col=RED, w=9):
    if t < t0: return
    k = eout((t - t0) / .25)
    d.line((x, y, x + s * k, y + s * k), fill=col, width=w)
    if k > .5: d.line((x + s, y, x + s - s * (k - .5) * 2, y + s * (k - .5) * 2), fill=col, width=w)

def tick(d, t, t0, x, y, s=40, col=GREEN, w=9):
    if t < t0: return
    k = eout((t - t0) / .25)
    p = [(x, y + s * .5), (x + s * .35, y + s * .85), (x + s, y)]
    if k < .5: d.line((p[0], (p[0][0] + (p[1][0] - p[0][0]) * k * 2, p[0][1] + (p[1][1] - p[0][1]) * k * 2)), fill=col, width=w)
    else: d.line((p[0], p[1], (p[1][0] + (p[2][0] - p[1][0]) * (k - .5) * 2, p[1][1] + (p[2][1] - p[1][1]) * (k - .5) * 2)), fill=col, width=w, joint="curve")

def price_tag(fr, d, x, y, s=1.0, top="₹2,999", big="₹1,499", strike=True, t=0.0, t0=0.0):
    """generic hanging price tag with a struck MRP"""
    w, h = 330 * s, 230 * s
    d.polygon([(x + 8, y + 10 + h / 2), (x + 60 * s + 8, y + 10), (x + w + 8, y + 10), (x + w + 8, y + h + 10), (x + 60 * s + 8, y + h + 10)], fill=SHADOW)
    d.polygon([(x, y + h / 2), (x + 60 * s, y), (x + w, y), (x + w, y + h), (x + 60 * s, y + h)], fill=TAG, outline=INK, width=5)
    d.ellipse((x + 30 * s, y + h / 2 - 14 * s, x + 58 * s, y + h / 2 + 14 * s), fill=PAPER, outline=INK, width=4)
    fr.text((x + 90 * s, y + 20 * s), top, HB(int(58 * s)), GREY)
    if strike and t > t0: d.line((x + 85 * s, y + 70 * s, x + 85 * s + (230 * s) * eout((t - t0) / .3), y + 62 * s), fill=RED, width=int(8 * s))
    fr.text((x + 90 * s, y + 100 * s), big, blk(int(92 * s)), RED)

def bag(d, x, y, s=1.0):
    d.rounded_rectangle((x + 8, y + 10, x + 200 * s + 8, y + 220 * s + 10), int(18 * s), fill=SHADOW)
    d.rounded_rectangle((x, y, x + 200 * s, y + 220 * s), int(18 * s), fill=PURP, outline=INK, width=5)
    d.arc((x + 50 * s, y - 60 * s, x + 150 * s, y + 50 * s), 180, 360, fill=INK, width=int(10 * s))
    d.rounded_rectangle((x + 40 * s, y + 70 * s, x + 160 * s, y + 150 * s), int(12 * s), fill=HL, outline=INK, width=4)
    d.text((x + 100 * s, y + 110 * s), "%", font=blk(int(70 * s)), fill=RED, anchor="mm")

def tag_strip(fr, d):
    d.rounded_rectangle((90, 288, 470, 348), 14, fill=INK)
    fr.text((112, 290), "काम की खबर", HB(42), HL)

def head(fr, d, n, txt):
    d.rounded_rectangle((90, 380, 760, 470), 24, fill=HL, outline=INK, width=5)
    d.ellipse((104, 390, 174, 460), fill=RED); fr.text((139, 425), str(n), blk(48), WHITE, anchor="mm")
    fr.text((190, 390), txt, HB(52), INK)
    d.rounded_rectangle((790, 384, 910, 456), 20, fill=INK); fr.text((850, 420), f"{n}/3", blk(46), HL, anchor="mm")

def chart(fr, d, t, t0, x0=110, y0=520, x1=890, y1=820):
    """30-day price line drawn by pen; lowest point circled"""
    d.rounded_rectangle((x0 - 10, y0 - 10, x1 + 10, y1 + 60), 18, fill=WHITE, outline=INK, width=4)
    vals = [1499, 1399, 1450, 1299, 1350, 1199, 1250, 1099, 1180, 1250, 1320, 1400, 1480, 1550, 1700, 1850, 1990, 2100,
            2250, 2400, 2550, 2700, 2800, 2900, 2999, 2999, 2950, 2999, 2999, 2999]
    lo, hi = 900, 3100
    X = lambda i: x0 + 30 + (x1 - x0 - 60) * i / (len(vals) - 1)
    Y = lambda v: y1 - 20 - (y1 - y0 - 40) * (v - lo) / (hi - lo)
    k = eout(min(1, max(0, (t - t0) / 1.0)))
    n = max(2, int(len(vals) * k))
    d.line([(X(i), Y(vals[i])) for i in range(n)], fill=BLUE, width=8, joint="curve")
    fr.text((x0 + 20, y1 + 6), "30 दिन पहले", HB(40), GREY)
    fr.text((x0 + 20, y0 + 4), "उदाहरण", HB(36), GREY)
    fr.text((x1 - 20, y1 + 6), "आज", HB(40), GREY, anchor="ra")
    if k >= 1:
        i = vals.index(min(vals)); cx, cy = X(i), Y(vals[i])
        pen_circle(d, t, t0 + 1.05, cx, cy, 46, 40, w=7)
        if t > t0 + 1.35: fr.text((cx + 50, cy - 90), "₹1,099", blk(50), RED)

def hook_vis(fr, d, t, h0, loop=False):
    fx.slam_word(fr, t, h0, "1 जनवरी से", (100, 380), size=96, col=RED, font=HB)
    if t > h0 + .15:
        k = eback(min(1, (t - h0 - .15) / .3))
        price_tag(fr, d, 560, 520 + (1 - k) * 160, .95, t=t, t0=h0 + .35)
    fx.count_up(fr, t, h0 + .25, 30, (100, 500), size=230, col=BLUE, dur=.35, font=blk)
    if t > h0 + .5: fr.text((100, 760), "दिन वाला नियम", HB(70), INK)
    fx.verdict_pill(fr, t, h0 + .7, "नकली डिस्काउंट बंद!", (100, 880), size=74, bg=RED, fg=WHITE, font=HB)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    tag_strip(fr, d)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "who":
        fr.text((100, 390), "मम्मी,", HB(90), INK)
        fr.text((100, 500), "सेल देखकर", HB(84), INK); underline(d, t, t0 + .3, 100, 520, 610)
        fx.verdict_pill(fr, t, t0 + .6, "ऑर्डर करती हो?", (100, 650), size=74, bg=BLUE, fg=WHITE, font=HB)
        fx.verdict_pill(fr, t, t0 + dur * .55, "3 बातें नोट करो", (100, 830), size=64, bg=INK, fg=HL, font=HB)
        k = eback(min(1, max(0, (t - t0 - .3) / .35)))
        if k > .05: bag(d, 660, 520 + (1 - k) * 80, .95)
    elif tag in ("t1", "save"):
        head(fr, d, 1, "30 दिन का सबसे कम दाम")
        chart(fr, d, t, t0 + .2 if tag == "t1" else t0 - 5)
        if tag == "t1":
            if t > t0 + dur * .6:
                fx.verdict_pill(fr, t, t0 + dur * .6, "सेल ₹1,499? 30 दिन में ₹1,099 था!", (100, 920), size=44, bg=INK, fg=HL, font=HB)
        else:
            fx.verdict_pill(fr, t, t0 + .1, "बाकी 2 बातें?", (100, 920), size=64, bg=INK, fg=HL, font=HB)
    elif tag == "t2":
        head(fr, d, 2, "साफ़ 'Sponsored' लेबल")
        for j in range(3):
            a = t - t0 - .2 - j * .2
            if a < 0: continue
            k = eback(min(1, a / .3)); y = 510 + j * 130 + (1 - k) * 50
            d.rounded_rectangle((108, y + 8, 568, y + 118), 16, fill=SHADOW)
            d.rounded_rectangle((100, y, 560, y + 110), 16, fill=WHITE, outline=INK, width=4)
            d.rounded_rectangle((116, y + 14, 200, y + 96), 12, fill=(200, 215, 240) if j else (255, 200, 200))
            d.rounded_rectangle((220, y + 24, 400, y + 46), 10, fill=(225, 225, 232))
            d.rounded_rectangle((220, y + 62, 330, y + 84), 10, fill=(225, 225, 232))
            if j == 0 and t > t0 + .9:
                d.rounded_rectangle((380, y + 54, 552, y + 100), 14, fill=HL, outline=INK, width=3)
                fr.text((466, y + 77), "Sponsored", HB(32), INK, anchor="mm")
                pen_circle(d, t, t0 + 1.1, 466, y + 77, 110, 40, w=6)
        if t > t0 + dur * .5:
            k = eback(min(1, (t - t0 - dur * .5) / .35)); cx, cy, r = 760, 640, 110 * k
            if r > 4:
                d.ellipse((cx - r + 8, cy - r + 10, cx + r + 8, cy + r + 10), fill=SHADOW)
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(120, 190, 240), outline=INK, width=5)
                d.ellipse((cx - r * .45, cy - r, cx + r * .45, cy + r), outline=INK, width=4)
                d.line((cx - r, cy, cx + r, cy), fill=INK, width=4)
                d.polygon([(cx - r * .6, cy - r * .5), (cx - r * .1, cy - r * .6), (cx, cy - r * .1), (cx - r * .5, cy + r * .1)], fill=GREEN)
            if t > t0 + dur * .5 + .35:
                fx.verdict_pill(fr, t, t0 + dur * .5 + .35, "बाहर का माल? देश का नाम", (100, 920), size=52, bg=BLUE, fg=WHITE, font=HB)
    elif tag == "t3":
        head(fr, d, 3, "शिकायत का हिसाब")
        fx.count_up(fr, t, t0 + .3, 48, (100, 500), size=170, col=RED, dur=.4, font=blk)
        if t > t0 + .6: fr.text((330, 545), "घंटे में जवाब", HB(64), INK)
        if t > t0 + dur * .35:
            k = eback(min(1, (t - t0 - dur * .35) / .3)); x, y = 110, 700 + (1 - k) * 40
            d.rounded_rectangle((x + 8, y + 10, x + 200 + 8, y + 170 + 10), 16, fill=SHADOW)
            d.rounded_rectangle((x, y, x + 200, y + 170), 16, fill=WHITE, outline=INK, width=5)
            d.rectangle((x, y, x + 200, y + 46), fill=GREEN)
            fr.text((x + 100, y + 110), "1", blk(90), INK, anchor="mm")
            fr.text((340, 740), "महीने में हल", HB(64), INK)
        if t > t0 + dur * .65:
            x, y = 760, 520
            d.rounded_rectangle((x + 8, y + 10, x + 140 + 8, y + 180 + 10), 10, fill=SHADOW)
            d.rounded_rectangle((x, y, x + 140, y + 180), 10, fill=WHITE, outline=INK, width=5)
            for j in range(4): d.rectangle((x + 20, y + 30 + j * 34, x + 120 - (j % 2) * 30, y + 42 + j * 34), fill=GREY)
            tick(d, t, t0 + dur * .7, x + 40, y + 120, 60, w=11)
            fx.verdict_pill(fr, t, t0 + dur * .7, "शिकायत की कॉपी आपको", (100, 920), size=54, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "tip":
        fr.text((100, 390), "सेल में क्या देखें?", HB(76), INK); underline(d, t, t0 + .1, 100, 700, 490)
        price_tag(fr, d, 110, 540, .8, t=t, t0=t0 + .2)
        cross(d, t, t0 + .5, 160, 560, 170, w=12)
        if t > t0 + .5: fr.text((110, 780), "सिर्फ़ कटा दाम", HB(52), RED)
        if t > t0 + dur * .45:
            k = eback(min(1, (t - t0 - dur * .45) / .3)); x, y = 520, 540 + (1 - k) * 60
            d.rounded_rectangle((x + 8, y + 10, x + 370 + 8, y + 210 + 10), 18, fill=SHADOW)
            d.rounded_rectangle((x, y, x + 370, y + 210), 18, fill=WHITE, outline=GREEN, width=6)
            fr.text((x + 24, y + 16), "30 दिन में", HB(48), INK)
            fr.text((x + 24, y + 76), "सबसे कम:", HB(48), INK)
            fr.text((x + 24, y + 130), "₹1,099", blk(64), GREEN)
            tick(d, t, t0 + dur * .45 + .3, x + 290, y + 130, 50, w=11)
            if t > t0 + dur * .45 + .3: fr.text((520, 780), "ये देखो!", HB(52), GREEN)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = (HL, INK) if blink else (INK, HL)
    f = HB(44); txt = "सेव: 30 दिन · Sponsored · 48 घंटे"
    w = fr.d.textlength(txt, font=f) + 110
    fr.d.rounded_rectangle((90, 380, 90 + w, 476), 48, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 428, 24, fg)
    fr.text((180, 392), txt, f, fg)

R = Reel("Trending_20261225_B", "swiss", LINES, tone="warm", seed=1225)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 214, 60), bg=(20, 24, 40, 220), font="xb", who_fg=(255, 214, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def scene_all(fr, t, R):
    L = R.active(t)
    if L and L.tag == "cta":
        fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d; tag_strip(fr, d)
        save_chip(fr, t, L.t0)
    else:
        scene(fr, t, R)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: बाकी 2 बातें आ रही हैं", icon="save", at=s, dur=4.5, bg=(255, 214, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="मम्मी को भेजो", body="जो हर सेल में\nकार्ट भर लेती हैं!",
                 acc=(205, 40, 40), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.2 for L in LINES] + [R.dur - .5]
    print(R.render(scene_all, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
