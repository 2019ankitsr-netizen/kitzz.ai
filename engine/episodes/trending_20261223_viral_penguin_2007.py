"""Trending Today · Fan Buzz (Reel A) · Wed 23 Dec 2026 · posts 6:13 PM IST · "2026 का सबसे वायरल मीम? 2007 का पेंगुइन!" — Pop Comic (Hindi-first).
Year-ender: Instagram trends that ruled 2026 (Aaj Tak, 22 Dec 2026, "1980 में कैसे दिखते थे और अकेला पेंगुइन..."):
- Nihilist Penguin: lone penguin walking away toward the mountains, from Werner Herzog's 2007 documentary
  "Encounters at the End of the World"; went viral Jan 2026 (Know Your Meme; TBS News; The News "2026's biggest viral meme");
  people used it for office stress / wanting time alone (Aaj Tak)
- "6-7": nonsense slang + hand gesture; Dictionary.com Word of the Year 2025 "67" (CBS News; Smithsonian)
- AI 80s look: ChatGPT / Gemini prompts turning photos into 1980s portraits, Sept 2026; Indian ministers, politicians and
  film stars joined (Business Today 9 Sep 2026; India TV 10 Sep 2026; Gulf News)
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
Original drawings only: a generic cartoon penguin, mountains, hands, a faceless polaroid. No film frames, no faces, no
app logos, no celebrity names on screen.
Usage: python3 episodes/trending_20261223_viral_penguin_2007.py OUT_DIR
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
    Line(V, "दो हज़ार छब्बीस का, सबसे वायरल मीम? दो हज़ार सात का, एक पेंगुइन!",
         "2026 का सबसे वायरल मीम? 2007 का एक पेंगुइन!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। अकेला पेंगुइन, पहाड़ की तरफ़। ऑफ़िस वालों का, फ़ेवरेट मूड!",
         "1. अकेला पेंगुइन, पहाड़ की तरफ़ · ऑफ़िस वालों का मूड", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। सिक्स सेवन! मतलब किसी को नहीं पता, फिर भी, वर्ड ऑफ़ द ईयर!",
         "2. 6-7! मतलब किसी को नहीं पता · फिर भी Word of the Year", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। ए आई से, अस्सी के दशक वाली फ़ोटो! नेता से स्टार तक, सबने बनाई।",
         "3. AI से 80s वाली फ़ोटो · नेता से स्टार तक, सबने बनाई", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो हर ट्रेंड पे, रील बनाता है!",
         "उस दोस्त को भेजो जो हर ट्रेंड पे रील बनाता है!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "तो, दो हज़ार छब्बीस का, सबसे वायरल मीम?", "तो, 2026 का सबसे वायरल मीम?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# ice-blue halftone comic page (new vs 21 Dec teal / 19 Dec lilac / 17 Dec lemon)
PAGE, DOT = (214, 234, 250), (190, 218, 242)
YEL, RED, CYAN, INK, WHITE = (255, 222, 30), (225, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, ORNG, PURP = (255, 120, 160), (40, 170, 90), (175, 175, 182), (60, 110, 230), (255, 150, 40), (120, 70, 200)
SNOW, ROCK = (250, 252, 255), (120, 130, 150)
POINTS = [("1", "अकेला पेंगुइन (2007)", YEL), ("2", "6-7: Word of the Year", PINK), ("3", "AI वाली 80s फ़ोटो", ORNG)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    # snowy ground below the safe zone (background only)
    d.rectangle((0, 1700, W, H), fill=(235, 244, 252))
    for x in range(0, W, 120): d.ellipse((x - 40, 1680, x + 100, 1730), fill=(235, 244, 252))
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

def mountains(d, x0, y0, x1, y1):
    w = x1 - x0; h = y1 - y0
    peaks = [(.0, .55), (.22, .1), (.42, .45), (.62, .0), (.85, .4), (1, .3)]
    pts = [(x0, y1)] + [(x0 + w * px, y0 + h * py) for px, py in peaks] + [(x1, y1)]
    d.polygon(pts, fill=ROCK, outline=INK)
    for (ax, ay) in [(.22, .1), (.62, .0)]:
        cx, cy = x0 + w * ax, y0 + h * ay
        d.polygon([(cx, cy), (cx - 50, cy + 70), (cx - 15, cy + 55), (cx + 10, cy + 75), (cx + 45, cy + 60)], fill=SNOW, outline=INK)
    d.line(pts[1:-1], fill=INK, width=6)

def penguin(d, cx, cy, s=1.0, t=0.0, walk=True, face_away=True):
    """generic cartoon penguin (original), seen from behind walking away"""
    bob = abs(math.sin(t * 7)) * 8 * s if walk else 0
    lean = math.sin(t * 7) * 6 * s if walk else 0
    cy -= bob
    # feet
    for k, fx_ in ((-1, -28), (1, 28)):
        ph = math.sin(t * 7 + (0 if k < 0 else math.pi)) * 10 * s if walk else 0
        d.ellipse((cx + fx_ * s - 26 * s, cy + 108 * s + ph, cx + fx_ * s + 26 * s, cy + 132 * s + ph), fill=ORNG, outline=INK, width=4)
    # body
    d.ellipse((cx - 80 * s + 8 + lean, cy - 100 * s + 10, cx + 80 * s + 8 + lean, cy + 125 * s + 10), fill=(60, 80, 110))
    d.ellipse((cx - 80 * s + lean, cy - 100 * s, cx + 80 * s + lean, cy + 125 * s), fill=(28, 30, 40), outline=INK, width=6)
    if not face_away:
        d.ellipse((cx - 52 * s + lean, cy - 40 * s, cx + 52 * s + lean, cy + 115 * s), fill=WHITE)
    # head
    d.ellipse((cx - 55 * s + lean, cy - 170 * s, cx + 55 * s + lean, cy - 60 * s), fill=(28, 30, 40), outline=INK, width=6)
    if not face_away:
        d.ellipse((cx - 25 * s + lean, cy - 135 * s, cx - 5 * s + lean, cy - 115 * s), fill=WHITE)
        d.polygon([(cx - 14 * s + lean, cy - 100 * s), (cx + 14 * s + lean, cy - 100 * s), (cx + lean, cy - 78 * s)], fill=ORNG)
    # flippers
    sw = math.sin(t * 7) * 10 * s if walk else 0
    d.polygon([(cx - 78 * s + lean, cy - 40 * s), (cx - 115 * s + lean, cy + 50 * s + sw), (cx - 72 * s + lean, cy + 30 * s)], fill=(28, 30, 40), outline=INK)
    d.polygon([(cx + 78 * s + lean, cy - 40 * s), (cx + 115 * s + lean, cy + 50 * s - sw), (cx + 72 * s + lean, cy + 30 * s)], fill=(28, 30, 40), outline=INK)

def hand(d, cx, cy, s, up, col=(250, 200, 160)):
    """simple open palm (cartoon), moving up or down"""
    d.rounded_rectangle((cx - 50 * s, cy - 40 * s, cx + 50 * s, cy + 60 * s), int(30 * s), fill=col, outline=INK, width=5)
    for i in range(4):
        x = cx - 42 * s + i * 28 * s
        d.rounded_rectangle((x, cy - 100 * s, x + 22 * s, cy - 20 * s), int(11 * s), fill=col, outline=INK, width=4)
    d.rounded_rectangle((cx + 40 * s, cy - 10 * s, cx + 85 * s, cy + 20 * s), int(14 * s), fill=col, outline=INK, width=4)
    ay = cy - 160 * s if up else cy + 120 * s
    d.line((cx, cy + (-120 if up else 80) * s, cx, ay), fill=RED, width=10)
    tip = -1 if up else 1
    d.polygon([(cx, ay + tip * 30), (cx - 24, ay), (cx + 24, ay)], fill=RED)

def polaroid(fr, d, x, y, s=1.0, k=1.0):
    """faceless retro portrait card"""
    w, h = 300 * s, 360 * s
    d.rectangle((x + 10, y + 12, x + w + 10, y + h + 12), fill=INK)
    d.rectangle((x, y, x + w, y + h), fill=WHITE, outline=INK, width=6)
    ix0, iy0, ix1, iy1 = x + 22 * s, y + 22 * s, x + w - 22 * s, y + h - 80 * s
    for i in range(int(iy1 - iy0)):
        a = i / (iy1 - iy0)
        c = (int(255 - 60 * a), int(140 + 40 * a), int(90 + 110 * a))
        d.line((ix0, iy0 + i, ix1, iy0 + i), fill=c)
    cx = (ix0 + ix1) / 2
    d.ellipse((cx - 95 * s, iy0 + 30 * s, cx + 95 * s, iy0 + 150 * s), fill=(60, 30, 30))   # big 80s hair
    d.ellipse((cx - 55 * s, iy0 + 55 * s, cx + 55 * s, iy0 + 165 * s), fill=(150, 100, 80))  # faceless head
    d.rounded_rectangle((cx - 100 * s, iy0 + 170 * s, cx + 100 * s, iy1), int(30 * s), fill=(90, 60, 160))
    fr.text((x + w / 2, y + h - 40 * s), "1980s", BK(int(50 * s)), INK, anchor="mm")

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
    panel(d, (90, 380, 900, 1040), (232, 244, 255))
    mountains(d, 100, 620, 890, 900)
    d.rectangle((97, 900, 893, 1033), fill=SNOW)
    walk_x = 560 + min(1.5, max(0, t - h0)) * 40
    penguin(d, walk_x, 860, .62, t=t)
    burst(d, 310, 565, 200, YEL, eback((t - h0) / .3), rot=t * .3)
    fx.count_up(fr, t, h0 + .02, 2007, (165, 490), size=120, col=RED, dur=.45, font=BK)
    if loop:
        fx.verdict_pill(fr, t, h0 + .2, "2026 का सबसे वायरल मीम?", (110, 960), size=52, bg=INK, fg=YEL, font=HB)
    else:
        if t > h0 + .25: fr.text((300, 800), "का पेंगुइन", HB(64), INK, anchor="mm", stroke=7, stroke_fill=WHITE)
        fx.verdict_pill(fr, t, h0 + .45, "2026 का सबसे वायरल मीम?", (110, 960), size=52, bg=RED, fg=WHITE, font=HB)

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
        fr.text((260, 400 + dy), "अकेला पेंगुइन", HB(60), INK)
        if dy < 5:
            mountains(d, 100, 560, 890, 820)
            d.rectangle((97, 820, 893, 1033), fill=SNOW)
            # the flock stays behind, one walks off
            for j, px in enumerate((180, 260, 340)):
                penguin(d, px, 870, .36, t=0, walk=False, face_away=False)
            penguin(d, 520 + (t - t0) * 70, 860, .5, t=t)
            if t > t0 + dur * .5:
                fx.verdict_pill(fr, t, t0 + dur * .5, "ऑफ़िस वालों का मूड!", (110, 950), size=52, bg=INK, fg=YEL, font=HB)
            if t > t0 + .6: fr.text((600, 500), "2007 की फ़िल्म", HB(44), INK, stroke=4, stroke_fill=WHITE)
    elif tag == "nudge":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, POINTS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), "अकेला पेंगुइन", HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=480, y1=1040)
        fr.text((260, 500 + dy), "मतलब? किसी को नहीं पता", HB(52), INK)
        if dy < 5:
            ph = math.sin(t * 9)
            burst(d, 330, 720, 130, PINK, eback((t - t0 - .1) / .3), n=12, rot=t * .3)
            if t > t0 + .15: fr.text((330, 720), "6-7", BK(130), INK, anchor="mm", stroke=6, stroke_fill=WHITE)
            if t > t0 + .3:
                hand(d, 640, 700 + ph * 30, .7, up=ph > 0)
                hand(d, 800, 700 - ph * 30, .7, up=ph <= 0)
            if t > t0 + dur * .55:
                fx.verdict_pill(fr, t, t0 + dur * .55, "फिर भी Word of the Year!", (110, 905), size=52, bg=RED, fg=WHITE, font=HB)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=560, y1=1040)
        fr.text((260, 580 + dy), "AI फ़ोटो ट्रेंड", HB(56), INK)
        if dy < 5:
            k = eback(min(1, (t - t0 - .1) / .35))
            if k > .2: polaroid(fr, d, 140, 670 + (1 - k) * 100, .85)
            if t > t0 + .4:
                kk = eback(min(1, (t - t0 - .4) / .3)); x = 480 + (1 - kk) * 300
                d.rounded_rectangle((x + 6, 707, x + 406, 787), 18, fill=INK)
                d.rounded_rectangle((x, 700, x + 400, 780), 18, fill=YEL, outline=INK, width=5)
                fr.text((x + 24, 740), "सितंबर 2026", HB(46), INK, anchor="lm")
            if t > t0 + dur * .5:
                fx.verdict_pill(fr, t, t0 + dur * .5, "नेता से स्टार तक!", (480, 830), size=48, bg=RED, fg=WHITE, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: पेंगुइन · 6-7 · 80s फ़ोटो"; f = HB(44); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 393), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(56), RED)
        fr.text((120, 870 + dy), "जो हर ट्रेंड पे", HB(52), INK)
        fr.text((120, 940 + dy), "रील बनाता है!", HB(52), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 960 + dy, 850 + wob, 960 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 960 + dy), (845 + wob, 934 + dy), (845 + wob, 986 + dy)], fill=RED)

R = Reel("Trending_20261223", "xray", LINES, tone="bright", seed=1223, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 222, 30), bg=(16, 40, 80, 230), font="xb", who_fg=(255, 222, 30),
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
