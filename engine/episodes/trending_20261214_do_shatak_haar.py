"""Trending Today · Fan Buzz (Reel A) · Mon 14 Dec 2026 · "दो शतक, फिर भी हार? 340 भी कम पड़ गए!" — Breaking Board (Hindi-first).
India v Sri Lanka, 1st ODI, Visakhapatnam, Sun 13 Dec 2026 (India.com, Deccan Chronicle, ANI, ESPNcricinfo match report headline):
- India 340 all out (49.5 ov): Kohli 136 (96), Rohit 116 (108); India made only 63 in the last 11 overs, losing 7 wickets
- Kohli passed Sachin Tendulkar for most List A hundreds; Rohit (39 y 227 d) oldest ODI centurion from a top nation
- Sri Lanka 345/4 in 42.1 ov: Kusal Mendis 123 (95), Pavan Rathnayake 119 (87), 243 stand; won by 6 wickets, 47 balls to spare; SL lead 1-0
- 2nd ODI: Wed 16 Dec 2026
No team logos/jerseys/faces: drawn generic scoreboard, bat, ball, stumps, over bars; names as text.
Usage: python3 episodes/trending_20261214_do_shatak_haar.py OUT_DIR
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
    Line(V, "दो शतक, फिर भी हार? तीन सौ चालीस भी, कम पड़ गए!", "दो शतक, फिर भी हार? 340 भी कम पड़ गए!", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। रोहित एक सौ सोलह, कोहली एक सौ छत्तीस। कोहली ने, सचिन का लिस्ट ए रिकॉर्ड भी तोड़ा!",
         "1. रोहित 116 · कोहली 136 · सचिन का List A रिकॉर्ड टूटा!", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, पूरी लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। आखिरी ग्यारह ओवर में, सिर्फ़ तिरसठ रन, और सात विकेट!", "2. आखिरी 11 ओवर: सिर्फ़ 63 रन, 7 विकेट!", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। श्रीलंका ने, सैंतालीस गेंद पहले, तीन सौ पैंतालीस ठोक दिए!", "3. श्रीलंका 345/4 · 47 गेंद पहले!", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस क्रिकेट वाले दोस्त को भेजो, जो बोला था, तीन सौ चालीस तो सेफ है!",
         "उस क्रिकेट वाले दोस्त को भेजो जो बोला था '340 तो safe है!'", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "तो, दो शतक के बाद भी, हार?", "तो दो शतक के बाद भी… हार?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

NAVY, GRID, INK, WHITE = (10, 30, 34), (22, 52, 58), (8, 16, 20), (255, 255, 255)
RED, YEL, CYAN, PINK, GREEN, GREY, ORNG = (232, 44, 52), (255, 206, 40), (70, 205, 240), (255, 110, 170), (60, 210, 120), (110, 130, 140), (255, 150, 40)
CARD, PITCH = (20, 56, 64), (30, 70, 44)
POINTS = [("1", "रोहित 116 · कोहली 136", YEL), ("2", "आखिरी 11 ओवर: 63/7", RED), ("3", "SL 345/4 · 47 गेंद पहले", CYAN)]

def base():
    im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=GRID, width=2)
    for y in range(0, H, 60): d.line((0, y, W, y), fill=GRID, width=2)
    # stadium floodlights + crowd dots, background only (outside safe zone)
    for x in (120, 960):
        d.rectangle((x - 6, 60, x + 6, 230), fill=(40, 70, 76))
        d.rounded_rectangle((x - 60, 40, x + 60, 90), 10, fill=(230, 230, 200))
    d.ellipse((-200, 1500, W + 200, 2300), fill=PITCH)
    d.rectangle((470, 1560, 610, 1920), fill=(170, 150, 100))
    return im
BASE = base()

def header(fr, d, t, idx):
    d.rectangle((80, 284, 600, 346), fill=RED)
    if int(t / .5) % 2 == 0: d.ellipse((98, 302, 124, 328), fill=WHITE)
    fr.text((140, 287), "TRENDING · क्रिकेट", HB(44), WHITE)
    if idx:
        d.rounded_rectangle((770, 284, 1000, 346), 18, fill=WHITE)
        fr.text((885, 315), f"{idx}/3", BK(46), INK, anchor="mm")

def bat(d, x, y, s, ang, col=(226, 190, 120)):
    ca, sa = math.cos(ang), math.sin(ang)
    def P(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    d.polygon([P(-14, 0), P(14, 0), P(14, -90), P(-14, -90)], fill=(90, 60, 40))
    d.polygon([P(-34, 0), P(34, 0), P(30, 230), P(-30, 230)], fill=col, outline=INK)
    d.line([P(0, 20), P(0, 210)], fill=(190, 150, 90), width=max(2, int(4 * s)))

def ball(d, cx, cy, r, t=0.0):
    d.ellipse((cx - r + 5, cy - r + 6, cx + r + 5, cy + r + 6), fill=(4, 8, 10))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(200, 30, 40), outline=INK, width=4)
    a = t * 6
    d.arc((cx - r * .6, cy - r, cx + r * .6, cy + r), 80 + math.degrees(a) % 20, 280, fill=WHITE, width=3)

def stumps(d, x, y, fallen=0.0):
    for i in range(3):
        sx = x + i * 26; tilt = fallen * (i - 1) * 30
        d.line((sx, y, sx + tilt, y - 110 + abs(tilt) * .3), fill=(240, 230, 200), width=10)
    if fallen < .2: d.line((x - 4, y - 112, x + 56, y - 112), fill=ORNG, width=6)

def scoreboard(fr, d, t, t0, x, y, team, score, ov, col, w=810, h=170):
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 22, fill=(2, 6, 8))
    d.rounded_rectangle((x, y, x + w, y + h), 22, fill=(18, 18, 18), outline=col, width=6)
    d.rounded_rectangle((x + 18, y + 22, x + 210, y + h - 22), 14, fill=col)
    fr.text((x + 114, y + h / 2), team, BK(64), INK, anchor="mm")
    fr.text((x + 240, y + 18), score, BK(104), YEL)
    fr.text((x + w - 24, y + h - 24), ov, HB(42), WHITE, anchor="rs")

def compact(fr, d, upto, y0=376):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 70
        d.rounded_rectangle((90, y, 900, y + 62), 16, fill=CARD, outline=col, width=3)
        d.ellipse((102, y + 6, 152, y + 56), fill=col); fr.text((127, y + 31), n, BK(34), INK, anchor="mm")
        fr.text((172, y + 2), txt, HB(46), WHITE)

def bigcard(fr, d, t, t0, i, y0, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35))
    dy = (1 - k) * 160
    d.rounded_rectangle((98, y0 + dy + 10, 908, y1 + dy + 10), 34, fill=(2, 6, 8))
    d.rounded_rectangle((90, y0 + dy, 900, y1 + dy), 34, fill=CARD, outline=col, width=6)
    d.ellipse((115, y0 + dy + 22, 225, y0 + dy + 132), fill=col)
    fr.text((170, y0 + dy + 77), n, BK(84), INK, anchor="mm")
    return dy

def hook_vis(fr, d, t, h0, loop=False):
    fx.words_in(fr, t, h0, ["दो", "शतक,"], (100, 372), size=96, col=WHITE, gap=.06, font=HB)
    fx.verdict_pill(fr, t, h0 + .25, "फिर भी हार?", (460, 380), size=84, bg=RED, fg=WHITE, font=HB)
    fx.count_up(fr, t, h0 + .1, 340, (100, 500), size=230, col=YEL, dur=.4, font=BK)
    if t > h0 + .5: fr.text((100, 740), "भी कम पड़ गए!", HB(80), WHITE)
    if t > h0 + .6:
        k = eback(min(1, (t - h0 - .6) / .35))
        scoreboard(fr, d, t, h0, 90, 860 + (1 - k) * 60, "SL", "345/4", "42.1 ov", CYAN)
    if t > h0 + .35:
        ball(d, 840, 600, 40, t)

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
        fr.text((250, 405 + dy), "दोनों के शतक", HB(60), WHITE)
        if dy < 5:
            for j, (nm, v, col) in enumerate((("रोहित", 116, YEL), ("कोहली", 136, ORNG))):
                a = t - t0 - .3 - j * .45
                if a < 0: continue
                x = 130 + j * 390
                fr.text((x, 540), nm, HB(58), col)
                fx.count_up(fr, t, t0 + .3 + j * .45, v, (x, 600), size=150, col=WHITE, dur=.35, font=BK)
                bat(d, x + 320, 640, .4, .3 + math.sin(t * 4 + j) * .1)
            if t > t0 + dur * .5:
                fx.verdict_pill(fr, t, t0 + dur * .5, "सचिन का List A रिकॉर्ड पार!", (120, 880), size=54, bg=YEL, fg=INK, font=HB)
    elif tag == "nudge":
        compact(fr, d, 1)
        d.rounded_rectangle((90, 470, 900, 1040), 34, fill=CARD, outline=GREY, width=4)
        for j in range(3):
            y = 510 + j * 160; ok = j == 0
            d.ellipse((120, y, 230, y + 110), fill=POINTS[j][2] if ok else GREY)
            fr.text((175, y + 55), str(j + 1), BK(60), INK, anchor="mm")
            if ok: fr.text((260, y + 22), "116 + 136", HB(58), WHITE)
            else: d.rounded_rectangle((260, y + 36, 260 + 460 + int(50 * math.sin(t * 6 + j)), y + 76), 20, fill=(40, 80, 90))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=470, y1=1040)
        fr.text((250, 495 + dy), "आखिरी 11 ओवर", HB(60), WHITE)
        if dy < 5:
            # 11 over bars, short; wickets fall as dots
            runs = [9, 7, 4, 8, 5, 6, 3, 7, 6, 5, 3]; wk = {1, 3, 4, 6, 8, 9, 10}
            for j, rv in enumerate(runs):
                a = t - t0 - .3 - j * .08
                if a < 0: continue
                k = eout(min(1, a / .2)); x = 130 + j * 60; hh = rv * 14 * k
                d.rectangle((x, 780 - hh, x + 40, 780), fill=GREEN)
                if j in wk and k > .9: d.ellipse((x + 4, 790, x + 36, 822), fill=RED)
            d.line((120, 782, 800, 782), fill=WHITE, width=3)
            if t > t0 + 1.2:
                fx.slam_word(fr, t, t0 + 1.2, "63/7", (130, 850), size=130, col=RED, font=BK)
                stumps(d, 640, 990, fallen=min(1, max(0, (t - t0 - 1.4) / .3)))
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=540, y1=1040)
        fr.text((250, 565 + dy), "श्रीलंका का पीछा", HB(58), WHITE)
        if dy < 5:
            # chase bar overtaking the 340 line
            k = eout(min(1, max(0, (t - t0 - .3) / 1.0)))
            x0, x1 = 130, 860; tgt = x0 + (x1 - x0) * 340 / 360
            d.rounded_rectangle((x0, 700, x1, 760), 20, fill=(30, 40, 44))
            d.rounded_rectangle((x0, 700, x0 + (x1 - x0) * 345 / 360 * k, 760), 20, fill=CYAN)
            d.line((tgt, 680, tgt, 780), fill=YEL, width=6); fr.text((tgt - 40, 790), "340", BK(44), YEL)
            fr.text((x0, 800), f"{int(345 * k)}/4", BK(72), WHITE)
            if t > t0 + 1.3:
                fx.verdict_pill(fr, t, t0 + 1.3, "47 गेंद बाकी!", (130, 900), size=64, bg=CYAN, fg=INK, font=HB)
                fr.text((560, 915), "123 + 119", HB(54), WHITE)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 116 · 136 · 63/7 · 345"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=YEL, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        d.rounded_rectangle((98, 760 + dy + 10, 908, 1040 + dy + 10), 30, fill=(2, 6, 8))
        d.rounded_rectangle((90, 760 + dy, 900, 1040 + dy), 30, fill=WHITE, outline=RED, width=6)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस क्रिकेट वाले दोस्त को", HB(52), RED)
        fr.text((120, 870 + dy), "जो बोला था:", HB(54), INK)
        fr.text((120, 940 + dy), "'340 तो safe है!'", HB(54), INK)
        wob = math.sin(t * 6) * 10
        d.line((770 + wob, 980 + dy, 850 + wob, 980 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 980 + dy), (845 + wob, 954 + dy), (845 + wob, 1006 + dy)], fill=RED)

R = Reel("Trending_20261214", "xray", LINES, tone="bright", seed=1214, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 206, 40), bg=(8, 16, 20, 230), font="xb", who_fg=(255, 206, 40),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 206, 40), fg=(8, 16, 20), fontfile=FB)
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
