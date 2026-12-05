"""Trending Today · Fan Buzz (Reel A) · Sat 5 Dec 2026 · "Panchayat 5 आ गया! असली फुलेरा UP में नहीं?" — Group Chat (Hindi-first).
Panchayat Season 5 premiered on Prime Video on 3 Dec 2026 (midnight), all 8 episodes (32-47 min) (India TV X-review 3 Dec;
The Week 30 Nov; Esquire India). X reactions: Sachiv ji-Rinki love story, mostly positive, some mixed.
- Season 4: Manju Devi lost the panchayat election by 73 votes (Wikipedia; The Week)
- Phulera is a fictional UP village; the panchayat office scenes are shot in Mahodiya, Sehore district, Madhya Pradesh,
  about 40 km from Bhopal (Wikipedia "Panchayat (TV series)")
Format (checkpoint 29 Nov): hook <1.5 s, numbered 3-point list with persistent cards + 1/3 counter, save nudge ~38%,
end card = blinking save chip + one named send target, last line loops to the hook. 20-25 s.
No actor faces/likeness, no key art, no Prime Video / TVF logos: generic unbranded chat, drawn water tank + map pin; names as text.
Usage: python3 episodes/trending_20261205_panchayat5_phulera.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_A", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_A", "1.38"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "पंचायत फ़ाइव आ गया! पर असली फुलेरा, यूपी में नहीं!", "Panchayat 5 आ गया! असली फुलेरा UP में नहीं?", lang="hi", tag="hook", sfx="hit", gap=.12),
    Line(V, "एक। सीज़न फ़ोर में, मंजू देवी, सिर्फ़ तिहत्तर वोट से हारीं।", "1. मंजू देवी सिर्फ़ 73 वोट से हारीं", lang="hi", tag="p1", sfx="pop", gap=.12),
    Line(V, "सेव कर लो, लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="nudge", sfx="tick", gap=.1),
    Line(V, "दो। आठों एपिसोड, एक साथ आ गए। एक संडे का बिंज।", "2. 8 एपिसोड, एक संडे का binge", lang="hi", tag="p2", sfx="pop", gap=.12),
    Line(V, "तीन। पंचायत ऑफ़िस, एम पी के महोदिया में है। भोपाल से चालीस किलोमीटर।",
         "3. असली ऑफ़िस: महोदिया (MP), भोपाल से 40 km", lang="hi", tag="p3", sfx="hit", gap=.12),
    Line(V, "उस दोस्त को भेजो, जो सचिव जी और रिंकी का फ़ैन है।", "सचिव जी-रिंकी वाले दोस्त को भेजो!", lang="hi", tag="cta", sfx="pop", gap=.12),
    Line(V, "तो बताओ, असली फुलेरा, कहाँ है?", "तो बताओ… असली फुलेरा कहाँ है?", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# warm village-dusk chat wallpaper (peach), teal header: generic, not any real messenger's colours
BG, DOT, PAPER, INK = (252, 232, 208), (244, 216, 186), (255, 252, 246), (30, 28, 40)
TEAL, RED, GREEN, GOLD, GREY, BLUE, WHITE = (20, 120, 120), (215, 50, 45), (40, 140, 80), (245, 180, 40), (160, 155, 150), (45, 95, 185), (255, 255, 255)
ME, THEM = (210, 240, 236), (255, 255, 255)
POINTS = [("1", "सिर्फ़ 73 वोट से हार", GOLD), ("2", "8 एपिसोड, एक संडे", (120, 200, 255)), ("3", "असली ऑफ़िस: महोदिया, MP", (255, 140, 160))]

CHAT = [
    ("hook", "पिंकी", "Panchayat 5 आ गया!!", False),
    ("p1", "बंटी", "73 वोट... दिल टूट गया", True),
    ("p2", "गोलू", "संडे प्लान: पूरा सीज़न", False),
    ("p3", "पिंकी", "मुझे लगा UP में शूट हुआ!", False),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 50):
        for x in range((y // 50) % 2 * 25, W, 50): d.ellipse((x, y, x + 6, y + 6), fill=DOT)
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(46); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 96
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(220, 200, 180), width=2)
    fr.text((x + 30, y + 2 + dy), who, fw, TEAL if mine else RED)
    fr.text((x + 30, y + 30 + dy), text, f, INK)

def tank(d, cx, by, s=1.0, k=1.0):
    """generic village water tank on stilts (original doodle)"""
    if k <= 0: return
    s *= max(.05, k)
    for dx in (-70, -25, 25, 70):
        d.line((cx + dx * s, by, cx + dx * .6 * s, by - 150 * s), fill=INK, width=max(3, int(9 * s)))
    d.line((cx - 60 * s, by - 60 * s, cx + 60 * s, by - 60 * s), fill=INK, width=max(2, int(6 * s)))
    d.rounded_rectangle((cx - 95 * s + 8, by - 290 * s + 10, cx + 95 * s + 8, by - 150 * s + 10), 20, fill=(220, 195, 170))
    d.rounded_rectangle((cx - 95 * s, by - 290 * s, cx + 95 * s, by - 150 * s), 20, fill=(150, 200, 220), outline=INK, width=6)
    d.polygon([(cx - 105 * s, by - 290 * s), (cx, by - 340 * s), (cx + 105 * s, by - 290 * s)], fill=(110, 160, 190), outline=INK)
    d.line([(cx - 105 * s, by - 290 * s), (cx, by - 340 * s), (cx + 105 * s, by - 290 * s)], fill=INK, width=6)

def pin(d, cx, cy, r=60, col=RED, k=1.0):
    if k <= 0: return
    r *= k
    d.ellipse((cx - r + 6, cy - r + 8, cx + r + 6, cy + r + 8), fill=(220, 195, 170))
    d.polygon([(cx - r * .8, cy + r * .5), (cx, cy + r * 2.1), (cx + r * .8, cy + r * .5)], fill=col, outline=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=6)
    d.ellipse((cx - r * .4, cy - r * .4, cx + r * .4, cy + r * .4), fill=WHITE, outline=INK, width=4)

def hero_box(d, y0=370, y1=700):
    d.rounded_rectangle((80 + 6, y0 + 8, 900 + 6, y1 + 8), 34, fill=(225, 200, 175))
    d.rounded_rectangle((80, y0, 900, y1), 34, fill=PAPER, outline=INK, width=4)

def compact(fr, d, upto, active, t, t0, y0=380):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 92; on = i == active
        k = eback(min(1, (t - t0) / .35)) if on else 1
        d.rounded_rectangle((90 + 6, y + 8, 90 + 810 * k + 6, y + 80 + 8), 22, fill=(225, 200, 175))
        d.rounded_rectangle((90, y, 90 + 810 * k, y + 80), 22, fill=(255, 240, 170) if on else WHITE, outline=INK, width=4)
        if k > .8:
            d.ellipse((104, y + 10, 164, y + 70), fill=col, outline=INK, width=4); fr.text((134, y + 40), n, BK(38), INK, anchor="mm")
            fr.text((186, y + 8), txt, HB(52), INK)

def counter(fr, d, i):
    d.rounded_rectangle((640, 294, 886, 338), 20, fill=GOLD); fr.text((763, 316), f"3 बातें · {i}/3", HB(32), INK, anchor="mm")

def hook_vis(fr, d, t, h0, loop=False):
    hero_box(d, 370, 760)
    fx.slam_word(fr, t, h0 + .02, "Panchayat 5", (120, 395), size=96, col=TEAL, font=BK)
    fx.words_in(fr, t, h0 + .25, ["असली", "फुलेरा"], (120, 520), size=84, col=INK, gap=.08, font=HB)
    fx.verdict_pill(fr, t, h0 + .5, "UP में नहीं?", (120, 625), size=80, bg=RED, fg=WHITE, font=HB)
    if t > h0 + .7:
        k = eback((t - h0 - .7) / .3)
        tank(d, 810, 750, .72, k)
    if loop and t > h0 + 1.0:
        pin(d, 560, 640, 34, RED, eback((t - h0 - 1.0) / .3))

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=TEAL)
    d.ellipse((96, 290, 148, 342), fill=WHITE); fr.text((122, 316), "B", BK(34), TEAL, anchor="mm")
    fr.text((166, 284), "Binge Gang", HB(44), WHITE)
    idx = {"p1": 1, "nudge": 1, "p2": 2, "p3": 3, "cta": 3}.get(tag, 0)
    if idx: counter(fr, d, idx)
    else:
        d.rounded_rectangle((640, 294, 886, 338), 20, fill=GOLD); fr.text((763, 316), "TRENDING", BK(30), INK, anchor="mm")
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "p1":
        compact(fr, d, 1, 0, t, t0)
        hero_box(d, 490, 800)
        fr.text((120, 505), "Season 4 का चुनाव", HB(54), INK)
        fx.count_up(fr, t, t0 + .3, 73, (120, 570), size=170, col=RED, dur=.5, font=BK)
        if t > t0 + .7: fr.text((370, 630), "वोट से हार!", HB(70), RED)
        if t > t0 + 1.2:
            d.rounded_rectangle((120, 730, 120 + 700 * eout((t - t0 - 1.2) / .5), 780), 14, fill=(245, 225, 200), outline=INK, width=3)
            fr.text((140, 730), "मंजू देवी", HB(40), INK)
    elif tag == "nudge":
        compact(fr, d, 1, -1, t, t0)
        hero_box(d, 490, 800)
        for j in range(1, 3):
            y = 520 + (j - 1) * 120
            d.ellipse((120, y, 190, y + 70), fill=GREY); fr.text((155, y + 35), str(j + 1), BK(40), WHITE, anchor="mm")
            d.rounded_rectangle((220, y + 18, 220 + 460 + int(60 * math.sin(t * 6 + j)), y + 56), 18, fill=(235, 225, 212))
        fr.text((120, 745), "सेव कर लो!", HB(46), RED)
    elif tag == "p2":
        compact(fr, d, 2, 1, t, t0)
        hero_box(d, 580, 800)
        for e in range(8):
            if t < t0 + .25 + e * .1: continue
            x = 120 + e * 96
            d.rounded_rectangle((x, 610, x + 80, 690), 12, fill=TEAL, outline=INK, width=4)
            d.polygon([(x + 30, 630), (x + 30, 670), (x + 58, 650)], fill=WHITE)
        if t > t0 + 1.2:
            fx.verdict_pill(fr, t, t0 + 1.2, "Sunday binge!", (120, 705), size=60, bg=INK, fg=GOLD, font=BK)
    elif tag == "p3":
        compact(fr, d, 3, 2, t, t0)
        hero_box(d, 670, 900)
        pin(d, 200, 750, 50, RED, eback((t - t0 - .3) / .3))
        if t > t0 + .6:
            fr.text((300, 690), "महोदिया, सीहोर (MP)", HB(56), INK)
        if t > t0 + 1.3:
            d.line((300, 800, 300 + 380 * eout((t - t0 - 1.3) / .6), 800), fill=TEAL, width=8)
            fr.text((300, 815), "भोपाल से 40 km", HB(52), TEAL)
            tank(d, 845, 893, .4)
    elif tag == "cta":
        compact(fr, d, 3, -1, t, t0, y0=500)
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (GOLD, INK) if blink else (INK, GOLD)
        txt = "सेव कर लो: 73 · 8 एपिसोड · MP"; f = HB(46); w = fr.d.textlength(txt, font=f) + 110
        d.rounded_rectangle((90, 384, 90 + w, 470), 43, fill=bg, outline=INK, width=4)
        icon(d, "save", 140, 427, 24, fg); fr.text((180, 392), txt, f, fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        d.rounded_rectangle((90 + 8, 790 + dy + 10, 900 + 8, 1040 + dy + 10), 30, fill=(225, 200, 175))
        d.rounded_rectangle((90, 790 + dy, 900, 1040 + dy), 30, fill=WHITE, outline=INK, width=5)
        icon(d, "send", 150, 850 + dy, 40, RED)
        fr.text((210, 808 + dy), "उस दोस्त को भेजो", HB(58), RED)
        fr.text((120, 900 + dy), "जो सचिव जी-रिंकी", HB(56), INK)
        fr.text((120, 966 + dy), "का फ़ैन है!", HB(56), INK)
        wob = math.sin(t * 6) * 10
        d.line((740 + wob, 990 + dy, 830 + wob, 990 + dy), fill=RED, width=12)
        d.polygon([(865 + wob, 990 + dy), (828 + wob, 964 + dy), (828 + wob, 1016 + dy)], fill=RED)
        return
    if tag in ("loop", "nudge"): return
    # chat bubbles under the hero
    shown = []
    for tg, who, txt, mine in CHAT:
        try: tt = R.T(tg)
        except KeyError: continue
        delay = 1.0 if tg == "hook" else 1.3
        if t >= tt + delay: shown.append((tt + delay, who, txt, mine))
    ybase = {"hook": 790, "p1": 830, "p2": 830, "p3": 930}.get(tag, 830)
    if shown:
        ts, who, txt, mine = shown[-1]
        bubble(fr, ybase, who, txt, mine, (t - ts) / .3)

R = Reel("Trending_20261205", "story", LINES, tone="bright", seed=1205, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(245, 180, 40), bg=(24, 30, 40, 225), font="xb", who_fg=(245, 180, 40),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो, पूरी लिस्ट आ रही है", icon="save", at=s, dur=3.0, bg=(245, 180, 40), fg=(18, 18, 24), fontfile=FB)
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
