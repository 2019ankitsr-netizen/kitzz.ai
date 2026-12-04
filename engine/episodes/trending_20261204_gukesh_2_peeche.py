"""Trending Today · Fan Buzz (Reel A) · Fri 4 Dec 2026 · "गुकेश 2 अंक पीछे! सिर्फ़ 6 गेम बाकी" — Pop Comic (Hindi-first).
FIDE World Championship 2026, Geneva (Fondation Martin Bodmer, Cologny), 14 classical games, first to 7.5 wins:
- after Game 8 (draw, Thu 3 Dec): Sindarov (UZB) 5 - 3 Gukesh; Sindarov won games 5 and 6, all others drawn
  (ChessBase India game-8 report; ANI 3 Dec "Sindarov keeps 5-3 lead"; Chess.com game 8)
- Sindarov needs 2.5 more points; Gukesh needs 4.5 to win outright, 4 of the last 6 to force 7-7 -> rapid tiebreaks on 12 Dec (ChessBase India)
- Game 9 today, Fri 4 Dec, 3:00 PM CET = 7:30 PM IST (ChessBase India)
- 2024: Gukesh lost Game 1 to Ding Liren and still won the title 7.5-6.5 in Game 14 (12 Dec 2024)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No player faces or likeness, no FIDE/broadcaster logos: drawn chess king, board, scoreboard; names as text only.
Usage: python3 episodes/trending_20261204_gukesh_2_peeche.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.36"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "गुकेश, दो अंक पीछे! और सिर्फ़, छह गेम बाकी।",
         "गुकेश 2 अंक पीछे! सिर्फ़ 6 गेम बाकी", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। स्कोर पाँच, तीन। सिंदारोव को, बस ढाई अंक चाहिए।",
         "1. स्कोर 5-3: Sindarov को बस 2.5 चाहिए", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। गुकेश को, छह में से चार अंक चाहिए। तब जाकर, टाईब्रेक।",
         "2. Gukesh को 6 में से 4 = टाईब्रेक", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। दो हज़ार चौबीस में भी, पहला गेम हारे, फिर चैंपियन!",
         "3. 2024 में भी पहला गेम हारकर चैंपियन!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "शतरंज वाले दोस्त को भेजो, जो कहता है, गुकेश वापसी करेगा।",
         "शतरंज वाले दोस्त को भेजो!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "आज रात साढ़े सात, गेम नौ। और गुकेश…", "आज रात 7:30, गेम 9… और गुकेश", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# mint-teal halftone comic page (new vs 2 Dec lilac / 30 Nov orange)
PAGE, DOT = (150, 228, 212), (120, 205, 188)
YEL, RED, CYAN, INK, WHITE = (255, 214, 0), (230, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, ORANGE = (255, 120, 160), (40, 170, 90), (175, 175, 182), (60, 110, 230), (255, 150, 40)
LIGHT, DARK = (245, 226, 190), (150, 100, 60)
POINTS = [("1", "5-3: Sindarov को बस 2.5", YEL), ("2", "Gukesh को 6 में से 4", CYAN), ("3", "2024: हारकर शुरू, फिर जीते", PINK)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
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

def king(d, cx, by, s=1.0, col=WHITE):
    """original flat chess king: base, body, collar, head, cross"""
    def R(x0, y0, x1, y1): return (cx + x0 * s, by + y0 * s, cx + x1 * s, by + y1 * s)
    d.rounded_rectangle(R(-80, -40, 80, 0), 10 * s, fill=col, outline=INK, width=6)
    d.polygon([(cx - 60 * s, by - 40 * s), (cx - 38 * s, by - 170 * s), (cx + 38 * s, by - 170 * s), (cx + 60 * s, by - 40 * s)], fill=col, outline=INK)
    d.line([(cx - 60 * s, by - 40 * s), (cx - 38 * s, by - 170 * s)], fill=INK, width=6)
    d.line([(cx + 60 * s, by - 40 * s), (cx + 38 * s, by - 170 * s)], fill=INK, width=6)
    d.rounded_rectangle(R(-58, -192, 58, -166), 8 * s, fill=col, outline=INK, width=6)
    d.ellipse(R(-48, -262, 48, -186), fill=col, outline=INK, width=6)
    d.rectangle(R(-9, -318, 9, -256), fill=col, outline=INK, width=5)
    d.rectangle(R(-30, -300, 30, -282), fill=col, outline=INK, width=5)

def board(d, x0, y0, n=8, sq=34, ph=0.0):
    d.rectangle((x0 - 8 + 8, y0 - 8 + 10, x0 + n * sq + 8 + 8, y0 + n * sq + 8 + 10), fill=INK)
    d.rectangle((x0 - 8, y0 - 8, x0 + n * sq + 8, y0 + n * sq + 8), fill=DARK, outline=INK, width=5)
    for i in range(n):
        for j in range(n):
            d.rectangle((x0 + i * sq, y0 + j * sq, x0 + (i + 1) * sq, y0 + (j + 1) * sq), fill=LIGHT if (i + j) % 2 == 0 else DARK)

def score_bar(fr, d, y, a, b, t, t0):
    """race to 7.5: Sindarov (orange) vs Gukesh (blue)"""
    x0, x1 = 130, 860; u = (x1 - x0) / 7.5
    for row, (who, v, col) in enumerate((("Sindarov", a, ORANGE), ("Gukesh", b, BLUE))):
        yy = y + row * 96; k = eout((t - t0 - row * .15) / .5)
        d.rectangle((x0, yy, x1, yy + 54), fill=WHITE, outline=INK, width=5)
        if k > 0: d.rectangle((x0, yy, x0 + u * v * k, yy + 54), fill=col, outline=INK, width=5)
        fr.text((x0 + 14, yy + 4), f"{who}  {v:g}", F("xb", 38), INK)
    xt = x0 + u * 7.5
    d.line((xt - 4, y - 24, xt - 4, y + 172), fill=RED, width=8)
    fr.text((xt - 18, y - 70), "7.5", BK(40), RED, anchor="ra")

def header(fr, d, idx):
    d.rectangle((90, 288, 480, 346), fill=INK); fr.text((108, 292), "TRENDING TODAY", F("xb", 38), YEL)
    if idx:
        d.rounded_rectangle((760, 284, 1000, 346), 18, fill=WHITE, outline=INK, width=4)
        fr.text((880, 315), f"{idx}/3", BK(46), INK, anchor="mm")

def compact(fr, d, upto, y0=380):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 78
        d.rectangle((90 + 6, y + 7, 900 + 6, y + 68 + 7), fill=INK)
        d.rectangle((90, y, 900, y + 68), fill=WHITE, outline=INK, width=5)
        d.ellipse((102, y + 6, 158, y + 62), fill=col, outline=INK, width=4); fr.text((130, y + 34), n, BK(36), INK, anchor="mm")
        fr.text((176, y + 4), txt, HB(50), INK)

def bigcard(fr, d, t, t0, i, y0=640, y1=1040, col_bg=WHITE):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    panel(d, (90, y0 + dy, 900, y1 + dy), col_bg)
    burst(d, 165, y0 + dy + 80, 70, col, 1, n=10)
    fr.text((165, y0 + dy + 80), n, BK(80), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    burst(d, 300, 580, 210, YEL, eback((t - h0) / .3), rot=t * .3)
    fr.text((300, 470), "गुकेश", HB(66), INK, anchor="mm")
    fx.count_up(fr, t, h0 + .02, 2, (215, 510), size=190, col=RED, dur=.3, fmt="-{}", font=BK)
    if t > h0 + .25:
        d.rounded_rectangle((150, 718, 450, 800), 20, fill=WHITE, outline=INK, width=5)
        fr.text((300, 757), "अंक पीछे!", HB(58), INK, anchor="mm")
    if t > h0 + .4:
        k = eback((t - h0 - .4) / .3)
        panel(d, (590, 400, 590 + 310 * min(1, k), 720), WHITE)
        if k > .8:
            fr.text((745, 450), "स्कोर", HB(52), INK, anchor="mm")
            fr.text((745, 580), "5-3", BK(140), RED, anchor="mm")
            fr.text((745, 680), "8 गेम के बाद", HB(40), INK, anchor="mm")
    if loop:
        fx.verdict_pill(fr, t, h0 + .2, "आज रात 7:30 · गेम 9", (100, 870), size=70, bg=INK, fg=YEL, font=HB)
    else:
        fx.verdict_pill(fr, t, h0 + .65, "सिर्फ़ 6 गेम बाकी!", (100, 870), size=80, bg=RED, fg=WHITE, font=HB)
    if t > h0 + 1.0:
        king(d, 800, 1010, .45, WHITE)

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
        dy = bigcard(fr, d, t, t0, 0, y0=380, y1=1040)
        fr.text((260, 400 + dy), "वर्ल्ड चैंपियनशिप", HB(60), INK)
        if dy < 5:
            fr.text((260, 480), "8 गेम के बाद", HB(48), INK)
            if t > t0 + .3: score_bar(fr, d, 640, 5, 3, t, t0 + .3)
            if t > t0 + 1.4:
                fx.verdict_pill(fr, t, t0 + 1.4, "Sindarov: बस 2.5!", (130, 880), size=70, bg=INK, fg=YEL, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "5-3: बस 2.5 चाहिए", HB(56), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040)
        fr.text((260, 500 + dy), "Gukesh को चाहिए", HB(58), INK)
        if dy < 5:
            fx.count_up(fr, t, t0 + .3, 4, (150, 590), size=220, col=BLUE, dur=.4, font=BK)
            if t > t0 + .6: fr.text((300, 680), "/ 6 अंक", HB(80), INK)
            if t > t0 + 1.2:
                panel(d, (600, 600, 880, 800), YEL)
                fr.text((740, 650), "7-7 =", BK(52), INK, anchor="mm"); fr.text((740, 735), "टाईब्रेक", HB(56), INK, anchor="mm")
            if t > t0 + 1.8:
                fx.verdict_pill(fr, t, t0 + 1.8, "टाईब्रेक: 12 दिसंबर", (130, 880), size=64, bg=RED, fg=WHITE, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "2024 · Ding Liren से", HB(56), INK)
        if dy < 5:
            if t > t0 + .3:
                panel(d, (130, 680, 450, 800), WHITE)
                fr.text((290, 740), "गेम 1: हार", HB(56), RED, anchor="mm")
                fx.strike(d, t, t0 + .9, (140, 742), (440, 742), col=RED, width=10)
            if t > t0 + 1.0:
                d.line((470, 740, 540, 740), fill=INK, width=10); d.polygon([(560, 740), (530, 718), (530, 762)], fill=INK)
                burst(d, 720, 800, 150, YEL, eback((t - t0 - 1.0) / .3), n=12, rot=t * .4)
                fr.text((720, 775), "7.5-6.5", BK(50), INK, anchor="mm")
                fr.text((720, 840), "चैंपियन!", HB(52), RED, anchor="mm")
            if t > t0 + .5: king(d, 260, 1010, .5, YEL)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव कर लो: 5-3 · 6 में से 4 · 7:30"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "शतरंज वाले दोस्त को भेजो", HB(56), RED)
        fr.text((120, 870 + dy), "जो कहता है: 'Gukesh", HB(54), INK)
        fr.text((120, 940 + dy), "वापसी करेगा!'", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 950 + dy, 850 + wob, 950 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 950 + dy), (845 + wob, 924 + dy), (845 + wob, 976 + dy)], fill=RED)

R = Reel("Trending_20261204", "cctv", LINES, tone="bright", seed=1204, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 214, 0), bg=(18, 18, 24, 230), font="xb", who_fg=(255, 214, 0),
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
