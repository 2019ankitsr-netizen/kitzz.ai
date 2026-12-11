"""Trending Today · Kaam Ki Khabar (Reel B) · Fri 11 Dec 2026 · "1 जनवरी से: ₹500 तक का बैंक SMS बंद!" — Group Chat (Hindi).
Facts (verified; Business Today 8 Dec 2026; Angel One 8 Dec 2026; Free Press Journal 29 Nov 2026):
- RBI Responsible Business Conduct Directions (24 Jun 2026), effective 1 Jan 2027: instant SMS mandatory only for electronic
  transactions above ₹500; for ₹500 or less each bank decides; email alerts for all transactions when an email is registered
- HDFC Bank: no SMS for UPI transactions of ₹500 or less from 1 Jan 2027 · ICICI Bank: same for e-banking txns from 7 Jan 2027
- Canara Bank: from 1 Jan 2027 SMS only for credits above ₹500 and debits above ₹200
- Fraud: third-party breach reported within 5 calendar days -> zero liability; report via bank, 1930 or cybercrime.gov.in
Generic unbranded chat, generic drawn phone / envelope / bell; bank names as plain text only, no logos.
Usage: python3 episodes/trending_20261211_b_sms_500.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.45"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "एक जनवरी से, पाँच सौ रुपये तक का, बैंक एस एम एस बंद!", "1 जनवरी से: ₹500 तक का बैंक SMS बंद!",
         lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "पापा, जो हर एस एम एस पढ़ते हैं, ये ज़रूर देखें।", "पापा, जो हर SMS पढ़ते हैं, ये देखें",
         lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। आर बी आई का नया नियम। पाँच सौ से ऊपर, एस एम एस ज़रूरी। पाँच सौ तक, बैंक की मर्ज़ी।",
         "1. RBI: ₹500 से ऊपर SMS ज़रूरी · ₹500 तक बैंक की मर्ज़ी", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, बैंक की तारीख़ें आ रही हैं।", "सेव कर लो, बैंक की तारीख़ें आ रही हैं", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। एच डी एफ सी, एक जनवरी से, यू पी आई पर। आई सी आई सी आई, सात जनवरी से। केनरा में, दो सौ तक के डेबिट पर, एस एम एस नहीं।",
         "2. HDFC: 1 जनवरी (UPI) · ICICI: 7 जनवरी · Canara: ₹200 तक डेबिट पर SMS नहीं", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। ईमेल अलर्ट, हर लेन देन पर आएगा। तो बैंक में, ईमेल अपडेट करो, और ऐप नोटिफ़िकेशन, ऑन करो।",
         "3. ईमेल अलर्ट हर बार आएगा · ईमेल अपडेट करो, ऐप नोटिफ़िकेशन ऑन", lang="hi", tag="t3", sfx="pop"),
    Line(V, "छोटे छोटे फ़्रॉड, जुड़ कर हज़ारों बन जाते हैं। गड़बड़ दिखे, तो पाँच दिन के अंदर, एक नौ तीन शून्य।",
         "छोटे फ़्रॉड जुड़कर हज़ारों! गड़बड़ दिखे? 5 दिन के अंदर 1930", lang="hi", tag="warn", sfx="hit"),
    Line(V, "ये रील, पापा को भेजो, जो कहते हैं, एस एम एस नहीं आया, मतलब पैसा नहीं कटा!",
         "पापा को भेजो, जो कहते हैं: SMS नहीं आया = पैसा नहीं कटा!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि एक जनवरी से, पाँच सौ तक, एस एम एस बंद!", "क्योंकि 1 जनवरी से… ₹500 तक SMS बंद!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

# generic family chat: pale teal wallpaper, deep-teal header (differs from 9 Dec peach / 7 Dec mint / 3 Dec lavender)
BG, PAPER, INK = (214, 236, 236), (255, 255, 253), (20, 34, 40)
TEAL, RED, GREEN, GOLD, GREY, BLUE = (16, 96, 110), (215, 45, 45), (32, 140, 90), (245, 180, 40), (150, 160, 162), (40, 95, 190)
ME, THEM = (220, 246, 226), (255, 255, 255)
SHADOW = (186, 210, 210)
TIPS = [("1", "₹500 से ऊपर: SMS ज़रूरी"), ("2", "HDFC 1 · ICICI 7 जनवरी"), ("3", "ईमेल + ऐप अलर्ट ऑन")]

CHAT = [
    ("hook", "बंटी", "पापा, SMS बंद होने वाले हैं!", False),
    ("who", "पापा", "SMS नहीं आया मतलब पैसा नहीं कटा", False),
    ("t1", "पिंकी", "₹500 से ऊपर वाले आएँगे", True),
    ("t2", "मम्मी", "मेरा तो ICICI में है!", False),
    ("t3", "पिंकी", "पापा, ईमेल मैं डाल दूँगी", True),
    ("warn", "पापा", "रोज़ 99-99 कटे तो?", False),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 56):
        for x in range((y // 56) % 2 * 28, W, 56): d.ellipse((x, y, x + 6, y + 6), fill=(198, 224, 224))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(190, 214, 210), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, TEAL if mine else RED)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def phone(fr, d, x, y, s=1.0, t=0.0, msg=True, k=1.0):
    """generic phone with an SMS card (no brand UI)"""
    w, h = 220 * s, 300 * s
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 30 * s, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 30 * s, fill=INK)
    d.rounded_rectangle((x + 14 * s, y + 30 * s, x + w - 14 * s, y + h - 30 * s), 14 * s, fill=(236, 244, 246))
    if msg and k > 0:
        my = y + 60 * s + (1 - k) * 40
        d.rounded_rectangle((x + 26 * s, my, x + w - 26 * s, my + 90 * s), 14, fill=WHITE_(), outline=TEAL, width=3)
        fr.text((x + 40 * s, my + 6 * s), "SMS", BK(int(30 * s)), TEAL)
        d.rounded_rectangle((x + 40 * s, my + 52 * s, x + w - 60 * s, my + 68 * s), 6, fill=(200, 212, 214))

def WHITE_(): return (255, 255, 255)

def envelope(d, x, y, s=1.0):
    w, h = 220 * s, 150 * s
    d.rectangle((x + 8, y + 10, x + w + 8, y + h + 10), fill=SHADOW)
    d.rectangle((x, y, x + w, y + h), fill=(255, 255, 255), outline=INK, width=5)
    d.line((x, y, x + w / 2, y + h * .55, x + w, y), fill=INK, width=5)

def bell(d, cx, cy, r, t=0.0):
    a = math.sin(t * 12) * .25
    ox = math.sin(a) * r * .3
    d.pieslice((cx - r + ox, cy - r, cx + r + ox, cy + r * .9), 180, 360, fill=GOLD, outline=INK, width=5)
    d.rectangle((cx - r + ox, cy - 4, cx + r + ox, cy + r * .5), fill=GOLD, outline=INK, width=5)
    d.ellipse((cx - 14 + ox * 1.4, cy + r * .45, cx + 14 + ox * 1.4, cy + r * .45 + 28), fill=INK)

def xmark(d, cx, cy, r, k):
    if k <= 0: return
    k = min(1, k)
    d.line((cx - r, cy - r, cx - r + 2 * r * k, cy - r + 2 * r * k), fill=RED, width=16)
    if k > .5:
        k2 = (k - .5) * 2
        d.line((cx + r, cy - r, cx + r - 2 * r * k2, cy - r + 2 * r * k2), fill=RED, width=16)

def chip(fr, x, y, txt, f, fg, bg, ol):
    w = fr.d.textlength(txt, font=f) + 44
    fr.d.rounded_rectangle((x, y, x + w, y + f.size + 34), 20, fill=bg, outline=ol, width=4)
    fr.text((x + 22, y + 6), txt, f, fg); return w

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
        fr.text((x0 + 40, y0 + 20), "1 जनवरी से", HB(58), INK)
        fx.count_up(fr, t, h0 + .05, 500, (x0 + 40, y0 + 85), size=130, col=RED, dur=.35, fmt="₹{}", font=BK)
        if t > h0 + .3: fr.text((x0 + 40, y0 + 235), "तक का SMS", HB(56), INK)
        if t > h0 + .5:
            fx.verdict_pill(fr, t, h0 + .5, "बंद!", (x0 + 340, y0 + 222), size=60, bg=RED, fg=(255, 255, 255), font=HB)
        phone(fr, d, x1 - 225, y0 + 20, .85, t, msg=True, k=1)
        xmark(d, x1 - 132, y0 + 148, 70, (t - h0 - .45) / .3)
    elif tag == "who":
        phone(fr, d, x0 + 50, y0 + 15, .95, t, msg=True, k=eback(min(1, (t - t0) / .4)))
        fr.text((x0 + 330, y0 + 40), "हर SMS", HB(70), INK)
        fr.text((x0 + 330, y0 + 130), "पढ़ने वाले पापा?", HB(60), INK)
        if t > t0 + .8:
            fx.verdict_pill(fr, t, t0 + .8, "ये ज़रूर देखें", (x0 + 330, y0 + 225), size=56, bg=TEAL, fg=(255, 255, 255), font=HB)
    elif tag == "t1":
        counter(fr, d, x1, y0, 1)
        fr.text((x0 + 40, y0 + 14), "RBI का नियम", HB(58), INK)
        # two lanes split at ₹500
        for j, (lab, sub, c, dl) in enumerate((("₹500 से ऊपर", "SMS ज़रूरी", GREEN, .4), ("₹500 तक", "बैंक की मर्ज़ी", GOLD, 1.6))):
            if t < t0 + dl: continue
            k = eback(min(1, (t - t0 - dl) / .35)); y = y0 + 110 + j * 105
            d.rounded_rectangle((x0 + 40, y, x0 + 40 + 720 * k, y + 90), 22, fill=c, outline=INK, width=4)
            if k > .9:
                fr.text((x0 + 70, y + 12), lab, HB(54), (255, 255, 255) if c == GREEN else INK)
                fr.text((x0 + 420, y + 12), sub, HB(54), (255, 255, 255) if c == GREEN else INK)
    elif tag == "save":
        fr.text((x0 + 40, y0 + 14), "आपका बैंक कब से?", HB(54), INK)
        counter(fr, d, x1, y0, 1)
        for j in range(3):
            y = y0 + 100 + j * 76; ok = j == 0
            d.rounded_rectangle((x0 + 30, y, x0 + 790, y + 66), 20, fill=(255, 255, 255), outline=INK, width=4)
            d.ellipse((x0 + 42, y + 8, x0 + 92, y + 58), fill=RED if ok else GREY)
            fr.text((x0 + 67, y + 33), str(j + 1), BK(34), (255, 255, 255), anchor="mm")
            if ok: fr.text((x0 + 112, y + 6), TIPS[0][1], HB(46), INK)
            else: d.rounded_rectangle((x0 + 112, y + 18, x0 + 112 + 420 + int(60 * math.sin(t * 6 + j)), y + 48), 14, fill=(222, 232, 232))
    elif tag == "t2":
        counter(fr, d, x1, y0, 2)
        fr.text((x0 + 40, y0 + 14), "₹500 तक SMS नहीं:", HB(54), INK)
        rows = [("HDFC", "1 जनवरी · UPI", .3), ("ICICI", "7 जनवरी", 1.6), ("Canara", "डेबिट ₹200 तक", 2.6)]
        for j, (bank, when, dl) in enumerate(rows):
            if t < t0 + dl: continue
            k = eback(min(1, (t - t0 - dl) / .3)); y = y0 + 95 + j * 76
            d.rounded_rectangle((x0 + 30, y, x0 + 30 + 760 * k, y + 66), 20, fill=(255, 236, 150) if j == 0 else (255, 255, 255), outline=INK, width=4)
            if k > .9:
                fr.text((x0 + 56, y + 6), bank, BK(44), TEAL)
                fr.text((x0 + 300, y + 6), when, HB(46), INK)
    elif tag == "t3":
        counter(fr, d, x1, y0, 3)
        fr.text((x0 + 40, y0 + 14), "SMS नहीं, तो भी अलर्ट", HB(54), INK)
        envelope(d, x0 + 60, y0 + 120, 1.0)
        if t > t0 + .4: fr.text((x0 + 170, y0 + 300), "ईमेल अपडेट", HB(42), INK, anchor="mm")
        if t > t0 + 1.2:
            bell(d, x0 + 470, y0 + 180, 70, t)
            fr.text((x0 + 470, y0 + 300), "ऐप अलर्ट ऑन", HB(42), INK, anchor="mm")
        if t > t0 + 2.0:
            fx.verdict_pill(fr, t, t0 + 2.0, "हर बार!", (x0 + 600, y0 + 110), size=54, bg=GREEN, fg=(255, 255, 255), font=HB)
    elif tag == "warn":
        fr.text((x0 + 40, y0 + 14), "छोटे फ़्रॉड, बड़ा जोड़", HB(54), INK)
        for j in range(4):
            if t < t0 + .2 + j * .25: continue
            chip(fr, x0 + 40 + j * 175, y0 + 100, "₹99", BK(40), RED, (255, 232, 228), RED)
        if t > t0 + 1.3: fr.text((x0 + 750, y0 + 105), "= ?", BK(44), INK)
        if t > t0 + dur * .45:
            fx.verdict_pill(fr, t, t0 + dur * .45, "5 दिन के अंदर: 1930", (x0 + 40, y0 + 200), size=58, bg=RED, fg=(255, 255, 255), font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(46); txt = "सेव: ₹500 · 1 और 7 जनवरी · 1930"
    w = fr.d.textlength(txt, font=f) + 120
    fr.d.rounded_rectangle((90, 390, 90 + w, 490), 50, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 440, 26, fg)
    fr.text((180, 404), txt, f, fg)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=TEAL)
    d.ellipse((96, 290, 148, 342), fill=(255, 255, 255)); fr.text((122, 316), "व", HB(34), TEAL, anchor="mm")
    fr.text((166, 284), "वर्मा परिवार", HB(44), (255, 255, 255))
    d.rounded_rectangle((640, 294, 886, 338), 20, fill=GOLD); fr.text((763, 316), "काम की खबर", HB(32), INK, anchor="mm")
    if tag == "cta":
        save_chip(fr, t, t0); return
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

R = Reel("Trending_20261211_B", "cctv", LINES, tone="warm", seed=1211, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(16, 40, 46, 225), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: बैंक की तारीख़ें", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जो कहते हैं: SMS नहीं\nआया = पैसा नहीं कटा!",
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
