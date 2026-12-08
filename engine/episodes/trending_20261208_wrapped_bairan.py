"""Trending Today · Fan Buzz (Reel A) · Tue 8 Dec 2026 · "India का No. 1 गाना? Bollywood नहीं!" — Breaking Board (Hindi-first).
Spotify Wrapped 2026 India (Filmibeat 5 Dec 2026; Storyboard18; IBTimes India; MusiCulture):
- India's most-streamed song of 2026: "Bairan" by Banjaare = first Haryanvi song ever to top India's year-end list
- 7 of the top 10 songs are from outside the film industry
- Arijit Singh = India's most-streamed artist for the 8th consecutive year
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No Spotify logo/green brand look, no cover art, no artist faces, no song audio: drawn generic headphones, chart tiles,
music notes; names as plain text. Music is the engine's original synth bed.
Usage: python3 episodes/trending_20261208_wrapped_bairan.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.38"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "इंडिया का नंबर वन गाना? बॉलीवुड का नहीं!", "India का No. 1 गाना? Bollywood नहीं!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। साल का नंबर वन, बैरन। पहली बार, कोई हरियाणवी गाना!",
         "1. No. 1: 'Bairan' · पहली बार हरियाणवी गाना!", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। टॉप दस में, सात गाने, फ़िल्मों के नहीं!", "2. Top 10 में 7 गाने फ़िल्मों के नहीं!", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। पर सिंगर नंबर वन? अरिजीत सिंह। लगातार, आठवाँ साल!",
         "3. No. 1 सिंगर: Arijit Singh · लगातार 8वाँ साल!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो कहता है, बॉलीवुड के बिना, गाना हिट नहीं!",
         "उस दोस्त को भेजो जो कहता है: Bollywood के बिना हिट नहीं!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "तो इंडिया का नंबर वन गाना?", "तो India का No. 1 गाना…?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

NAVY, GRID, INK, WHITE = (14, 12, 40), (30, 26, 70), (10, 10, 26), (255, 255, 255)
RED, YEL, CYAN, PINK, GREEN, GREY, ORNG = (232, 44, 52), (255, 206, 40), (70, 205, 240), (255, 110, 170), (60, 210, 120), (110, 110, 150), (255, 150, 40)
CARD = (30, 28, 72)
POINTS = [("1", "No. 1: Bairan (हरियाणवी)", YEL), ("2", "Top 10 में 7 नॉन-फ़िल्म", CYAN), ("3", "Arijit: 8वाँ साल No. 1", PINK)]

def base():
    im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=GRID, width=2)
    for y in range(0, H, 60): d.line((0, y, W, y), fill=GRID, width=2)
    # equaliser bars as background texture (outside the safe zone)
    for i, x in enumerate(range(40, W, 70)):
        h = 60 + (i * 37) % 160
        d.rectangle((x, 1720 - h, x + 40, 1720), fill=(36, 30, 86))
    return im
BASE = base()

def header(fr, d, t, idx):
    d.rectangle((80, 284, 640, 346), fill=RED)
    if int(t / .5) % 2 == 0: d.ellipse((98, 302, 124, 328), fill=WHITE)
    fr.text((140, 287), "TRENDING · म्यूज़िक", HB(44), WHITE)
    if idx:
        d.rounded_rectangle((770, 284, 1000, 346), 18, fill=WHITE)
        fr.text((885, 315), f"{idx}/3", BK(46), INK, anchor="mm")

def note(d, x, y, s, col):
    d.ellipse((x - 26 * s, y - 18 * s, x + 26 * s, y + 18 * s), fill=col)
    d.rectangle((x + 18 * s, y - 110 * s, x + 28 * s, y), fill=col)
    d.polygon([(x + 28 * s, y - 110 * s), (x + 75 * s, y - 80 * s), (x + 75 * s, y - 55 * s), (x + 28 * s, y - 80 * s)], fill=col)

def headphones(d, cx, cy, s, t=0.0):
    """generic drawn headphones (no brand)"""
    bob = math.sin(t * 8) * 6
    d.arc((cx - 150 * s, cy - 170 * s + bob, cx + 150 * s, cy + 120 * s + bob), 180, 360, fill=WHITE, width=int(22 * s))
    for sx in (-1, 1):
        x = cx + sx * 150 * s
        d.rounded_rectangle((x - 45 * s, cy - 30 * s + bob, x + 45 * s, cy + 110 * s + bob), 30 * s, fill=PINK, outline=WHITE, width=int(6 * s))
    for i in range(3):
        k = (t * 1.5 + i / 3) % 1
        note(d, cx - 60 * s + i * 60 * s, cy - 40 * s - 160 * s * k, .5 * s, (YEL, CYAN, GREEN)[i])

def rank_tile(fr, d, x, y, txt, col, w=150, h=150):
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 18, fill=(4, 4, 16))
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=(236, 236, 246))
    d.rectangle((x, y, x + w, y + 30), fill=col)
    fr.text((x + w / 2, y + 92), txt, BK(64), INK, anchor="mm")

def compact(fr, d, upto, y0=376):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 70
        d.rounded_rectangle((90, y, 900, y + 62), 16, fill=CARD, outline=col, width=3)
        d.ellipse((102, y + 6, 152, y + 56), fill=col); fr.text((127, y + 31), n, BK(34), INK, anchor="mm")
        fr.text((172, y + 2), txt, HB(46), WHITE)

def bigcard(fr, d, t, t0, i, y0, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35))
    dy = (1 - k) * 160
    d.rounded_rectangle((98, y0 + dy + 10, 908, y1 + dy + 10), 34, fill=(4, 4, 16))
    d.rounded_rectangle((90, y0 + dy, 900, y1 + dy), 34, fill=CARD, outline=col, width=6)
    d.ellipse((115, y0 + dy + 22, 225, y0 + dy + 132), fill=col)
    fr.text((170, y0 + dy + 77), n, BK(84), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    fx.words_in(fr, t, h0, ["India", "का"], (100, 380), size=90, col=WHITE, gap=.06, font=HB)
    fx.slam_word(fr, t, h0 + .05, "No. 1", (100, 470), size=210, col=YEL, font=BK)
    if t > h0 + .3: fr.text((640, 530), "गाना?", HB(96), WHITE)
    fx.verdict_pill(fr, t, h0 + .55, "Bollywood नहीं!", (100, 730), size=96, bg=RED, fg=WHITE, font=HB)
    if t > h0 + .4:
        k = eback(min(1, (t - h0 - .4) / .35))
        headphones(d, 740, 985, .6 * max(.1, k), t)
    if loop:
        fx.verdict_pill(fr, t, h0 + .4, "Bairan · 8 साल · 7/10", (100, 900), size=56, bg=YEL, fg=INK, font=HB)
    elif t > h0 + 1.0:
        fr.text((110, 900), "Wrapped 2026", BK(54), CYAN)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    idx = {"p1": 1, "nudge": 1, "p2": 2, "p3": 3, "cta": 3}.get(tag, 0)
    header(fr, d, t, idx)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "p1":
        dy = bigcard(fr, d, t, t0, 0, y0=380, y1=1040)
        fr.text((250, 405 + dy), "साल का No. 1 गाना", HB(56), WHITE)
        if dy < 5:
            # rank flips 10 -> 1
            a = t - t0 - .15
            n = max(1, 10 - int(a / .06)) if a > 0 else 10
            rank_tile(fr, d, 130, 540, str(n), YEL if n == 1 else GREY, w=190, h=190)
            if n == 1:
                fx.slam_word(fr, t, t0 + .15 + .6, "Bairan", (360, 560), size=120, col=YEL, font=BK)
                if t > t0 + 1.0: fr.text((370, 690), "by Banjaare", HB(56), WHITE)
            if t > t0 + 1.5:
                fx.verdict_pill(fr, t, t0 + 1.5, "पहली बार हरियाणवी!", (130, 790), size=72, bg=RED, fg=WHITE, font=HB)
            if t > t0 + 2.1:
                for j in range(4): note(d, 680 + j * 55, 990 - (j % 2) * 30, .55, (YEL, CYAN, PINK, GREEN)[j])
    elif tag == "nudge":
        compact(fr, d, 1)
        d.rounded_rectangle((90, 470, 900, 1040), 34, fill=CARD, outline=GREY, width=4)
        for j in range(3):
            y = 510 + j * 160; ok = j == 0
            d.ellipse((120, y, 230, y + 110), fill=POINTS[j][2] if ok else GREY)
            fr.text((175, y + 55), str(j + 1), BK(60), INK, anchor="mm")
            if ok: fr.text((260, y + 22), "Bairan · हरियाणवी", HB(58), WHITE)
            else: d.rounded_rectangle((260, y + 36, 260 + 460 + int(50 * math.sin(t * 6 + j)), y + 76), 20, fill=(56, 52, 110))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=470, y1=1040)
        fr.text((250, 495 + dy), "Top 10 गाने", HB(60), WHITE)
        if dy < 5:
            film = {1, 6, 7}  # film soundtracks: Gehra Hua (#2), Samjhawan (#7), Mann Mera (#8)
            lit = 0
            for j in range(10):
                x = 130 + (j % 5) * 150; y = 620 + (j // 5) * 150
                a = t - t0 - .3 - j * .1
                if a < 0: continue
                k = eback(min(1, a / .25))
                nf = j not in film
                col = CYAN if nf else (70, 66, 110)
                s2 = 60 * k
                d.rounded_rectangle((x + 60 - s2, y + 60 - s2, x + 60 + s2, y + 60 + s2), 16, fill=col)
                if k > .9:
                    if nf: note(d, x + 48, y + 88, .45, INK); lit += 1
                    else: fr.text((x + 60, y + 60), "फ़िल्म", HB(30), (180, 176, 220), anchor="mm")
            if t > t0 + 1.6:
                fx.count_up(fr, t, t0 + 1.6, 7, (130, 925), size=100, col=CYAN, dur=.3, fmt="{}/10", font=BK)
                fr.text((420, 945), "नॉन-फ़िल्म!", HB(64), WHITE)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=540, y1=1040)
        fr.text((250, 565 + dy), "No. 1 सिंगर", HB(58), WHITE)
        if dy < 5 and t > t0 + .3:
            fr.text((130, 670), "Arijit Singh", BK(66), PINK)
            for j in range(8):
                x = 130 + j * 92; a = t - t0 - .7 - j * .1
                if a < 0: continue
                k = eback(min(1, a / .2))
                d.rounded_rectangle((x, 790 + (1 - k) * 40, x + 78, 860), 12, fill=PINK if k > .5 else GREY)
                if k > .9: fr.text((x + 39, 825), str(19 + j), BK(36), INK, anchor="mm")
            if t > t0 + 1.6:
                fx.count_up(fr, t, t0 + 1.6, 8, (130, 880), size=110, col=YEL, dur=.3, fmt="{}वाँ", font=HB)
                fr.text((380, 905), "साल लगातार!", HB(66), WHITE)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: Bairan · 7/10 · Arijit 8 साल"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=YEL, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        d.rounded_rectangle((98, 760 + dy + 10, 908, 1040 + dy + 10), 30, fill=(4, 4, 16))
        d.rounded_rectangle((90, 760 + dy, 900, 1040 + dy), 30, fill=WHITE, outline=RED, width=6)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(56), RED)
        fr.text((120, 870 + dy), "जो कहता है: Bollywood", HB(54), INK)
        fr.text((120, 940 + dy), "के बिना गाना हिट नहीं!", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 980 + dy, 850 + wob, 980 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 980 + dy), (845 + wob, 954 + dy), (845 + wob, 1006 + dy)], fill=RED)

R = Reel("Trending_20261208", "xray", LINES, tone="bright", seed=1208, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 206, 40), bg=(10, 10, 26, 230), font="xb", who_fg=(255, 206, 40),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 206, 40), fg=(10, 10, 26), fontfile=FB)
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
