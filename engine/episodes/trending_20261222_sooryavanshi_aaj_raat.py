"""Trending Today · Fan Buzz (Reel A) · Tue 22 Dec 2026 · posts 6:13 PM IST · Breaking Board (Hindi-first).
"15 साल का लड़का + नया कप्तान! आज रात vs श्रीलंका" — India vs Sri Lanka 1st T20I, Rajkot, Tue 22 Dec 2026, 7 PM IST.
Facts (verified):
- 1st T20I Tue 22 Dec 2026, Niranjan Shah Stadium Rajkot, 7:00 PM IST (toss 6:30) (Outlook India 21 Dec; The Open Press 22 Dec)
- India T20I captain Shreyas Iyer, VC Tilak Varma; Sanju Samson, Hardik Pandya, Jasprit Bumrah not in the T20I squad
  (The Open Press; IANS via Telangana Today 21 Dec)
- Vaibhav Sooryavanshi (15) in the squad (IANS); India's youngest international debutant: 15 y 3 m 7 d, 2nd T20I v England,
  Manchester, 4 Jul 2026 (Business Today 4 Jul 2026)
- Sri Lanka have never won a bilateral series in India in any format (IANS via Telangana Today); India won the ODI series 2-1
  on 19 Dec (newswire.lk; Outlook)
No player faces / likeness / team logos / jerseys: drawn board, stumps, ball, TV; names as text only.
Usage: python3 episodes/trending_20261222_sooryavanshi_aaj_raat.py OUT_DIR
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
    Line(V, "पंद्रह साल का लड़का, और नया कप्तान! आज रात, श्रीलंका से!",
         "15 साल का लड़का + नया कप्तान! आज रात vs श्रीलंका", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। कप्तान, श्रेयस अय्यर। बुमराह, हार्दिक, सैमसन, स्क्वॉड में नहीं!",
         "1. कप्तान Shreyas Iyer · Bumrah, Hardik, Samson बाहर", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। वैभव सूर्यवंशी, सिर्फ़ पंद्रह साल। भारत का, सबसे युवा इंटरनेशनल खिलाड़ी!",
         "2. Vaibhav Sooryavanshi · 15 साल · India का सबसे युवा", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। श्रीलंका ने, भारत में, आज तक, एक भी सीरीज़ नहीं जीती!",
         "3. श्रीलंका: भारत में सीरीज़ जीत = 0", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस क्रिकेट वाले दोस्त को भेजो, जो सात बजे, रिमोट छीन लेता है!",
         "उस क्रिकेट वाले दोस्त को भेजो जो 7 बजे रिमोट छीन लेता है!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "तो आज रात सात बजे, पंद्रह साल वाला?", "तो आज रात 7 बजे… 15 साल वाला?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# floodlit stadium-night board: deep green pitch grid (new vs 18 Dec maroon cinema board)
BG, GRID, INK, WHITE = (8, 40, 30), (18, 58, 44), (6, 12, 10), (255, 255, 255)
RED, YEL, CYAN, PINK, GREEN, GREY, ORNG = (232, 44, 52), (255, 214, 40), (70, 205, 240), (255, 110, 170), (60, 210, 120), (110, 130, 120), (255, 150, 40)
CARD = (16, 70, 52)
POINTS = [("1", "कप्तान Shreyas · 3 बड़े नाम बाहर", YEL), ("2", "Sooryavanshi: सिर्फ़ 15 साल", CYAN), ("3", "श्रीलंका: भारत में सीरीज़ = 0", RED)]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=GRID, width=2)
    for y in range(0, H, 60): d.line((0, y, W, y), fill=GRID, width=2)
    # floodlight towers (top band, background only)
    for cx in (110, 970):
        d.rectangle((cx - 6, 60, cx + 6, 250), fill=(40, 70, 60))
        for r in range(2):
            for c in range(3): d.ellipse((cx - 50 + c * 34, 40 + r * 34, cx - 22 + c * 34, 68 + r * 34), fill=(255, 245, 200))
    # crowd dots at bottom, background only
    for r in range(6):
        for x in range((r % 2) * 22, W, 44):
            d.ellipse((x, 1440 + r * 70, x + 30, 1470 + r * 70), fill=(22, 66, 50))
    return im
BASE = base()

def header(fr, d, t, idx):
    d.rectangle((80, 284, 600, 346), fill=RED)
    if int(t / .5) % 2 == 0: d.ellipse((98, 302, 124, 328), fill=WHITE)
    fr.text((140, 287), "BREAKING · क्रिकेट", HB(44), WHITE)
    if idx:
        d.rounded_rectangle((770, 284, 1000, 346), 18, fill=WHITE)
        fr.text((885, 315), f"{idx}/3", BK(46), INK, anchor="mm")
    else:
        d.rounded_rectangle((620, 284, 1000, 346), 18, fill=YEL)
        fr.text((810, 315), "आज 7 PM · Rajkot", HB(38), INK, anchor="mm")

def stumps(d, x, y, s=1.0):
    for k in range(3):
        xx = x + k * 40 * s
        d.rectangle((xx + 4, y + 6, xx + 22 * s + 4, y + 230 * s + 6), fill=INK)
        d.rectangle((xx, y, xx + 22 * s, y + 230 * s), fill=(250, 236, 200), outline=INK, width=3)
    d.rounded_rectangle((x - 6, y - 14 * s, x + 108 * s, y + 2), 6, fill=ORNG, outline=INK, width=3)

def ball(d, cx, cy, r, ang=0.0):
    d.ellipse((cx - r + 4, cy - r + 6, cx + r + 4, cy + r + 6), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RED, outline=INK, width=4)
    d.arc((cx - r * .7, cy - r, cx + r * .7, cy + r), 70 + ang, 290 + ang, fill=WHITE, width=4)

def tv(fr, d, x, y, w, h, t):
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 20, fill=INK)
    d.rounded_rectangle((x, y, x + w, y + h), 20, fill=(30, 34, 40), outline=WHITE, width=5)
    d.rectangle((x + 20, y + 20, x + w - 20, y + h - 20), fill=(30, 110, 70))
    d.ellipse((x + w / 2 - 60, y + h / 2 - 40, x + w / 2 + 60, y + h / 2 + 40), outline=(220, 240, 220), width=4)
    fr.text((x + w / 2, y + h / 2), "LIVE", BK(40), WHITE, anchor="mm")
    d.rectangle((x + w / 2 - 40, y + h, x + w / 2 + 40, y + h + 30), fill=(30, 34, 40))

def compact(fr, d, upto, y0=376):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 70
        d.rounded_rectangle((90, y, 900, y + 62), 16, fill=CARD, outline=col, width=3)
        d.ellipse((102, y + 6, 152, y + 56), fill=col); fr.text((127, y + 31), n, BK(34), INK, anchor="mm")
        fr.text((172, y + 2), txt, HB(46), WHITE)

def bigcard(fr, d, t, t0, i, y0, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35))
    dy = (1 - k) * 160
    d.rounded_rectangle((98, y0 + dy + 10, 908, y1 + dy + 10), 34, fill=(2, 6, 4))
    d.rounded_rectangle((90, y0 + dy, 900, y1 + dy), 34, fill=CARD, outline=col, width=6)
    d.ellipse((115, y0 + dy + 22, 225, y0 + dy + 132), fill=col)
    fr.text((170, y0 + dy + 77), n, BK(84), INK, anchor="mm")
    return dy

def namechip(fr, d, x, y, txt, out=False, t=0, ts=0):
    f = HB(50); w = fr.d.textlength(txt, font=f) + 50
    d.rounded_rectangle((x, y, x + w, y + 80), 20, fill=(40, 60, 54) if out else WHITE, outline=INK, width=3)
    fr.text((x + 25, y + 8), txt, f, (200, 210, 205) if out else INK)
    if out and t > ts:
        fx.strike(d, t, ts, (x + 10, y + 40), (x + w - 10, y + 40), col=RED, width=10)
    return w

def hook_vis(fr, d, t, h0, loop=False):
    fx.count_up(fr, t, h0, 15, (100, 380), size=230, col=YEL, dur=.35, font=BK)
    xe = 100 + fr.d.textlength("15", font=BK(230)) + 30
    if t > h0 + .3:
        fr.text((xe, 400), "साल का", HB(84), WHITE)
        fr.text((xe, 500), "लड़का", HB(84), WHITE)
    fx.verdict_pill(fr, t, h0 + .55, "+ नया कप्तान!", (100, 660), size=84, bg=RED, fg=WHITE, font=HB)
    if t > h0 + .85:
        fx.words_in(fr, t, h0 + .85, ["आज", "रात", "vs", "श्रीलंका"], (100, 800), size=72, col=WHITE, gap=.06, font=HB)
    if t > h0 + .4:
        k = eback(min(1, (t - h0 - .4) / .35))
        stumps(d, 760, 840 + (1 - k) * 80, .8)
        ball(d, 160 + 320 * min(1, (t - h0 - .4) / .6), 960 - 40 * math.sin(min(1, (t - h0 - .4) / .6) * math.pi), 34, ang=t * 200)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    idx = {"p1": 1, "nudge": 1, "p2": 2, "p3": 3, "cta": 3}.get(tag, 0)
    header(fr, d, t, idx)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "p1":
        dy = bigcard(fr, d, t, t0, 0, y0=380, y1=1040)
        fr.text((250, 405 + dy), "नया T20 कप्तान", HB(58), WHITE)
        if dy < 5:
            if t > t0 + .25:
                fx.slam_word(fr, t, t0 + .25, "Shreyas Iyer", (130, 530), size=96, col=YEL, frm=200, font=HB)
                fr.text((130, 650), "उप-कप्तान: Tilak Varma", HB(50), WHITE)
            fr.text((130, 745), "स्क्वॉड से बाहर:", HB(52), (200, 220, 210))
            x = 130
            for j, nm in enumerate(["Bumrah", "Hardik", "Samson"]):
                ts = t0 + dur * .45 + j * .2
                if t > ts: x += namechip(fr, d, x, 830, nm, out=True, t=t, ts=ts + .1) + 20
    elif tag == "nudge":
        compact(fr, d, 1)
        d.rounded_rectangle((90, 470, 900, 1040), 34, fill=CARD, outline=GREY, width=4)
        for j in range(3):
            y = 510 + j * 160; ok = j == 0
            d.ellipse((120, y, 230, y + 110), fill=POINTS[j][2] if ok else GREY)
            fr.text((175, y + 55), str(j + 1), BK(60), INK, anchor="mm")
            if ok: fr.text((260, y + 22), "कप्तान Shreyas", HB(58), WHITE)
            else: d.rounded_rectangle((260, y + 36, 260 + 460 + int(50 * math.sin(t * 6 + j)), y + 76), 20, fill=(40, 96, 76))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=470, y1=1040)
        fr.text((250, 495 + dy), "Vaibhav Sooryavanshi", HB(56), WHITE)
        if dy < 5:
            fx.count_up(fr, t, t0 + .3, 15, (130, 600), size=200, col=CYAN, dur=.35, font=BK)
            xe = 130 + fr.d.textlength("15", font=BK(200)) + 24
            if t > t0 + .6:
                fr.text((xe, 630), "साल", HB(80), WHITE)
            if t > t0 + dur * .5:
                fx.verdict_pill(fr, t, t0 + dur * .5, "India का सबसे युवा डेब्यू", (130, 850), size=54, bg=CYAN, fg=INK, font=HB)
                fr.text((130, 950), "जुलाई 2026 · Sachin थे 16 के", HB(44), (200, 220, 210))
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=540, y1=1040)
        fr.text((250, 565 + dy), "भारत में सीरीज़ जीत", HB(56), WHITE)
        if dy < 5:
            if t > t0 + .3:
                fx.slam_word(fr, t, t0 + .3, "0", (140, 650), size=250, col=RED, frm=420, font=BK)
            fr.text((360, 690), "श्रीलंका", HB(70), WHITE)
            fr.text((360, 780), "किसी फ़ॉर्मेट में नहीं", HB(48), (200, 220, 210))
            if t > t0 + dur * .55:
                fx.verdict_pill(fr, t, t0 + dur * .55, "ODI सीरीज़: India 2-1", (140, 920), size=52, bg=YEL, fg=INK, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: आज 7 PM · 15 साल · 0 सीरीज़"; f = HB(44); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=YEL, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 393), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        d.rounded_rectangle((98, 760 + dy + 10, 908, 1040 + dy + 10), 30, fill=INK)
        d.rounded_rectangle((90, 760 + dy, 900, 1040 + dy), 30, fill=WHITE, outline=RED, width=6)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस क्रिकेट वाले दोस्त को", HB(52), RED)
        fr.text((120, 870 + dy), "जो 7 बजे", HB(54), INK)
        fr.text((120, 940 + dy), "रिमोट छीन लेता है!", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((780 + wob, 900 + dy, 850 + wob, 900 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 900 + dy), (845 + wob, 874 + dy), (845 + wob, 926 + dy)], fill=RED)

R = Reel("Trending_20261222", "cctv", LINES, tone="bright", seed=1222, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 214, 40), bg=(6, 12, 10, 230), font="xb", who_fg=(255, 214, 40),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 214, 40), fg=(6, 12, 10), fontfile=FB)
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
