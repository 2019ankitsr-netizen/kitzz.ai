"""Trending Today · Kaam Ki Khabar (Reel B) · Sun 13 Dec 2026 · "15 दिसंबर से: गाड़ी बीमा = 4 हिस्से!" — Group Chat (Hindi).
Facts (verified; Policybazaar "IRDAI introduces four-layer motor insurance structure"; Utkarsh current affairs "New motor
insurance rules from December 15: 4 key changes explained"):
- IRDAI circular (2 Nov 2026, IRDAI/CIR/MOT/10/2026): private car + two-wheeler policies issued from 15 Dec 2026 follow a
  four-section structure with standard wordings
- Section I third-party liability: mandatory · Section II occupant + pillion rider liability: optional
- Section III personal accident: mandatory for the owner-driver, optional for others · Section IV own damage: optional
- Optional covers are chosen on a customer option form (online/offline) that becomes part of the policy; the schedule must
  show cover + premium for each section separately; a Customer Information Sheet is issued at purchase
- Existing policyholders can add Section II mid-term (extra premium, same insurer, no need to cancel the TP policy)
- No general premium increase announced by IRDAI (so the reel makes no price claim)
Generic unbranded chat, drawn generic car / scooter / form; no insurer or app logos.
Usage: python3 episodes/trending_20261213_b_bima_4_hisse.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.4"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "पंद्रह दिसंबर से, गाड़ी का बीमा, चार हिस्सों में!", "15 दिसंबर से: गाड़ी बीमा = 4 हिस्से!",
         lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "पापा, जिनकी कार या स्कूटर है, ये ज़रूर देखें।", "पापा, जिनकी कार या स्कूटर है, ये देखें",
         lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। पहला हिस्सा, थर्ड पार्टी, ज़रूरी। तीसरा हिस्सा, मालिक का एक्सीडेंट कवर, ये भी ज़रूरी।",
         "1. थर्ड पार्टी + मालिक का एक्सीडेंट कवर: ज़रूरी", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, चारों हिस्से आ रहे हैं।", "सेव कर लो, चारों हिस्से आ रहे हैं", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। दूसरा हिस्सा, गाड़ी में बैठे लोग, और पीछे बैठी सवारी। चौथा, अपनी गाड़ी का नुकसान। ये दोनों, आपकी मर्ज़ी।",
         "2. सवारी कवर + अपनी गाड़ी का नुकसान: आपकी मर्ज़ी", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। अब एक ऑप्शन फ़ॉर्म भरना होगा। और पॉलिसी में, हर हिस्से का प्रीमियम, अलग दिखेगा।",
         "3. ऑप्शन फ़ॉर्म भरो · हर हिस्से का प्रीमियम अलग", lang="hi", tag="t3", sfx="pop"),
    Line(V, "रिन्यूअल पर, बिना पढ़े टिक मत करना। और पुरानी पॉलिसी में भी, सवारी कवर, बीच में जुड़ सकता है।",
         "बिना पढ़े टिक मत करो! सवारी कवर बीच में भी जुड़ता है", lang="hi", tag="warn", sfx="hit"),
    Line(V, "ये रील, पापा को भेजो, जिनकी गाड़ी का बीमा, इसी महीने रिन्यू होना है!",
         "पापा को भेजो, जिनका बीमा इसी महीने रिन्यू है!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि पंद्रह दिसंबर से, बीमा, चार हिस्सों में!", "क्योंकि 15 दिसंबर से… बीमा = 4 हिस्से!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

# generic family chat: pale butter wallpaper, indigo header (differs from 11 Dec teal / 9 Dec peach / 7 Dec mint / 3 Dec lavender)
BG, PAPER, INK = (246, 238, 205), (255, 255, 252), (24, 28, 48)
INDIGO, RED, GREEN, GOLD, GREY, BLUE = (52, 58, 140), (215, 45, 45), (32, 140, 90), (245, 180, 40), (150, 154, 166), (40, 95, 190)
ME, THEM = (226, 232, 255), (255, 255, 255)
SHADOW = (220, 208, 170)
WHITE = (255, 255, 255)
SECTIONS = [("I", "थर्ड पार्टी", True), ("II", "सवारी कवर", False), ("III", "मालिक PA", True), ("IV", "अपनी गाड़ी", False)]

CHAT = [
    ("hook", "बंटी", "पापा, बीमा अब 4 हिस्सों में!", False),
    ("who", "पापा", "बीमा तो एजेंट देख लेता है", False),
    ("t1", "पिंकी", "2 हिस्से ज़रूरी हैं पापा", True),
    ("t2", "मम्मी", "पीछे तो मैं ही बैठती हूँ!", False),
    ("t3", "पिंकी", "फ़ॉर्म मैं पढ़ के भरूँगी", True),
    ("warn", "पापा", "मेरा अगले हफ़्ते रिन्यू है!", False),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 56):
        for x in range((y // 56) % 2 * 28, W, 56): d.ellipse((x, y, x + 6, y + 6), fill=(232, 222, 184))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(214, 206, 176), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, INDIGO if mine else RED)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def car(d, x, y, s=1.0, col=(230, 70, 60)):
    """generic hatchback, (x, y) = left of the wheel line"""
    d.rounded_rectangle((x + 8, y - 70 * s + 10, x + 260 * s + 8, y + 10), 22 * s, fill=SHADOW)
    d.rounded_rectangle((x, y - 70 * s, x + 260 * s, y), 22 * s, fill=col, outline=INK, width=5)
    d.polygon([(x + 50 * s, y - 70 * s), (x + 85 * s, y - 125 * s), (x + 195 * s, y - 125 * s), (x + 230 * s, y - 70 * s)],
              fill=col, outline=INK)
    d.line((x + 50 * s, y - 70 * s, x + 85 * s, y - 125 * s, x + 195 * s, y - 125 * s, x + 230 * s, y - 70 * s), fill=INK, width=5)
    d.polygon([(x + 70 * s, y - 74 * s), (x + 95 * s, y - 115 * s), (x + 135 * s, y - 115 * s), (x + 135 * s, y - 74 * s)], fill=(200, 230, 245), outline=INK)
    d.polygon([(x + 145 * s, y - 74 * s), (x + 145 * s, y - 115 * s), (x + 188 * s, y - 115 * s), (x + 212 * s, y - 74 * s)], fill=(200, 230, 245), outline=INK)
    for wx in (x + 60 * s, x + 200 * s):
        d.ellipse((wx - 30 * s, y - 30 * s, wx + 30 * s, y + 30 * s), fill=INK)
        d.ellipse((wx - 12 * s, y - 12 * s, wx + 12 * s, y + 12 * s), fill=GREY)

def scooter(d, x, y, s=1.0, col=(60, 120, 220), rider=False):
    """generic scooter, (x, y) = left of the wheel line"""
    d.polygon([(x + 40 * s, y - 20 * s), (x + 60 * s, y - 80 * s), (x + 170 * s, y - 80 * s), (x + 190 * s, y - 20 * s)], fill=col, outline=INK)
    d.line((x + 40 * s, y - 20 * s, x + 60 * s, y - 80 * s, x + 170 * s, y - 80 * s, x + 190 * s, y - 20 * s), fill=INK, width=5)
    d.rounded_rectangle((x + 70 * s, y - 100 * s, x + 160 * s, y - 80 * s), 8, fill=INK)
    d.line((x + 190 * s, y - 20 * s, x + 215 * s, y - 140 * s), fill=INK, width=int(9 * s))
    d.line((x + 195 * s, y - 140 * s, x + 240 * s, y - 140 * s), fill=INK, width=int(8 * s))
    for wx in (x + 40 * s, x + 200 * s):
        d.ellipse((wx - 26 * s, y - 26 * s, wx + 26 * s, y + 26 * s), fill=INK)
        d.ellipse((wx - 10 * s, y - 10 * s, wx + 10 * s, y + 10 * s), fill=GREY)
    if rider:  # simple faceless pillion figure: round head + body block
        d.ellipse((x + 75 * s, y - 175 * s, x + 115 * s, y - 135 * s), fill=GOLD, outline=INK, width=4)
        d.rounded_rectangle((x + 70 * s, y - 135 * s, x + 120 * s, y - 95 * s), 12, fill=(240, 120, 160), outline=INK, width=4)

def tile(fr, d, x, y, sec, k=1.0, big=True, hi=False):
    n, lab, must = sec; w, h = 190, 220
    if k <= 0: return
    yy = y + (1 - eback(min(1, k))) * 60
    d.rounded_rectangle((x + 6, yy + 8, x + w + 6, yy + h + 8), 22, fill=SHADOW)
    d.rounded_rectangle((x, yy, x + w, yy + h), 22, fill=(255, 246, 200) if hi else WHITE, outline=INK, width=5 if hi else 4)
    fr.text((x + w / 2, yy + 50), n, BK(64), INDIGO, anchor="mm")
    fr.text((x + w / 2, yy + 118), lab, HB(33), INK, anchor="mm")
    c = GREEN if must else GREY
    d.rounded_rectangle((x + 14, yy + 156, x + w - 14, yy + 204), 18, fill=c)
    fr.text((x + w / 2, yy + 178), "ज़रूरी" if must else "मर्ज़ी", HB(34), WHITE, anchor="mm")

def counter(fr, d, x1, y0, i):
    d.rounded_rectangle((x1 - 150, y0 + 20, x1 - 30, y0 + 84), 20, fill=INK)
    fr.text((x1 - 90, y0 + 52), f"{i}/3", BK(42), (255, 210, 60), anchor="mm")

def hero(fr, t, R, tag, t0):
    d = fr.d
    x0, y0, x1, y1 = 80, 370, 900, 700
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), 34, fill=SHADOW)
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=PAPER, outline=INK, width=4)
    dur = R.line(tag).t1 - R.line(tag).t0 if tag in [L.tag for L in R.lines] else 2
    if tag in ("hook", "loop"):
        h0 = t0 if tag == "loop" else 0.0
        # date tile
        d.rounded_rectangle((x0 + 36, y0 + 30, x0 + 236, y0 + 230), 24, fill=WHITE, outline=INK, width=5)
        d.rounded_rectangle((x0 + 36, y0 + 30, x0 + 236, y0 + 92), 24, fill=RED)
        d.rectangle((x0 + 36, y0 + 70, x0 + 236, y0 + 92), fill=RED)
        fr.text((x0 + 136, y0 + 62), "दिसंबर", HB(38), WHITE, anchor="mm")
        fx.slam_word(fr, t, h0 + .02, "15", (x0 + 76, y0 + 92), size=110, col=INK, frm=200, font=BK)
        if t > h0 + .25: fr.text((x0 + 270, y0 + 30), "गाड़ी बीमा", HB(62), INK)
        if t > h0 + .35:
            fx.count_up(fr, t, h0 + .35, 4, (x0 + 270, y0 + 105), size=130, col=RED, dur=.2, font=BK)
        if t > h0 + .55: fr.text((x0 + 370, y0 + 150), "हिस्से!", HB(64), RED)
        if t > h0 + .4:
            k = eback(min(1, (t - h0 - .4) / .35))
            car(d, x0 + 560, y0 + 300, .9 * max(.1, k))
        if t > h0 + .7:
            fx.verdict_pill(fr, t, h0 + .7, "पापा, ये देखो!", (x0 + 36, y0 + 248), size=50, bg=INDIGO, fg=WHITE, font=HB)
    elif tag == "who":
        car(d, x0 + 50, y0 + 270, 1.0, (230, 70, 60))
        scooter(d, x0 + 380, y0 + 270, 1.0)
        fr.text((x0 + 650, y0 + 70), "कार?", HB(64), INK)
        fr.text((x0 + 650, y0 + 150), "स्कूटर?", HB(60), INK)
        if t > t0 + .8:
            fx.verdict_pill(fr, t, t0 + .8, "ये ज़रूर देखें", (x0 + 40, y0 + 20), size=50, bg=INDIGO, fg=WHITE, font=HB)
    elif tag in ("t1", "save", "t2"):
        idx = {"t1": 1, "save": 1, "t2": 2}[tag]
        counter(fr, d, x1, y0, idx)
        fr.text((x0 + 40, y0 + 18), "ज़रूरी" if tag == "t1" else ("4 हिस्से" if tag == "save" else "आपकी मर्ज़ी"), HB(56), INK)
        order = [0, 2] if tag == "t1" else ([0, 1, 2, 3] if tag == "save" else [0, 2, 1, 3])
        for j in range(4):
            x = x0 + 18 + j * 200; sec = SECTIONS[j]
            if tag == "t1":
                show = j in (0, 2); dl = .3 if j == 0 else dur * .45
                if show: tile(fr, d, x, y0 + 100, sec, (t - t0 - dl) / .35, hi=True)
                else: d.rounded_rectangle((x, y0 + 100, x + 190, y0 + 320), 22, outline=GREY, width=3)
            elif tag == "save":
                must = j in (0, 2)
                if must: tile(fr, d, x, y0 + 100, sec, 1)
                else:
                    d.rounded_rectangle((x, y0 + 100, x + 190, y0 + 320), 22, outline=GREY, width=3)
                    fr.text((x + 95, y0 + 210), "?", BK(80), GREY, anchor="mm")
            else:
                dl = {1: .3, 3: dur * .45}.get(j, -1)
                tile(fr, d, x, y0 + 100, sec, 1 if dl < 0 else (t - t0 - dl) / .35, hi=j in (1, 3))
    elif tag == "t3":
        counter(fr, d, x1, y0, 3)
        fr.text((x0 + 40, y0 + 18), "ऑप्शन फ़ॉर्म", HB(56), INK)
        # drawn form with tick boxes
        d.rounded_rectangle((x0 + 40, y0 + 100, x0 + 380, y0 + 310), 16, fill=WHITE, outline=INK, width=4)
        for j in range(4):
            y = y0 + 118 + j * 46
            d.rectangle((x0 + 60, y, x0 + 92, y + 32), outline=INK, width=4)
            if t > t0 + .3 + j * .3 and j in (0, 2):
                d.line((x0 + 64, y + 16, x0 + 74, y + 28, x0 + 90, y + 4), fill=GREEN, width=6)
            fr.text((x0 + 110, y - 6), SECTIONS[j][0], BK(32), INDIGO)
            d.rounded_rectangle((x0 + 170, y + 8, x0 + 350, y + 24), 8, fill=(222, 222, 230))
        # premium receipt: 4 separate lines
        if t > t0 + dur * .45:
            k = eback(min(1, (t - t0 - dur * .45) / .35))
            xx = x0 + 420
            d.rounded_rectangle((xx, y0 + 100 + (1 - k) * 40, xx + 360, y0 + 310), 16, fill=(255, 246, 200), outline=INK, width=4)
            for j in range(4):
                y = y0 + 116 + j * 46
                fr.text((xx + 20, y - 6), SECTIONS[j][0], BK(32), INDIGO)
                fr.text((xx + 110, y - 6), "₹ ___", HB(36), INK)
            fr.text((xx + 330, y0 + 112), "अलग", HB(36), RED, anchor="ra")
    elif tag == "warn":
        fr.text((x0 + 40, y0 + 18), "रिन्यूअल पर ध्यान!", HB(56), INK)
        d.rectangle((x0 + 60, y0 + 120, x0 + 160, y0 + 220), outline=INK, width=6)
        d.line((x0 + 72, y0 + 170, x0 + 102, y0 + 205, x0 + 150, y0 + 130), fill=GREEN, width=10)
        if t > t0 + .5:
            k = min(1, (t - t0 - .5) / .3)
            d.line((x0 + 40, y0 + 100, x0 + 40 + 140 * k, y0 + 100 + 140 * k), fill=RED, width=14)
        if t > t0 + .3: fr.text((x0 + 200, y0 + 125), "बिना पढ़े", HB(54), RED)
        if t > t0 + .5: fr.text((x0 + 200, y0 + 190), "टिक मत करो", HB(54), INK)
        if t > t0 + dur * .5:
            scooter(d, x0 + 560, y0 + 300, .85, rider=True)
            fx.verdict_pill(fr, t, t0 + dur * .5, "सवारी कवर: बीच में भी", (x0 + 40, y0 + 250), size=42, bg=GREEN, fg=WHITE, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(46); txt = "सेव: 15 दिसंबर · 4 हिस्से · 2 ज़रूरी"
    w = fr.d.textlength(txt, font=f) + 120
    fr.d.rounded_rectangle((90, 390, 90 + w, 490), 50, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 440, 26, fg)
    fr.text((180, 404), txt, f, fg)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=INDIGO)
    d.ellipse((96, 290, 148, 342), fill=WHITE); fr.text((122, 316), "सि", HB(30), INDIGO, anchor="mm")
    fr.text((166, 284), "सिंह परिवार", HB(44), WHITE)
    d.rounded_rectangle((640, 294, 886, 338), 20, fill=GOLD); fr.text((763, 316), "काम की खबर", HB(32), INK, anchor="mm")
    if tag == "cta":
        save_chip(fr, t, t0)
        return
    hero(fr, t, R, tag, t0)
    if tag in ("save", "loop"): return
    shown = []
    for i, (tg, who, txt, mine) in enumerate(CHAT):
        try: tt = R.T(tg)
        except KeyError: continue
        delay = .9 if tg == "hook" else 1.2
        if t >= tt + delay: shown.append((tt + delay, who, txt, mine))
    y = 716
    for ts, who, txt, mine in shown[-3:]:
        bubble(fr, y, who, txt, mine, (t - ts) / .3); y += 110

R = Reel("Trending_20261213_B", "swiss", LINES, tone="warm", seed=1213, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(24, 28, 60, 225), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: चारों हिस्से", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जिनका गाड़ी बीमा\nइसी महीने रिन्यू है!",
                 acc=(215, 45, 45), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.4 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
