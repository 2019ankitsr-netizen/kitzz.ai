"""Trending Today · Kaam Ki Khabar (Reel B) · Wed 16 Dec 2026 · posts 3:43 PM IST · Pop Comic (Hindi).
"4 छुट्टी लो, 17 दिन घूमो! 2027 के 4 लंबे वीकेंड" — leave-planning utility for the 2027 holiday calendar.
Facts (verified, weekdays checked in code):
- DoPT O.M. F. No. 12/2/2023-JCA, 16 July 2026: 2027 central government holidays, Delhi/New Delhi offices (banaka.in/holidays/2027;
  Live Mint via MENAFN 26 Nov 2026 "17 days off, 4 long weekends")
- Republic Day Tue 26 Jan -> leave Mon 25 Jan -> Sat 23 - Tue 26 = 4 days
- Holi Tue 23 Mar -> leave Mon 22 Mar -> Sat 20 - Tue 23 = 4 days
- Ram Navami Thu 15 Apr + Mahavir Jayanti Mon 19 Apr -> leave Fri 16 Apr -> Thu 15 - Mon 19 = 5 days
- Buddha Purnima Thu 20 May -> leave Fri 21 May -> Thu 20 - Sun 23 = 4 days      => 4 leaves = 17 days off
- On a weekend (no substitute, O.M. para 3.2): Independence Day Sun 15 Aug, Gandhi Jayanti Sat 2 Oct, Dussehra Sat 9 Oct,
  Guru Nanak Jayanti Sun 14 Nov, Christmas Sat 25 Dec
- Caveat spoken: central list; state / office holidays can differ.
Pop Comic: drawn calendar strips, starbursts, suitcase; no logos or real UI.
Usage: python3 episodes/trending_20261216_b_lambe_weekend.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.42"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "चार छुट्टी लो, सत्रह दिन घूमो! दो हज़ार सत्ताईस के, चार लंबे वीकेंड।",
         "4 छुट्टी लो, 17 दिन घूमो! 2027 के 4 लंबे वीकेंड", lang="hi", tag="hook", sfx="hit", gap=.18),
    Line(V, "छुट्टियों की लिस्ट आ गई, नोट करो।", "छुट्टियों की लिस्ट आ गई · नोट करो",
         lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। छब्बीस जनवरी, मंगलवार। सोमवार की छुट्टी लो, चार दिन।",
         "1. 26 जनवरी मंगलवार · सोमवार की छुट्टी = 4 दिन", lang="hi", tag="t1", sfx="pop"),
    Line(V, "दो। होली, तेईस मार्च, मंगलवार। फिर सोमवार, चार दिन।",
         "2. होली 23 मार्च मंगलवार · सोमवार की छुट्टी = 4 दिन", lang="hi", tag="t2", sfx="pop"),
    Line(V, "सेव कर लो, बाकी तारीखें आ रही हैं।", "सेव कर लो, बाकी तारीखें आ रही हैं", lang="hi", tag="save", sfx="tick"),
    Line(V, "तीन। अप्रैल, सबसे बड़ा। राम नवमी गुरुवार, महावीर जयंती सोमवार। शुक्रवार की छुट्टी, पाँच दिन!",
         "3. राम नवमी गुरुवार + महावीर जयंती सोमवार · शुक्रवार की छुट्टी = 5 दिन!", lang="hi", tag="t3", sfx="hit"),
    Line(V, "चार। बुद्ध पूर्णिमा, बीस मई, गुरुवार। शुक्रवार की छुट्टी, चार दिन।",
         "4. बुद्ध पूर्णिमा 20 मई गुरुवार · शुक्रवार की छुट्टी = 4 दिन", lang="hi", tag="t4", sfx="pop"),
    Line(V, "पर बुरी खबर। पंद्रह अगस्त, दो अक्टूबर, क्रिसमस, सब वीकेंड पर।",
         "पर बुरी खबर: 15 अगस्त, 2 अक्टूबर, क्रिसमस · सब वीकेंड पर", lang="hi", tag="bad", sfx="hit"),
    Line(V, "ये सेंट्रल लिस्ट है, राज्य या ऑफिस में, बदल सकती है।",
         "सेंट्रल लिस्ट · राज्य या ऑफिस में बदल सकती है", lang="hi", tag="note", sfx="pop"),
    Line(V, "उस दोस्त को भेजो, जिसके साथ ट्रिप, हर साल प्लान होती है, पर जाती नहीं!",
         "उस दोस्त को भेजो जिसके साथ हर साल ट्रिप प्लान होती है, पर जाती नहीं!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि चार छुट्टी में, सत्रह दिन!", "क्योंकि 4 छुट्टी में… 17 दिन!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# pale mint halftone comic page (new vs 12 Dec peach / 11 Dec lime / 9 Dec sky-blue)
PAGE, DOT = (196, 238, 214), (174, 224, 196)
YEL, RED, CYAN, INK, WHITE = (255, 222, 30), (225, 40, 50), (40, 190, 230), (18, 18, 24), (255, 255, 255)
PINK, GREEN, GREY, BLUE, PURPLE, ORANGE = (255, 120, 160), (40, 170, 90), (175, 175, 182), (60, 110, 230), (150, 90, 220), (255, 150, 40)
TIPS = [("1", "जनवरी: 23 से 26", YEL), ("2", "मार्च: 20 से 23 (होली)", PINK), ("3", "अप्रैल: 15 से 19", CYAN), ("4", "मई: 20 से 23", ORANGE)]

def base():
    im = Image.new("RGB", (W, H), PAGE); d = ImageDraw.Draw(im)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            r = 3 + 3 * (y / H); d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    # calendar ring band at the very bottom (background only)
    d.rectangle((0, 1720, W, H), fill=(120, 200, 160))
    for x in range(30, W, 90):
        d.rounded_rectangle((x, 1690, x + 26, 1760), 13, fill=(80, 80, 92))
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

KIND = {"w": ((210, 236, 244), "वीकेंड"), "h": (YEL, ""), "l": (PINK, "छुट्टी लो")}

def strip(fr, d, t, t0, days, y, x0=110, x1=890):
    """days: list of (date, weekday, kind, label). Boxes pop in one by one."""
    n = len(days); gap = 14; bw = (x1 - x0 - gap * (n - 1)) / n
    for j, (dt, wd, kind, lab) in enumerate(days):
        ts = t0 + .15 + j * .14
        if t < ts: continue
        k = eback(min(1, (t - ts) / .25)); x = x0 + j * (bw + gap)
        col, deflab = KIND[kind]
        hh = 150 * k
        d.rectangle((x + 6, y + 8, x + bw + 6, y + hh + 8), fill=INK)
        d.rectangle((x, y, x + bw, y + hh), fill=col, outline=INK, width=5)
        if k > .9:
            d.rectangle((x, y, x + bw, y + 44), fill=INK)
            fr.text((x + bw / 2, y + 22), wd, HB(34), WHITE, anchor="mm")
            fr.text((x + bw / 2, y + 98), str(dt), BK(62), RED if kind == "l" else INK, anchor="mm")
            txt = lab or deflab
            if txt:
                f = HB(30 if len(txt) > 8 else 34)
                fr.text((x + bw / 2, y + 182), txt, f, RED if kind == "l" else INK, anchor="mm")

def suitcase(d, cx, cy, s=1.0, col=ORANGE):
    d.rounded_rectangle((cx - 30 * s, cy - 95 * s, cx + 30 * s, cy - 55 * s), 10, outline=INK, width=int(9 * s))
    d.rounded_rectangle((cx - 90 * s + 8, cy - 60 * s + 10, cx + 90 * s + 8, cy + 80 * s + 10), 20, fill=INK)
    d.rounded_rectangle((cx - 90 * s, cy - 60 * s, cx + 90 * s, cy + 80 * s), 20, fill=col, outline=INK, width=6)
    for dx in (-45, 45):
        d.line((cx + dx * s, cy - 60 * s, cx + dx * s, cy + 80 * s), fill=INK, width=6)

def header(fr, d, idx):
    d.rectangle((90, 288, 450, 346), fill=INK); fr.text((108, 290), "काम की खबर", HB(44), YEL)
    if idx:
        d.rounded_rectangle((740, 284, 900, 346), 18, fill=WHITE, outline=INK, width=4)
        fr.text((820, 315), f"{idx}/4", BK(46), INK, anchor="mm")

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
    burst(d, 160, y0 + dy + 70, 60, col, 1, n=10)
    fr.text((160, y0 + dy + 70), n, BK(70), INK, anchor="mm")
    if title: fr.text((240, y0 + 24 + dy), title, HB(56), INK)
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    burst(d, 280, 570, 200, YEL, eback((t - h0) / .3), rot=t * .3)
    fx.slam_word(fr, t, h0 + .02, "4", (225, 400), size=200, col=RED, font=BK)
    if t > h0 + .15: fr.text((280, 670), "छुट्टी लो", HB(64), INK, anchor="mm")
    if t > h0 + .3:
        k = eback(min(1, (t - h0 - .3) / .3))
        panel(d, (540, 400, 540 + 360 * k, 730), WHITE)
        if k > .8:
            fx.count_up(fr, t, h0 + .4, 17, (600, 410), size=200, col=RED, dur=.45, font=BK)
            fr.text((720, 670), "दिन घूमो!", HB(60), INK, anchor="mm")
    if t > h0 + .7:
        k = eback(min(1, (t - h0 - .7) / .3))
        panel(d, (100, 800, 100 + 800 * k, 910), CYAN)
        if k > .8: fr.text((500, 853), "2027 के 4 लंबे वीकेंड", HB(64), INK, anchor="mm")
    if loop:
        fx.verdict_pill(fr, t, h0 + .2, "25/1 · 22/3 · 16/4 · 21/5", (100, 940), size=60, bg=INK, fg=YEL, font=HB)

def save_chip(fr, d, t, t0, txt="सेव: छुट्टी 25/1 · 22/3 · 16/4 · 21/5"):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = (YEL, INK) if blink else (INK, YEL)
    f = HB(44); w = fr.d.textlength(txt, font=f) + 110
    d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
    icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)

def pill_once(fr, t, t0, txt, y, bg=INK, fg=YEL, size=52):
    if t > t0: fx.verdict_pill(fr, t, t0, txt, (130, y), size=size, bg=bg, fg=fg, font=HB)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    idx = {"t1": 1, "save": 2, "t2": 2, "t3": 3, "t4": 4}.get(tag, 0)
    header(fr, d, idx)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "who":
        hook_vis(fr, d, t, -5)
        fx.verdict_pill(fr, t, t0 + .1, "तारीखें नोट करो!", (100, 940), size=62, bg=RED, fg=WHITE, font=HB)
    elif tag == "t1":
        dy = bigcard(fr, d, t, t0, 0, 380, title="26 जनवरी · मंगलवार")
        if dy < 5:
            strip(fr, d, t, t0 + .6, [(23, "शनि", "w", ""), (24, "रवि", "w", ""), (25, "सोम", "l", ""), (26, "मंगल", "h", "26 जनवरी")], 540)
            pill_once(fr, t, t0 + 2.6, "1 छुट्टी = 4 दिन", 800, size=64)
    elif tag == "save":
        compact(fr, d, 2)
        panel(d, (90, 560, 900, 1040), WHITE)
        for j in range(4):
            y = 585 + j * 112; ok = j < 2
            burst(d, 170, y + 42, 46, TIPS[j][2] if ok else GREY, 1, n=10)
            fr.text((170, y + 42), str(j + 1), BK(48), INK, anchor="mm")
            if ok: fr.text((250, y + 12), TIPS[j][1], HB(52), INK)
            else: d.rounded_rectangle((250, y + 24, 250 + 440 + int(50 * math.sin(t * 6 + j)), y + 62), 20, fill=(225, 225, 232))
    elif tag == "t2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, 480, title="होली · 23 मार्च")
        if dy < 5:
            strip(fr, d, t, t0 + .5, [(20, "शनि", "w", ""), (21, "रवि", "w", ""), (22, "सोम", "l", ""), (23, "मंगल", "h", "होली")], 620)
            pill_once(fr, t, t0 + 2.4, "1 छुट्टी = 4 दिन", 880, size=60)
    elif tag == "t3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, 560, title="अप्रैल · सबसे बड़ा!")
        if dy < 5:
            strip(fr, d, t, t0 + .5, [(15, "गुरु", "h", "राम नवमी"), (16, "शुक्र", "l", ""), (17, "शनि", "w", ""),
                                      (18, "रवि", "w", ""), (19, "सोम", "h", "महावीर ज.")], 690)
            pill_once(fr, t, t0 + 3.2, "1 छुट्टी = 5 दिन!", 925, bg=RED, fg=WHITE, size=60)
    elif tag == "t4":
        compact(fr, d, 3)
        dy = bigcard(fr, d, t, t0, 3, 640, title="बुद्ध पूर्णिमा · 20 मई")
        if dy < 5:
            strip(fr, d, t, t0 + .5, [(20, "गुरु", "h", "बुद्ध पूर्णिमा"), (21, "शुक्र", "l", ""), (22, "शनि", "w", ""), (23, "रवि", "w", "")], 760)
            if t > t0 + 2.4: suitcase(d, 800, 690, .45)
    elif tag == "bad":
        compact(fr, d, 4)
        panel(d, (90, 712, 900, 1040), (255, 228, 228))
        fr.text((120, 722), "वीकेंड पर डूबीं:", HB(56), RED)
        chips = [("15", "अग", "रवि"), ("2", "अक्टू", "शनि"), ("9", "अक्टू", "शनि"), ("14", "नव", "रवि"), ("25", "दिस", "शनि")]
        for j, (dt, mo, wd) in enumerate(chips):
            ts = t0 + .4 + j * .35
            if t < ts: continue
            x = 115 + j * 155; y = 815; k = eback(min(1, (t - ts) / .25))
            d.rectangle((x + 6, y + 8, x + 140 + 6, y + 150 * k + 8), fill=INK)
            d.rectangle((x, y, x + 140, y + 150 * k), fill=WHITE, outline=INK, width=5)
            if k > .9:
                fr.text((x + 70, y + 45), dt, BK(56), INK, anchor="mm")
                fr.text((x + 70, y + 100), mo, HB(36), INK, anchor="mm")
                fr.text((x + 70, y + 136), wd, HB(28), RED, anchor="mm")
                fx.strike(d, t, ts + .2, (x + 10, y + 140), (x + 130, y + 10), width=8)
    elif tag == "note":
        compact(fr, d, 4)
        panel(d, (90, 712, 900, 1040), WHITE)
        fr.text((120, 730), "सेंट्रल गवर्नमेंट लिस्ट", HB(56), INK)
        fr.text((120, 800), "(दिल्ली ऑफिस)", HB(44), GREY)
        pill_once(fr, t, t0 + .8, "राज्य / ऑफिस में अलग हो सकती है", 900, size=46)
    elif tag == "cta":
        save_chip(fr, d, t, t0)
        burst(d, 220, 610, 120, YEL, 1, n=12, rot=t * .4)
        fr.text((220, 600), "4", BK(110), RED, anchor="mm")
        fr.text((400, 610), "=", BK(90), INK, anchor="mm")
        burst(d, 600, 610, 120, CYAN, 1, n=12, rot=-t * .4)
        fr.text((600, 600), "17", BK(100), RED, anchor="mm")
        fr.text((800, 610), "दिन", HB(56), INK, anchor="lm")
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        panel(d, (90, 760 + dy, 900, 1040 + dy), WHITE)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(56), RED)
        fr.text((120, 870 + dy), "जिसके साथ हर साल ट्रिप", HB(50), INK)
        fr.text((120, 940 + dy), "प्लान होती है, पर जाती नहीं!", HB(50), INK)
        wob = math.sin(t * 6) * 10
        d.line((760 + wob, 820 + dy, 840 + wob, 820 + dy), fill=RED, width=12)
        d.polygon([(870 + wob, 820 + dy), (835 + wob, 794 + dy), (835 + wob, 846 + dy)], fill=RED)

R = Reel("Trending_20261216_B", "festive", LINES, tone="warm", seed=1216, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 222, 30), bg=(16, 50, 40, 228), font="xb", who_fg=(255, 222, 30),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: बाकी तारीखें आ रही हैं", icon="save", at=s, dur=4.5, bg=(255, 222, 30), fg=(18, 18, 24), fontfile=FB)
    R.cta = None
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 3.0 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
