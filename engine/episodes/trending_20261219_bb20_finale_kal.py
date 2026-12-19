"""Trending Today · Fan Buzz (Reel A) · Sat 19 Dec 2026 · posts 6:13 PM IST · "₹50 लाख किसके? फिनाले कल!" — Pop Comic (Hindi-first).
Bigg Boss 20 (Hindi) grand finale, Sun 20 Dec 2026:
- JioHotstar 9:00 PM IST, Colors TV 10:30 PM IST; host Salman Khan (Zee News English; News Minimalist)
- Top 5: Qazi Touqeer, Gullu (Kushal Tanwar), Arishfa Khan, Scout OP (Tanmay Singh), Young DSA (Zee News; Daily Jagran 18-19 Dec 2026)
- Voting on JioHotstar app, up to 99 votes a day, closes 10:00 AM IST Sun 20 Dec (News Minimalist; Daily Jagran)
- Prize: reportedly ₹50 lakh, not officially confirmed (Daily Jagran) -> shown as "रिपोर्ट्स" on screen
- Premiered 6 Sep 2026, ~15 weeks
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No contestant/host faces or likeness, no show logo/eye, no channel/app logos: drawn generic TV, trophy, clock, ballot; names as text only.
Usage: python3 episodes/trending_20261219_bb20_finale_kal.py OUT_DIR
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
    Line(V, "बिग बॉस बीस का फिनाले, कल! पचास लाख, किसके?",
         "Bigg Boss 20 फिनाले कल! ₹50 लाख किसके?", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। कल रात नौ बजे, जियो हॉटस्टार पर। कलर्स पर, साढ़े दस बजे।",
         "1. कल रात 9 बजे JioHotstar · Colors पर 10:30", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। टॉप फ़ाइव। काज़ी तौक़ीर, गुल्लू, अरिश्फ़ा, स्काउट ओ पी, यंग डी एस ए।",
         "2. Top 5: Qazi, Gullu, Arishfa, Scout OP, Young DSA", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। रोज़ निन्यानवे वोट! पर वोटिंग, कल सुबह दस बजे बंद।",
         "3. रोज़ 99 वोट · वोटिंग कल सुबह 10 बजे बंद", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो कहता है, मैं बिग बॉस नहीं देखता!",
         "उस दोस्त को भेजो जो कहता है 'मैं Bigg Boss नहीं देखता'!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "पचास लाख, किसके? कल रात, नौ बजे!", "₹50 लाख किसके? कल रात 9 बजे!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# lilac halftone comic page (new vs 17 Dec lemon / 15 Dec coral / 13 Dec navy)
PAGE, DOT = (226, 214, 250), (208, 192, 240)
YEL, RED, CYAN, INK, WHITE = (255, 222, 30), (225, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, GOLD, PURP = (255, 120, 160), (40, 170, 90), (175, 175, 182), (60, 110, 230), (245, 185, 40), (120, 70, 200)
POINTS = [("1", "कल रात 9 बजे · 10:30 TV", YEL), ("2", "Top 5 finalists", PINK), ("3", "रोज़ 99 वोट · 10 AM बंद", CYAN)]
TOP5 = [("Qazi Touqeer", YEL), ("Gullu", PINK), ("Arishfa Khan", CYAN), ("Scout OP", (150, 230, 120)), ("Young DSA", (255, 170, 90))]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    # stage floor + spotlights below the safe zone (background only)
    d.rectangle((0, 1700, W, H), fill=(60, 40, 110))
    for x in range(0, W, 90): d.rectangle((x, 1700, x + 45, H), fill=(72, 50, 130))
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

def trophy(d, cx, cy, s=1.0):
    cup = [(cx - 90 * s, cy - 120 * s), (cx + 90 * s, cy - 120 * s), (cx + 70 * s, cy + 10 * s), (cx + 20 * s, cy + 50 * s),
           (cx - 20 * s, cy + 50 * s), (cx - 70 * s, cy + 10 * s)]
    d.polygon([(x + 8, y + 10) for x, y in cup], fill=INK)
    d.arc((cx - 140 * s, cy - 110 * s, cx - 40 * s, cy - 10 * s), 90, 270, fill=INK, width=int(14 * s))
    d.arc((cx + 40 * s, cy - 110 * s, cx + 140 * s, cy - 10 * s), 270, 90, fill=INK, width=int(14 * s))
    d.polygon(cup, fill=GOLD, outline=INK, width=6)
    d.rectangle((cx - 16 * s, cy + 50 * s, cx + 16 * s, cy + 100 * s), fill=GOLD, outline=INK, width=5)
    d.rectangle((cx - 70 * s, cy + 100 * s, cx + 70 * s, cy + 140 * s), fill=(150, 90, 40), outline=INK, width=6)
    d.polygon([(cx - 40 * s, cy - 100 * s), (cx - 20 * s, cy - 100 * s), (cx - 35 * s, cy - 10 * s), (cx - 50 * s, cy - 10 * s)], fill=(255, 230, 140))

def tv(fr, d, box, txt=None, col=CYAN, size=80):
    x0, y0, x1, y1 = box; cx = (x0 + x1) / 2
    d.line((cx - 60, y0 - 70, cx, y0 - 5), fill=INK, width=8); d.line((cx + 60, y0 - 70, cx, y0 - 5), fill=INK, width=8)
    panel(d, box, (50, 50, 70))
    d.rectangle((x0 + 24, y0 + 24, x1 - 24, y1 - 24), fill=col, outline=INK, width=5)
    d.rectangle((cx - 80, y1 + 12, cx + 80, y1 + 34), fill=INK)
    if txt: fr.text((cx, (y0 + y1) / 2), txt, BK(size), INK, anchor="mm")

def clock(fr, d, cx, cy, r, hh, mm, t, col=WHITE):
    d.ellipse((cx - r + 8, cy - r + 10, cx + r + 8, cy + r + 10), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=8)
    for i in range(12):
        a = i * math.pi / 6; d.line((cx + .82 * r * math.cos(a), cy + .82 * r * math.sin(a), cx + .92 * r * math.cos(a), cy + .92 * r * math.sin(a)), fill=INK, width=5)
    ah = (hh % 12 + mm / 60) / 12 * 2 * math.pi - math.pi / 2; am = mm / 60 * 2 * math.pi - math.pi / 2
    d.line((cx, cy, cx + .5 * r * math.cos(ah), cy + .5 * r * math.sin(ah)), fill=INK, width=12)
    d.line((cx, cy, cx + .78 * r * math.cos(am), cy + .78 * r * math.sin(am)), fill=RED, width=8)
    d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=INK)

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
        fr.text((176, y + 4), txt, HB(50), INK)

def bigcard(fr, d, t, t0, i, y0=640, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    panel(d, (90, y0 + dy, 900, y1 + dy), WHITE)
    burst(d, 165, y0 + dy + 80, 70, col, 1, n=10)
    fr.text((165, y0 + dy + 80), n, BK(80), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    burst(d, 330, 620, 250, YEL, eback((t - h0) / .3), rot=t * .3)
    if t > h0 + .02: fr.text((150, 560), "₹", HB(150), RED, anchor="mm", stroke=5, stroke_fill=WHITE)
    fx.count_up(fr, t, h0 + .02, 50, (230, 500), size=210, col=RED, dur=.4, font=BK)
    if t > h0 + .3: fr.text((330, 790), "लाख किसके?", HB(64), INK, anchor="mm", stroke=6, stroke_fill=WHITE)
    if t > h0 + .2:
        k = eback(min(1, (t - h0 - .2) / .3))
        if k > .3: trophy(d, 760, 560, .95 * min(1, k))
    if t > h0 + .9: fr.text((640, 790), "(रिपोर्ट्स)", HB(44), (90, 80, 110))
    if loop:
        fx.verdict_pill(fr, t, h0 + .2, "कल रात 9 बजे!", (300, 880), size=64, bg=INK, fg=YEL, font=HB)
    else:
        fx.verdict_pill(fr, t, h0 + .5, "Bigg Boss 20 फिनाले: कल!", (150, 870), size=58, bg=RED, fg=WHITE, font=HB)
        if t > h0 + 1.0: fr.text((170, 975), "रविवार, 20 दिसंबर", HB(52), INK)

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
        fr.text((260, 400 + dy), "कब और कहाँ?", HB(58), INK)
        if dy < 5:
            clock(fr, d, 270, 680, 130, 9, 0, t)
            fr.text((270, 865), "रात 9:00", HB(68), RED, anchor="mm")
            fr.text((270, 930), "JioHotstar", HB(50), INK, anchor="mm")
            if t > t0 + 1.4:
                tv(fr, d, (520, 560, 860, 800), "10:30", YEL, size=84)
                fr.text((690, 870), "Colors TV", HB(50), INK, anchor="mm")
            if t > t0 + 2.2:
                fx.verdict_pill(fr, t, t0 + 2.2, "रविवार, 20 दिसंबर", (500, 940), size=44, bg=INK, fg=YEL, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "कल रात 9 बजे", HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040)
        fr.text((260, 500 + dy), "टॉप 5 फ़ाइनलिस्ट", HB(56), INK)
        if dy < 5:
            span = max(.8, (L.t1 - t0) - .6) if hasattr(L, "t1") else 3.0
            for j, (nm, col) in enumerate(TOP5):
                tj = t0 + .35 + j * span / 5.5
                if t < tj: continue
                k = eback(min(1, (t - tj) / .25)); y = 610 + j * 84; x0 = 130 + (1 - k) * 300
                d.rounded_rectangle((x0 + 6, y + 7, x0 + 560 + 6, y + 75), 18, fill=INK)
                d.rounded_rectangle((x0, y, x0 + 560, y + 68), 18, fill=col, outline=INK, width=5)
                fr.text((x0 + 30, y + 34), nm, F("xb", 46), INK, anchor="lm")
            if t > t0 + span:
                burst(d, 790, 820, 80, YEL, eback((t - t0 - span) / .3), n=10)
                fr.text((790, 820), "?", BK(90), RED, anchor="mm")
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "वोटिंग: कल सुबह तक", HB(56), INK)
        if dy < 5:
            burst(d, 290, 800, 130, CYAN, eback((t - t0 - .2) / .3), n=12, rot=t * .3)
            fx.count_up(fr, t, t0 + .2, 99, (215, 720), size=130, col=INK, dur=.5, font=BK)
            if t > t0 + .5: fr.text((290, 955), "वोट/दिन", HB(50), INK, anchor="mm", stroke=4, stroke_fill=WHITE)
            if t > t0 + 1.2:
                clock(fr, d, 700, 770, 110, 10, 0, t, col=(255, 235, 235))
                fr.text((700, 915), "10 AM बंद", HB(56), RED, anchor="mm")
            if t > t0 + 2.0:
                fx.verdict_pill(fr, t, t0 + 2.0, "रविवार सुबह 10 बजे तक", (380, 975), size=46, bg=RED, fg=WHITE, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: कल 9 PM · वोटिंग 10 AM तक"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(54), RED)
        fr.text((120, 870 + dy), "जो कहता है 'मैं Bigg Boss", HB(52), INK)
        fr.text((120, 940 + dy), "नहीं देखता'!", HB(52), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 960 + dy, 850 + wob, 960 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 960 + dy), (845 + wob, 934 + dy), (845 + wob, 986 + dy)], fill=RED)

R = Reel("Trending_20261219", "xray", LINES, tone="bright", seed=1219, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 222, 30), bg=(28, 16, 50, 230), font="xb", who_fg=(255, 222, 30),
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
