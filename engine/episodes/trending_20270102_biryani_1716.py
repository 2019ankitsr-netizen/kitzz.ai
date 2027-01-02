"""Trending Today · Fan Buzz (Reel A) · Sat 2 Jan 2027 · posts 6:13 PM IST · "हर मिनट 1,716 बिरयानी! 31 की रात, India!"
Pop Comic (Hindi-first). What India ordered on New Year's Eve (31 Dec 2026).
Facts (verified, Business Standard 1 Jan 2027 "India rings in 2027 with record food orders" + Udayavani 1 Jan 2027):
- One food-delivery app peaked at 1,716 biryani orders per minute, up from 1,336 last year (BS + Udayavani)
- Same app: 19,718 salad orders ("the resolution people are fighting bravely, but they're outnumbered") (Udayavani)
- One delivery group (food app + quick-commerce app): over 11 million (1.1 crore) orders on 31 Dec,
  its biggest day ever by order count (BS + Udayavani)
No brand names / logos on screen; drawn biryani handi, salad bowl, delivery bags, clock. No faces.
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
Usage: python3 episodes/trending_20270102_biryani_1716.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.6"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "हर मिनट, सत्रह सौ सोलह बिरयानी! इकतीस की रात, इंडिया!",
         "हर मिनट 1,716 बिरयानी! 31 की रात, India!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। एक फ़ूड ऐप पर, हर मिनट, सत्रह सौ सोलह बिरयानी। पिछले साल, तेरह सौ छत्तीस थी!",
         "1. 1,716 बिरयानी/मिनट · पिछले साल 1,336", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, पूरी लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। उसी ऐप पर सलाद? सिर्फ़, उन्नीस हज़ार। डाइट वाले, हार गए!",
         "2. सलाद? बस 19,718 · डाइट वाले हार गए!", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। एक ही डिलीवरी ग्रुप पर, एक रात में, एक करोड़ दस लाख ऑर्डर!",
         "3. एक रात, एक ग्रुप: 1.1 करोड़+ ऑर्डर!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जिसने इकतीस को बिरयानी खाई, और एक से, डाइट शुरू की!",
         "उस दोस्त को भेजो: 31 को बिरयानी, 1 से डाइट!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "तो बताओ, हर मिनट, कितनी बिरयानी?", "तो… हर मिनट कितनी बिरयानी?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# saffron-red halftone comic page with dark maroon hems (vs 31 Dec midnight blue / 29 Dec lilac / 27 Dec mint)
PAGE, DOT = (214, 74, 38), (232, 100, 56)
YEL, RED, CYAN, INK, WHITE = (255, 210, 30), (200, 30, 40), (40, 190, 230), (14, 14, 22), (255, 255, 255)
PINK, GREEN, GREY, BLUE, ORNG, PURP, GOLD = (255, 120, 160), (40, 150, 80), (175, 175, 182), (60, 110, 230), (255, 150, 40), (120, 70, 200), (245, 185, 40)
CREAM, RICE, POT, LEAF = (255, 244, 214), (255, 236, 170), (150, 80, 40), (90, 180, 70)
POINTS = [("1", "1,716 बिरयानी हर मिनट", YEL), ("2", "सलाद: बस 19,718", GREEN), ("3", "1.1 करोड़+ ऑर्डर, एक रात", CYAN)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    import random
    rnd = random.Random(102)
    for y0, y1 in ((0, 230), (1700, H)):
        d.rectangle((0, y0, W, y1), fill=(90, 20, 24))
        for _ in range(60):
            x, y = rnd.randint(0, W), rnd.randint(y0 + 10, y1 - 10)
            col = rnd.choice([GOLD, YEL, WHITE, ORNG])
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=col)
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

def handi(d, cx, by, s=1.0, t=0.0):
    """Original drawn biryani pot: round clay handi, rice mound, steam curls."""
    w = 150 * s
    d.ellipse((cx - w + 8, by - 1.5 * w + 10, cx + w + 8, by + 10), fill=INK)
    d.ellipse((cx - w, by - 1.5 * w, cx + w, by), fill=POT, outline=INK, width=6)
    d.rectangle((cx - w * .8, by - 1.45 * w, cx + w * .8, by - 1.25 * w), fill=(120, 60, 30), outline=INK, width=5)
    # rice mound
    d.chord((cx - w * .78, by - 1.75 * w, cx + w * .78, by - 1.05 * w), 180, 360, fill=RICE, outline=INK, width=5)
    for i in range(7):
        gx = cx - w * .5 + i * w * .16; gy = by - 1.52 * w + (i % 2) * 10 * s
        d.ellipse((gx, gy, gx + 14 * s, gy + 7 * s), fill=ORNG)
    # steam
    for j in range(3):
        sx = cx - w * .4 + j * w * .4
        pts = [(sx + 14 * s * math.sin(t * 5 + j + k * .9), by - 1.8 * w - k * 18 * s) for k in range(6)]
        d.line(pts, fill=WHITE, width=int(7 * s) + 1)
    d.ellipse((cx - w * .35, by - w * .8, cx + w * .35, by - w * .45), fill=(180, 100, 50))

def salad(d, cx, cy, s=1.0):
    w = 140 * s
    d.chord((cx - w + 8, cy - w * .6 + 10, cx + w + 8, cy + w * .9 + 10), 0, 180, fill=INK)
    for i, col in enumerate((LEAF, (60, 150, 60), (230, 60, 50), LEAF, (250, 200, 60))):
        x = cx - w * .7 + i * w * .35
        d.ellipse((x - 34 * s, cy - 52 * s, x + 34 * s, cy + 10 * s), fill=col, outline=INK, width=4)
    d.chord((cx - w, cy - w * .6, cx + w, cy + w * .9), 0, 180, fill=WHITE, outline=INK, width=6)

def bag(d, x, y, s=1.0, col=ORNG):
    w, h = 120 * s, 130 * s
    d.rectangle((x + 8, y + 10, x + w + 8, y + h + 10), fill=INK)
    d.rectangle((x, y, x + w, y + h), fill=col, outline=INK, width=5)
    d.arc((x + w * .25, y - h * .35, x + w * .75, y + h * .25), 180, 360, fill=INK, width=6)
    d.rectangle((x + w * .3, y + h * .45, x + w * .7, y + h * .65), fill=WHITE, outline=INK, width=3)

def clock(d, cx, cy, r, t):
    d.ellipse((cx - r + 8, cy - r + 10, cx + r + 8, cy + r + 10), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE, outline=INK, width=6)
    for i in range(12):
        a = i * math.pi / 6
        d.line((cx + .8 * r * math.sin(a), cy - .8 * r * math.cos(a), cx + .92 * r * math.sin(a), cy - .92 * r * math.cos(a)), fill=INK, width=4)
    am = t * 6.0
    d.line((cx, cy, cx, cy - .55 * r), fill=INK, width=9)
    d.line((cx, cy, cx + .8 * r * math.sin(am), cy - .8 * r * math.cos(am)), fill=RED, width=6)
    d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=INK)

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
    panel(d, (90, 380, 900, 1040), CREAM)
    burst(d, 330, 540, 200, YEL, eback((t - h0) / .3), rot=t * .3)
    fx.count_up(fr, t, h0 + .02, 1716, (150, 445), size=150, col=RED, dur=.5, fmt="{:,}", font=BK)
    if t > h0 + .2: fr.text((560, 480), "हर मिनट!", HB(74), INK, stroke=6, stroke_fill=WHITE)
    if t > h0 + .3:
        handi(d, 280, 960, .8, t)
        fr.text((470, 760), "बिरयानी,", HB(64), INK)
        fr.text((470, 840), "31 की रात", HB(64), RED)
    fx.verdict_pill(fr, t, h0 + .6, "India!", (470, 935), size=60, bg=(INK if loop else RED), fg=(YEL if loop else WHITE), font=HB)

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
        dy = bigcard(fr, d, t, t0, 0, y0=380, y1=1040, col=CREAM)
        fr.text((260, 400 + dy), "हर मिनट बिरयानी", HB(56), INK)
        if dy < 5:
            handi(d, 300, 990, .85, t)
            clock(d, 740, 600, 95, t)
            if t > t0 + dur * .3:
                fx.count_up(fr, t, t0 + dur * .3, 1716, (520, 720), size=110, col=RED, dur=.4, fmt="{:,}", font=BK)
            if t > t0 + dur * .65:
                fx.verdict_pill(fr, t, t0 + dur * .65, "पिछले साल: 1,336", (500, 880), size=48, bg=INK, fg=YEL, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "1,716 / मिनट", HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040, col=CREAM)
        fr.text((260, 500 + dy), "और सलाद?", HB(56), INK)
        if dy < 5:
            salad(d, 290, 800, .95)
            fx.count_up(fr, t, t0 + .3, 19718, (470, 620), size=96, col=GREEN, dur=.45, fmt="{:,}", font=BK)
            if t > t0 + .5: fr.text((480, 740), "बस इतने!", HB(56), INK)
            if t > t0 + dur * .6:
                fx.verdict_pill(fr, t, t0 + dur * .6, "डाइट वाले हार गए!", (440, 850), size=48, bg=RED, fg=WHITE, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "एक रात, एक ग्रुप", HB(56), INK)
        if dy < 5:
            for j in range(5):
                k = eback(min(1, max(0, (t - t0 - .15 - j * .08) / .3)))
                if k > 0: bag(d, 130 + j * 150, 880 + (1 - k) * 60, .9, (ORNG, YEL, CYAN, PINK, ORNG)[j])
            if t > t0 + .3:
                fx.slam_word(fr, t, t0 + .3, "1.1 करोड़+", (130, 705), size=104, col=RED, frm=220, font=HB)
            if t > t0 + .6: fr.text((640, 745), "ऑर्डर!", HB(64), INK)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 1,716/मिनट · 19,718 सलाद · 1.1 करोड़"; f = HB(40); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 397), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(54), RED)
        fr.text((120, 870 + dy), "31 को बिरयानी,", HB(52), INK)
        fr.text((120, 940 + dy), "1 से डाइट!", HB(52), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 800 + dy, 850 + wob, 800 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 800 + dy), (845 + wob, 774 + dy), (845 + wob, 826 + dy)], fill=RED)

R = Reel("Trending_20270102", "swiss", LINES, tone="bright", seed=102, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 30), bg=(70, 14, 18, 235), font="xb", who_fg=(255, 210, 30),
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
