"""Trending Today · Fan Buzz (Reel A) · Fri 1 Jan 2027 · posts 6:13 PM IST · Notebook Math (Hindi-first).
"Carlsen नंबर 2? 20 साल का Indian चैंपियन!" — Pranav Venkatesh wins the 2026 FIDE World Rapid Championship.
Facts (chess.com "Pranav V, Lei Tingjie Win Maiden World Rapid Titles", Istanbul, 26-28 Dec 2026; Outlook India,
Gulf News, myKhel 28-29 Dec 2026; myKhel 31 Dec 2026 sports bulletin):
- GM Pranav Venkatesh, 20, Chennai: undefeated 10/13, won outright (no tiebreak), beat Praggnanandhaa in the final round
  (and Ponomariov, Bu Xiangzhi — last three games won). Prize EUR 70,000.
- Carlsen 2nd on 9.5 (Abdusattorov drew him in the last round -> no playoff); Sarana 3rd on 9.5.
- Second Indian World Rapid champion after Viswanathan Anand (2003, 2017) -> first Indian in 9 years.
- Undefeated 10/13 = 7 wins + 6 draws (w + d = 13, w + d/2 = 10) — simple notebook maths, no per-round detail invented.
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No faces / likeness / logos / photos: drawn graph-paper notebook, generic chess pieces, pen sums; names as text only.
Usage: python3 episodes/trending_20270101_pranav_carlsen_2.py OUT_DIR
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
    Line(V, "कार्लसन, नंबर दो? बीस साल का इंडियन, वर्ल्ड चैंपियन!",
         "Carlsen नंबर 2? 20 साल का Indian चैंपियन!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। प्रणव वेंकटेश, वर्ल्ड रैपिड चैंपियन। तेरह में से, दस अंक। एक भी हार नहीं!",
         "1. Pranav Venkatesh: 13 में 10 अंक · 0 हार!", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, पूरी लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। आखिरी राउंड में, प्रज्ञानानंद को हराया। कार्लसन, सिर्फ आधे अंक से पीछे!",
         "2. Pragg को हराया · Carlsen ½ अंक पीछे", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। विश्वनाथन आनंद के बाद, दूसरा इंडियन। नौ साल बाद, ये ताज, भारत आया!",
         "3. Anand के बाद दूसरा Indian · 9 साल बाद!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस चेस वाले दोस्त को भेजो, जो कहता है, चेस में बस कार्लसन ही है!",
         "उस चेस वाले दोस्त को भेजो!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "कार्लसन, नंबर दो?", "Carlsen… नंबर 2?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# white graph-paper notebook, pale-blue squares, spiral binding, black + red pen (differs from the 30 Dec yellow legal pad)
PAPER, GRID, MARGIN = (252, 252, 246), (196, 214, 236), (214, 70, 70)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (22, 24, 34), (30, 80, 190), (205, 40, 40), (25, 120, 70), (255, 214, 60), (255, 255, 255), (140, 140, 150)
PURPLE = (110, 50, 160)
SHADOW = (222, 226, 232)
POINTS = [("1", "13 में 10 अंक · 0 हार", (255, 190, 120)), ("2", "Pragg को हराया · Carlsen ½ पीछे", (150, 220, 255)), ("3", "Anand के बाद · 9 साल बाद", (170, 235, 170))]

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for x in range(0, W, 45): d.line((x, 0, x, H), fill=GRID, width=1)
    for y in range(0, H, 45): d.line((0, y, W, y), fill=GRID, width=1)
    d.rectangle((0, 0, W, 120), fill=(40, 46, 70))               # spiral strip (outside safe zone)
    for x in range(40, W, 70):
        d.ellipse((x, 70, x + 30, 100), fill=PAPER); d.arc((x - 4, 20, x + 34, 96), 200, 340, fill=(190, 194, 204), width=7)
    r = random.Random(101)
    for _ in range(600): x, y = r.randint(0, W), r.randint(130, H); d.point((x, y), fill=(232, 232, 224))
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

def king(d, x, y, s=1.0, col=WHITE, ang=0.0):
    """generic flat chess king: base, body, collar, head, cross (rotated about its base)"""
    pts = [(-60, 0), (60, 0), (50, -30), (30, -40), (38, -150), (52, -165), (30, -180), (22, -200), (-22, -200), (-30, -180), (-52, -165), (-38, -150), (-30, -40), (-50, -30)]
    ca, sa = math.cos(ang), math.sin(ang)
    R = lambda px, py: (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    P = [R(*p) for p in pts]
    d.polygon([(a + 6, b + 8) for a, b in P], fill=SHADOW); d.polygon(P, fill=col)
    d.line(P + [P[0]], fill=INK, width=5)
    cr = [R(-8, -200), R(8, -200), R(8, -225), R(24, -225), R(24, -240), R(8, -240), R(8, -258), R(-8, -258), R(-8, -240), R(-24, -240), R(-24, -225), R(-8, -225)]
    d.polygon(cr, fill=col); d.line(cr + [cr[0]], fill=INK, width=4)

def pawn(d, x, y, s=1.0, col=WHITE):
    d.polygon([(x - 50 * s + 5, y + 8), (x + 50 * s + 5, y + 8), (x + 28 * s + 5, y - 30 * s + 8), (x - 28 * s + 5, y - 30 * s + 8)], fill=SHADOW)
    d.polygon([(x - 50 * s, y), (x + 50 * s, y), (x + 28 * s, y - 30 * s), (x + 16 * s, y - 90 * s), (x - 16 * s, y - 90 * s), (x - 28 * s, y - 30 * s)], fill=col, outline=INK, width=5)
    d.ellipse((x - 30 * s, y - 140 * s, x + 30 * s, y - 80 * s), fill=col, outline=INK, width=5)

def board(d, x, y, n=4, c=42):
    for i in range(n):
        for j in range(n):
            d.rectangle((x + i * c, y + j * c, x + (i + 1) * c, y + (j + 1) * c), fill=(70, 74, 92) if (i + j) % 2 else WHITE)
    d.rectangle((x, y, x + n * c, y + n * c), outline=INK, width=5)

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
        fr.text((176, y + 6), txt, HB(46), INK)

def bigcard(fr, d, t, t0, i, y0, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    d.rounded_rectangle((98, y0 + 10 + dy, 908, y1 + 10 + dy), 26, fill=SHADOW)
    d.rounded_rectangle((90, y0 + dy, 900, y1 + dy), 26, fill=WHITE, outline=INK, width=5)
    d.ellipse((110, y0 + 20 + dy, 220, y0 + 130 + dy), fill=col, outline=INK, width=5)
    fr.text((165, y0 + 75 + dy), n, BK(70), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    fx.slam_word(fr, t, h0, "Carlsen", (100, 380), size=120, col=INK, frm=300, font=BK)
    if t > h0 + .15: fr.text((100, 530), "नंबर", HB(110), INK)
    fx.slam_word(fr, t, h0 + .12, "2", (390, 470), size=260, col=RED, frm=250, font=BK)
    if t > h0 + .3:
        k = eback(min(1, (t - h0 - .3) / .35))
        king(d, 780, 760, .9 * max(.1, k), col=(255, 236, 170), ang=.0 if loop else .0)
    if t > h0 + .55:
        fx.verdict_pill(fr, t, h0 + .55, "20 साल का Indian No. 1!", (100, 800), size=66, bg=INK, fg=HL, font=HB)
    if not loop and t > h0 + 1.0:
        fr.text((100, 950), "World Rapid 2026", HB(56), BLUE)
    if loop and t > h0 + .5:
        fr.text((100, 950), "10 > 9.5", BK(72), BLUE)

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
        fr.text((245, 400 + dy), "Pranav Venkatesh", HB(62), INK)
        if dy < 5:
            if t > t0 + .2: fr.text((130, 540), "13 बाज़ी", HB(60), GREY)
            fx.count_up(fr, t, t0 + .3, 10, (420, 500), size=140, col=BLUE, dur=.35, font=BK)
            if t > t0 + .55: fr.text((600, 540), "अंक", HB(60), INK)
            if t > t0 + dur * .4:
                fr.text((130, 680), "7 जीत + 6 ड्रॉ", HB(80), INK)
            if t > t0 + dur * .6:
                d.line((130, 800, 860, 800), fill=INK, width=6)
                fr.text((130, 815), "हार = 0", BK(110), RED)
                pen_circle(d, t, t0 + dur * .65, 330, 885, 220, 75, col=RED)
                board(d, 650, 830, 4, 46)
    elif tag == "nudge":
        compact(fr, d, 1)
        d.rounded_rectangle((90, 520, 900, 1040), 26, fill=WHITE, outline=INK, width=5)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            d.ellipse((120, y, 220, y + 100), fill=POINTS[j][2] if ok else (225, 225, 232), outline=INK, width=4)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "10/13 · 0 हार", HB(56), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480)
        fr.text((245, 500 + dy), "आखिरी राउंड", HB(62), INK)
        if dy < 5:
            if t > t0 + .2:
                pawn(d, 190, 740, .9); fr.text((260, 650), "Pranav", HB(56), INK); fr.text((260, 710), "जीता vs Pragg", HB(48), GREEN)
            rows = [("Pranav", 10.0, RED), ("Carlsen", 9.5, BLUE), ("Sarana", 9.5, GREY)]
            for j, (nm, pts, col) in enumerate(rows):
                tj = t0 + dur * (.35 + j * .12)
                if t < tj: break
                k = eout(min(1, (t - tj) / .35)); y = 800 + j * 72
                fr.text((130, y), nm, HB(48), INK)
                d.rounded_rectangle((350, y + 10, 350 + int(430 * pts / 10 * k), y + 56), 12, fill=col)
                fr.text((800, y + 2), f"{pts:g}", BK(50), col)
            if t > t0 + dur * .8:
                fx.verdict_pill(fr, t, t0 + dur * .8, "½ अंक!", (640, 620), size=64, bg=PURPLE, fg=WHITE, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560)
        fr.text((245, 580 + dy), "World Rapid · India", HB(58), INK)
        if dy < 5:
            yrs = [("2003", "Anand", GREY), ("2017", "Anand", GREY), ("2026", "Pranav", RED)]
            d.line((150, 820, 860, 820), fill=INK, width=6)
            for j, (yr, nm, col) in enumerate(yrs):
                tj = t0 + .2 + j * dur * .2
                if t < tj: break
                x = 190 + j * 290
                d.ellipse((x - 18, 802, x + 18, 838), fill=col, outline=INK, width=4)
                fr.text((x, 740), yr, BK(56), col, anchor="mm"); fr.text((x, 880), nm, HB(50), INK, anchor="mm")
            if t > t0 + dur * .65:
                fx.verdict_pill(fr, t, t0 + dur * .65, "9 साल बाद!", (300, 940), size=62, bg=GREEN, fg=WHITE, font=HB)
                underline(d, t, t0 + dur * .65, 480, 860, 770, col=RED, w=7)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (HL, INK) if blink else (INK, HL)
        txt = "सेव: 10/13 · 0 हार · Carlsen No. 2"; f = HB(42); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 394), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        d.rounded_rectangle((98, 770 + dy, 908, 1050 + dy), 26, fill=SHADOW)
        d.rounded_rectangle((90, 760 + dy, 900, 1040 + dy), 26, fill=WHITE, outline=INK, width=5)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "चेस वाले दोस्त को भेजो", HB(54), RED)
        fr.text((120, 870 + dy), "जो कहता है 'चेस में बस", HB(50), INK)
        fr.text((120, 940 + dy), "Carlsen ही है'!", HB(52), INK)
        wob = math.sin(t * 6) * 10
        d.line((740 + wob, 990 + dy, 820 + wob, 990 + dy), fill=RED, width=12)
        d.polygon([(850 + wob, 990 + dy), (815 + wob, 964 + dy), (815 + wob, 1016 + dy)], fill=RED)

R = Reel("Trending_20270101", "xray", LINES, tone="bright", seed=101, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 214, 60), bg=(22, 24, 34, 230), font="xb", who_fg=(255, 214, 60),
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
