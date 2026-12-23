"""Trending Today · Kaam Ki Khabar (Reel B) · Wed 23 Dec 2026 · posts 3:43 PM IST · Notebook Math (Hindi).
"सुबह 8 से पहले, शाम 7 के बाद: रिकवरी कॉल बंद!" — RBI loan-recovery rules from 1 Jan 2027.
Facts (RBI directions effective 1 Jan 2027; Free Press Journal, updated 7 Aug 2026; The Policy Edge; Outlook Money
"January 2027 money changes", 22 Dec 2026; Business Today 6 Aug 2026):
- Recovery calls / visits ordinarily only 8 am - 7 pm, other times only if the borrower asks.
- Borrower gets the recovery agency's details at least one day before the first in-person visit; agent carries ID +
  authorisation letter (with the lender's grievance-officer contact).
- Device locking only when the loan financed that device: nothing before 30 days overdue, full restriction only after
  60 days; incoming calls, SMS, emergency functions stay on.
- Restore within 1 hour of payment; Rs 250 per hour compensation for delayed restoration / wrongful restriction,
  capped at the loan amount. Calls recorded.
No bank/app logos: drawn notebook, generic phone, clock, ID card, letter.
Usage: python3 episodes/trending_20261223_b_recovery_8_se_7.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.35"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def blk(s): return F("black", s)

LINES = [
    Line(V, "सुबह आठ से पहले, शाम सात के बाद, लोन रिकवरी कॉल, बंद! एक जनवरी से।",
         "सुबह 8 से पहले, शाम 7 के बाद: रिकवरी कॉल बंद!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "पापा, लोन, या ई एम आई चल रही है? तीन बातें, नोट करो।",
         "पापा, लोन या EMI चल रही है? 3 बातें नोट करो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। रिकवरी कॉल, या विज़िट, सिर्फ़ सुबह आठ से, शाम सात तक।",
         "1. रिकवरी कॉल या विज़िट: सिर्फ़ 8 AM - 7 PM", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, पूरी लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। पहली विज़िट से, एक दिन पहले, सूचना। और एजेंट के पास, आई डी, और बैंक का लेटर।",
         "2. पहली विज़िट से 1 दिन पहले सूचना · एजेंट के पास ID + बैंक का लेटर", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। लोन वाला फ़ोन, साठ दिन से पहले, पूरा लॉक नहीं। इनकमिंग कॉल, एस एम एस, चालू।",
         "3. लोन वाला फ़ोन: 60 दिन से पहले पूरा लॉक नहीं · कॉल, SMS चालू", lang="hi", tag="t3", sfx="pop"),
    Line(V, "और पेमेंट के, एक घंटे में, अनलॉक नहीं? तो हर घंटे, ढाई सौ रुपये, मुआवज़ा!",
         "पेमेंट के 1 घंटे में अनलॉक नहीं? हर घंटे ₹250 मुआवज़ा!", lang="hi", tag="warn", sfx="hit"),
    Line(V, "पापा को भेजो, जिनकी कोई भी, ई एम आई चल रही है!", "पापा को भेजो, जिनकी कोई भी EMI चल रही है!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि एक जनवरी से, सात बजे के बाद, कॉल बंद!", "क्योंकि 1 जनवरी से… 7 बजे के बाद कॉल बंद!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# squared maths notebook, pale blue grid (vs 18 Dec ruled cream)
PAPER, LINE_C, MARGIN = (246, 249, 252), (205, 222, 240), (232, 150, 150)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (32, 30, 44), (30, 70, 170), (205, 40, 40), (30, 125, 75), (255, 228, 92), (255, 255, 255), (150, 150, 160)
SHADOW, NIGHT, SUN = (208, 214, 222), (40, 46, 90), (255, 190, 60)

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(0, H, 46): d.line((0, y, W, y), fill=LINE_C, width=2)
    for x in range(0, W, 46): d.line((x, 0, x, H), fill=LINE_C, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    r = random.Random(1223)
    for _ in range(700): x, y = r.randint(0, W), r.randint(0, H); d.point((x, y), fill=(226, 232, 240))
    return im
BASE = base()

def underline(d, t, t0, x0, x1, y, col=RED, w=8, dur=.35):
    if t < t0: return
    k = eout((t - t0) / dur); pts = [(x0 + (x1 - x0) * i / 20, y + math.sin(i * .9) * 4) for i in range(int(20 * k) + 1)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")

def pen_circle(d, t, t0, cx, cy, rx, ry, col=RED, w=7, dur=.4):
    if t < t0: return
    k = eout((t - t0) / dur); n = int(36 * k * 1.1) + 1
    pts = [(cx + rx * math.cos(-1.9 + i * 2 * math.pi / 36) * (1 + .04 * math.sin(i)), cy + ry * math.sin(-1.9 + i * 2 * math.pi / 36)) for i in range(n)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint="curve")

def cross(d, t, t0, x, y, s, col=RED, w=9):
    if t < t0: return
    k = eout((t - t0) / .25)
    d.line((x, y, x + s * k, y + s * k), fill=col, width=w)
    if k > .5: d.line((x + s, y, x + s - s * (k - .5) * 2, y + s * (k - .5) * 2), fill=col, width=w)

def tick(d, t, t0, x, y, s=40, col=GREEN, w=9):
    if t < t0: return
    k = eout((t - t0) / .25)
    p = [(x, y + s * .5), (x + s * .35, y + s * .85), (x + s, y)]
    if k < .5: d.line((p[0], (p[0][0] + (p[1][0] - p[0][0]) * k * 2, p[0][1] + (p[1][1] - p[0][1]) * k * 2)), fill=col, width=w)
    else: d.line((p[0], p[1], (p[1][0] + (p[2][0] - p[1][0]) * (k - .5) * 2, p[1][1] + (p[2][1] - p[1][1]) * (k - .5) * 2)), fill=col, width=w, joint="curve")

def clock(fr, d, cx, cy, r, hh, mm, col=WHITE):
    d.ellipse((cx - r + 8, cy - r + 10, cx + r + 8, cy + r + 10), fill=SHADOW)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=INK, width=7)
    for i in range(12):
        a = i * math.pi / 6; d.line((cx + .8 * r * math.cos(a), cy + .8 * r * math.sin(a), cx + .92 * r * math.cos(a), cy + .92 * r * math.sin(a)), fill=INK, width=5)
    ah = (hh % 12 + mm / 60) / 12 * 2 * math.pi - math.pi / 2; am = mm / 60 * 2 * math.pi - math.pi / 2
    d.line((cx, cy, cx + .5 * r * math.cos(ah), cy + .5 * r * math.sin(ah)), fill=INK, width=11)
    d.line((cx, cy, cx + .76 * r * math.cos(am), cy + .76 * r * math.sin(am)), fill=RED, width=7)
    d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=INK)

def phone(fr, d, x, y, s=1.0, screen=(200, 230, 250), ring=0.0, lock=False, t=0.0):
    sh = math.sin(t * 40) * 6 * ring
    x += sh
    d.rounded_rectangle((x + 8, y + 10, x + 170 * s + 8, y + 320 * s + 10), int(26 * s), fill=SHADOW)
    d.rounded_rectangle((x, y, x + 170 * s, y + 320 * s), int(26 * s), fill=INK)
    d.rounded_rectangle((x + 12 * s, y + 30 * s, x + 158 * s, y + 280 * s), int(12 * s), fill=screen)
    d.ellipse((x + 75 * s, y + 290 * s, x + 95 * s, y + 310 * s), fill=GREY)
    if ring > 0:
        for k in (1, 2):
            d.arc((x - 30 * k * s, y + 40 * s, x + 40 * s, y + 140 * s), 120, 240, fill=RED, width=6)
            d.arc((x + 130 * s, y + 40 * s, x + 170 * s + 30 * k * s, y + 140 * s), 300, 60, fill=RED, width=6)
    if lock:
        cx, cy = x + 85 * s, y + 160 * s
        d.arc((cx - 32 * s, cy - 70 * s, cx + 32 * s, cy), 180, 360, fill=INK, width=int(10 * s))
        d.rounded_rectangle((cx - 45 * s, cy - 30 * s, cx + 45 * s, cy + 45 * s), int(10 * s), fill=SUN, outline=INK, width=5)

def moon(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(250, 235, 160), outline=INK, width=5)
    d.ellipse((cx - r + 26, cy - r - 10, cx + r + 26, cy + r - 10), fill=NIGHT)

def tag_strip(fr, d):
    d.rounded_rectangle((90, 288, 470, 348), 14, fill=INK)
    fr.text((112, 290), "काम की खबर", HB(42), HL)

def head(fr, d, n, txt):
    d.rounded_rectangle((90, 380, 760, 470), 24, fill=HL, outline=INK, width=5)
    d.ellipse((104, 390, 174, 460), fill=RED); fr.text((139, 425), str(n), blk(48), WHITE, anchor="mm")
    fr.text((190, 390), txt, HB(52), INK)
    d.rounded_rectangle((790, 384, 910, 456), 20, fill=INK); fr.text((850, 420), f"{n}/3", blk(46), HL, anchor="mm")

def time_band(fr, d, t, t0, y=560):
    """a 24 h bar: 8-19 green, rest night-blue with a moon; pen draws the green window"""
    x0, x1 = 100, 900; hx = lambda h: x0 + (x1 - x0) * h / 24
    d.rounded_rectangle((x0, y, x1, y + 90), 20, fill=NIGHT, outline=INK, width=5)
    k = eout(min(1, max(0, (t - t0) / .6)))
    if k > 0: d.rectangle((hx(8), y + 5, hx(8) + (hx(19) - hx(8)) * k, y + 85), fill=GREEN)
    for h, lab in ((8, "8 AM"), (19, "7 PM")):
        d.line((hx(h), y - 10, hx(h), y + 100), fill=INK, width=5)
        fr.text((hx(h), y + 140), lab, blk(48), INK, anchor="mm")
    moon(d, hx(3), y + 45, 26); moon(d, hx(22.2), y + 45, 26)

def hook_vis(fr, d, t, h0, loop=False):
    fx.slam_word(fr, t, h0, "1 जनवरी से", (100, 380), size=96, col=RED, font=HB)
    fx.count_up(fr, t, h0 + .1, 8, (100, 480), size=200, col=GREEN, dur=.3, font=blk)
    if t > h0 + .3: fr.text((270, 520), "सुबह से पहले", HB(70), INK)
    fx.count_up(fr, t, h0 + .35, 7, (100, 680), size=200, col=BLUE, dur=.3, font=blk)
    if t > h0 + .55: fr.text((270, 720), "शाम के बाद", HB(70), INK)
    if t > h0 + .5:
        k = eback(min(1, (t - h0 - .5) / .3))
        phone(fr, d, 700, 520 + (1 - k) * 200, .9, screen=NIGHT, ring=1 if t < h0 + 1.0 else 0, t=t)
        cross(d, t, h0 + .9, 690, 560, 180, w=14)
    fx.verdict_pill(fr, t, h0 + .7, "रिकवरी कॉल बंद!", (100, 880), size=76, bg=RED, fg=WHITE, font=HB)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    dur = (L.t1 - L.t0) if L else 1
    tag_strip(fr, d)
    if tag == "hook":
        hook_vis(fr, d, t, 0.0)
    elif tag == "loop":
        hook_vis(fr, d, t, t0, loop=True)
    elif tag == "who":
        fr.text((100, 390), "पापा,", HB(90), INK)
        fr.text((100, 500), "लोन या EMI", HB(84), INK); underline(d, t, t0 + .3, 100, 560, 610)
        fx.verdict_pill(fr, t, t0 + .6, "चल रही है?", (100, 650), size=80, bg=BLUE, fg=WHITE, font=HB)
        fx.verdict_pill(fr, t, t0 + dur * .55, "3 बातें नोट करो", (100, 820), size=64, bg=INK, fg=HL, font=HB)
        k = eback(min(1, max(0, (t - t0 - .3) / .35)))
        if k > .05: phone(fr, d, 690, 520, .8 * k, t=t)
    elif tag in ("t1", "save"):
        head(fr, d, 1, "सिर्फ़ 8 AM - 7 PM")
        fr.text((100, 490), "कॉल या विज़िट का टाइम:", HB(52), INK)
        time_band(fr, d, t, t0 + .3 if tag == "t1" else t0 - 5)
        if tag == "t1":
            clock(fr, d, 230, 900, 95, 8, 0); clock(fr, d, 470, 900, 95, 7, 0)
            if t > t0 + dur * .55:
                fx.verdict_pill(fr, t, t0 + dur * .55, "आप कहें तभी और टाइम", (580, 790), size=42, bg=INK, fg=HL, font=HB)
        else:
            fx.verdict_pill(fr, t, t0 + .1, "पूरी लिस्ट?", (100, 830), size=80, bg=INK, fg=HL, font=HB)
    elif tag == "t2":
        head(fr, d, 2, "पहली विज़िट: 1 दिन पहले")
        # calendar: day 1 notice -> day 2 visit
        for i, (lab, col) in enumerate((("आज: सूचना", BLUE), ("कल: विज़िट", GREEN))):
            a = t - t0 - .3 - i * .5
            if a < 0: continue
            x = 100 + i * 330; k = eback(min(1, a / .3)); yy = 520 + (1 - k) * 60
            d.rounded_rectangle((x + 8, yy + 10, x + 300 + 8, yy + 240 + 10), 18, fill=SHADOW)
            d.rounded_rectangle((x, yy, x + 300, yy + 240), 18, fill=WHITE, outline=INK, width=5)
            d.rectangle((x, yy, x + 300, yy + 60), fill=col)
            fr.text((x + 150, yy + 30), lab, HB(42), WHITE, anchor="mm")
            fr.text((x + 150, yy + 150), str(i + 1), blk(110), INK, anchor="mm")
        if t > t0 + 1.0:
            a = eout(min(1, (t - t0 - 1.0) / .3)); d.line((400, 640, 400 + 30 * a, 640), fill=RED, width=8)
        # ID + letter checklist
        if t > t0 + dur * .5:
            k = eback(min(1, (t - t0 - dur * .5) / .3)); x = 760
            d.rounded_rectangle((x, 520, x + 150, 720), 14, fill=WHITE, outline=INK, width=5)
            d.ellipse((x + 45, 545, x + 105, 605), fill=GREY); d.rectangle((x + 30, 625, x + 120, 640), fill=GREY); d.rectangle((x + 30, 660, x + 100, 672), fill=GREY)
            fr.text((x + 75, 760), "ID", blk(48), INK, anchor="mm")
            for j, it in enumerate(("एजेंट का ID कार्ड", "बैंक का लेटर")):
                y = 830 + j * 90
                d.rounded_rectangle((100, y, 160, y + 60), 12, fill=WHITE, outline=INK, width=4)
                tick(d, t, t0 + dur * .55 + j * .35, 110, y + 10, 40)
                fr.text((185, y - 4), it, HB(54), INK)
    elif tag == "t3":
        head(fr, d, 3, "लोन वाला फ़ोन")
        fx.count_up(fr, t, t0 + .3, 60, (100, 500), size=190, col=RED, dur=.4, font=blk)
        if t > t0 + .6: fr.text((100, 700), "दिन से पहले", HB(60), INK)
        if t > t0 + .8: fr.text((100, 765), "पूरा लॉक नहीं!", HB(60), RED)
        phone(fr, d, 720, 500, .85, lock=t > t0 + .8, t=t)
        if t > t0 + dur * .5:
            for j, it in enumerate(("इनकमिंग कॉल", "SMS", "इमरजेंसी")):
                y = 860 + j * 62
                tick(d, t, t0 + dur * .5 + j * .25, 110, y + 6, 36)
                if t > t0 + dur * .5 + j * .25: fr.text((170, y - 8), it + " चालू", HB(52), INK)
    elif tag == "warn":
        fr.text((100, 390), "और सबसे बड़ी बात:", HB(70), INK); underline(d, t, t0 + .1, 100, 640, 480)
        clock(fr, d, 210, 640, 100, 1, 0)
        if t > t0 + .3: fr.text((340, 560), "पेमेंट के 1 घंटे में", HB(56), INK)
        if t > t0 + .5: fr.text((340, 630), "अनलॉक नहीं?", HB(56), INK)
        if t > t0 + dur * .45:
            fr.text((100, 790), "₹", HB(150), GREEN)
            fx.count_up(fr, t, t0 + dur * .45, 250, (200, 760), size=180, col=GREEN, dur=.45, font=blk)
            if t > t0 + dur * .45 + .4:
                fx.verdict_pill(fr, t, t0 + dur * .45 + .4, "हर घंटे मुआवज़ा", (540, 820), size=50, bg=GREEN, fg=WHITE, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = (HL, INK) if blink else (INK, HL)
    f = HB(44); txt = "सेव: 8 AM-7 PM · 1 दिन · ₹250/घंटा"
    w = fr.d.textlength(txt, font=f) + 110
    fr.d.rounded_rectangle((90, 380, 90 + w, 476), 48, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 428, 24, fg)
    fr.text((180, 392), txt, f, fg)

R = Reel("Trending_20261223_B", "swiss", LINES, tone="warm", seed=1223)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(20, 24, 40, 220), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def scene_all(fr, t, R):
    L = R.active(t)
    if L and L.tag == "cta":
        fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d; tag_strip(fr, d)
        save_chip(fr, t, L.t0)
    else:
        scene(fr, t, R)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: पूरी लिस्ट आ रही है", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जिनकी कोई भी\nEMI चल रही है!",
                 acc=(205, 40, 40), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.2 for L in LINES] + [R.dur - .5]
    print(R.render(scene_all, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
