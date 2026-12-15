"""Trending Today · Kaam Ki Khabar (Reel B) · Tue 15 Dec 2026 · "कल 287 फ्लाइट कैंसल! आपके 3 हक़" — Group Chat (Hindi).
Facts (verified):
- Mon 14 Dec 2026: a global Microsoft Azure storage outage hit IndiGo's reservation + check-in systems; IndiGo cancelled
  287 of 2,253 scheduled flights; 51,264 passengers affected; 31,134 rebooked, 3,497 refunds (ministry); systems back ~6 AM
  (Deccan Herald 15 Dec 2026 "51,000 fliers hit as Microsoft outage cripples IndiGo operations"; Millennium Post 15 Dec 2026)
- Ministry of Civil Aviation advice: check flight status with the airline before going to the airport (Deccan Herald)
- DGCA CAR (airline cancels): alternate flight or refund, as acceptable to the passenger (Wego "DGCA passenger rights 2026")
- DGCA refund rules (24 Feb 2026, effective 26 Mar 2026): card refund within 7 days; travel agent / portal within 14 working
  days; credit shell is the passenger's choice, not the default (SCC Online 27 Feb 2026)
- Delay > 6 h (domestic): alternate flight within 6 h or full refund; long delays: meals/refreshments (Wego, CAR Sec 3 M IV)
- The reel makes NO claim about cash compensation (IT outage may count as extraordinary circumstances).
Generic unbranded chat, drawn generic plane / board / card / clock; no airline names, logos or liveries on screen.
Usage: python3 episodes/trending_20261215_b_flight_cancel.py OUT_DIR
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
    Line(V, "कल, दो सौ सत्तासी फ्लाइट कैंसल! इक्यावन हज़ार लोग फंसे।", "कल 287 फ्लाइट कैंसल! 51,000 लोग फंसे",
         lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "इस हफ्ते फ्लाइट है? तो ये तीन हक़, याद रखो।", "इस हफ्ते फ्लाइट है? ये 3 हक़ याद रखो",
         lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। एयरलाइन ने फ्लाइट कैंसल की, तो चुनना आपका है। दूसरी फ्लाइट, या पूरा रिफंड।",
         "1. कैंसल? दूसरी फ्लाइट या पूरा रिफंड: चुनना आपका", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, तीनों हक़ आ रहे हैं।", "सेव कर लो, तीनों हक़ आ रहे हैं", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। कार्ड से टिकट लिया, तो रिफंड, सात दिन में। एजेंट या ऐप से, चौदह वर्किंग दिन। और क्रेडिट शेल, ज़बरदस्ती नहीं।",
         "2. कार्ड: 7 दिन में रिफंड · एजेंट/ऐप: 14 वर्किंग दिन", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। फ्लाइट छह घंटे से ज़्यादा लेट, तो दूसरी फ्लाइट, या पूरा रिफंड। और लंबी देरी पर, खाना-पानी भी।",
         "3. 6 घंटे+ लेट: दूसरी फ्लाइट या रिफंड · खाना-पानी भी", lang="hi", tag="t3", sfx="pop"),
    Line(V, "और घर से निकलने से पहले, फ्लाइट का स्टेटस, ज़रूर चेक करो।",
         "घर से निकलने से पहले: फ्लाइट स्टेटस चेक!", lang="hi", tag="warn", sfx="hit"),
    Line(V, "ये रील, उस दोस्त को भेजो, जिसकी शादी वाली फ्लाइट, इसी हफ्ते है!",
         "उस दोस्त को भेजो जिसकी शादी वाली फ्लाइट इसी हफ्ते है!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि कल, दो सौ सत्तासी फ्लाइट कैंसल हुईं!", "क्योंकि कल… 287 फ्लाइट कैंसल!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

# generic family chat: pale sky wallpaper, plum header (differs from 13 Dec butter / 11 Dec teal / 9 Dec peach / 7 Dec mint)
BG, PAPER, INK = (214, 232, 246), (255, 255, 252), (24, 28, 48)
PLUM, RED, GREEN, GOLD, GREY, BLUE = (110, 50, 120), (215, 45, 45), (32, 140, 90), (245, 180, 40), (150, 154, 166), (40, 95, 190)
ME, THEM = (240, 226, 248), (255, 255, 255)
SHADOW = (180, 200, 220)
WHITE = (255, 255, 255)
BOARD, AMBER = (30, 34, 52), (255, 196, 60)

CHAT = [
    ("hook", "बंटी", "मेरी फ्लाइट भी कैंसल!", False),
    ("who", "मम्मी", "शादी में कैसे पहुँचेगा?", False),
    ("t1", "पिंकी", "दूसरी फ्लाइट या रिफंड, तू चुन", True),
    ("t2", "पापा", "पैसे कब वापस आएँगे?", False),
    ("t3", "पिंकी", "कार्ड से लिया था? 7 दिन!", True),
    ("warn", "मम्मी", "निकलने से पहले स्टेटस देखना!", False),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 56):
        for x in range((y // 56) % 2 * 28, W, 56): d.ellipse((x, y, x + 6, y + 6), fill=(196, 216, 236))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(186, 200, 220), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, PLUM if mine else RED)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def plane(d, cx, cy, s=1.0, col=WHITE, tilt=0.0):
    """generic airliner seen from the side, nose to the right, no livery"""
    ca, sa = math.cos(tilt), math.sin(tilt)
    def P(pts): return [(cx + (x * ca - y * sa) * s, cy + (x * sa + y * ca) * s) for x, y in pts]
    body = P([(-150, -18), (110, -22), (150, -6), (160, 6), (110, 22), (-150, 18), (-165, 0)])
    tail = P([(-150, -18), (-175, -85), (-135, -85), (-100, -20)])
    wing = P([(-30, 8), (40, 8), (-10, 85), (-50, 85)])
    wing2 = P([(-20, -10), (30, -10), (0, -45), (-30, -45)])
    for poly, c in ((wing2, (200, 206, 220)), (tail, BLUE), (body, col), (wing, (220, 226, 236))):
        d.polygon([(x + 6, y + 8) for x, y in poly], fill=SHADOW)
        d.polygon(poly, fill=c, outline=INK, width=max(3, int(5 * s)))
    for i in range(7):
        x, y = P([(-100 + i * 28, -4)])[0]
        d.ellipse((x - 6 * s, y - 6 * s, x + 6 * s, y + 6 * s), fill=(120, 170, 220), outline=INK, width=2)

def counter(fr, d, x1, y0, i):
    d.rounded_rectangle((x1 - 150, y0 + 20, x1 - 30, y0 + 84), 20, fill=INK)
    fr.text((x1 - 90, y0 + 52), f"{i}/3", BK(42), (255, 210, 60), anchor="mm")

def option(fr, d, x, y, w, h, title, sub, col, k=1.0, hi=False):
    if k <= 0: return
    yy = y + (1 - eback(min(1, k))) * 60
    d.rounded_rectangle((x + 6, yy + 8, x + w + 6, yy + h + 8), 22, fill=SHADOW)
    d.rounded_rectangle((x, yy, x + w, yy + h), 22, fill=(255, 246, 200) if hi else WHITE, outline=INK, width=5)
    fr.text((x + w / 2, yy + h - (92 if sub else 50)), title, HB(48), INK, anchor="mm")
    if sub:
        d.rounded_rectangle((x + 20, yy + h - 58, x + w - 20, yy + h - 14), 18, fill=col)
        fr.text((x + w / 2, yy + h - 36), sub, HB(32), WHITE, anchor="mm")
    return yy

def clock(d, cx, cy, r, t, col=WHITE):
    d.ellipse((cx - r + 6, cy - r + 8, cx + r + 6, cy + r + 8), fill=SHADOW)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=6)
    a = t * 3.0
    d.line((cx, cy, cx + r * .75 * math.sin(a), cy - r * .75 * math.cos(a)), fill=RED, width=6)
    d.line((cx, cy, cx + r * .5 * math.sin(a / 12), cy - r * .5 * math.cos(a / 12)), fill=INK, width=8)
    d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=INK)

def hero(fr, t, R, tag, t0):
    d = fr.d
    x0, y0, x1, y1 = 80, 370, 900, 700
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), 34, fill=SHADOW)
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=PAPER, outline=INK, width=4)
    dur = R.line(tag).t1 - R.line(tag).t0 if tag in [L.tag for L in R.lines] else 2
    if tag in ("hook", "loop"):
        h0 = t0 if tag == "loop" else 0.0
        # departures board with red CANCELLED rows
        d.rounded_rectangle((x0 + 30, y0 + 30, x0 + 420, y0 + 300), 18, fill=BOARD, outline=INK, width=5)
        rows = [("DEL", True), ("BOM", True), ("BLR", True), ("PAT", True)]
        for j, (code, can) in enumerate(rows):
            y = y0 + 50 + j * 62
            fr.text((x0 + 50, y), code, BK(40), AMBER)
            if t > h0 + .05 + j * .1:
                d.rounded_rectangle((x0 + 160, y + 4, x0 + 400, y + 50), 10, fill=RED)
                fr.text((x0 + 280, y + 27), "कैंसल", HB(34), WHITE, anchor="mm")
        fx.count_up(fr, t, h0 + .02, 287, (x0 + 450, y0 + 20), size=150, col=RED, dur=.45, font=BK)
        if t > h0 + .3: fr.text((x0 + 455, y0 + 175), "फ्लाइट कैंसल", HB(54), INK)
        if t > h0 + .7:
            fx.verdict_pill(fr, t, h0 + .7, "51,000 लोग फंसे!", (x0 + 450, y0 + 240), size=44, bg=INK, fg=(255, 210, 60), font=HB)
    elif tag == "who":
        k = eout(min(1, (t - t0) / 1.2))
        plane(d, x0 + 560 + 80 * k, y0 + 230 - 40 * k, .8, tilt=-.15)
        fr.text((x0 + 40, y0 + 24), "इस हफ्ते फ्लाइट?", HB(60), INK)
        if t > t0 + .8:
            fx.verdict_pill(fr, t, t0 + .8, "3 हक़ याद रखो", (x0 + 40, y0 + 150), size=54, bg=PLUM, fg=WHITE, font=HB)
    elif tag in ("t1", "save"):
        counter(fr, d, x1, y0, 1)
        pill1 = tag == "save" or t > t0 + dur * .7
        if not pill1: fr.text((x0 + 40, y0 + 18), "फ्लाइट कैंसल हुई?", HB(56), INK)
        yy = option(fr, d, x0 + 40, y0 + 110, 350, 200, "दूसरी फ्लाइट", None, GREEN, 1 if tag == "save" else (t - t0 - .3) / .35)
        if yy is not None: plane(d, x0 + 222, yy + 62, .4)
        yy = option(fr, d, x0 + 430, y0 + 110, 350, 200, "पूरा रिफंड", None, GREEN,
                    1 if tag == "save" else (t - t0 - dur * .55) / .35)
        if yy is not None: fr.text((x0 + 605, yy + 58), "₹", BK(80), GREEN, anchor="mm")
        fr.text((x0 + 410, y0 + 210), "या", HB(40), RED, anchor="mm")
        if tag == "t1" and t > t0 + dur * .7 or tag == "save":
            fx.verdict_pill(fr, t, (t0 + dur * .7) if tag == "t1" else t0 - 1, "चुनना आपका!", (x0 + 40, y0 + 18), size=52, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "t2":
        counter(fr, d, x1, y0, 2)
        if t <= t0 + dur * .75: fr.text((x0 + 40, y0 + 18), "रिफंड कब?", HB(56), INK)
        yy = option(fr, d, x0 + 40, y0 + 110, 350, 200, "कार्ड से", "7 दिन", GREEN, (t - t0 - .3) / .35, hi=True)
        if yy is not None:
            d.rounded_rectangle((x0 + 160, yy + 14, x0 + 270, yy + 66), 10, fill=BLUE, outline=INK, width=4)
            d.rectangle((x0 + 160, yy + 28, x0 + 270, yy + 38), fill=INK)
        yy = option(fr, d, x0 + 430, y0 + 110, 350, 200, "एजेंट/ऐप", "14 वर्किंग दिन", BLUE, (t - t0 - dur * .4) / .35)
        if yy is not None:
            d.rounded_rectangle((x0 + 580, yy + 10, x0 + 630, yy + 74), 12, fill=INK)
            d.rounded_rectangle((x0 + 586, yy + 17, x0 + 624, yy + 64), 6, fill=(200, 230, 245))
        if t > t0 + dur * .75:
            fx.verdict_pill(fr, t, t0 + dur * .75, "क्रेडिट शेल: ज़बरदस्ती नहीं", (x0 + 40, y0 + 18), size=46, bg=RED, fg=WHITE, font=HB)
    elif tag == "t3":
        counter(fr, d, x1, y0, 3)
        fr.text((x0 + 40, y0 + 18), "फ्लाइट लेट?", HB(56), INK)
        clock(d, x0 + 160, y0 + 200, 85, t)
        if t > t0 + .3:
            fx.slam_word(fr, t, t0 + .3, "6+", (x0 + 270, y0 + 105), size=120, col=RED, frm=200, font=BK)
            fr.text((x0 + 270, y0 + 235), "घंटे", HB(50), INK)
        if t > t0 + dur * .3:
            fx.verdict_pill(fr, t, t0 + dur * .3, "दूसरी फ्लाइट / रिफंड", (x0 + 430, y0 + 120), size=40, bg=GREEN, fg=WHITE, font=HB)
        if t > t0 + dur * .65:
            # cup + plate
            cx, cy = x0 + 520, y0 + 250
            d.rounded_rectangle((cx - 30, cy - 40, cx + 30, cy + 20), 10, fill=WHITE, outline=INK, width=5)
            d.arc((cx + 18, cy - 30, cx + 50, cy + 5), -90, 90, fill=INK, width=5)
            fr.text((cx + 70, cy - 40), "खाना-पानी", HB(46), INK)
    elif tag == "warn":
        fr.text((x0 + 40, y0 + 18), "निकलने से पहले", HB(56), INK)
        # phone with status screen
        d.rounded_rectangle((x0 + 60, y0 + 95, x0 + 260, y0 + 310), 28, fill=INK)
        d.rounded_rectangle((x0 + 74, y0 + 112, x0 + 246, y0 + 290), 16, fill=(235, 242, 250))
        fr.text((x0 + 160, y0 + 140), "STATUS", BK(30), INK, anchor="mm")
        blink = int((t - t0) / .4) % 2 == 0
        d.rounded_rectangle((x0 + 86, y0 + 170, x0 + 234, y0 + 220), 12, fill=AMBER if blink else GREEN)
        fr.text((x0 + 160, y0 + 195), "?", BK(40), INK, anchor="mm")
        if t > t0 + .3: fr.text((x0 + 300, y0 + 120), "फ्लाइट स्टेटस", HB(56), INK)
        if t > t0 + .6:
            fx.verdict_pill(fr, t, t0 + .6, "ज़रूर चेक करो!", (x0 + 300, y0 + 210), size=54, bg=RED, fg=WHITE, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(44); txt = "सेव: रिफंड या फ्लाइट · कार्ड 7 दिन · 6 घंटे"
    w = fr.d.textlength(txt, font=f) + 110
    fr.d.rounded_rectangle((90, 390, 90 + w, 488), 49, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 138, 439, 24, fg)
    fr.text((176, 405), txt, f, fg)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=PLUM)
    d.ellipse((96, 290, 148, 342), fill=WHITE); fr.text((122, 316), "मि", HB(30), PLUM, anchor="mm")
    fr.text((166, 284), "मिश्रा परिवार", HB(44), WHITE)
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

R = Reel("Trending_20261215_B", "swiss", LINES, tone="warm", seed=1215, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(40, 20, 50, 225), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: तीनों हक़", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="उस दोस्त को भेजो", body="जिसकी शादी वाली\nफ्लाइट इसी हफ्ते है!",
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
