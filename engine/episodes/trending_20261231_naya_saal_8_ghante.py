"""Trending Today · Fan Buzz (Reel A) · Thu 31 Dec 2026 · posts 6:13 PM IST · "आज 3:30 PM नया साल? India से 8.5 घंटे पहले!"
Pop Comic (Hindi-first). New Year's Eve: who enters 2027 first, India's own first/last sunrise, and the 26-hour New Year.
Facts (verified):
- Kiritimati (Kiribati, UTC+14) enters 2027 at 3:30 PM IST on 31 Dec = 8.5 h before India (timeanddate.com
  "When Year 2027 Starts"; UTC+14 midnight = 10:00 UTC = 15:30 IST)
- Last: Baker / Howland Island (UTC-12) at 5:30 PM IST on 1 Jan (timeanddate) -> 26 hours from first to last
- 1 Jan 2027 sunrise: Dong, Arunachal ~5:53 AM; Guhar Moti, Kutch ~7:38 AM; gap 1 h 45 min, same IST
  (Business Today 28 Nov 2026; OdishaBytes)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
Original drawings only: clock faces, island with palm, mountains + sun, globe band. No logos, no faces.
Usage: python3 episodes/trending_20261231_naya_saal_8_ghante.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.65"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "आज दोपहर, साढ़े तीन बजे, नया साल? इंडिया से, साढ़े आठ घंटे पहले!",
         "आज 3:30 PM नया साल? India से 8.5 घंटे पहले!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। किरिबाती का द्वीप, आज साढ़े तीन बजे ही, दो हज़ार सत्ताईस में!",
         "1. Kiribati: आज 3:30 PM (IST) पर ही 2027!", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, पूरी लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। इंडिया का पहला सूरज, अरुणाचल के डोंग में, पाँच तिरेपन पर। कच्छ में, सात अड़तीस!",
         "2. पहला सूरज: Dong 5:53 · Kutch 7:38", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। आखिरी, बेकर आइलैंड, कल शाम साढ़े पाँच। यानी, छब्बीस घंटे का नया साल!",
         "3. आखिरी: Baker Island, कल 5:30 PM · 26 घंटे!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो बारह बजे, सबसे पहले, हैप्पी न्यू ईयर भेजता है!",
         "उस दोस्त को भेजो जो 12 बजे सबसे पहले wish करता है!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "तो बताओ, नया साल, सबसे पहले, कहाँ?", "तो… नया साल सबसे पहले कहाँ?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# midnight-blue halftone comic page with gold confetti hems (vs 29 Dec lilac / 27 Dec mint / 25 Dec saffron-cream)
PAGE, DOT = (30, 36, 82), (46, 54, 112)
YEL, RED, CYAN, INK, WHITE = (255, 210, 30), (225, 40, 50), (40, 190, 230), (14, 14, 22), (255, 255, 255)
PINK, GREEN, GREY, BLUE, ORNG, PURP, GOLD = (255, 120, 160), (40, 150, 80), (175, 175, 182), (60, 110, 230), (255, 150, 40), (120, 70, 200), (245, 185, 40)
SEA, SAND, SKY = (40, 150, 210), (245, 215, 140), (255, 236, 200)
POINTS = [("1", "Kiribati: आज 3:30 PM", CYAN), ("2", "पहला सूरज: Dong 5:53", ORNG), ("3", "आखिरी: Baker, 26 घंटे", PINK)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    import random
    rnd = random.Random(31)
    for y0, y1 in ((0, 230), (1700, H)):
        d.rectangle((0, y0, W, y1), fill=(18, 20, 50))
        for _ in range(70):
            x, y = rnd.randint(0, W), rnd.randint(y0 + 10, y1 - 10)
            col = rnd.choice([GOLD, PINK, CYAN, WHITE])
            a = rnd.random() * math.pi
            d.line((x, y, x + 22 * math.cos(a), y + 22 * math.sin(a)), fill=col, width=8)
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

def clock(fr, d, cx, cy, r, hh, mm, label=None, col=WHITE):
    d.ellipse((cx - r + 8, cy - r + 10, cx + r + 8, cy + r + 10), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=7)
    for i in range(12):
        a = i * math.pi / 6
        d.line((cx + .8 * r * math.sin(a), cy - .8 * r * math.cos(a), cx + .92 * r * math.sin(a), cy - .92 * r * math.cos(a)), fill=INK, width=5)
    ah = (hh % 12 + mm / 60) * math.pi / 6; am = mm * math.pi / 30
    d.line((cx, cy, cx + .5 * r * math.sin(ah), cy - .5 * r * math.cos(ah)), fill=INK, width=11)
    d.line((cx, cy, cx + .78 * r * math.sin(am), cy - .78 * r * math.cos(am)), fill=RED, width=7)
    d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=INK)
    if label: fr.text((cx, cy + r + 40), label, HB(46), INK, anchor="mm")

def island(d, cx, by, k=1.0):
    if k <= 0: return
    d.ellipse((cx - 170 * k, by - 40 * k, cx + 170 * k, by + 40 * k), fill=SAND, outline=INK, width=6)
    # palm
    d.line((cx - 10, by - 10, cx + 20, by - 170 * k), fill=(120, 80, 40), width=16)
    for a in (-2.6, -2.0, -1.2, -0.5):
        x2, y2 = cx + 20 + 110 * k * math.cos(a), by - 170 * k + 70 * k * math.sin(a) + 40 * k
        d.line((cx + 20, by - 170 * k, x2, y2), fill=GREEN, width=18)

def mountains(d, x0, by, w, sun_k, sun_col=ORNG):
    sx, sy = x0 + w * .62, by - 120 - 80 * sun_k
    r = 60
    d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=sun_col, outline=INK, width=6)
    for i in range(10):
        a = i * math.pi / 5
        d.line((sx + 75 * math.cos(a), sy + 75 * math.sin(a), sx + 100 * math.cos(a), sy + 100 * math.sin(a)), fill=sun_col, width=8)
    pts = [(x0, by), (x0 + w * .25, by - 190), (x0 + w * .45, by - 80), (x0 + w * .7, by - 230), (x0 + w, by - 60), (x0 + w, by)]
    d.polygon(pts, fill=(90, 130, 110), outline=INK)
    d.line(pts + [pts[0]], fill=INK, width=6)
    d.polygon([(x0 + w * .62, by - 175), (x0 + w * .7, by - 230), (x0 + w * .78, by - 172)], fill=WHITE, outline=INK)

def header(fr, d, idx):
    d.rectangle((90, 288, 480, 346), fill=YEL); fr.text((108, 292), "TRENDING TODAY", F("xb", 38), INK)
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

def bigcard(fr, d, t, t0, i, y0=640, y1=1040, col=WHITE):
    n, txt, c = POINTS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    panel(d, (90, y0 + dy, 900, y1 + dy), col)
    burst(d, 165, y0 + dy + 80, 70, c, 1, n=10)
    fr.text((165, y0 + dy + 80), n, BK(80), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    panel(d, (90, 380, 900, 1040), SKY)
    burst(d, 300, 560, 190, YEL, eback((t - h0) / .3), rot=t * .3)
    fx.slam_word(fr, t, h0 + .02, "8.5", (140, 455), size=170, col=RED, frm=300, font=BK)
    if t > h0 + .2: fr.text((500, 490), "घंटे पहले!", HB(74), INK, stroke=6, stroke_fill=WHITE)
    if t > h0 + .3:
        clock(fr, d, 250, 840, 110, 3, 30)
        fr.text((390, 760), "आज 3:30 PM", HB(62), INK)
        fr.text((390, 840), "नया साल?", HB(62), RED)
    fx.verdict_pill(fr, t, h0 + .7, "India से पहले!", (390, 930), size=56, bg=(INK if loop else RED), fg=(YEL if loop else WHITE), font=HB)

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
        dy = bigcard(fr, d, t, t0, 0, y0=380, y1=1040, col=SKY)
        fr.text((260, 400 + dy), "सबसे पहले 2027", HB(56), INK)
        if dy < 5:
            # sea band + island
            d.rectangle((97, 900, 893, 1033), fill=SEA)
            island(d, 300, 910, eout(min(1, (t - t0 - .1) / .4)))
            fr.text((180, 960), "Kiribati", F("xb", 50), WHITE)
            clock(fr, d, 700, 640, 105, 3, 30)
            if t > t0 + dur * .4:
                fx.verdict_pill(fr, t, t0 + dur * .4, "आज 3:30 PM", (520, 790), size=54, bg=INK, fg=YEL, font=HB)
            if t > t0 + dur * .65:
                fx.slam_word(fr, t, t0 + dur * .65, "2027!", (130, 490), size=110, col=RED, frm=200, font=BK)
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "Kiribati: 3:30 PM", HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040, col=SKY)
        fr.text((260, 500 + dy), "India में ही फ़र्क", HB(56), INK)
        if dy < 5:
            k = ease(min(1, (t - t0 - .1) / .6))
            mountains(d, 97, 1033, 796, k)
            # two time tags
            if t > t0 + .3:
                fx.verdict_pill(fr, t, t0 + .3, "Dong (अरुणाचल) 5:53", (130, 600), size=48, bg=ORNG, fg=INK, font=HB)
            if t > t0 + dur * .55:
                fx.verdict_pill(fr, t, t0 + dur * .55, "Kutch (गुजरात) 7:38", (130, 690), size=48, bg=WHITE, fg=INK, font=HB)
            if t > t0 + dur * .75:
                fx.verdict_pill(fr, t, t0 + dur * .75, "1 घंटा 45 मिनट!", (130, 780), size=54, bg=RED, fg=WHITE, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "सबसे आखिर में", HB(56), INK)
        if dy < 5:
            # 26-hour bar: Kiribati -> India -> Baker
            bx0, bx1, by = 130, 860, 810
            k = eout(min(1, (t - t0 - .2) / .8))
            d.rectangle((bx0 + 8, by + 10, bx1 + 8, by + 70), fill=INK)
            d.rectangle((bx0, by, bx1, by + 60), fill=WHITE, outline=INK, width=5)
            d.rectangle((bx0 + 5, by + 5, bx0 + 5 + (bx1 - bx0 - 10) * k, by + 55), fill=PINK)
            for frac, lab in ((0, "Kiribati"), (8.5 / 26, "India"), (1, "Baker")):
                x = bx0 + (bx1 - bx0) * frac
                if k >= frac - .01:
                    d.line((x, by - 20, x, by + 80), fill=INK, width=6)
                    fr.text((min(max(x, 190), 800), by + 100), lab, F("xb", 38), INK, anchor="mm")
            fx.count_up(fr, t, t0 + .3, 26, (250, 662), size=100, col=RED, dur=.6, font=BK)
            if t > t0 + .4: fr.text((410, 682), "घंटे का नया साल!", HB(56), INK)
            if t > t0 + dur * .6:
                fx.verdict_pill(fr, t, t0 + dur * .6, "Baker: कल 5:30 PM", (130, 958), size=48, bg=INK, fg=YEL, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 3:30 PM · 5:53 AM · 26 घंटे"; f = HB(44); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 394), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(54), RED)
        fr.text((120, 870 + dy), "जो 12 बजे सबसे पहले", HB(52), INK)
        fr.text((120, 940 + dy), "wish करता है!", HB(52), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 800 + dy, 850 + wob, 800 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 800 + dy), (845 + wob, 774 + dy), (845 + wob, 826 + dy)], fill=RED)

R = Reel("Trending_20261231", "festive", LINES, tone="bright", seed=1231, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 30), bg=(14, 18, 56, 235), font="xb", who_fg=(255, 210, 30),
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
    st = [0.2, 0.5, 0.9, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.4 for L in LINES] + [L.t1 - .3 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
