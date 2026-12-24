"""Trending Today · Fan Buzz (Reel A) · Thu 24 Dec 2026 · posts 6:13 PM IST · Breaking Board (Hindi-first).
"15 ODI शतक! वर्ल्ड रिकॉर्ड की बराबरी, एक Indian ने!" — India Women v South Africa Women, 3rd ODI, Bloemfontein, Tue 22 Dec 2026.
Facts (The Hans India 24 Dec 2026 "Mandhana, Shafali slam tons as India complete 3-0 clean sweep"; Yahoo Sports 23 Dec 2026
"Shafali Verma on maiden ODI ton"; SportsAdda; Tribune):
- India 378/5 (50 ov); South Africa 224 all out (38.3 ov); India won by 154 runs, series 3-0
- Smriti Mandhana 137 off 117 = her 15th ODI hundred (126th match), equalling Meg Lanning's record for most women's ODI tons
- Shafali Verma 131 off 119 (maiden ODI hundred) + 4/31, Player of the Match; Mandhana-Shafali stand 255
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No player faces / likeness / team logos / jerseys: drawn board, generic bat + ball + stumps, bar chart; names as text only.
Usage: python3 episodes/trending_20261224_mandhana_15.py OUT_DIR
"""
import os, sys, math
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
    Line(V, "पंद्रह वनडे शतक! वर्ल्ड रिकॉर्ड की बराबरी, एक इंडियन ने!",
         "15 ODI शतक! वर्ल्ड रिकॉर्ड की बराबरी, एक Indian ने!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। स्मृति मंधाना, एक सौ सैंतीस रन। पंद्रहवां शतक, मेग लैनिंग के बराबर!",
         "1. Mandhana 137 · 15वां ODI शतक = Lanning का रिकॉर्ड", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। शेफ़ाली वर्मा, एक सौ इकत्तीस रन, और चार विकेट! पहला वनडे शतक।",
         "2. Shafali: 131 रन + 4 विकेट · पहला ODI शतक", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। दोनों ने, दो सौ पचपन जोड़े। साउथ अफ़्रीका में, तीन ज़ीरो से सफ़ाया!",
         "3. 255 की साझेदारी · South Africa में 3-0!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो कहता है, लड़कियों का क्रिकेट, कौन देखता है!",
         "उस दोस्त को भेजो जो कहता है 'लड़कियों का क्रिकेट कौन देखता है?'", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "पंद्रह शतक, और वर्ल्ड रिकॉर्ड!", "15 शतक… और वर्ल्ड रिकॉर्ड!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# deep navy news board with saffron + magenta accents (new vs 22 Dec stadium-green board)
BG, GRID, INK, WHITE = (14, 20, 52), (26, 34, 78), (6, 8, 20), (255, 255, 255)
RED, YEL, CYAN, PINK, GREEN, GREY, ORNG = (232, 44, 52), (255, 200, 40), (70, 205, 240), (240, 80, 160), (60, 210, 120), (120, 130, 160), (255, 150, 40)
CARD = (28, 38, 96)
POINTS = [("1", "Mandhana: 15वां ODI शतक", YEL), ("2", "Shafali: 131 + 4 विकेट", PINK), ("3", "255 साझेदारी · 3-0", CYAN)]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=GRID, width=2)
    for y in range(0, H, 60): d.line((0, y, W, y), fill=GRID, width=2)
    # ticker stripes top band (background only)
    for i in range(-2, 20):
        x = i * 90
        d.polygon([(x, 120), (x + 45, 120), (x + 105, 200), (x + 60, 200)], fill=(40, 30, 90))
    # crowd dots bottom band
    for r in range(6):
        for x in range((r % 2) * 22, W, 44):
            d.ellipse((x, 1440 + r * 70, x + 30, 1470 + r * 70), fill=(30, 40, 90))
    return im
BASE = base()

def header(fr, d, t, idx):
    d.rectangle((80, 284, 640, 346), fill=RED)
    if int(t / .5) % 2 == 0: d.ellipse((98, 302, 124, 328), fill=WHITE)
    fr.text((140, 287), "BREAKING · महिला क्रिकेट", HB(42), WHITE)
    if idx:
        d.rounded_rectangle((770, 284, 1000, 346), 18, fill=WHITE)
        fr.text((885, 315), f"{idx}/3", BK(46), INK, anchor="mm")
    else:
        d.rounded_rectangle((660, 284, 1000, 346), 18, fill=YEL)
        fr.text((830, 315), "IND 3-0 SA", HB(40), INK, anchor="mm")

def stumps(d, x, y, s=1.0):
    for k in range(3):
        xx = x + k * 40 * s
        d.rectangle((xx + 4, y + 6, xx + 22 * s + 4, y + 230 * s + 6), fill=INK)
        d.rectangle((xx, y, xx + 22 * s, y + 230 * s), fill=(250, 236, 200), outline=INK, width=3)
    d.rounded_rectangle((x - 6, y - 14 * s, x + 108 * s, y + 2), 6, fill=ORNG, outline=INK, width=3)

def ball(d, cx, cy, r, ang=0.0, col=WHITE):
    d.ellipse((cx - r + 4, cy - r + 6, cx + r + 4, cy + r + 6), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=4)
    d.arc((cx - r * .7, cy - r, cx + r * .7, cy + r), 70 + ang, 290 + ang, fill=RED, width=4)

def bat(d, x, y, s=1.0, ang=0.0, col=(222, 180, 110)):
    pts = [(-14, -150), (14, -150), (14, -70), (34, -55), (30, 140), (-30, 140), (-34, -55), (-14, -70)]
    ca, sa = math.cos(ang), math.sin(ang)
    P = [(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts]
    d.polygon([(a + 6, b + 8) for a, b in P], fill=INK)
    d.polygon(P, fill=col, outline=INK)
    d.line(P + [P[0]], fill=INK, width=5)

def compact(fr, d, upto, y0=376):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 70
        d.rounded_rectangle((90, y, 900, y + 62), 16, fill=CARD, outline=col, width=3)
        d.ellipse((102, y + 6, 152, y + 56), fill=col); fr.text((127, y + 31), n, BK(34), INK, anchor="mm")
        fr.text((172, y + 2), txt, HB(46), WHITE)

def bigcard(fr, d, t, t0, i, y0, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35))
    dy = (1 - k) * 160
    d.rounded_rectangle((98, y0 + dy + 10, 908, y1 + dy + 10), 34, fill=INK)
    d.rounded_rectangle((90, y0 + dy, 900, y1 + dy), 34, fill=CARD, outline=col, width=6)
    d.ellipse((115, y0 + dy + 22, 225, y0 + dy + 132), fill=col)
    fr.text((170, y0 + dy + 77), n, BK(84), INK, anchor="mm")
    return dy

def bars(fr, d, t, ts, x, y, items, maxv=15, wmax=520):
    for j, (nm, v, col) in enumerate(items):
        k = eout(min(1, max(0, (t - ts - j * .15) / .45)))
        yy = y + j * 100
        fr.text((x, yy + 4), nm, HB(46), WHITE)
        bx = x + 240
        d.rounded_rectangle((bx, yy + 10, bx + wmax, yy + 70), 14, fill=(40, 50, 110))
        if k > 0: d.rounded_rectangle((bx, yy + 10, bx + max(30, wmax * k * v / maxv), yy + 70), 14, fill=col)
        if k > .6: fr.text((bx + wmax * v / maxv - 20, yy + 40), str(v), BK(46), INK, anchor="rm")

def hook_vis(fr, d, t, h0, loop=False):
    fx.count_up(fr, t, h0, 15, (100, 380), size=230, col=YEL, dur=.35, font=BK)
    xe = 100 + fr.d.textlength("15", font=BK(230)) + 30
    if t > h0 + .3:
        fr.text((xe, 400), "ODI", HB(84), WHITE)
        fr.text((xe, 500), "शतक!", HB(84), WHITE)
    fx.verdict_pill(fr, t, h0 + .55, "वर्ल्ड रिकॉर्ड की बराबरी", (100, 660), size=70, bg=RED, fg=WHITE, font=HB)
    if t > h0 + .85 and not loop:
        fx.words_in(fr, t, h0 + .85, ["एक", "Indian", "ने!"], (100, 800), size=78, col=YEL, gap=.06, font=HB)
    if t > h0 + .4:
        k = eback(min(1, (t - h0 - .4) / .35))
        bat(d, 790, 560, .9 * max(.1, k), ang=.35 + math.sin(t * 5) * .05)
        stumps(d, 700, 860 + (1 - k) * 80, .7)
        ball(d, 160 + 380 * min(1, (t - h0 - .4) / .6), 980 - 50 * math.sin(min(1, (t - h0 - .4) / .6) * math.pi), 30, ang=t * 200)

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
        fr.text((250, 405 + dy), "Smriti Mandhana", HB(60), WHITE)
        if dy < 5:
            fx.count_up(fr, t, t0 + .2, 137, (130, 530), size=150, col=YEL, dur=.4, font=BK)
            if t > t0 + .55: fr.text((470, 570), "रन · 117 गेंद", HB(52), WHITE)
            if t > t0 + dur * .4:
                bars(fr, d, t, t0 + dur * .4, 130, 730, [("Mandhana", 15, YEL), ("Lanning", 15, GREY)])
            if t > t0 + dur * .72:
                fx.verdict_pill(fr, t, t0 + dur * .72, "= वर्ल्ड रिकॉर्ड!", (130, 935), size=56, bg=RED, fg=WHITE, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        d.rounded_rectangle((90, 470, 900, 1040), 34, fill=CARD, outline=GREY, width=4)
        for j in range(3):
            y = 510 + j * 160; ok = j == 0
            d.ellipse((120, y, 230, y + 110), fill=POINTS[j][2] if ok else GREY)
            fr.text((175, y + 55), str(j + 1), BK(60), INK, anchor="mm")
            if ok: fr.text((260, y + 22), "Mandhana: 15", HB(58), WHITE)
            else: d.rounded_rectangle((260, y + 36, 260 + 460 + int(50 * math.sin(t * 6 + j)), y + 76), 20, fill=(48, 60, 130))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=470, y1=1040)
        fr.text((250, 495 + dy), "Shafali Verma", HB(60), WHITE)
        if dy < 5:
            fx.count_up(fr, t, t0 + .2, 131, (130, 600), size=150, col=PINK, dur=.4, font=BK)
            if t > t0 + .5: fr.text((470, 640), "रन", HB(60), WHITE)
            if t > t0 + dur * .35:
                fx.slam_word(fr, t, t0 + dur * .35, "+ 4 विकेट", (130, 770), size=84, col=YEL, frm=200, font=HB)
                ball(d, 720, 830, 40, ang=t * 180)
            if t > t0 + dur * .65:
                fx.verdict_pill(fr, t, t0 + dur * .65, "पहला ODI शतक!", (130, 920), size=56, bg=PINK, fg=WHITE, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=540, y1=1040)
        fr.text((250, 565 + dy), "दोनों की साझेदारी", HB(58), WHITE)
        if dy < 5:
            fx.count_up(fr, t, t0 + .2, 255, (130, 660), size=150, col=CYAN, dur=.4, font=BK)
            if t > t0 + .55: fr.text((470, 700), "रन", HB(60), WHITE)
            if t > t0 + dur * .4: fr.text((130, 830), "378/5 · 154 रन से जीत", HB(50), (210, 220, 240))
            if t > t0 + dur * .6:
                fx.verdict_pill(fr, t, t0 + dur * .6, "South Africa में 3-0!", (130, 920), size=56, bg=YEL, fg=INK, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 15 शतक · 131+4 · 3-0"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=YEL, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        d.rounded_rectangle((98, 760 + dy + 10, 908, 1040 + dy + 10), 30, fill=INK)
        d.rounded_rectangle((90, 760 + dy, 900, 1040 + dy), 30, fill=WHITE, outline=RED, width=6)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(54), RED)
        fr.text((120, 870 + dy), "जो कहता है 'लड़कियों का", HB(50), INK)
        fr.text((120, 940 + dy), "क्रिकेट कौन देखता है?'", HB(50), INK)
        wob = math.sin(t * 6) * 10
        d.line((790 + wob, 820 + dy, 850 + wob, 820 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 820 + dy), (845 + wob, 794 + dy), (845 + wob, 846 + dy)], fill=RED)

R = Reel("Trending_20261224", "xray", LINES, tone="bright", seed=1224, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 200, 40), bg=(120, 20, 40, 230), font="xb", who_fg=(255, 200, 40),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 200, 40), fg=(18, 18, 24), fontfile=FB)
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
