"""Trending Today · Kaam Ki Khabar (Reel B) · Sat 12 Dec 2026 · posts 3:43 PM IST · Pop Comic (Hindi).
"कल CTET, 14 से UGC NET! गेट पर ये गलती मत करना" — exam-day checklist for this weekend / next week.
Facts (verified):
- CTET December 2026: 12 and 13 Dec 2026, nationwide (Business Standard 10 Dec 2026; Testbook "CTET Dec 2026 admit card out")
  Paper II 9:30 AM-12 noon, report 7:30-9:30, gate closes 9:30 AM; Paper I 2:30-5 PM, report 12:30-2:30, gate closes 2:30 PM (Business Standard)
  carry: printed admit card in a clear plastic pouch, one valid photo ID, blue/black ballpoint pen (Business Standard);
  banned: phones, smart watches, calculators, Bluetooth devices, earphones, bags, wallets, purses (Testbook)
  full-sleeve / winter clothing or religious attire -> arrive early for extra checks (Business Standard)
- UGC NET December 2026: 14-18 Dec and 21 Dec 2026, CBT, Shift 1 9 AM-12 noon, Shift 2 3-6 PM; reporting time on the hall ticket;
  printed admit card mandatory; 8,55,405 paid the fee (Deccan Herald, UGC NET Dec 2026 admit card released)
Pop Comic: drawn generic admit card, ID card, clocks, gate, phone/watch/bag crossed out; no exam-body logos or real UI.
Usage: python3 episodes/trending_20261212_b_ctet_kal.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.38"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "कल सी टेट, और परसों से, यू जी सी नेट! गेट पर, ये गलती मत करना।",
         "कल CTET, 14 से UGC NET! गेट पर ये गलती मत करना", lang="hi", tag="hook", sfx="hit", gap=.18),
    Line(V, "जिसका पेपर है, उसे ज़रूर दिखाओ।", "जिसका पेपर है, उसे ज़रूर दिखाओ",
         lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। एडमिट कार्ड का प्रिंट, साफ़ पाउच में। और ओरिजिनल फ़ोटो आई डी।",
         "1. Admit card का प्रिंट, साफ़ पाउच में + ओरिजिनल फ़ोटो ID", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, गेट का टाइम आ रहा है।", "सेव कर लो, गेट का टाइम आ रहा है", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। सी टेट गेट बंद। पेपर टू, सुबह साढ़े नौ बजे। पेपर वन, दोपहर ढाई बजे। फिर एंट्री नहीं।",
         "2. CTET गेट बंद: पेपर 2 = 9:30 AM · पेपर 1 = 2:30 PM", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। फ़ोन, स्मार्टवॉच, बैग, पर्स, सब घर पर। पेन, नीला या काला।",
         "3. फ़ोन, स्मार्टवॉच, बैग, पर्स घर पर · पेन: नीला या काला", lang="hi", tag="t3", sfx="pop"),
    Line(V, "यू जी सी नेट, चौदह से अठारह, और इक्कीस दिसंबर। शिफ़्ट नौ, और तीन बजे। टाइम, एडमिट कार्ड पर।",
         "UGC NET: 14-18 और 21 दिसंबर · शिफ़्ट 9 AM / 3 PM · टाइम admit card पर", lang="hi", tag="net", sfx="pop"),
    Line(V, "पूरी बाजू, या धार्मिक पहनावा? जल्दी पहुँचो, चेकिंग लंबी है।",
         "पूरी बाजू या धार्मिक पहनावा? जल्दी पहुँचो, चेकिंग लंबी है", lang="hi", tag="tip", sfx="hit"),
    Line(V, "उस दोस्त को भेजो, जिसका कल पेपर है, और जो हमेशा, आख़िरी मिनट पर निकलता है!",
         "उस दोस्त को भेजो जिसका कल पेपर है और जो आख़िरी मिनट पर निकलता है!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि कल, सी टेट है!", "क्योंकि कल… CTET है!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# pale peach halftone comic page (new vs 11 Dec lime / 9 Dec sky-blue / 7 Dec orange)
PAGE, DOT = (255, 214, 186), (246, 194, 160)
YEL, RED, CYAN, INK, WHITE = (255, 222, 30), (225, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, PURPLE = (255, 120, 160), (40, 170, 90), (175, 175, 182), (60, 110, 230), (150, 90, 220)
TIPS = [("1", "Admit card + फ़ोटो ID", YEL), ("2", "गेट: 9:30 / 2:30", PINK), ("3", "फ़ोन-बैग घर पर", CYAN)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    # pencil stripes at the very bottom (background only)
    for i, x in enumerate(range(-40, W, 120)):
        d.polygon([(x, H), (x + 60, 1700), (x + 120, H)], fill=(255, 196, 60) if i % 2 else (250, 170, 40))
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

def clock(fr, d, cx, cy, r, hh, mm, col=WHITE):
    d.ellipse((cx - r + 8, cy - r + 10, cx + r + 8, cy + r + 10), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=7)
    for i in range(12):
        a = i * math.pi / 6; d.line((cx + .8 * r * math.sin(a), cy - .8 * r * math.cos(a), cx + .9 * r * math.sin(a), cy - .9 * r * math.cos(a)), fill=INK, width=5)
    am = mm / 60 * 2 * math.pi; ah = (hh % 12 + mm / 60) / 12 * 2 * math.pi
    d.line((cx, cy, cx + .72 * r * math.sin(am), cy - .72 * r * math.cos(am)), fill=INK, width=8)
    d.line((cx, cy, cx + .48 * r * math.sin(ah), cy - .48 * r * math.cos(ah)), fill=RED, width=11)
    d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=INK)

def gate(d, x, y, w, h, k):
    """school gate; k = 0 open .. 1 closed"""
    d.rectangle((x - 14, y - 20, x + 6, y + h), fill=INK); d.rectangle((x + w - 6, y - 20, x + w + 14, y + h), fill=INK)
    half = w / 2 * k
    for side in (0, 1):
        x0 = x + 6 if side == 0 else x + w - 6 - half
        if half < 4: continue
        d.rectangle((x0, y, x0 + half, y + h), outline=INK, width=6)
        n = max(1, int(half / 34))
        for j in range(n + 1):
            xx = x0 + j * half / n; d.line((xx, y, xx, y + h), fill=INK, width=5)
        d.line((x0, y + h / 2, x0 + half, y + h / 2), fill=INK, width=6)

def admit_card(fr, d, x, y, s=1.0, pouch=True):
    w, h = 300 * s, 380 * s
    if pouch:
        d.rounded_rectangle((x - 18 * s, y - 30 * s, x + w + 18 * s, y + h + 18 * s), 18, fill=(226, 244, 252), outline=(110, 170, 200), width=5)
        d.line((x - 18 * s, y - 6 * s, x + w + 18 * s, y - 6 * s), fill=(110, 170, 200), width=5)
    d.rectangle((x + 8, y + 10, x + w + 8, y + h + 10), fill=INK)
    d.rectangle((x, y, x + w, y + h), fill=WHITE, outline=INK, width=6)
    d.rectangle((x, y, x + w, y + 60 * s), fill=BLUE, outline=INK, width=6)
    fr.text((x + w / 2, y + 30 * s), "ADMIT CARD", BK(int(34 * s)), WHITE, anchor="mm")
    d.rectangle((x + 20 * s, y + 85 * s, x + 110 * s, y + 195 * s), fill=(230, 230, 236), outline=INK, width=4)
    d.ellipse((x + 45 * s, y + 100 * s, x + 85 * s, y + 140 * s), fill=GREY)
    d.pieslice((x + 32 * s, y + 140 * s, x + 98 * s, y + 210 * s), 180, 360, fill=GREY)
    for j in range(5):
        yy = y + (95 + j * 24) * s; d.line((x + 130 * s, yy, x + (270 - 25 * (j % 2)) * s, yy), fill=GREY, width=7)
    for j in range(4):
        yy = y + (240 + j * 30) * s; d.line((x + 25 * s, yy, x + (275 - 40 * (j % 3)) * s, yy), fill=(200, 200, 208), width=7)

def id_card(fr, d, x, y, s=1.0):
    w, h = 300 * s, 190 * s
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 18, fill=INK)
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=(255, 246, 214), outline=INK, width=6)
    d.ellipse((x + 30 * s, y + 40 * s, x + 100 * s, y + 110 * s), fill=GREY, outline=INK, width=3)
    d.pieslice((x + 20 * s, y + 110 * s, x + 110 * s, y + 200 * s), 180, 360, fill=GREY)
    fr.text((x + 130 * s, y + 30 * s), "PHOTO ID", BK(int(36 * s)), INK)
    for j in range(3):
        yy = y + (95 + j * 28) * s; d.line((x + 130 * s, yy, x + (270 - 30 * j) * s, yy), fill=GREY, width=7)

def phone(d, cx, cy, s=1.0):
    d.rounded_rectangle((cx - 50 * s, cy - 90 * s, cx + 50 * s, cy + 90 * s), 18, fill=INK)
    d.rounded_rectangle((cx - 40 * s, cy - 72 * s, cx + 40 * s, cy + 66 * s), 8, fill=CYAN)

def watch(d, cx, cy, s=1.0):
    d.rectangle((cx - 26 * s, cy - 90 * s, cx + 26 * s, cy + 90 * s), fill=GREY, outline=INK, width=5)
    d.rounded_rectangle((cx - 50 * s, cy - 50 * s, cx + 50 * s, cy + 50 * s), 20, fill=INK)
    d.rounded_rectangle((cx - 38 * s, cy - 38 * s, cx + 38 * s, cy + 38 * s), 12, fill=GREEN)

def bag(d, cx, cy, s=1.0):
    d.arc((cx - 40 * s, cy - 110 * s, cx + 40 * s, cy - 30 * s), 180, 360, fill=INK, width=10)
    d.rounded_rectangle((cx - 75 * s, cy - 70 * s, cx + 75 * s, cy + 80 * s), 24, fill=PURPLE, outline=INK, width=6)
    d.rectangle((cx - 45 * s, cy + 5 * s, cx + 45 * s, cy + 55 * s), fill=(190, 140, 240), outline=INK, width=4)

def pen(d, cx, cy, s=1.0, col=BLUE):
    d.polygon([(cx - 120 * s, cy - 14 * s), (cx + 80 * s, cy - 14 * s), (cx + 120 * s, cy), (cx + 80 * s, cy + 14 * s), (cx - 120 * s, cy + 14 * s)],
              fill=col, outline=INK)
    d.rectangle((cx - 120 * s, cy - 14 * s, cx - 80 * s, cy + 14 * s), fill=INK)

def cross(d, t, t0, cx, cy, r):
    fx.strike(d, t, t0, (cx - r, cy - r), (cx + r, cy + r), width=14)
    fx.strike(d, t, t0 + .12, (cx + r, cy - r), (cx - r, cy + r), width=14)

def header(fr, d, idx):
    d.rectangle((90, 288, 450, 346), fill=INK); fr.text((108, 290), "काम की खबर", HB(44), YEL)
    if idx:
        d.rounded_rectangle((740, 284, 900, 346), 18, fill=WHITE, outline=INK, width=4)
        fr.text((820, 315), f"{idx}/3", BK(46), INK, anchor="mm")

def compact(fr, d, upto, y0=380):
    for i in range(upto):
        n, txt, col = TIPS[i]; y = y0 + i * 78
        d.rectangle((96, y + 7, 906, y + 75), fill=INK)
        d.rectangle((90, y, 900, y + 68), fill=WHITE, outline=INK, width=5)
        d.ellipse((102, y + 6, 158, y + 62), fill=col, outline=INK, width=4); fr.text((130, y + 34), n, BK(36), INK, anchor="mm")
        fr.text((176, y + 4), txt, HB(50), INK)

def bigcard(fr, d, t, t0, i, y0, y1=1040, title=""):
    n, txt, col = TIPS[i]; k = eback(min(1, (t - t0) / .35)); dy = (1 - k) * 160
    panel(d, (90, y0 + dy, 900, y1 + dy), WHITE)
    burst(d, 165, y0 + dy + 80, 70, col, 1, n=10)
    fr.text((165, y0 + dy + 80), n, BK(80), INK, anchor="mm")
    if title: fr.text((260, y0 + 30 + dy), title, HB(56), INK)
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    burst(d, 280, 560, 200, YEL, eback((t - h0) / .3), rot=t * .3)
    fx.slam_word(fr, t, h0 + .02, "कल", (200, 410), size=120, col=INK, font=HB)
    if t > h0 + .12: fr.text((280, 610), "CTET", BK(110), RED, anchor="mm")
    if t > h0 + .3:
        k = eback(min(1, (t - h0 - .3) / .3))
        panel(d, (540, 400, 540 + 360 * k, 720), WHITE)
        if k > .8:
            fr.text((720, 450), "13 दिसंबर", HB(56), INK, anchor="mm")
            clock(fr, d, 720, 600, 90, 9, 30)
    if t > h0 + .6:
        k = eback(min(1, (t - h0 - .6) / .3))
        panel(d, (100, 790, 100 + 800 * k, 900), CYAN)
        if k > .8: fr.text((500, 843), "14 से UGC NET", HB(70), INK, anchor="mm")
    if loop:
        fx.verdict_pill(fr, t, h0 + .2, "गेट 9:30 / 2:30", (100, 930), size=62, bg=INK, fg=YEL, font=HB)

def save_chip(fr, d, t, t0, txt="सेव: गेट 9:30 / 2:30 · NET 14-21 दिसंबर"):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = (YEL, INK) if blink else (INK, YEL)
    f = HB(42); w = fr.d.textlength(txt, font=f) + 110
    d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
    icon(d, "save", 140, 427, 24, fg); fr.text((180, 394), txt, f, fg)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    idx = {"t1": 1, "save": 1, "t2": 2, "t3": 3}.get(tag, 0)
    header(fr, d, idx)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "who":
        hook_vis(fr, d, t, -5)
        fx.verdict_pill(fr, t, t0 + .1, "पेपर वाले को दिखाओ!", (100, 930), size=62, bg=RED, fg=WHITE, font=HB)
    elif tag == "t1":
        dy = bigcard(fr, d, t, t0, 0, 380, title="साथ ले जाओ")
        if dy < 5:
            if t > t0 + .2: admit_card(fr, d, 150, 560, .95)
            if t > t0 + 1.6:
                k = eback(min(1, (t - t0 - 1.6) / .3)); id_card(fr, d, 520, 640, .95 * max(.2, k))
            if t > t0 + 2.6: fx.verdict_pill(fr, t, t0 + 2.6, "ओरिजिनल!", (560, 880), size=56, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "save":
        compact(fr, d, 1)
        panel(d, (90, 520, 900, 1040), WHITE)
        for j in range(3):
            y = 560 + j * 150; ok = j == 0
            burst(d, 170, y + 50, 55, TIPS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 50), str(j + 1), BK(56), INK, anchor="mm")
            if ok: fr.text((250, y + 18), TIPS[0][1], HB(54), INK)
            else: d.rounded_rectangle((250, y + 30, 250 + 460 + int(50 * math.sin(t * 6 + j)), y + 72), 20, fill=(225, 225, 232))
    elif tag == "t2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, 480, title="CTET गेट बंद")
        if dy < 5:
            for j, (hh, mm, lab, ts) in enumerate(((9, 30, "पेपर 2 · सुबह", .4), (2, 30, "पेपर 1 · दोपहर", 2.2))):
                if t < t0 + ts: continue
                cx = 290 + j * 400
                k = eback(min(1, (t - t0 - ts) / .3))
                clock(fr, d, cx, 720, 100 * max(.2, k), hh, mm, WHITE if j == 0 else (255, 240, 200))
                fr.text((cx, 860), f"{hh}:{mm:02d}", BK(70), RED, anchor="mm")
                fr.text((cx, 935), lab, HB(44), INK, anchor="mm")
            if t > t0 + 4.2:
                gate(d, 300, 970, 400, 60, min(1, (t - t0 - 4.2) / .5))
    elif tag == "t3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, 560, title="घर पर छोड़ो")
        if dy < 5:
            items = [(phone, 200, .2), (watch, 360, .5), (bag, 540, .8)]
            for fn, cx, ts in items:
                if t < t0 + ts: continue
                fn(d, cx, 790, .8)
                cross(d, t, t0 + ts + .25, cx, 790, 80)
            if t > t0 + 2.6:
                pen(d, 780, 760, .75, BLUE); pen(d, 780, 830, .75, INK)
                fr.text((780, 900), "नीला / काला", HB(44), INK, anchor="mm")
    elif tag == "net":
        compact(fr, d, 3)
        panel(d, (90, 640, 900, 1040), CYAN)
        fr.text((120, 656), "UGC NET · दिसंबर", HB(62), INK)
        days = [14, 15, 16, 17, 18, 19, 20, 21]
        for j, dd in enumerate(days):
            ts = t0 + .2 + j * .12
            if t < ts: continue
            on = dd not in (19, 20)
            x = 120 + j * 96; y = 760
            k = eback(min(1, (t - ts) / .2)); s = 42 * k
            d.rectangle((x + 42 - s + 5, y + 42 - s + 6, x + 42 + s + 5, y + 42 + s + 6), fill=INK)
            d.rectangle((x + 42 - s, y + 42 - s, x + 42 + s, y + 42 + s), fill=YEL if on else (210, 236, 244), outline=INK, width=5)
            if k > .9: fr.text((x + 42, y + 42), str(dd), BK(40), INK if on else GREY, anchor="mm")
        if t > t0 + 2.0:
            for j, lab in enumerate(("9 AM", "3 PM")):
                x = 130 + j * 260
                d.rounded_rectangle((x, 870, x + 230, 940), 22, fill=WHITE, outline=INK, width=5)
                fr.text((x + 115, 905), lab, BK(52), INK, anchor="mm")
        if t > t0 + 3.4:
            fx.verdict_pill(fr, t, t0 + 3.4, "रिपोर्टिंग टाइम: admit card पर", (130, 960), size=44, bg=INK, fg=YEL, font=HB)
    elif tag == "tip":
        compact(fr, d, 3)
        panel(d, (90, 640, 900, 1040), WHITE)
        # long sleeve shirt
        sx, sy = 260, 800
        d.polygon([(sx - 70, sy - 90), (sx + 70, sy - 90), (sx + 150, sy + 120), (sx + 110, sy + 135), (sx + 60, sy - 10), (sx + 60, sy + 150),
                   (sx - 60, sy + 150), (sx - 60, sy - 10), (sx - 110, sy + 135), (sx - 150, sy + 120)], fill=PINK, outline=INK)
        d.polygon([(sx - 25, sy - 90), (sx, sy - 55), (sx + 25, sy - 90)], fill=WHITE, outline=INK)
        if t > t0 + .5:
            burst(d, 650, 790, 130, YEL, eback((t - t0 - .5) / .3), n=12, rot=t * .4)
            fr.text((650, 760), "जल्दी", HB(64), RED, anchor="mm"); fr.text((650, 830), "पहुँचो!", HB(56), INK, anchor="mm")
        if t > t0 + 1.8:
            fx.verdict_pill(fr, t, t0 + 1.8, "चेकिंग लंबी", (130, 960), size=50, bg=INK, fg=YEL, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        save_chip(fr, d, t, t0)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(56), RED)
        fr.text((120, 870 + dy), "जिसका कल पेपर है और जो", HB(50), INK)
        fr.text((120, 940 + dy), "आख़िरी मिनट पर निकलता है!", HB(50), INK)
        wob = math.sin(t * 6) * 10
        d.line((760 + wob, 820 + dy, 840 + wob, 820 + dy), fill=RED, width=12)
        d.polygon([(870 + wob, 820 + dy), (835 + wob, 794 + dy), (835 + wob, 846 + dy)], fill=RED)

R = Reel("Trending_20261212_B", "swiss", LINES, tone="warm", seed=1212, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 222, 30), bg=(40, 20, 30, 228), font="xb", who_fg=(255, 222, 30),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: गेट का टाइम आ रहा है", icon="save", at=s, dur=4.5, bg=(255, 222, 30), fg=(18, 18, 24), fontfile=FB)
    R.cta = None
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.6 for L in LINES] + [R.T("t2") + 4.8, R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
