"""Trending Today · Kaam Ki Khabar (Reel B) · Mon 28 Dec 2026 · posts 3:43 PM IST · Notebook Math (Hindi).
"1 जनवरी से: ₹500 तक के पेमेंट पर SMS बंद!" — RBI's revised transaction-alert rules (in force 1 Jan 2027).
Facts (verified):
- RBI directive: banks "shall mandatorily send instant SMS alerts" for electronic transactions of value more than ₹500;
  at or below ₹500 each bank decides. Banks can no longer charge for these alerts (earlier ~₹15-18 per quarter).
  In force 1 Jan 2027. (Business Standard 9 Dec 2026 "Banks to stop SMS alerts for transactions of ₹500 or less from
  January 2027"; Daily Pioneer 17 Dec 2026 "New rules from January 1, 2027")
- HDFC Bank: no SMS for UPI payments of ₹500 or less from 1 Jan 2027, email alerts continue (Zee Business; IBTimes India)
- ICICI Bank: no SMS for electronic transactions of ₹500 or less from 7 Jan (Business Standard)
- Canara Bank: from 1 Jan, SMS for debits above ₹200 and credits above ₹500 (Business Standard; Daily Pioneer)
- Advice in the reports: keep your registered email correct so you still get every alert.
Original drawings only: yellow notebook, generic phone, generic bank building, envelope, coins. No bank logos/app UI.
Usage: python3 episodes/trending_20261228_b_sms_500.py OUT_DIR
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
    Line(V, "एक जनवरी से, कई बैंकों में, पाँच सौ रुपये तक के पेमेंट का, एस एम एस, बंद!",
         "1 जनवरी से: ₹500 तक के पेमेंट पर SMS बंद!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "पापा, बैंक के मैसेज से, हिसाब मिलाते हो? तीन बातें, नोट करो।",
         "पापा, बैंक के मैसेज से हिसाब मिलाते हो? 3 बातें नोट करो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। आर बी आई का नियम। पाँच सौ से ऊपर, हर लेन देन का एस एम एस, ज़रूरी। उससे कम, बैंक की मर्ज़ी।",
         "1. RBI: ₹500 से ऊपर SMS ज़रूरी · उससे कम? बैंक की मर्ज़ी", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, बैंक वाली लिस्ट, आ रही है।", "सेव कर लो, बैंक वाली लिस्ट आ रही है", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। एच डी एफ सी, एक जनवरी से। आई सी आई सी आई, सात जनवरी से। केनरा बैंक, सिर्फ़ दो सौ से ऊपर के, डेबिट पर।",
         "2. HDFC: 1 जनवरी · ICICI: 7 जनवरी · Canara: ₹200+ डेबिट पर ही", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। अच्छी बात। ईमेल अलर्ट, चालू रहेंगे। और एस एम एस का चार्ज, अब नहीं लगेगा।",
         "3. अच्छी बात: Email alert चालू · SMS का चार्ज खत्म", lang="hi", tag="t3", sfx="pop"),
    Line(V, "तो आज ही, बैंक में, अपना ईमेल, सही है या नहीं, चेक कर लो!",
         "आज ही चेक करो: बैंक में आपका Email सही है?", lang="hi", tag="tip", sfx="hit"),
    Line(V, "पापा को भेजो, जो सौ रुपये का भी, मैसेज पढ़ते हैं!", "पापा को भेजो, जो ₹100 का भी मैसेज पढ़ते हैं!",
         lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि एक जनवरी से, छोटे पेमेंट का, एस एम एस, बंद!", "क्योंकि 1 जनवरी से… छोटे पेमेंट का SMS बंद!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

# mint-green squared notebook, dark-green ink (vs 25 Dec yellow legal pad / 23 Dec blue grid)
PAPER, LINE_C, MARGIN = (236, 248, 238), (190, 222, 200), (225, 90, 90)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (26, 40, 36), (30, 80, 170), (205, 40, 40), (20, 130, 80), (255, 214, 60), (255, 255, 255), (140, 150, 150)
SHADOW, PURP = (200, 222, 206), (110, 60, 170)

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(0, H, 48): d.line((0, y, W, y), fill=LINE_C, width=2)
    for x in range(0, W, 48): d.line((x, 0, x, H), fill=LINE_C, width=1)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    d.rectangle((0, 0, W, 120), fill=(214, 236, 220))
    for i in range(12): d.ellipse((30 + i * 90, 40, 60 + i * 90, 70), fill=(180, 200, 186))
    r = random.Random(1228)
    for _ in range(600): x, y = r.randint(0, W), r.randint(0, H); d.point((x, y), fill=(214, 232, 218))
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

def phone(fr, d, x, y, s=1.0, msg="₹250 debited", crossed=False, t=0.0, t0=0.0):
    """generic phone with a generic SMS bubble"""
    w, h = 250 * s, 440 * s
    d.rounded_rectangle((x + 10, y + 12, x + w + 10, y + h + 12), int(36 * s), fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), int(36 * s), fill=INK)
    d.rounded_rectangle((x + 16 * s, y + 40 * s, x + w - 16 * s, y + h - 40 * s), int(18 * s), fill=WHITE)
    d.rounded_rectangle((x + w / 2 - 30 * s, y + 16 * s, x + w / 2 + 30 * s, y + 26 * s), 5, fill=GREY)
    bx, by = x + 30 * s, y + 90 * s
    d.rounded_rectangle((bx, by, x + w - 30 * s, by + 120 * s), int(18 * s), fill=(220, 236, 255), outline=BLUE, width=3)
    fr.text((bx + 14 * s, by + 10 * s), "SMS", HB(int(34 * s)), BLUE)
    fr.text((bx + 14 * s, by + 56 * s), msg, HB(int(32 * s)), INK)
    for j in range(2):
        yy = by + 150 * s + j * 46 * s
        d.rounded_rectangle((bx, yy, x + w - 60 * s - j * 30 * s, yy + 26 * s), 10, fill=(225, 230, 230))
    if crossed: cross(d, t, t0, bx - 10, by - 10, (w - 40 * s), w=12)

def envelope(d, x, y, s=1.0, col=WHITE):
    w, h = 240 * s, 160 * s
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 12, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 12, fill=col, outline=INK, width=5)
    d.line((x, y, x + w / 2, y + h * .58, x + w, y), fill=INK, width=5, joint="curve")

def bank(d, x, y, s=1.0, col=(255, 236, 200)):
    w = 120 * s
    d.polygon([(x - 8 * s, y + 40 * s), (x + w / 2, y), (x + w + 8 * s, y + 40 * s)], fill=RED, outline=INK)
    for k in range(3):
        xx = x + 12 * s + k * 36 * s
        d.rectangle((xx, y + 46 * s, xx + 20 * s, y + 104 * s), fill=col, outline=INK, width=3)
    d.rectangle((x - 6 * s, y + 104 * s, x + w + 6 * s, y + 118 * s), fill=INK)

def tag_strip(fr, d):
    d.rounded_rectangle((90, 288, 470, 348), 14, fill=INK)
    fr.text((112, 290), "काम की खबर", HB(42), HL)

def head(fr, d, n, txt):
    d.rounded_rectangle((90, 380, 760, 470), 24, fill=HL, outline=INK, width=5)
    d.ellipse((104, 390, 174, 460), fill=RED); fr.text((139, 425), str(n), blk(48), WHITE, anchor="mm")
    fr.text((190, 390), txt, HB(52), INK)
    d.rounded_rectangle((790, 384, 910, 456), 20, fill=INK); fr.text((850, 420), f"{n}/3", blk(46), HL, anchor="mm")

def number_line(fr, d, t, t0):
    """₹0 ... ₹500 ... ₹2000 drawn by pen; left grey = bank's choice, right green = SMS must"""
    x0, x1, y = 120, 880, 700; xm = x0 + (x1 - x0) * .35
    k = eout(min(1, max(0, (t - t0) / .7)))
    d.line((x0, y, x0 + (x1 - x0) * k, y), fill=INK, width=8)
    if k > .3:
        d.line((x0, y - 20, x0, y + 20), fill=INK, width=6); fr.text((x0 - 10, y + 30), "₹0", HB(44), INK)
    if k > .6:
        d.line((xm, y - 40, xm, y + 40), fill=RED, width=10); fr.text((xm - 60, y + 40), "₹500", blk(56), RED)
    if k >= 1:
        fr.text((x1 - 140, y + 30), "₹2000", HB(44), INK)
        a = t - t0 - .8
        if a > 0:
            kk = eback(min(1, a / .3))
            d.rounded_rectangle((x0, 540 + (1 - kk) * 30, xm - 14, 650), 18, fill=(225, 228, 228), outline=GREY, width=4)
            fr.text((x0 + 18, 552), "बैंक की", HB(44), INK); fr.text((x0 + 18, 598), "मर्ज़ी", HB(44), INK)
        if a > .45:
            kk = eback(min(1, (a - .45) / .3))
            d.rounded_rectangle((xm + 14, 540 + (1 - kk) * 30, x1, 650), 18, fill=(210, 240, 220), outline=GREEN, width=5)
            fr.text((xm + 34, 552), "SMS ज़रूरी", HB(52), GREEN)
            tick(d, t, t0 + 1.4, x1 - 90, 560, 50, w=10)

def hook_vis(fr, d, t, h0, loop=False):
    fx.slam_word(fr, t, h0, "1 जनवरी से", (100, 380), size=96, col=RED, font=HB)
    fx.count_up(fr, t, h0 + .2, 500, (100, 510), size=180, col=BLUE, dur=.35, fmt="₹{}", font=blk)
    if t > h0 + .5: fr.text((100, 740), "तक के पेमेंट पर", HB(64), INK)
    if t > h0 + .15:
        k = eback(min(1, (t - h0 - .15) / .3))
        phone(fr, d, 700, 470 + (1 - k) * 160, .78, crossed=True, t=t, t0=h0 + .55)
    fx.verdict_pill(fr, t, h0 + .7, "SMS बंद!", (100, 860), size=84, bg=RED, fg=WHITE, font=HB)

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
        fr.text((100, 500), "बैंक के मैसेज से", HB(76), INK); underline(d, t, t0 + .3, 100, 640, 600)
        fx.verdict_pill(fr, t, t0 + .6, "हिसाब मिलाते हो?", (100, 640), size=70, bg=BLUE, fg=WHITE, font=HB)
        fx.verdict_pill(fr, t, t0 + dur * .55, "3 बातें नोट करो", (100, 830), size=64, bg=INK, fg=HL, font=HB)
        k = eback(min(1, max(0, (t - t0 - .3) / .35)))
        if k > .05: phone(fr, d, 680, 380 + (1 - k) * 80, .75, msg="₹120 debited")
    elif tag in ("t1", "save"):
        head(fr, d, 1, "₹500 वाली लाइन")
        number_line(fr, d, t, t0 + .2 if tag == "t1" else t0 - 5)
        if tag == "t1":
            if t < t0 + .95: fx.verdict_pill(fr, t, t0 + .1, "RBI का नियम", (100, 490), size=50, bg=INK, fg=HL, font=HB)
            if t > t0 + dur * .7:
                fx.verdict_pill(fr, t, t0 + dur * .7, "₹500 से ऊपर: हर बार SMS", (100, 900), size=52, bg=GREEN, fg=WHITE, font=HB)
        else:
            fx.verdict_pill(fr, t, t0 + .1, "कौन सा बैंक, कब?", (100, 900), size=64, bg=INK, fg=HL, font=HB)
    elif tag == "t2":
        head(fr, d, 2, "कौन सा बैंक, कब?")
        rows = [("HDFC", "1 जनवरी से", "UPI ₹500 तक", RED), ("ICICI", "7 जनवरी से", "₹500 तक", BLUE),
                ("Canara", "1 जनवरी से", "डेबिट ₹200+ पर ही", PURP)]
        cues = [.15, .38, .62]
        for j, (nm, when, what, col) in enumerate(rows):
            a = t - t0 - dur * cues[j] + .15
            if a < 0: continue
            k = eback(min(1, a / .3)); y = 500 + j * 160 + (1 - k) * 40
            d.rounded_rectangle((108, y + 8, 908, y + 148), 18, fill=SHADOW)
            d.rounded_rectangle((100, y, 900, y + 140), 18, fill=WHITE, outline=col, width=5)
            bank(d, 128, y + 14, .9)
            fr.text((270, y + 12), nm, blk(52), col)
            fr.text((520, y + 16), when, HB(48), INK)
            fr.text((270, y + 76), what, HB(44), GREY)
            if j == 1: pen_circle(d, t, t0 + dur * cues[j] + .3, 640, y + 46, 140, 42, w=6)
    elif tag == "t3":
        head(fr, d, 3, "अच्छी बात")
        k = eback(min(1, max(0, (t - t0 - .2) / .35)))
        if k > .05:
            envelope(d, 120, 540 + (1 - k) * 60, 1.0)
            fr.text((390, 560), "Email alert", HB(58), INK); fr.text((390, 630), "चालू रहेंगे", HB(58), GREEN)
            tick(d, t, t0 + .7, 780, 580, 70, w=12)
        if t > t0 + dur * .5:
            kk = eback(min(1, (t - t0 - dur * .5) / .3)); y = 790 + (1 - kk) * 40
            d.rounded_rectangle((100, y, 900, y + 110), 18, fill=WHITE, outline=RED, width=5)
            fr.text((130, y + 22), "SMS का चार्ज", HB(54), INK)
            fr.text((560, y + 22), "₹ / तिमाही", HB(54), GREY)
            if t > t0 + dur * .62: d.line((550, y + 58, 850, y + 52), fill=RED, width=10)
            fx.verdict_pill(fr, t, t0 + dur * .7, "अब नहीं लगेगा!", (130, 920), size=56, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "tip":
        fr.text((100, 390), "आज ही करो:", HB(80), INK); underline(d, t, t0 + .1, 100, 560, 495)
        k = eback(min(1, max(0, (t - t0 - .2) / .35)))
        if k > .05: envelope(d, 110, 560 + (1 - k) * 50, 1.1, col=(255, 248, 210))
        if t > t0 + .5:
            fr.text((420, 560), "बैंक में", HB(60), INK); fr.text((420, 635), "आपका Email", HB(60), BLUE)
            fr.text((420, 710), "सही है?", HB(60), INK)
        if t > t0 + dur * .55:
            tick(d, t, t0 + dur * .55, 780, 720, 70, w=12)
            fx.verdict_pill(fr, t, t0 + dur * .55, "चेक कर लो!", (110, 880), size=64, bg=RED, fg=WHITE, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = (HL, INK) if blink else (INK, HL)
    f = HB(44); txt = "सेव: ₹500 · HDFC 1 · ICICI 7 जनवरी"
    w = fr.d.textlength(txt, font=f) + 110
    fr.d.rounded_rectangle((90, 380, 90 + w, 476), 48, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 428, 24, fg)
    fr.text((180, 392), txt, f, fg)

R = Reel("Trending_20261228_B", "swiss", LINES, tone="warm", seed=1228, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 214, 60), bg=(18, 48, 38, 225), font="xb", who_fg=(255, 214, 60),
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
    R.nudge = dict(text="सेव कर लो: बैंक वाली लिस्ट आ रही है", icon="save", at=s, dur=4.5, bg=(255, 214, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जो ₹100 का भी\nमैसेज पढ़ते हैं!",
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
