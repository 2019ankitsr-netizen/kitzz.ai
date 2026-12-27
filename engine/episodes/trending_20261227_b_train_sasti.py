"""Trending Today · Kaam Ki Khabar (Reel B) · Sun 27 Dec 2026 · posts 3:43 PM IST · Group Chat (Hindi).
"जनवरी से 40+ ट्रेनें सस्ती! पर नंबर भी बदलेगा" — superfast tag removed from slow trains.
Facts (verified):
- From the first week of January 2027 at least 40+ trains (Transclew zone lists: 48 minimum) lose the superfast tag; Central
  Railway's 18 from 1 Jan, East Central's 20 between 1-7 Jan (Transclew 3-4 Nov 2026; Business Today 4 & 6 Nov 2026)
- Superfast surcharge dropped, flat per passenger: second class Rs 15, sleeper Rs 30, AC chair / 3A / 2A Rs 45, 1A Rs 75
  (Business Today 4 Nov + 6 Nov; Transclew)
- New numbers: Sapt Kranti 12557/12558 -> 15577/15578 (BT 4 Nov + 6 Nov, Transclew); Goa Express 12779/12780 -> 17379/17380
  (Transclew); Tanakpur-Delhi 12035/12036 -> 15317/15318 (BT x2)
- Why: a superfast must average at least 55 km/h over the whole run, stops included (Railway Board rule; BT, Transclew)
- Other way round: 8 Tamil Nadu trains become superfast -> surcharge starts (BT 6 Nov; Transclew)
Generic unbranded family chat; drawn train / ticket / number board / speedometer; no IRCTC or railway logo, no app UI clone.
Usage: python3 episodes/trending_20261227_b_train_sasti.py OUT_DIR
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
    Line(V, "जनवरी से, चालीस से ज़्यादा ट्रेनें, सस्ती! पर नंबर भी, बदलेगा।",
         "जनवरी से 40+ ट्रेनें सस्ती! पर नंबर भी बदलेगा", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "पापा, ट्रेन से घर जाते हो? तीन बातें, नोट करो।",
         "पापा, ट्रेन से घर जाते हो? 3 बातें नोट करो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। इनका सुपरफ़ास्ट टैग, हट रहा है। हर टिकट पर, स्लीपर में तीस रुपये, एसी में पैंतालीस रुपये, कम।",
         "1. Superfast टैग हटा: Sleeper ₹30 · AC ₹45 कम", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, नंबर वाली बात, आ रही है।", "सेव कर लो, नंबर वाली बात आ रही है", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। ट्रेन का नंबर, बदलेगा। सप्त क्रांति, बारह पाँच पाँच सात, अब, पंद्रह पाँच सात सात। बुकिंग से पहले, नया नंबर देखो।",
         "2. नंबर बदलेगा: सप्त क्रांति 12557 अब 15577", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। वजह? सुपरफ़ास्ट को, औसत पचपन किलोमीटर प्रति घंटा, चलना होता है। ये ट्रेनें, धीमी निकलीं।",
         "3. वजह: औसत स्पीड 55 km/h से कम निकली", lang="hi", tag="t3", sfx="pop"),
    Line(V, "पर उल्टा भी है। तमिलनाडु की, आठ ट्रेनें, अब सुपरफ़ास्ट बनेंगी, यानी, थोड़ी महंगी।",
         "उल्टा भी: तमिलनाडु की 8 ट्रेनें थोड़ी महंगी", lang="hi", tag="note", sfx="hit"),
    Line(V, "ये रील, पापा को भेजो, जिन्हें ट्रेन का नंबर, ज़ुबानी याद है!",
         "पापा को भेजो, जिन्हें नंबर ज़ुबानी याद है!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि जनवरी से, नंबर बदल रहा है!", "क्योंकि जनवरी से… नंबर बदल रहा है!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

# generic family chat: pale mint wallpaper, deep maroon header (vs 24 Dec butter/indigo, 22 Dec peach/green)
BG, PAPER, INK = (222, 242, 232), (255, 255, 252), (30, 26, 40)
TEAL, RED, GREEN, GOLD, GREY, BLUE = (128, 28, 52), (210, 50, 40), (32, 140, 90), (245, 180, 40), (150, 150, 160), (40, 95, 190)
ME, THEM = (252, 228, 232), (255, 255, 255)
SHADOW = (190, 220, 204)
WHITE = (255, 255, 255)
TRAINC = (40, 95, 190)

CHAT = [
    ("hook", "बंटी", "पापा, जनवरी से ट्रेन सस्ती!", True),
    ("who", "पापा", "सच में? कितनी?", False),
    ("t1", "पिंकी", "Sleeper में ₹30 कम!", True),
    ("t2", "पापा", "पर मुझे तो 12557 याद है!", False),
    ("t3", "मम्मी", "धीमी है, तभी तो!", False),
    ("note", "बंटी", "चेन्नई वाली मौसी के लिए उल्टा!", True),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 56):
        for x in range((y // 56) % 2 * 28, W, 56): d.ellipse((x, y, x + 6, y + 6), fill=(204, 230, 216))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(206, 200, 190), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, TEAL if mine else RED)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def train(d, x, y, s=1.0, cars=2, col=TRAINC):
    """generic flat locomotive + coaches, no livery/logo"""
    w, h = 190 * s, 120 * s
    for c in range(cars, -1, -1):
        cx = x + c * (w + 12 * s)
        d.rounded_rectangle((cx + 6, y + 8, cx + w + 6, y + h + 8), int(16 * s), fill=SHADOW)
        if c == 0:
            d.rounded_rectangle((cx, y, cx + w, y + h), int(22 * s), fill=col, outline=INK, width=5)
            d.rounded_rectangle((cx + 16 * s, y + 18 * s, cx + 80 * s, y + 62 * s), 8, fill=(200, 230, 250), outline=INK, width=3)
            d.ellipse((cx + 10 * s, y + 80 * s, cx + 30 * s, y + 100 * s), fill=GOLD, outline=INK)
        else:
            d.rounded_rectangle((cx, y, cx + w, y + h), int(14 * s), fill=(220, 70, 60), outline=INK, width=5)
            for j in range(3):
                wx = cx + 18 * s + j * 56 * s
                d.rectangle((wx, y + 22 * s, wx + 40 * s, y + 58 * s), fill=(250, 240, 210), outline=INK, width=3)
        for wx in (cx + 40 * s, cx + w - 40 * s):
            d.ellipse((wx - 18 * s, y + h - 10 * s, wx + 18 * s, y + h + 26 * s), fill=INK)
    d.line((x - 20, y + h + 30 * s, x + (cars + 1) * (w + 12 * s), y + h + 30 * s), fill=INK, width=5)

def ticket(fr, d, x, y, s=1.0):
    w, h = 300 * s, 150 * s
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 18, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=(255, 246, 220), outline=INK, width=5)
    for j in range(5): d.ellipse((x + 210 * s - 6, y + 14 + j * 26 * s, x + 210 * s + 6, y + 26 + j * 26 * s), fill=INK)
    fr.text((x + 105 * s, y + h / 2), "TICKET", BK(int(40 * s)), INK, anchor="mm")

def board(fr, d, x, y, num, col=INK, fg=(255, 210, 60), w=300):
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + 108), 14, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + 100), 14, fill=col, outline=INK, width=4)
    fr.text((x + w / 2, y + 50), num, BK(70), fg, anchor="mm")

def gauge(fr, d, cx, cy, r, val, k=1.0):
    d.pieslice((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=WHITE, outline=INK, width=5)
    d.pieslice((cx - r, cy - r, cx + r, cy + r), 180 + 180 * 55 / 110, 360, fill=(200, 235, 210))
    d.arc((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=INK, width=6)
    for v in range(0, 111, 11):
        a = math.radians(180 + 180 * v / 110)
        d.line((cx + (r - 18) * math.cos(a), cy + (r - 18) * math.sin(a), cx + r * math.cos(a), cy + r * math.sin(a)), fill=INK, width=4)
    a55 = math.radians(180 + 180 * 55 / 110)
    d.line((cx, cy, cx + r * math.cos(a55), cy + r * math.sin(a55)), fill=GREEN, width=6)
    v = val * k; a = math.radians(180 + 180 * v / 110)
    d.line((cx, cy, cx + (r - 26) * math.cos(a), cy + (r - 26) * math.sin(a)), fill=RED, width=10)
    d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=INK)
    fr.text((cx + r * math.cos(a55) + 14, cy + r * math.sin(a55) - 44), "55", BK(40), GREEN)

def counter(fr, d, x1, y0, i):
    d.rounded_rectangle((x1 - 150, y0 + 20, x1 - 30, y0 + 84), 20, fill=INK)
    fr.text((x1 - 90, y0 + 52), f"{i}/3", BK(42), (255, 210, 60), anchor="mm")

def hero(fr, t, R, tag, t0):
    d = fr.d
    x0, y0, x1, y1 = 80, 370, 900, 700
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), 34, fill=SHADOW)
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=PAPER, outline=INK, width=4)
    L = R.line(tag); dur = L.t1 - L.t0
    if tag in ("hook", "loop"):
        h0 = t0 if tag == "loop" else 0.0
        fr.text((x0 + 40, y0 + 26), "जनवरी से", HB(60), INK)
        fx.count_up(fr, t, h0 + .02, 40, (x0 + 40, y0 + 96), size=150, col=RED, dur=.35, font=BK)
        if t > h0 + .3: fr.text((x0 + 250, y0 + 110), "+ ट्रेनें", HB(66), INK)
        fx.slam_word(fr, t, h0 + .25, "सस्ती!", (x0 + 520, y0 + 96), size=110, col=GREEN, frm=220, font=HB)
        if t > h0 + .6:
            fx.verdict_pill(fr, t, h0 + .6, "पर नंबर भी बदलेगा!", (x0 + 40, y0 + 250), size=50, bg=TEAL, fg=WHITE, font=HB)
        if t > h0 + .9:
            kk = eout(min(1, (t - h0 - .9) / .6))
            train(d, x0 + 820 - 300 * kk, y0 + 250, .38, cars=1)
    elif tag == "who":
        train(d, x0 + 40, y0 + 60, .6, cars=1)
        fr.text((x0 + 470, y0 + 30), "पापा,", HB(64), INK)
        fr.text((x0 + 470, y0 + 110), "घर ट्रेन से?", HB(58), INK)
        if t > t0 + .7:
            fx.verdict_pill(fr, t, t0 + .7, "3 बातें नोट करो", (x0 + 470, y0 + 210), size=46, bg=TEAL, fg=WHITE, font=HB)
    elif tag in ("t1", "save"):
        counter(fr, d, x1, y0, 1)
        ticket(fr, d, x0 + 40, y0 + 40, .9)
        if tag == "save" or t > t0 + .4:
            fr.text((x0 + 60, y0 + 200), "Superfast", BK(44), INK)
            fx.strike(d, t, (t0 - 5 if tag == "save" else t0 + .4), (x0 + 50, y0 + 228), (x0 + 290, y0 + 228), width=10)
        rows = [("Sleeper", "₹30 कम"), ("AC", "₹45 कम"), ("1st AC", "₹75 कम")]
        for j, (a, b) in enumerate(rows):
            if tag == "save" or t > t0 + dur * (.3 + j * .18):
                y = y0 + 105 + j * 72
                fr.text((x0 + 370, y), a, BK(46), INK)
                fr.text((x0 + 590, y - 4), b, HB(56), GREEN)
    elif tag == "t2":
        counter(fr, d, x1, y0, 2)
        fr.text((x0 + 40, y0 + 28), "सप्त क्रांति", HB(60), INK)
        board(fr, d, x0 + 40, y0 + 120, "12557", col=(90, 90, 100), fg=WHITE)
        if t > t0 + dur * .3: fx.strike(d, t, t0 + dur * .3, (x0 + 50, y0 + 170), (x0 + 330, y0 + 170), width=12)
        if t > t0 + dur * .4:
            wob = math.sin(t * 6) * 6
            d.line((x0 + 360 + wob, y0 + 170, x0 + 430 + wob, y0 + 170), fill=RED, width=10)
            d.polygon([(x0 + 455 + wob, y0 + 170), (x0 + 425 + wob, y0 + 148), (x0 + 425 + wob, y0 + 192)], fill=RED)
            k = eback(min(1, (t - t0 - dur * .4) / .35))
            if k > .1: board(fr, d, x0 + 480, y0 + 120 + (1 - k) * 60, "15577")
        if t > t0 + dur * .7:
            fx.verdict_pill(fr, t, t0 + dur * .7, "बुकिंग से पहले नया नंबर देखो", (x0 + 40, y0 + 250), size=42, bg=RED, fg=WHITE, font=HB)
    elif tag == "t3":
        counter(fr, d, x1, y0, 3)
        k = eout(min(1, max(0, (t - t0 - .2) / (dur * .5))))
        gauge(fr, d, x0 + 210, y0 + 280, 170, 48, k)
        fr.text((x0 + 430, y0 + 100), "Superfast =", HB(50), INK)
        fr.text((x0 + 430, y0 + 164), "औसत 55 km/h", HB(52), GREEN)
        if t > t0 + dur * .6:
            fx.verdict_pill(fr, t, t0 + dur * .6, "ये धीमी निकलीं", (x0 + 430, y0 + 246), size=46, bg=RED, fg=WHITE, font=HB)
    elif tag == "note":
        fr.text((x0 + 40, y0 + 30), "उल्टा भी!", HB(64), RED)
        fr.text((x0 + 40, y0 + 120), "तमिलनाडु की", HB(54), INK)
        fx.count_up(fr, t, t0 + .3, 8, (x0 + 380, y0 + 96), size=110, col=TEAL, dur=.3, font=BK)
        fr.text((x0 + 470, y0 + 120), "ट्रेनें", HB(54), INK)
        if t > t0 + dur * .45:
            fx.verdict_pill(fr, t, t0 + dur * .45, "अब Superfast = थोड़ी महंगी", (x0 + 40, y0 + 230), size=46, bg=GOLD, fg=INK, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(44); txt = "सेव: ₹30/₹45 कम · नया नंबर देखो"
    w = fr.d.textlength(txt, font=f) + 110
    fr.d.rounded_rectangle((90, 390, 90 + w, 488), 49, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 138, 439, 24, fg)
    fr.text((176, 405), txt, f, fg)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=TEAL)
    d.ellipse((96, 290, 148, 342), fill=WHITE); fr.text((122, 316), "श", HB(30), TEAL, anchor="mm")
    fr.text((166, 284), "शर्मा परिवार", HB(44), WHITE)
    d.rounded_rectangle((640, 294, 886, 338), 20, fill=GOLD); fr.text((763, 316), "काम की खबर", HB(32), INK, anchor="mm")
    if tag == "cta":
        save_chip(fr, t, t0)
        return
    hero(fr, t, R, tag, t0)
    if tag in ("save", "loop"): return
    shown = []
    for (tg, who, txt, mine) in CHAT:
        tt = R.T(tg)
        delay = .9 if tg == "hook" else 1.2
        if t >= tt + delay: shown.append((tt + delay, who, txt, mine))
    y = 716
    for ts, who, txt, mine in shown[-3:]:
        bubble(fr, y, who, txt, mine, (t - ts) / .3); y += 110

R = Reel("Trending_20261227_B", "story", LINES, tone="warm", seed=1227, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(110, 24, 44, 228), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: नंबर वाली बात आ रही है", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जिन्हें ट्रेन का नंबर\nज़ुबानी याद है!",
                 acc=(210, 50, 40), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.4 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
