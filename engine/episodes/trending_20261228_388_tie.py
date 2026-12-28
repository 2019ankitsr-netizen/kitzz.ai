"""Trending Today · Fan Buzz (Reel A) · Mon 28 Dec 2026 · posts 6:13 PM IST · Breaking Board (Hindi-first).
"388 बनाए, फिर भी हारे!" — Vijay Hazare Trophy 2026-27, Jharkhand v Hyderabad, KSCA ground Bengaluru, Sun 27 Dec 2026.
Facts (Rajasthan Royals match report 27 Dec 2026 "Aman Rao's hundred helps Hyderabad beat Jharkhand in Super Over thriller";
NewsDive 28 Dec 2026 round report; Indian Opinion "Today in India: 28 December 2026"):
- Jharkhand 388 all out (49.2 ov): Utkarsh Singh 150, captain Kumar Kushagra 127
- Hyderabad 388 all out (50 ov): openers Aman Rao 105 (99) + captain Abhirath Reddy 120 (72) put on 200 in 23 overs
- Last over: 3 needed, 3 wickets in hand; three wickets fell (last man run out off the final ball) -> tie
- Super Over: Hyderabad 14/0, Jharkhand 7 -> Hyderabad won. 776 runs in the match.
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No player faces / likeness / team logos / jerseys: drawn scoreboard, generic bat + ball + stumps; names as text only.
Usage: python3 episodes/trending_20261228_388_tie.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.7"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "तीन सौ अठासी रन बनाए, फिर भी हारे! कैसे?",
         "388 रन बनाए, फिर भी हारे! कैसे?", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। झारखंड, तीन सौ अठासी। उत्कर्ष, एक सौ पचास। कुशाग्र, एक सौ सत्ताईस।",
         "1. Jharkhand 388 · Utkarsh 150 · Kushagra 127", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। हैदराबाद के ओपनर्स, तेईस ओवर में, दो सौ! अभिरथ, बहत्तर गेंद में, एक सौ बीस।",
         "2. Hyderabad: 23 ओवर में 200 · Abhirath 120 (72 गेंद)", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। आखिरी ओवर, तीन रन चाहिए, तीन विकेट बाकी। तीनों गिरे! टाई। सुपर ओवर, चौदह बनाम सात!",
         "3. 3 रन, 3 विकेट… तीनों गिरे! TIE · Super Over 14-7", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो कहता है, वनडे बोरिंग है!",
         "उस दोस्त को भेजो जो कहता है 'ODI बोरिंग है!'", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "तीन सौ अठासी बनाए, फिर भी हारे!", "388 बनाए… फिर भी हारे!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# dark teal scoreboard with lime + coral accents (new vs 24 Dec navy board / 22 Dec stadium green)
BG, GRID, INK, WHITE = (8, 40, 44), (16, 56, 60), (4, 14, 16), (255, 255, 255)
RED, YEL, CYAN, PINK, GREEN, GREY, ORNG = (240, 70, 70), (255, 206, 50), (90, 220, 230), (255, 110, 140), (160, 230, 60), (120, 150, 150), (255, 150, 40)
CARD = (18, 70, 76)
POINTS = [("1", "Jharkhand 388", YEL), ("2", "Hyderabad: 23 ओवर में 200", GREEN), ("3", "TIE · Super Over 14-7", PINK)]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=GRID, width=2)
    for y in range(0, H, 60): d.line((0, y, W, y), fill=GRID, width=2)
    for i in range(-2, 20):
        x = i * 90
        d.polygon([(x, 120), (x + 45, 120), (x + 105, 200), (x + 60, 200)], fill=(20, 70, 70))
    for r in range(6):
        for x in range((r % 2) * 22, W, 44):
            d.ellipse((x, 1440 + r * 70, x + 30, 1470 + r * 70), fill=(18, 60, 64))
    return im
BASE = base()

def header(fr, d, t, idx):
    d.rectangle((80, 284, 640, 346), fill=RED)
    if int(t / .5) % 2 == 0: d.ellipse((98, 302, 124, 328), fill=WHITE)
    fr.text((140, 287), "BREAKING · Vijay Hazare", HB(42), WHITE)
    if idx:
        d.rounded_rectangle((770, 284, 1000, 346), 18, fill=WHITE)
        fr.text((885, 315), f"{idx}/3", BK(46), INK, anchor="mm")
    else:
        d.rounded_rectangle((660, 284, 1000, 346), 18, fill=YEL)
        fr.text((830, 315), "388 = 388", BK(40), INK, anchor="mm")

def stumps(d, x, y, s=1.0, fall=0.0):
    for k in range(3):
        xx = x + k * 40 * s; a = fall * (k - 1) * .5
        top = (xx + 11 * s + math.sin(a) * 230 * s, y + (1 - math.cos(a)) * 230 * s)
        base_ = (xx + 11 * s, y + 230 * s)
        d.line((base_[0] + 4, base_[1] + 6, top[0] + 4, top[1] + 6), fill=INK, width=int(22 * s))
        d.line((base_, top), fill=(250, 236, 200), width=int(22 * s))
    if fall < .1: d.rounded_rectangle((x - 6, y - 14 * s, x + 108 * s, y + 2), 6, fill=ORNG, outline=INK, width=3)

def ball(d, cx, cy, r, ang=0.0, col=(220, 50, 50)):
    d.ellipse((cx - r + 4, cy - r + 6, cx + r + 4, cy + r + 6), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=4)
    d.arc((cx - r * .7, cy - r, cx + r * .7, cy + r), 70 + ang, 290 + ang, fill=WHITE, width=4)

def compact(fr, d, upto, y0=376):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 70
        d.rounded_rectangle((90, y, 900, y + 62), 16, fill=CARD, outline=col, width=3)
        d.ellipse((102, y + 6, 152, y + 56), fill=col); fr.text((127, y + 31), n, BK(34), INK, anchor="mm")
        fr.text((172, y + 2), txt, HB(46), WHITE)

def bigcard(fr, d, t, t0, i, y0, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35))
    dy = (1 - k) * 160
    d.rounded_rectangle((98, y0 + dy + 10, 908, y1 + dy + 10), 34, fill=INK)
    d.rounded_rectangle((90, y0 + dy, 900, y1 + dy), 34, fill=CARD, outline=col, width=6)
    d.ellipse((115, y0 + dy + 22, 225, y0 + dy + 132), fill=col)
    fr.text((170, y0 + dy + 77), n, BK(84), INK, anchor="mm")
    return dy

def score_row(fr, d, t, ts, x, y, team, score, col):
    k = eback(min(1, max(0, (t - ts) / .3)))
    if k <= 0: return
    yy = y + (1 - k) * 40
    d.rounded_rectangle((x, yy, x + 800, yy + 100), 18, fill=INK, outline=col, width=4)
    fr.text((x + 30, yy + 18), team, HB(54), WHITE)
    fr.text((x + 770, yy + 50), score, BK(70), col, anchor="rm")

def hook_vis(fr, d, t, h0, loop=False):
    fx.count_up(fr, t, h0, 388, (100, 380), size=230, col=YEL, dur=.4, font=BK)
    if t > h0 + .35: fr.text((100, 620), "रन बनाए…", HB(80), WHITE)
    fx.verdict_pill(fr, t, h0 + .6, "फिर भी हारे!", (100, 740), size=84, bg=RED, fg=WHITE, font=HB)
    if t > h0 + .95 and not loop:
        fx.words_in(fr, t, h0 + .95, ["कैसे?"], (100, 900), size=84, col=CYAN, gap=.06, font=HB)
    if t > h0 + .4:
        k = min(1, (t - h0 - .4) / .5)
        stumps(d, 720, 660, .8, fall=eout(max(0, (t - h0 - .8) / .3)))
        ball(d, 980 - 220 * k, 900 - 80 * math.sin(k * math.pi), 30, ang=t * 200)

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
        fr.text((250, 405 + dy), "Jharkhand पहले", HB(60), WHITE)
        if dy < 5:
            fx.count_up(fr, t, t0 + .2, 388, (130, 530), size=150, col=YEL, dur=.4, font=BK)
            if t > t0 + .55: fr.text((470, 570), "ऑल आउट", HB(56), WHITE)
            score_row(fr, d, t, t0 + dur * .35, 100, 730, "Utkarsh Singh", "150", YEL)
            score_row(fr, d, t, t0 + dur * .62, 100, 850, "कप्तान Kushagra", "127", CYAN)
    elif tag == "nudge":
        compact(fr, d, 1)
        d.rounded_rectangle((90, 470, 900, 1040), 34, fill=CARD, outline=GREY, width=4)
        for j in range(3):
            y = 510 + j * 160; ok = j == 0
            d.ellipse((120, y, 230, y + 110), fill=POINTS[j][2] if ok else GREY)
            fr.text((175, y + 55), str(j + 1), BK(60), INK, anchor="mm")
            if ok: fr.text((260, y + 22), "Jharkhand 388", HB(58), WHITE)
            else: d.rounded_rectangle((260, y + 36, 260 + 460 + int(50 * math.sin(t * 6 + j)), y + 76), 20, fill=(30, 96, 100))
    elif tag == "p2":
        compact(fr, d, 1)
        dy = bigcard(fr, d, t, t0, 1, y0=470, y1=1040)
        fr.text((250, 495 + dy), "Hyderabad के ओपनर्स", HB(58), WHITE)
        if dy < 5:
            fx.count_up(fr, t, t0 + .2, 200, (130, 600), size=150, col=GREEN, dur=.4, font=BK)
            if t > t0 + .5: fr.text((470, 640), "रन · 23 ओवर", HB(56), WHITE)
            score_row(fr, d, t, t0 + dur * .5, 100, 800, "Abhirath (72 गेंद)", "120", GREEN)
            if t > t0 + dur * .5: ball(d, 820, 760, 26, ang=t * 220)
    elif tag == "p3":
        compact(fr, d, 2)
        dy = bigcard(fr, d, t, t0, 2, y0=540, y1=1040)
        fr.text((250, 565 + dy), "आखिरी ओवर", HB(60), WHITE)
        if dy < 5:
            ph = (t - t0) / dur
            if ph < .5:
                fr.text((130, 680), "3 रन चाहिए", HB(60), YEL)
                fr.text((130, 760), "3 विकेट बाकी", HB(60), CYAN)
                for j in range(3):
                    if ph > .22 + j * .08:
                        cross_x = 560 + j * 110
                        d.ellipse((cross_x, 760, cross_x + 80, 840), fill=RED)
                        fr.text((cross_x + 40, 800), "W", BK(48), WHITE, anchor="mm")
            else:
                fx.slam_word(fr, t, t0 + dur * .5, "TIE!", (130, 660), size=130, col=PINK, frm=220, font=BK)
                if t > t0 + dur * .62:
                    d.rounded_rectangle((420, 680, 890, 800), 20, fill=INK, outline=YEL, width=4)
                    fr.text((655, 740), "Super Over", HB(54), YEL, anchor="mm")
                if t > t0 + dur * .72:
                    fx.verdict_pill(fr, t, t0 + dur * .72, "Hyderabad 14 · Jharkhand 7", (130, 880), size=54, bg=YEL, fg=INK, font=HB)
    elif tag == "cta":
        compact(fr, d, 3, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        txt = "सेव: 388 = 388 · Super Over 14-7"; f = HB(44); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=YEL, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        d.rounded_rectangle((98, 760 + dy + 10, 908, 1040 + dy + 10), 30, fill=INK)
        d.rounded_rectangle((90, 760 + dy, 900, 1040 + dy), 30, fill=WHITE, outline=RED, width=6)
        icon(d, "send", 150, 820 + dy, 40, RED)
        fr.text((210, 778 + dy), "उस दोस्त को भेजो", HB(54), RED)
        fr.text((120, 870 + dy), "जो कहता है", HB(52), INK)
        fr.text((120, 940 + dy), "'ODI बोरिंग है!'", HB(56), INK)
        wob = math.sin(t * 6) * 10
        d.line((790 + wob, 820 + dy, 850 + wob, 820 + dy), fill=RED, width=12)
        d.polygon([(880 + wob, 820 + dy), (845 + wob, 794 + dy), (845 + wob, 846 + dy)], fill=RED)

R = Reel("Trending_20261228", "cctv", LINES, tone="bright", seed=1228, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 206, 50), bg=(150, 30, 40, 230), font="xb", who_fg=(255, 206, 50),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(255, 206, 50), fg=(18, 18, 24), fontfile=FB)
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
