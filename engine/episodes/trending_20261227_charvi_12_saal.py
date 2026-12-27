"""Trending Today · Fan Buzz (Reel A) · Sun 27 Dec 2026 · posts 6:13 PM IST · "12 साल की Indian ने GRANDMASTER को हराया!" — Pop Comic (Hindi-first).
FIDE Women's World Rapid Championship 2026, Istanbul (WOW Istanbul), rapid 26-28 Dec, blitz 29-30 Dec.
Facts (verified):
- Charvi A (Charvi Anilkumar), India, born 2014 (12), FM, rapid rating 1945, starting no. 143 (ChessBase women's day-1 report;
  chess.com player page; NewsDive 27 Dec 2026)
- Day 1 (Sat 26 Dec): beat Anna Zhurova (2266), Govhar Beydullayeva (2241) and GM Zhao Xue (2411, round 4, 36 moves);
  lost to Savitha Shri; 3/4, 26th after day 1 (NewsDive 27 Dec; worldchess.com game page R4 board 33; ChessBase)
- 2022 Under-8 Girls World Champion (chess.com player page)
- Rounds 5-8 on Sun 27 Dec, 9-11 on Mon 28 Dec (ChessBase live page)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
Original drawings only: generic chess pieces, board, rating bars, clock. No faces, no photos, no logos.
Usage: python3 episodes/trending_20261227_charvi_12_saal.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.62"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "बारह साल की इंडियन ने, ग्रैंडमास्टर को हराया! वर्ल्ड चैंपियनशिप में!",
         "12 साल की Indian ने GRANDMASTER को हराया!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। चार्वी की रेटिंग, उन्नीस सौ पैंतालीस। सामने, चौबीस सौ ग्यारह वाली ग्रैंडमास्टर!",
         "1. Charvi 1945 vs GM 2411", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। पहले दिन, तीन बड़ी जीत। बाईस छियासठ, बाईस इकतालीस, चौबीस ग्यारह!",
         "2. पहले दिन 3 बड़ी जीत: 2266 · 2241 · 2411", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। वो अंडर एट की, वर्ल्ड चैंपियन रह चुकी है। और आज भी खेल रही है!",
         "3. Under-8 World Champion रह चुकी है!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो कहता है, बच्चे बस मोबाइल पर, टाइम पास करते हैं!",
         "भेजो उस दोस्त को: बच्चे बस टाइम पास करते हैं?", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "बारह साल, और ग्रैंडमास्टर, हार गई!", "12 साल… और GRANDMASTER हार गई!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# mint halftone comic page with chessboard hems (vs 25 Dec saffron-cream / 23 Dec ice blue / 21 Dec teal)
PAGE, DOT = (214, 244, 226), (180, 226, 200)
YEL, RED, CYAN, INK, WHITE = (255, 210, 30), (225, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, ORNG, PURP, GOLD = (255, 120, 160), (40, 150, 80), (175, 175, 182), (60, 110, 230), (255, 150, 40), (120, 70, 200), (245, 185, 40)
POINTS = [("1", "1945 vs GM 2411", YEL), ("2", "पहले दिन 3 बड़ी जीत", PINK), ("3", "Under-8 World Champion", CYAN)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    # chessboard hems outside the safe zone (background only)
    for band in ((0, 0, 230), (1700, 1700, H)):
        _, y0, y1 = band
        for yy in range(y0, y1, 60):
            for xx in range(0, W, 60):
                if ((xx // 60) + (yy // 60)) % 2 == 0: d.rectangle((xx, yy, xx + 59, yy + 59), fill=(30, 60, 50))
                else: d.rectangle((xx, yy, xx + 59, yy + 59), fill=(240, 236, 220))
    return im
BASE = base()

def burst(d, cx, cy, r, col, k=1.0, n=14, rot=0.0):
    if k <= 0: return
    pts = []
    for i in range(n * 2):
        a = rot + i * math.pi / n; rr = r * k * (1 if i % 2 == 0 else .68)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon([(x + 10, y + 12) for x, y in pts], fill=INK)
    d.polygon(pts, fill=col, outline=INK, width=7)

def panel(d, box, col=WHITE):
    x0, y0, x1, y1 = box
    d.rectangle((x0 + 10, y0 + 12, x1 + 10, y1 + 12), fill=INK)
    d.rectangle((x0, y0, x1, y1), fill=col, outline=INK, width=7)

def pawn(d, cx, by, s=1.0, col=WHITE, k=1.0):
    """generic chess pawn silhouette"""
    if k <= 0: return
    s *= k
    d.ellipse((cx - 34 * s + 7, by - 200 * s + 9, cx + 34 * s + 7, by - 132 * s + 9), fill=INK)
    d.polygon([(cx - 34 * s + 7, by - 120 * s + 9), (cx + 34 * s + 7, by - 120 * s + 9), (cx + 60 * s + 7, by - 30 * s + 9), (cx - 60 * s + 7, by - 30 * s + 9)], fill=INK)
    d.polygon([(cx - 34 * s, by - 120 * s), (cx + 34 * s, by - 120 * s), (cx + 60 * s, by - 30 * s), (cx - 60 * s, by - 30 * s)], fill=col, outline=INK, width=6)
    d.ellipse((cx - 34 * s, by - 200 * s, cx + 34 * s, by - 132 * s), fill=col, outline=INK, width=6)
    d.rounded_rectangle((cx - 50 * s, by - 136 * s, cx + 50 * s, by - 112 * s), 8, fill=col, outline=INK, width=5)
    d.rounded_rectangle((cx - 80 * s, by - 34 * s, cx + 80 * s, by), 10, fill=col, outline=INK, width=6)

def king(d, cx, by, s=1.0, col=(40, 40, 52), k=1.0, tilt=0.0):
    """generic chess king silhouette; tilt>0 = toppled"""
    if k <= 0: return
    s *= k
    pts_body = [(-46, -150), (46, -150), (70, -36), (-70, -36)]
    def rot(px, py):
        a = tilt; return (cx + px * s * math.cos(a) - py * s * math.sin(a), by + px * s * math.sin(a) + py * s * math.cos(a))
    body = [rot(*p) for p in pts_body]
    base_ = [rot(-90, -36), rot(90, -36), rot(90, 0), rot(-90, 0)]
    crown = [rot(-50, -150), rot(50, -150), rot(36, -196), rot(-36, -196)]
    cross_v = [rot(-10, -196), rot(10, -196), rot(10, -260), rot(-10, -260)]
    cross_h = [rot(-32, -236), rot(32, -236), rot(32, -218), rot(-32, -218)]
    for poly in (base_, body, crown, cross_v, cross_h):
        d.polygon([(x + 8, y + 10) for x, y in poly], fill=INK)
    for poly in (base_, body, crown, cross_v, cross_h):
        d.polygon(poly, fill=col, outline=INK)
        d.line(poly + [poly[0]], fill=INK, width=5)

def board(d, x, y, n=4, cell=60):
    for i in range(n):
        for j in range(n):
            d.rectangle((x + j * cell, y + i * cell, x + (j + 1) * cell, y + (i + 1) * cell),
                        fill=(30, 60, 50) if (i + j) % 2 else (240, 236, 220))
    d.rectangle((x, y, x + n * cell, y + n * cell), outline=INK, width=6)

def header(fr, d, idx):
    d.rectangle((90, 288, 480, 346), fill=INK); fr.text((108, 292), "TRENDING TODAY", F("xb", 38), YEL)
    if idx:
        d.rounded_rectangle((760, 284, 900, 346), 18, fill=WHITE, outline=INK, width=4)
        fr.text((830, 315), f"{idx}/3", BK(46), INK, anchor="mm")

def compact(fr, d, upto, y0=380):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 78
        d.rectangle((96, y + 7, 906, y + 75), fill=INK)
        d.rectangle((90, y, 900, y + 68), fill=WHITE, outline=INK, width=5)
        d.ellipse((102, y + 6, 158, y + 62), fill=col, outline=INK, width=4); fr.text((130, y + 34), n, BK(36), INK, anchor="mm")
        fr.text((176, y + 4), txt, HB(48), INK)

def bigcard(fr, d, t, t0, i, y0=640, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    panel(d, (90, y0 + dy, 900, y1 + dy), WHITE)
    burst(d, 165, y0 + dy + 80, 70, col, 1, n=10)
    fr.text((165, y0 + dy + 80), n, BK(80), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    panel(d, (90, 380, 900, 1040), (255, 252, 240))
    burst(d, 300, 600, 220, YEL, eback((t - h0) / .3), rot=t * .3)
    fx.count_up(fr, t, h0 + .02, 12, (190, 470), size=220, col=RED, dur=.35, font=BK)
    if t > h0 + .2: fr.text((215, 718), "साल!", HB(80), INK, stroke=7, stroke_fill=WHITE)
    # toppled king (the GM) and standing pawn (the 12-year-old)
    tl = min(1.2, max(0, (t - h0 - .35) / .4) * 1.2)
    king(d, 720, 870, .95, k=eback((t - h0 - .05) / .3), tilt=tl)
    pawn(d, 600, 900, .9, col=YEL, k=eback((t - h0 - .15) / .3))
    if t > h0 + .3: fr.text((140, 818), "एक Indian", HB(60), INK, stroke=6, stroke_fill=WHITE)
    fx.verdict_pill(fr, t, h0 + .5, "GRANDMASTER को हराया!", (120, 915), size=64, bg=(INK if loop else RED), fg=(YEL if loop else WHITE), font=HB)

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
        dy = bigcard(fr, d, t, t0, 0, y0=380, y1=1040)
        fr.text((260, 400 + dy), "रेटिंग का फ़र्क", HB(56), INK)
        if dy < 5:
            bars = [("Charvi", 1945, YEL), ("GM", 2411, (90, 90, 104))]
            for j, (nm, v, col) in enumerate(bars):
                a = t - t0 - .15 - j * .35
                if a < 0: continue
                k = eout(min(1, a / .45)); x = 170 + j * 300; top = 1000 - (v - 1500) * .45 * k
                d.rectangle((x + 8, top + 10, x + 220 + 8, 1010), fill=INK)
                d.rectangle((x, top, x + 220, 1000), fill=col, outline=INK, width=6)
                if k > .8:
                    fr.text((x + 110, top - 50), str(v), BK(64), RED if j == 0 else INK, anchor="mm", stroke=4, stroke_fill=WHITE)
                    fr.text((x + 110, 950), nm, HB(46), INK if j == 0 else WHITE, anchor="mm")
            if t > t0 + dur * .65:
                burst(d, 790, 700, 80, RED, eback((t - t0 - dur * .65) / .3), n=10)
                fr.text((790, 690), "466", BK(44), WHITE, anchor="mm")
                fr.text((790, 735), "कम", HB(34), WHITE, anchor="mm")
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "1945 vs 2411", HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040)
        fr.text((260, 500 + dy), "पहले दिन, 3 जीत", HB(58), INK)
        if dy < 5:
            for j, v in enumerate((2266, 2241, 2411)):
                a = t - t0 - .3 - j * dur * .2
                if a < 0: continue
                k = eback(min(1, a / .3)); x = 150 + j * 250
                king(d, x + 90, 900, .55, col=(90, 90, 104), k=k, tilt=min(1.3, max(0, (a - .2) / .3) * 1.3))
                if k > .8:
                    fr.text((x + 90, 960), str(v), BK(52), INK, anchor="mm", stroke=3, stroke_fill=WHITE)
                    d.ellipse((x + 150, 620, x + 200, 670), fill=GREEN, outline=INK, width=4)
                    d.line([(x + 162, 645), (x + 173, 657), (x + 190, 632)], fill=WHITE, width=6)
            if t > t0 + dur * .8:
                fx.verdict_pill(fr, t, t0 + dur * .8, "सब ऊपर की रेटिंग!", (470, 570), size=42, bg=RED, fg=WHITE, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "पहले भी चैंपियन!", HB(58), INK)
        if dy < 5:
            # trophy
            cx, cy = 270, 820
            d.polygon([(cx - 90 + 8, cy - 110 + 10), (cx + 90 + 8, cy - 110 + 10), (cx + 50 + 8, cy + 20 + 10), (cx - 50 + 8, cy + 20 + 10)], fill=INK)
            d.polygon([(cx - 90, cy - 110), (cx + 90, cy - 110), (cx + 50, cy + 20), (cx - 50, cy + 20)], fill=GOLD, outline=INK)
            d.arc((cx - 140, cy - 100, cx - 60, cy - 20), 90, 270, fill=INK, width=10)
            d.arc((cx + 60, cy - 100, cx + 140, cy - 20), 270, 90, fill=INK, width=10)
            d.rectangle((cx - 16, cy + 20, cx + 16, cy + 80), fill=GOLD, outline=INK, width=5)
            d.rounded_rectangle((cx - 80, cy + 80, cx + 80, cy + 120), 8, fill=(190, 120, 40), outline=INK, width=5)
            fr.text((cx, cy - 50), "U-8", BK(48), INK, anchor="mm")
            if t > t0 + .4:
                kk = eback(min(1, (t - t0 - .4) / .3)); x = 470 + (1 - kk) * 300
                d.rounded_rectangle((x + 6, 707, x + 416, 787), 18, fill=INK)
                d.rounded_rectangle((x, 700, x + 410, 780), 18, fill=YEL, outline=INK, width=5)
                fr.text((x + 24, 740), "World Champion", HB(46), INK, anchor="lm")
            if t > t0 + .7: fr.text((480, 800), "2022, Girls U-8", HB(46), INK)
            if t > t0 + dur * .6:
                fx.verdict_pill(fr, t, t0 + dur * .6, "आज भी खेल रही!", (470, 900), size=50, bg=RED, fg=WHITE, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 12 साल · 1945 vs GM 2411"; f = HB(42); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 395), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(54), RED)
        fr.text((120, 870 + dy), "जो कहता है बच्चे बस", HB(52), INK)
        fr.text((120, 940 + dy), "मोबाइल पर टाइम पास!", HB(52), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 800 + dy, 850 + wob, 800 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 800 + dy), (845 + wob, 774 + dy), (845 + wob, 826 + dy)], fill=RED)

R = Reel("Trending_20261227", "swiss", LINES, tone="bright", seed=1227, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 30), bg=(20, 60, 48, 230), font="xb", who_fg=(255, 210, 30),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 210, 30), fg=(18, 18, 24), fontfile=FB)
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
