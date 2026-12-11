"""Trending Today · Fan Buzz (Reel A) · Fri 11 Dec 2026 · "Gukesh का ताज गया? 21 साल के लड़के ने छीना!" — Pop Comic (Hindi-first).
FIDE World Chess Championship 2026, Geneva (Particle 10 Dec 2026; chessiro game table; Outlook India game-12 report 8 Dec 2026;
Wikipedia match page):
- Game 13 (Thu 10 Dec) drawn in 69 moves -> Javokhir Sindarov (Uzbekistan, 21) wins 7.5-5.5 and becomes world champion
- 13 games: 9 draws, Sindarov 3 wins (G5, G6, G12), Gukesh 1 win (G11)
- G12 (8 Dec) won by Sindarov on his birthday; he is the 2nd-youngest undisputed champion
- India twist: Gukesh (20) is still the youngest ever: champion at 18 (Singapore 2024)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No player faces/likeness, no FIDE or sponsor marks: drawn generic chess pieces, board, crown, cake; names as text only.
Usage: python3 episodes/trending_20261211_gukesh_taj.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.42"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "गुकेश का ताज गया? इक्कीस साल के लड़के ने छीना!",
         "Gukesh का ताज गया? 21 साल के लड़के ने छीना!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। साढ़े सात, साढ़े पाँच। तेरह गेम, नौ ड्रॉ, और तीन हार।",
         "1. 7.5 - 5.5 · 13 गेम: 9 ड्रॉ, 3 हार", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। सिंदारोव ने, बारहवाँ गेम, अपने बर्थडे पर जीता! और बने, दूसरे सबसे युवा चैंपियन।",
         "2. Game 12: बर्थडे पर जीत · दूसरे सबसे युवा चैंपियन", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। पर सबसे युवा, अब भी गुकेश! अठारह में चैंपियन, और अभी, सिर्फ़ बीस के।",
         "3. सबसे युवा अब भी Gukesh: 18 में चैंपियन, अभी सिर्फ़ 20!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस शतरंज वाले दोस्त को भेजो, जो कहता था, गुकेश ही जीतेगा!",
         "उस शतरंज वाले दोस्त को भेजो जो कहता था: Gukesh ही जीतेगा!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "तो, ताज किसने छीना?", "तो… ताज किसने छीना?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# pale lime halftone comic page (new vs 9 Dec sky-blue / 7 Dec orange / 4 Dec mint / 2 Dec lilac)
PAGE, DOT = (214, 236, 150), (196, 222, 126)
YEL, RED, CYAN, INK, WHITE = (255, 222, 30), (225, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, PURPLE, BROWN = (255, 120, 160), (40, 170, 90), (175, 175, 182), (60, 110, 230), (150, 90, 220), (150, 95, 50)
GOLD, SQL, SQD = (246, 190, 40), (240, 226, 196), (150, 110, 80)
POINTS = [("1", "7.5 - 5.5: 9 ड्रॉ, 3 हार", YEL), ("2", "Game 12: बर्थडे पर जीत", PINK), ("3", "सबसे युवा: Gukesh (18)", CYAN)]
GAMES = "DDDDLLDDDDWLD"  # Gukesh's view: D draw, L loss, W win (games 1-13)

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    # checkerboard strip at the very bottom (background only, outside safe zone)
    for i, x in enumerate(range(0, W, 90)):
        for j, y in enumerate(range(1740, H, 90)):
            d.rectangle((x, y, x + 90, y + 90), fill=SQD if (i + j) % 2 else SQL)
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

def crown(d, cx, cy, s=1.0, col=GOLD, tilt=0.0):
    pts = [(-60, 30), (-60, -20), (-30, 5), (0, -40), (30, 5), (60, -20), (60, 30)]
    ca, sa = math.cos(tilt), math.sin(tilt)
    P = [(cx + (x * ca - y * sa) * s, cy + (x * sa + y * ca) * s) for x, y in pts]
    d.polygon([(x + 6, y + 8) for x, y in P], fill=INK)
    d.polygon(P, fill=col, outline=INK, width=max(3, int(5 * s)))
    for x, y in ((-60, -20), (0, -40), (60, -20)):
        px, py = cx + (x * ca - y * sa) * s, cy + (x * sa + y * ca) * s
        d.ellipse((px - 9 * s, py - 9 * s, px + 9 * s, py + 9 * s), fill=RED, outline=INK, width=3)

def king(d, cx, by, s=1.0, col=WHITE):
    """generic chess king silhouette (base at by)"""
    d.rounded_rectangle((cx - 70 * s + 8, by - 34 * s + 10, cx + 70 * s + 8, by + 10), 10, fill=INK)
    d.rounded_rectangle((cx - 70 * s, by - 34 * s, cx + 70 * s, by), 10, fill=col, outline=INK, width=6)
    d.polygon([(cx - 48 * s, by - 34 * s), (cx + 48 * s, by - 34 * s), (cx + 28 * s, by - 170 * s), (cx - 28 * s, by - 170 * s)],
              fill=col, outline=INK, width=6)
    d.ellipse((cx - 50 * s, by - 215 * s, cx + 50 * s, by - 150 * s), fill=col, outline=INK, width=6)

def queen(d, cx, by, s=1.0, col=INK):
    d.rounded_rectangle((cx - 60 * s, by - 30 * s, cx + 60 * s, by), 10, fill=col, outline=INK, width=5)
    d.polygon([(cx - 40 * s, by - 30 * s), (cx + 40 * s, by - 30 * s), (cx + 22 * s, by - 140 * s), (cx - 22 * s, by - 140 * s)], fill=col, outline=INK)
    for i in range(5):
        x = cx + (i - 2) * 22 * s
        d.ellipse((x - 10 * s, by - 180 * s, x + 10 * s, by - 160 * s), fill=PINK, outline=INK, width=3)
    d.polygon([(cx - 50 * s, by - 140 * s), (cx + 50 * s, by - 140 * s), (cx + 44 * s, by - 168 * s), (cx - 44 * s, by - 168 * s)], fill=col, outline=INK)

def cake(fr, d, cx, by, s=1.0, t=0.0):
    d.rectangle((cx - 110 * s + 8, by - 110 * s + 10, cx + 110 * s + 8, by + 10), fill=INK)
    d.rectangle((cx - 110 * s, by - 110 * s, cx + 110 * s, by), fill=PINK, outline=INK, width=6)
    d.rectangle((cx - 110 * s, by - 110 * s, cx + 110 * s, by - 80 * s), fill=WHITE, outline=INK, width=5)
    for i in range(3):
        x = cx + (i - 1) * 60 * s
        d.rectangle((x - 8 * s, by - 170 * s, x + 8 * s, by - 110 * s), fill=CYAN, outline=INK, width=3)
        fl = 1 + .15 * math.sin(t * 14 + i)
        d.ellipse((x - 11 * s, by - (200 * fl) * s, x + 11 * s, by - 168 * s), fill=YEL, outline=RED, width=3)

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
    burst(d, 300, 640, 230, YEL, eback((t - h0) / .3), rot=t * .3)
    # king loses its crown: crown pops up and tilts away
    king(d, 300, 820, 1.0, WHITE)
    a = max(0, t - h0 - .25)
    lift = min(1, a / .5)
    fx.slam_word(fr, t, h0 + .02, "Gukesh", (110, 380), size=110, col=RED)
    if t > h0 + .2:
        k = eback((t - h0 - .2) / .3)
        panel(d, (560, 400, 560 + 350 * min(1, k), 800), WHITE)
        if k > .8:
            fr.text((735, 440), "ताज गया?", HB(64), INK, anchor="mm")
            fr.text((735, 570), "7.5", BK(120), RED, anchor="mm")
            d.line((620, 650, 850, 650), fill=INK, width=5)
            fr.text((735, 730), "5.5", BK(110), INK, anchor="mm")
    crown(d, 300 - 60 * lift, 590 - 40 * eout(lift) + 90 * lift * lift, 1.0, GOLD, tilt=-.7 * lift)
    if loop:
        fx.verdict_pill(fr, t, h0 + .2, "ताज किसने छीना?", (100, 900), size=70, bg=INK, fg=YEL, font=HB)
    else:
        fx.verdict_pill(fr, t, h0 + .55, "21 साल के लड़के ने!", (100, 900), size=70, bg=RED, fg=WHITE, font=HB)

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
        fr.text((260, 400 + dy), "Gukesh vs Sindarov", HB(54), INK)
        if dy < 5:
            fx.count_up(fr, t, t0 + .1, 13, (130, 500), size=110, col=INK, dur=.3, font=BK)
            if t > t0 + .3: fr.text((300, 520), "गेम", HB(64), INK)
            # 13 result tiles, two rows
            for g, r in enumerate(GAMES):
                tg = t0 + .4 + g * .12
                if t < tg: continue
                k = eback(min(1, (t - tg) / .2))
                row, col_ = divmod(g, 7)
                x = 120 + col_ * 110; y = 650 + row * 120
                c = {"D": GREY, "L": RED, "W": GREEN}[r]
                s = 46 * k
                d.rectangle((x + 46 - s + 6, y + 46 - s + 7, x + 46 + s + 6, y + 46 + s + 7), fill=INK)
                d.rectangle((x + 46 - s, y + 46 - s, x + 46 + s, y + 46 + s), fill=c, outline=INK, width=5)
                if k > .9: fr.text((x + 46, y + 46), "=" if r == "D" else str(g + 1), BK(38), INK if r == "D" else WHITE, anchor="mm")
            if t > t0 + 2.2:
                for j, (lab, c) in enumerate((("9 ड्रॉ", GREY), ("3 हार", RED), ("1 जीत", GREEN))):
                    x = 120 + j * 260
                    d.rounded_rectangle((x, 920, x + 230, 990), 20, fill=c, outline=INK, width=4)
                    fr.text((x + 115, 955), lab, HB(50), INK if c == GREY else WHITE, anchor="mm")
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), POINTS[0][1], HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040)
        fr.text((260, 500 + dy), "Game 12 = बर्थडे!", HB(56), INK)
        if dy < 5:
            if t > t0 + .2:
                k = eback(min(1, (t - t0 - .2) / .35))
                cake(fr, d, 290, 830, .9 * max(.1, k), t)
            if t > t0 + .7:
                k = eback(min(1, (t - t0 - .7) / .35))
                queen(d, 560, 830, .9 * max(.1, k), INK)
            if t > t0 + 1.4:
                burst(d, 770, 700, 100, YEL, eback((t - t0 - 1.4) / .3), n=12, rot=t * .4)
                fr.text((770, 680), "21", BK(70), RED, anchor="mm"); fr.text((770, 740), "साल", HB(38), INK, anchor="mm")
            if t > t0 + 2.2:
                fx.verdict_pill(fr, t, t0 + 2.2, "दूसरे सबसे युवा चैंपियन", (130, 880), size=56, bg=INK, fg=YEL, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "सबसे युवा चैंपियन", HB(56), INK)
        if dy < 5:
            if t > t0 + .2:
                burst(d, 250, 790, 110, CYAN, eback((t - t0 - .2) / .3), n=12, rot=t * .3)
                fr.text((250, 775), "18", BK(110), INK, anchor="mm")
                fr.text((250, 845), "साल", HB(40), INK, anchor="mm")
            if t > t0 + .6:
                crown(d, 790, 730, .7, GOLD)
                fr.text((400, 700), "Gukesh", BK(70), RED)
                fr.text((400, 780), "2024, Singapore", HB(46), INK)
            if t > t0 + 1.6:
                fx.verdict_pill(fr, t, t0 + 1.6, "अभी सिर्फ़ 20!", (400, 860), size=64, bg=RED, fg=WHITE, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 7.5-5.5 · 9 ड्रॉ · 18 में ताज"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "शतरंज वाले दोस्त को भेजो", HB(52), RED)
        fr.text((120, 870 + dy), "जो कहता था:", HB(54), INK)
        fr.text((120, 940 + dy), "Gukesh ही जीतेगा!", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 950 + dy, 850 + wob, 950 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 950 + dy), (845 + wob, 924 + dy), (845 + wob, 976 + dy)], fill=RED)

R = Reel("Trending_20261211", "xray", LINES, tone="bright", seed=1211, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 222, 30), bg=(18, 18, 24, 230), font="xb", who_fg=(255, 222, 30),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 222, 30), fg=(18, 18, 24), fontfile=FB)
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
