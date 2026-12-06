"""Trending Today · Kaam Ki Khabar (Reel B) · Sun 6 Dec 2026 · posts 3:43 PM IST · Breaking Board (Hindi-first).
"SpiceJet की टिकट है? 10 दिसंबर तक सारी फ़्लाइट बंद!" — SpiceJet paused ALL scheduled flights 5-10 Dec 2026,
plans to restart 11 Dec on a smaller, revised schedule (Onmanorama 5 Dec, Greater Kashmir, Deep Arrival 5 Dec, Aviation A2Z 5 Dec).
Reason given: operational/financial strain + fuel cost (ATF) more than doubled; ~6 operational aircraft left.
Passenger steps (Deep Arrival): refund or new date via "Change Assist" on the airline website; agent/app bookings -> ask that seller;
keep PNR + messages. DGCA refund rules (2026 CAR, SCC Online 27 Feb 2026): card refunds within 7 days; credit shell only if the passenger chooses.
No airline logos, livery or app UI: drawn generic plane, calendar tiles; airline name as plain text only.
Usage: python3 episodes/trending_20261206_b_spicejet_band.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.38"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FY = "/home/claude/gfonts/ofl/yatraone/YatraOne-Regular.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def YO(s): return ImageFont.truetype(FY, s)

LINES = [
    Line(V, "स्पाइसजेट की टिकट है? दस दिसंबर तक, सारी फ़्लाइटें बंद!",
         "SpiceJet की टिकट है? 10 दिसंबर तक सारी फ़्लाइट बंद!", lang="hi", tag="hook", sfx="hit", gap=.15),
    Line(V, "पाँच से दस दिसंबर, सारी फ़्लाइटें रुकी हैं। ग्यारह से, कम फ़्लाइटों के साथ, शुरू करने का प्लान।",
         "5 से 10 दिसंबर: सारी फ़्लाइट रुकीं · 11 से कम फ़्लाइट के साथ शुरू करने का प्लान", lang="hi", tag="dates", sfx="pop", gap=.15),
    Line(V, "वजह? पैसों की तंगी, और महँगा ईंधन। सिर्फ़ छह विमान बचे।",
         "वजह? पैसों की तंगी और महँगा ईंधन · सिर्फ़ 6 विमान बचे", lang="hi", tag="why", sfx="tick", gap=.15),
    Line(V, "टिकट है? ये चार काम, सेव कर लो।", "टिकट है? ये 4 काम अभी सेव कर लो", lang="hi", tag="nudge", sfx="tick", gap=.15),
    Line(V, "एक। रिफ़ंड, या नई तारीख़। वेबसाइट पर, चेंज असिस्ट से।",
         "1. रिफ़ंड या नई तारीख़: वेबसाइट पर Change Assist", lang="hi", tag="p1", sfx="pop", gap=.15),
    Line(V, "दो। ऐप या एजेंट से बुक किया? रिफ़ंड, वहीं से माँगो।",
         "2. ऐप या एजेंट से बुक किया? रिफ़ंड वहीं से माँगो", lang="hi", tag="p2", sfx="pop", gap=.15),
    Line(V, "तीन। कार्ड पेमेंट? सात दिन में रिफ़ंड का नियम। क्रेडिट शेल, सिर्फ़ आपकी मर्ज़ी से।",
         "3. कार्ड पेमेंट: नियम 7 दिन में रिफ़ंड · Credit shell सिर्फ़ आपकी मर्ज़ी से", lang="hi", tag="p3", sfx="pop", gap=.15),
    Line(V, "चार। शादी का सफ़र? ग्यारह के भरोसे मत रहो। पी एन आर, और मैसेज, संभाल कर रखो।",
         "4. शादी का सफ़र? 11 के भरोसे मत रहो · PNR और मैसेज संभालो", lang="hi", tag="p4", sfx="hit", gap=.15),
    Line(V, "पापा को भेजो, जिनकी स्पाइसजेट टिकट बुक है। या शादी में, उड़ कर आने वाले रिश्तेदार को।",
         "पापा को भेजो जिनकी SpiceJet टिकट बुक है · या शादी में उड़ कर आने वाले रिश्तेदार को", lang="hi", tag="cta", sfx="pop", gap=.15),
    Line(V, "क्योंकि, दस दिसंबर तक, सारी फ़्लाइटें बंद हैं।", "क्योंकि 10 दिसंबर तक… सारी फ़्लाइट बंद!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

NAVY, GRID, INK, WHITE = (12, 18, 38), (24, 34, 62), (10, 14, 26), (255, 255, 255)
RED, YEL, CYAN, PINK, GREEN, GREY, ORNG = (232, 44, 52), (255, 206, 40), (70, 205, 240), (255, 110, 170), (60, 210, 120), (125, 135, 160), (255, 150, 40)
POINTS = [("1", "रिफ़ंड या नई तारीख़", YEL), ("2", "ऐप/एजेंट से माँगो", CYAN),
          ("3", "कार्ड: 7 दिन में रिफ़ंड", GREEN), ("4", "11 के भरोसे मत रहो", PINK)]

def base():
    im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=GRID, width=2)
    for y in range(0, H, 60): d.line((0, y, W, y), fill=GRID, width=2)
    # amber hazard stripes (background only, outside the safe zone)
    for x in range(-200, W, 80):
        d.polygon([(x, 1700), (x + 40, 1700), (x + 140, 1600), (x + 100, 1600)], fill=(40, 34, 20))
    return im
BASE = base()

def header(fr, d, t, idx):
    d.rectangle((80, 284, 680, 346), fill=RED)
    if int(t / .5) % 2 == 0: d.ellipse((98, 302, 124, 328), fill=WHITE)
    fr.text((140, 287), "BREAKING · काम की खबर", HB(44), WHITE)
    if idx:
        d.rounded_rectangle((770, 284, 1000, 346), 18, fill=WHITE)
        fr.text((885, 315), f"{idx}/4", F("black", 46), INK, anchor="mm")

def plane(d, cx, cy, s, col=WHITE, tilt=0.0):
    """generic side-view jet (no livery)"""
    ca, sa = math.cos(tilt), math.sin(tilt)
    def P(pts): return [(cx + (x * ca - y * sa) * s, cy + (x * sa + y * ca) * s) for x, y in pts]
    d.polygon(P([(-1.0, -.08), (.75, -.1), (1.0, 0), (.75, .1), (-1.0, .08), (-1.05, 0)]), fill=col)          # fuselage
    d.polygon(P([(-.1, .02), (.2, .02), (-.25, .62), (-.42, .62)]), fill=col)                                 # wing
    d.polygon(P([(-.1, -.02), (.2, -.02), (-.25, -.5), (-.4, -.5)]), fill=tuple(int(c * .8) for c in col))
    d.polygon(P([(-.85, -.05), (-.7, -.05), (-.95, -.42), (-1.05, -.42)]), fill=col)                          # tail fin
    for k in range(5):
        wx = .5 - k * .22
        d.ellipse(P([(wx - .03, -.04)])[0] + P([(wx + .03, .02)])[0], fill=NAVY)

def cal_tile(fr, d, x, y, n, state, t, t0, w=118, h=140):
    a = t - t0
    if a < 0: return
    k = eback(min(1, a / .3)); hh = h * k
    col = {"off": RED, "on": GREEN, "idle": (60, 72, 104)}[state]
    d.rounded_rectangle((x, y + h - hh, x + w, y + h), 16, fill=(236, 239, 246))
    d.rectangle((x, y + h - hh, x + w, y + h - hh + 34), fill=col)
    if k > .9:
        fr.text((x + w / 2, y + 92), str(n), F("black", 66), INK, anchor="mm")
        if state == "off" and a > .45:
            fx.strike(d, t, t0 + .45, (x + 12, y + 50), (x + w - 12, y + h - 12))

def compact(fr, d, upto, y0=376, active=None):
    for i in range(upto):
        n, txt, col = POINTS[i]; y = y0 + i * 70
        d.rounded_rectangle((90, y, 900, y + 62), 16, fill=(26, 36, 66), outline=col, width=3)
        d.ellipse((102, y + 6, 152, y + 56), fill=col); fr.text((127, y + 31), n, F("black", 34), INK, anchor="mm")
        fr.text((172, y + 2), txt, HB(46), WHITE)

def bigcard(fr, d, t, t0, i, y0, y1=1040):
    n, txt, col = POINTS[i]; k = eback(min(1, (t - t0) / .35))
    dy = (1 - k) * 160
    d.rounded_rectangle((98, y0 + dy + 10, 908, y1 + dy + 10), 34, fill=(4, 8, 18))
    d.rounded_rectangle((90, y0 + dy, 900, y1 + dy), 34, fill=(24, 34, 64), outline=col, width=6)
    d.ellipse((115, y0 + dy + 22, 225, y0 + dy + 132), fill=col)
    fr.text((170, y0 + dy + 77), n, F("black", 84), INK, anchor="mm")
    return dy

def hook_block(fr, d, t, h0):
    fx.words_in(fr, t, h0, ["SpiceJet", "की", "टिकट", "है?"], (100, 372), size=80, col=WHITE, gap=.06, font=HB)
    a = t - h0 - .08
    if a >= 0:
        fr.text((100, 482), "10 दिसंबर तक", HB(92), YEL)
    fx.verdict_pill(fr, t, h0 + .45, "सारी फ़्लाइट बंद!", (100, 610), size=84, bg=RED, fg=WHITE, font=HB)
    if t > h0 + .2:
        k = eout((t - h0 - .2) / .6)
        px = 1150 - 470 * k
        plane(d, px, 900, 150, WHITE, tilt=-.08)
        if t > h0 + .9:
            fx.strike(d, t, h0 + .9, (530, 790), (850, 1010), col=RED) if True else None
    if t > h0 + 1.1:
        d.rounded_rectangle((100, 960, 470, 1036), 20, fill=WHITE)
        fr.text((120, 962), "5 – 10 दिसंबर", HB(56), INK)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    idx = {"p1": 1, "p2": 2, "p3": 3, "p4": 4, "cta": 4}.get(tag, 0)
    header(fr, d, t, idx)
    if tag in ("hook", "loop"):
        hook_block(fr, d, t, 0.0 if tag == "hook" else t0)
    elif tag == "dates":
        fr.text((100, 372), "कब से कब तक?", HB(76), WHITE)
        for j, n in enumerate(range(5, 12)):
            x = 100 + (j % 4) * 200; y = 490 + (j // 4) * 180
            st = "on" if n == 11 else "off"
            cal_tile(fr, d, x + 30, y, n, st, t, t0 + .15 + j * .12)
        if t > t0 + 1.4:
            fr.text((130, 860), "5–10: सारी फ़्लाइट रुकीं", HB(56), RED)
        cue = R.line("dates"); mid = cue.t0 + (cue.t1 - cue.t0) * .45
        if t > mid:
            d.rounded_rectangle((640, 670, 900, 760), 22, fill=GREEN)
            fr.text((770, 715), "11: फिर शुरू?", HB(46), INK, anchor="mm")
            fr.text((130, 940), "कम फ़्लाइट · शेड्यूल बदल सकता है", HB(48), YEL)
    elif tag == "why":
        fr.text((100, 372), "वजह?", HB(84), WHITE)
        fx.verdict_pill(fr, t, t0 + .3, "पैसों की तंगी", (100, 490), size=60, bg=YEL, fg=INK, font=HB)
        fx.verdict_pill(fr, t, t0 + .9, "महँगा ईंधन", (500, 490), size=60, bg=ORNG, fg=INK, font=HB)
        cue = R.line("why"); mid = cue.t0 + (cue.t1 - cue.t0) * .5
        if t > mid:
            fx.count_up(fr, t, mid, 6, (100, 640), size=200, col=YEL, dur=.4, fmt="{}", font=lambda s: F("black", s))
            fr.text((260, 690), "विमान बचे", HB(72), WHITE)
            for j in range(6):
                if t > mid + .1 + j * .08:
                    plane(d, 180 + (j % 3) * 250, 900 + (j // 3) * 90, 80, WHITE if j < 6 else GREY)
    elif tag == "nudge":
        fr.text((100, 372), "टिकट है? 4 काम:", HB(76), WHITE)
        d.rounded_rectangle((90, 500, 900, 1040), 34, fill=(24, 34, 64), outline=GREY, width=4)
        for j in range(4):
            y = 530 + j * 124
            d.ellipse((120, y, 210, y + 90), fill=POINTS[j][2]); fr.text((165, y + 45), str(j + 1), F("black", 56), INK, anchor="mm")
            d.rounded_rectangle((240, y + 26, 240 + 420 + int(50 * math.sin(t * 6 + j)), y + 64), 18, fill=(54, 66, 98))
    elif tag in ("p1", "p2", "p3", "p4"):
        i = int(tag[1]) - 1
        compact(fr, d, i)
        y0 = 376 + i * 70 + 14 if i else 400
        dy = bigcard(fr, d, t, t0, i, y0)
        cx = 250; top = y0 + dy
        if i == 0:
            fr.text((cx, top + 30), "रिफ़ंड", HB(84), YEL)
            fr.text((cx, top + 130), "या नई तारीख़", HB(70), WHITE)
            if dy < 5 and t > t0 + 1.2:
                d.rounded_rectangle((130, top + 280, 870, top + 380), 24, fill=WHITE)
                fr.text((160, top + 288), "वेबसाइट: Change Assist", HB(56), INK)
            if dy < 5 and t > t0 + 2.4:
                fr.text((140, top + 420), "Refund", HB(64), GREEN); fr.text((420, top + 420), "या", HB(64), WHITE); fr.text((520, top + 420), "New date", HB(64), CYAN)
        elif i == 1:
            fr.text((cx, top + 26), "ऐप / एजेंट से", HB(72), CYAN)
            fr.text((cx, top + 110), "बुक किया?", HB(72), WHITE)
            if dy < 5 and t > t0 + 1.3:
                # drawn generic phone -> arrow back
                d.rounded_rectangle((150, top + 230, 290, top + 450), 24, fill=(230, 234, 244)); d.rounded_rectangle((166, top + 254, 274, top + 420), 10, fill=(60, 72, 104))
                d.line((320, top + 340, 520, top + 340), fill=WHITE, width=10); d.polygon([(320, top + 340), (350, top + 318), (350, top + 362)], fill=WHITE)
                fr.text((540, top + 296), "वहीं से", HB(64), YEL)
        elif i == 2:
            fr.text((cx, top + 24), "कार्ड पेमेंट?", HB(70), WHITE)
            if dy < 5:
                fx.count_up(fr, t, t0 + .5, 7, (150, top + 120), size=150, col=GREEN, dur=.4, fmt="{} दिन", font=HB)
                fr.text((560, top + 170), "में रिफ़ंड", HB(62), WHITE)
                cue = R.line("p3"); mid = cue.t0 + (cue.t1 - cue.t0) * .55
                if t > mid:
                    d.rounded_rectangle((130, top + 320, 800, top + 400), 22, fill=(60, 72, 104))
                    fr.text((150, top + 324), "Credit shell: आपकी मर्ज़ी", HB(52), YEL)
        elif i == 3:
            fr.text((cx, top + 20), "शादी का सफ़र?", HB(66), PINK)
            if dy < 5 and t > t0 + 1.0:
                fr.text((150, top + 130), "11 के भरोसे मत रहो", HB(60), WHITE)
                cue = R.line("p4"); mid = cue.t0 + (cue.t1 - cue.t0) * .6
                if t > mid:
                    d.rounded_rectangle((150, top + 230, 420, top + 300), 20, fill=WHITE); fr.text((285, top + 265), "PNR", F("black", 50), INK, anchor="mm")
                    d.rounded_rectangle((450, top + 230, 760, top + 300), 20, fill=WHITE); fr.text((605, top + 265), "मैसेज", HB(52), INK, anchor="mm")
    elif tag == "cta":
        blink = int((t - t0) / .45) % 2 == 0
        bg, fg = (YEL, INK) if blink else (INK, YEL)
        d.rounded_rectangle((90, 376, 900, 470), 46, fill=bg, outline=YEL, width=4)
        icon(d, "save", 140, 423, 26, fg); fr.text((180, 384), "सेव: 5–10 बंद · 7 दिन रिफ़ंड", HB(52), fg)
        k = eback(min(1, (t - t0) / .4)); dy = (1 - k) * 140
        d.rounded_rectangle((98, 520 + dy + 10, 908, 1040 + dy + 10), 34, fill=(4, 8, 18))
        d.rounded_rectangle((90, 520 + dy, 900, 1040 + dy), 34, fill=WHITE)
        icon(d, "send", 160, 600 + dy, 44, RED)
        fr.text((230, 545 + dy), "पापा को भेजो", HB(80), RED)
        fr.text((130, 665 + dy), "जिनकी SpiceJet", HB(60), INK)
        fr.text((130, 740 + dy), "टिकट बुक है", HB(60), INK)
        cue = R.line("cta"); mid = cue.t0 + (cue.t1 - cue.t0) * .5
        if t > mid:
            fr.text((130, 840 + dy), "+ शादी में उड़ कर", HB(52), (90, 96, 120))
            fr.text((130, 905 + dy), "आने वाले रिश्तेदार को", HB(52), (90, 96, 120))
        wob = math.sin(t * 6) * 10
        d.line((740 + wob, 640 + dy, 840 + wob, 640 + dy), fill=RED, width=12)
        d.polygon([(875 + wob, 640 + dy), (838 + wob, 614 + dy), (838 + wob, 666 + dy)], fill=RED)
        fr.box((90, 520 + dy, 900, 1040 + dy), "send card")

R = Reel("Trending_20261206_B", "cctv", LINES, tone="bright", seed=1206, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 206, 40), bg=(6, 10, 22, 232), font="xb", who_fg=(255, 206, 40),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("nudge") - .1
    R.nudge = dict(text="सेव कर लो: 4 काम", icon="save", at=s, dur=4.5, bg=(255, 206, 40), fg=(10, 14, 26), fontfile=FB)
    R.cta = None
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "nudge at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.7, 1.4] + [R.T(L.tag) + 1.6 for L in LINES] + [R.T("cta") + 3.5, R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:30])
