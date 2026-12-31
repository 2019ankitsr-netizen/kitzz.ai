"""Trending Today · Kaam Ki Khabar (Reel B) · Thu 31 Dec 2026 · posts 3:43 PM IST · Group Chat (Hindi).
"आज रात 12 बजे तक! ITR नहीं भरा? Refund गया!" — belated / revised ITR deadline for AY 2026-27.
Facts (verified):
- 31 Dec 2026 = last date for belated ITR (sec 139(4)) and free revision for AY 2026-27 (DeshGujarat 26 Dec 2026;
  CareerIndia; StudyCafe; Business Today 26 Nov 2026)
- Late fee 234F: Rs 1,000 if total income up to Rs 5 lakh, Rs 5,000 above (DeshGujarat; CareerIndia)
- Revisions 1 Jan - 31 Mar 2027 carry a fee (234I) Rs 1,000 / Rs 5,000 (DeshGujarat; Business Today)
- After that: only ITR-U (sec 139(8A)); additional tax 25% in the first 12 months; ITR-U can't create/increase a refund
  (TaxConcept 30 Dec 2026; ClearTax)
- Unverified return isn't complete -> e-verify after filing (DeshGujarat)
Generic unbranded family chat; drawn tax form / calendar / clock / rupee notes; no IT-department logo, no portal UI.
Usage: python3 episodes/trending_20261231_b_itr_aaj_raat.py OUT_DIR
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
    Line(V, "आज रात, बारह बजे तक! आई टी आर, नहीं भरा, तो रिफ़ंड, गया!",
         "आज रात 12 बजे तक! ITR नहीं भरा? Refund गया!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "पापा, भैया, जिनका आई टी आर, बाकी है। तीन बातें, नोट करो।",
         "जिनका ITR बाकी है, 3 बातें नोट करो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। लेट आई टी आर, यानी बिलेटेड रिटर्न, आज आखिरी दिन। फ़ीस, पाँच लाख तक की इनकम पर, एक हज़ार रुपये। उससे ज़्यादा पर, पाँच हज़ार।",
         "1. Belated ITR: आज आखिरी दिन · फ़ीस ₹1,000/₹5,000", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, रिफ़ंड वाली बात, आ रही है।", "सेव कर लो, refund वाली बात आ रही है", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। आज के बाद, सिर्फ़ अपडेटेड रिटर्न, यानी आई टी आर यू। उसमें, पच्चीस प्रतिशत, एक्स्ट्रा टैक्स। और रिफ़ंड, मिलेगा ही नहीं।",
         "2. कल से ITR-U: 25% extra tax · refund नहीं", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। रिटर्न भर दिया, पर कोई गलती है? आज, बिना फ़ीस, रिवाइज़ करो। कल से, फ़ीस लगेगी।",
         "3. रिटर्न में गलती? आज Revise फ्री · कल से फ़ीस", lang="hi", tag="t3", sfx="pop"),
    Line(V, "और भरने के बाद, ई वेरिफ़ाई, ज़रूर करना। वेरिफ़ाई नहीं, तो रिटर्न, अधूरा।",
         "भरने के बाद e-Verify ज़रूर, वरना रिटर्न अधूरा", lang="hi", tag="note", sfx="hit"),
    Line(V, "ये रील, पापा को भेजो, जिनका रिफ़ंड, अभी तक नहीं आया!",
         "पापा को भेजो, जिनका refund अभी तक नहीं आया!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि आज रात बारह बजे के बाद, रिफ़ंड का रास्ता, बंद!", "क्योंकि आज रात 12 बजे के बाद… refund बंद!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

# generic family chat: warm peach wallpaper, deep forest-green header (vs 29 Dec lavender/teal, 27 Dec mint/maroon)
BG, PAPER, INK = (252, 234, 220), (255, 253, 248), (34, 26, 22)
TEAL, RED, GREEN, GOLD, GREY, BLUE = (24, 92, 62), (205, 45, 40), (32, 140, 90), (245, 180, 40), (150, 146, 140), (40, 95, 190)
ME, THEM = (226, 244, 230), (255, 255, 255)
SHADOW = (232, 206, 188)
WHITE = (255, 255, 255)
NOTE = (150, 200, 140)

CHAT = [
    ("hook", "बंटी", "पापा, ITR भरा या नहीं?", True),
    ("who", "पापा", "अरे! मैं तो जनवरी में भरने वाला था", False),
    ("t1", "पिंकी", "आज आखिरी दिन है पापा!", True),
    ("t2", "पापा", "कल भरूँ तो refund?", False),
    ("t3", "मम्मी", "नहीं जी, आज ही बैठो!", False),
    ("note", "बंटी", "OTP से e-Verify भी कर दूँगा", True),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 60):
        for x in range((y // 60) % 2 * 30, W, 60): d.rounded_rectangle((x, y, x + 10, y + 10), 3, fill=(244, 220, 204))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(220, 200, 190), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, TEAL if mine else RED)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def taxform(fr, d, x, y, s=1.0, title="ITR", stamp=None):
    w, h = 250 * s, 300 * s
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 14, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 14, fill=WHITE, outline=INK, width=5)
    fr.text((x + w / 2, y + 42 * s), title, BK(int(46 * s)), TEAL, anchor="mm")
    for j in range(4):
        yy = y + (96 + j * 46) * s
        d.line((x + 26 * s, yy + 14 * s, x + w - 26 * s, yy + 14 * s), fill=GREY, width=6)
    if stamp:
        fr.text((x + w / 2, y + h - 34 * s), stamp, HB(int(40 * s)), RED, anchor="mm")

def clock(d, cx, cy, r, t, spin=False):
    d.ellipse((cx - r + 6, cy - r + 8, cx + r + 6, cy + r + 8), fill=SHADOW)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE, outline=INK, width=6)
    for i in range(12):
        a = i * math.pi / 6
        d.line((cx + .82 * r * math.sin(a), cy - .82 * r * math.cos(a), cx + .92 * r * math.sin(a), cy - .92 * r * math.cos(a)), fill=INK, width=5)
    am = (t * 2.0) if spin else -0.25  # minute hand sweeps to 12
    d.line((cx, cy, cx, cy - .62 * r), fill=INK, width=9)  # hour hand at 12
    d.line((cx, cy, cx + .82 * r * math.sin(am), cy - .82 * r * math.cos(am)), fill=RED, width=6)
    d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=INK)

def calendar(fr, d, x, y, n, sub, col=RED, s=1.0):
    w, h = 220 * s, 220 * s
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 18, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=WHITE, outline=INK, width=5)
    d.rounded_rectangle((x, y, x + w, y + 58 * s), 18, fill=col, outline=INK, width=5)
    d.rectangle((x + 3, y + 40 * s, x + w - 3, y + 58 * s), fill=col)
    for rx in (x + 55 * s, x + w - 55 * s): d.rounded_rectangle((rx - 8, y - 16, rx + 8, y + 22), 6, fill=INK)
    fr.text((x + w / 2, y + 120 * s), str(n), BK(int(96 * s)), INK, anchor="mm")
    fr.text((x + w / 2, y + 186 * s), sub, HB(int(40 * s)), INK, anchor="mm")

def note(d, x, y, s=1.0):
    d.rounded_rectangle((x + 5, y + 7, x + 150 * s + 5, y + 76 * s + 7), 8, fill=SHADOW)
    d.rounded_rectangle((x, y, x + 150 * s, y + 76 * s), 8, fill=NOTE, outline=INK, width=4)
    d.ellipse((x + 50 * s, y + 14 * s, x + 100 * s, y + 62 * s), outline=INK, width=4)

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
        fx.slam_word(fr, t, h0 + .02, "आज रात", (x0 + 40, y0 + 24), size=76, col=TEAL, frm=200, font=HB)
        fx.count_up(fr, t, h0 + .05, 12, (x0 + 340, y0 + 6), size=150, col=RED, dur=.25, font=BK)
        if t > h0 + .25: fr.text((x0 + 540, y0 + 50), "बजे तक!", HB(66), RED)
        clock(d, x1 - 110, y0 + 230, 72, t - h0, spin=True)
        if t > h0 + .4:
            fx.verdict_pill(fr, t, h0 + .4, "ITR नहीं भरा? Refund गया!", (x0 + 40, y0 + 200), size=48, bg=RED, fg=WHITE, font=HB)
    elif tag == "who":
        taxform(fr, d, x0 + 40, y0 + 18, .95, "ITR", "बाकी?")
        fr.text((x0 + 330, y0 + 40), "पापा, भैया,", HB(62), INK)
        fr.text((x0 + 330, y0 + 120), "ITR बाकी है?", HB(56), INK)
        if t > t0 + .7:
            fx.verdict_pill(fr, t, t0 + .7, "3 बातें नोट करो", (x0 + 330, y0 + 215), size=48, bg=TEAL, fg=WHITE, font=HB)
    elif tag in ("t1", "save"):
        counter(fr, d, x1, y0, 1)
        calendar(fr, d, x0 + 40, y0 + 60, 31, "दिसंबर", RED, .95)
        fr.text((x0 + 300, y0 + 34), "आज आखिरी दिन", HB(54), INK)
        if tag == "save" or t > t0 + dur * .4:
            fx.verdict_pill(fr, t, (t0 - 5 if tag == "save" else t0 + dur * .4), "₹5 लाख तक: ₹1,000", (x0 + 300, y0 + 120), size=44, bg=GREEN, fg=WHITE, font=HB)
        if tag == "save" or t > t0 + dur * .7:
            fx.verdict_pill(fr, t, (t0 - 5 if tag == "save" else t0 + dur * .7), "उससे ज़्यादा: ₹5,000", (x0 + 300, y0 + 210), size=44, bg=RED, fg=WHITE, font=HB)
    elif tag == "t2":
        counter(fr, d, x1, y0, 2)
        taxform(fr, d, x0 + 40, y0 + 18, .95, "ITR-U")
        fr.text((x0 + 320, y0 + 34), "कल से: ITR-U", HB(54), INK)
        fx.count_up(fr, t, t0 + .3, 25, (x0 + 320, y0 + 92), size=100, col=RED, dur=.3, fmt="+{}%", font=BK)
        if t > t0 + .5: fr.text((x0 + 320, y0 + 196), "extra टैक्स", HB(46), RED)
        if t > t0 + dur * .6:
            fx.verdict_pill(fr, t, t0 + dur * .6, "Refund नहीं!", (x0 + 580, y0 + 190), size=50, bg=RED, fg=WHITE, font=HB)
    elif tag == "t3":
        counter(fr, d, x1, y0, 3)
        taxform(fr, d, x0 + 40, y0 + 18, .95, "Revise")
        fr.text((x0 + 320, y0 + 34), "गलती है?", HB(58), INK)
        if t > t0 + dur * .45:
            fx.verdict_pill(fr, t, t0 + dur * .45, "आज: फ्री", (x0 + 320, y0 + 120), size=56, bg=GREEN, fg=WHITE, font=HB)
        if t > t0 + dur * .7:
            fx.verdict_pill(fr, t, t0 + dur * .7, "कल से: फ़ीस", (x0 + 320, y0 + 220), size=56, bg=RED, fg=WHITE, font=HB)
    elif tag == "note":
        fr.text((x0 + 40, y0 + 30), "भरने के बाद", HB(60), TEAL)
        fx.slam_word(fr, t, t0 + .2, "e-Verify", (x0 + 40, y0 + 110), size=96, col=RED, frm=200, font=BK)
        # generic check badge
        k = eback(min(1, max(0, (t - t0 - .4) / .3)))
        if k > 0:
            cx, cy, r = x1 - 140, y0 + 150, 80 * k
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GREEN, outline=INK, width=6)
            d.line((cx - r * .45, cy, cx - r * .1, cy + r * .38, cx + r * .5, cy - r * .35), fill=WHITE, width=int(14 * k) + 1)
        if t > t0 + dur * .5:
            fx.verdict_pill(fr, t, t0 + dur * .5, "वरना रिटर्न अधूरा", (x0 + 40, y0 + 232), size=48, bg=GOLD, fg=INK, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(44); txt = "सेव: आज 12 बजे तक · ₹1,000/₹5,000"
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

R = Reel("Trending_20261231_B", "story", LINES, tone="warm", seed=1231, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(20, 72, 48, 228), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: refund वाली बात आ रही है", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जिनका refund\nअभी तक नहीं आया!",
                 acc=(205, 45, 40), fontfile=FB)
    return s

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    R.build_audio(f"{out}/cache"); s = setup(R)
    print("duration", round(R.dur, 2), "save at", round(s, 2), f"({s / R.dur:.0%})")
    if os.environ.get("AUDIO_ONLY"): sys.exit()
    st = [0.3, 0.8, 1.4] + [R.T(L.tag) + .9 for L in LINES] + [R.T(L.tag) + 2.4 for L in LINES] + [L.t1 - .3 for L in LINES] + [R.dur - .5]
    print(R.render(scene, out, stills=sorted(set(round(x, 2) for x in st))))
    print("violations", R.violations[:20])
