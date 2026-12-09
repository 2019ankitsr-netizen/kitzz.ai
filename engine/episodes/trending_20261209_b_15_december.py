"""Trending Today · Kaam Ki Khabar (Reel B) · Wed 9 Dec 2026 · "15 दिसंबर! कार्ड और टैक्स के 3 बदलाव" — Group Chat (Hindi).
Money deadlines this week (verified):
- 11 Dec 2026: ICICI Bank credit card replacement fee ₹200 + GST -> ₹300 + GST; Priority Pass cards: free -> ₹300 + GST
  (NewsBytes 20 Nov 2026; Credsense "money rules December 2026")
- 15 Dec 2026: complimentary INOX movie benefit discontinued on select ICICI debit/credit cards; certain complimentary
  insurance covers end on cards incl. Emeralde Private Metal, Times Black, Emeralde (NewsBytes; Credsense)
- 15 Dec 2026: 3rd advance-tax instalment = 75% of the year's tax (cumulative) if tax after TDS/TCS >= ₹10,000;
  miss -> 1% per month interest for 3 months on the shortfall (s.425 / old 234C). Salaried with full TDS usually not needed;
  residents 60+ without business income exempt; presumptive (44AD/ADA) pay by 15 Mar (calcguru.in; Credsense)
Generic unbranded chat, generic drawn bank card / ticket / umbrella; bank named as plain text only, no logos.
Usage: python3 episodes/trending_20261209_b_15_december.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.38"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "पंद्रह दिसंबर! कार्ड और टैक्स के, तीन बदलाव।", "15 दिसंबर! कार्ड और टैक्स के 3 बदलाव",
         lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "आई सी आई सी आई कार्ड वाले, और टैक्स भरने वाले, ध्यान दो।", "ICICI कार्ड वाले + टैक्स भरने वाले, ध्यान दो",
         lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। ग्यारह दिसंबर से, कार्ड बदलवाने की फ़ीस, दो सौ से, तीन सौ रुपये, प्लस जी एस टी।",
         "1. 11 दिसंबर से कार्ड बदलवाना: ₹200 से ₹300 + GST", lang="hi", tag="t1", sfx="pop"),
    Line(V, "कार्ड घिसा या टूटा है? तो, ग्यारह से पहले, बदलवा लो।", "कार्ड घिसा या टूटा? 11 से पहले बदलवा लो",
         lang="hi", tag="t1b", sfx="tick"),
    Line(V, "सेव कर लो, अगली दो, और ज़रूरी हैं।", "सेव कर लो, अगली 2 और ज़रूरी हैं", lang="hi", tag="save", sfx="pop"),
    Line(V, "दो। पंद्रह दिसंबर से, कुछ आई सी आई सी आई कार्ड्स पर, फ़्री मूवी ऑफ़र, और फ़्री बीमा, बंद।",
         "2. 15 दिसंबर से कुछ ICICI कार्ड्स पर फ़्री मूवी + फ़्री बीमा बंद", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। पंद्रह दिसंबर, एडवांस टैक्स की तीसरी किस्त। साल के टैक्स का, पचहत्तर परसेंट।",
         "3. 15 दिसंबर: Advance Tax की तीसरी किस्त, कुल 75%", lang="hi", tag="t3", sfx="hit"),
    Line(V, "दुकान, फ़्रीलांस, या किराए की कमाई पर, टैक्स दस हज़ार से ज़्यादा? चूके, तो हर महीने, एक परसेंट ब्याज।",
         "दुकान / फ़्रीलांस / किराया: टैक्स ₹10,000+? चूके तो 1% महीना ब्याज", lang="hi", tag="t3b", sfx="tick"),
    Line(V, "ये रील, पापा को भेजो, जिनका कार्ड भी है, और दुकान भी।", "पापा को भेजो: कार्ड भी, दुकान भी!",
         lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि, पंद्रह दिसंबर, बस छह दिन दूर!", "क्योंकि 15 दिसंबर… बस 6 दिन दूर!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

# generic family chat: warm peach wallpaper, maroon header (differs from 7 Dec mint / 3 Dec lavender)
BG, PAPER, INK = (252, 234, 220), (255, 253, 250), (40, 24, 28)
MAROON, RED, GREEN, GOLD, GREY, BLUE = (140, 40, 60), (215, 45, 45), (32, 140, 90), (245, 180, 40), (160, 150, 150), (40, 95, 190)
ME, THEM = (255, 224, 214), (255, 255, 255)
SHADOW = (226, 204, 190)
TIPS = [("1", "11 दिसंबर: कार्ड फ़ीस ₹300"), ("2", "15 दिसंबर: फ़्री मूवी/बीमा बंद"), ("3", "15 दिसंबर: Advance Tax 75%")]

CHAT = [
    ("hook", "पिंकी", "15 दिसंबर को क्या है?", False),
    ("who", "पापा", "मेरे पास ICICI कार्ड है!", False),
    ("t1", "मम्मी", "आपका कार्ड तो घिसा पड़ा है", False),
    ("t2", "बंटी", "मेरा मूवी वाला ऑफ़र!", True),
    ("t3", "पापा", "दुकान का टैक्स…", False),
    ("t3b", "पिंकी", "पापा, CA को आज ही फ़ोन करो", True),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 50):
        for x in range((y // 50) % 2 * 25, W, 50): d.ellipse((x, y, x + 6, y + 6), fill=(240, 218, 204))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(225, 200, 190), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, MAROON if mine else RED)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def card(d, x, y, s=1.0, crack=0.0):
    """generic bank card (no bank branding)"""
    w, h = 260 * s, 165 * s
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 18, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=BLUE, outline=INK, width=5)
    d.rectangle((x, y + 32 * s, x + w, y + 60 * s), fill=INK)
    d.rounded_rectangle((x + 24 * s, y + 80 * s, x + 74 * s, y + 118 * s), 6, fill=GOLD, outline=INK, width=3)
    if crack > 0:
        pts = [(x + w * .55, y), (x + w * .5, y + h * .3), (x + w * .62, y + h * .5), (x + w * .52, y + h * .75), (x + w * .6, y + h)]
        n = max(2, int(len(pts) * crack)); d.line(pts[:n], fill=(255, 255, 255), width=int(8 * s), joint="curve")

def ticket(d, x, y, s=1.0):
    w, h = 230 * s, 130 * s
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), 14, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 14, fill=GOLD, outline=INK, width=5)
    for cy in (y + h * .5,):
        d.ellipse((x - 18 * s, cy - 18 * s, x + 18 * s, cy + 18 * s), fill=PAPER, outline=INK, width=4)
        d.ellipse((x + w - 18 * s, cy - 18 * s, x + w + 18 * s, cy + 18 * s), fill=PAPER, outline=INK, width=4)
    for i in range(5): d.line((x + w * .7, y + 12 + i * h / 5.2, x + w * .7, y + 22 + i * h / 5.2), fill=INK, width=4)

def umbrella(d, cx, cy, r):
    d.pieslice((cx - r + 8, cy - r + 10, cx + r + 8, cy + r + 10), 180, 360, fill=SHADOW)
    d.pieslice((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=GREEN, outline=INK, width=5)
    d.line((cx, cy, cx, cy + r * .9), fill=INK, width=8)
    d.arc((cx - r * .25, cy + r * .7, cx + 4, cy + r * 1.05), 0, 180, fill=INK, width=8)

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

def date_tile(fr, t, h0, cx, cy, size=230, top="डेडलाइन", big="15"):
    d = fr.d; k = eback(min(1, max(0, (t - h0) / .25)))
    if k <= .1: return
    s = size * k
    d.rounded_rectangle((cx - s / 2 + 8, cy - s / 2 + 10, cx + s / 2 + 8, cy + s / 2 + 10), 26, fill=SHADOW)
    d.rounded_rectangle((cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), 26, fill=(255, 255, 255), outline=RED, width=7)
    d.rectangle((cx - s / 2 + 5, cy - s / 2 + 5, cx + s / 2 - 5, cy - s / 2 + s * .27), fill=RED)
    for i in (-1, 1): d.rounded_rectangle((cx + i * s * .25 - 8, cy - s / 2 - 18, cx + i * s * .25 + 8, cy - s / 2 + 18), 6, fill=INK)
    if k > .9:
        fr.text((cx, cy - s / 2 + s * .14), top, HB(36), (255, 255, 255), anchor="mm")
        fr.text((cx, cy + s * .14), big, BK(110), INK, anchor="mm")

def counter(fr, d, x1, y0, i):
    d.rounded_rectangle((x1 - 150, y0 + 20, x1 - 30, y0 + 84), 20, fill=INK)
    fr.text((x1 - 90, y0 + 52), f"{i}/3", BK(42), (255, 210, 60), anchor="mm")

def tiplist(fr, d, t, t0, upto, active, x0, y0):
    for j in range(upto):
        n, txt = TIPS[j]; y = y0 + j * 76; on = j == active
        k = eback(min(1, (t - t0) / .35)) if on else 1
        d.rounded_rectangle((x0 + 30, y, x0 + 30 + 760 * k, y + 66), 20, fill=(255, 236, 150) if on else (255, 255, 255), outline=INK, width=4)
        if k > .8:
            d.ellipse((x0 + 42, y + 8, x0 + 92, y + 58), fill=RED); fr.text((x0 + 67, y + 33), n, BK(34), (255, 255, 255), anchor="mm")
            fr.text((x0 + 112, y + 6), txt, HB(46), INK)

def hero(fr, t, R, tag, t0):
    d = fr.d
    x0, y0, x1, y1 = 80, 370, 900, 700
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), 34, fill=SHADOW)
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=PAPER, outline=INK, width=4)
    if tag in ("hook", "loop"):
        h0 = t0 if tag == "loop" else 0.0
        fx.count_up(fr, t, h0 + .02, 15, (x0 + 40, y0 + 20), size=190, col=RED, dur=.3, font=BK)
        if t > h0 + .25: fr.text((x0 + 300, y0 + 60), "दिसंबर!", HB(90), INK)
        if t > h0 + .5:
            fx.verdict_pill(fr, t, h0 + .5, "Card + Tax: 3 बदलाव" if tag == "hook" else "बस 6 दिन दूर!", (x0 + 40, y0 + 220),
                            size=60, bg=INK, fg=(255, 210, 60), font=HB)
        date_tile(fr, t, h0 + .3, x1 - 130, y0 + 130, size=190, top="डेडलाइन", big="15")
    elif tag == "who":
        card(d, x0 + 50, y0 + 50, 1.0)
        if t > t0 + .3: chip(fr, x0 + 50, y0 + 240, "ICICI कार्ड", HB(46), BLUE, (228, 236, 252), BLUE)
        if t > t0 + .9:
            # generic tax paper
            px, py = x0 + 470, y0 + 40
            d.rectangle((px + 8, py + 10, px + 228, py + 250), fill=SHADOW)
            d.rectangle((px, py, px + 220, py + 240), fill=(255, 255, 255), outline=INK, width=5)
            fr.text((px + 110, py + 50), "टैक्स", HB(54), MAROON, anchor="mm")
            for i in range(4): d.line((px + 30, py + 110 + i * 32, px + 190 - (i % 2) * 40, py + 110 + i * 32), fill=GREY, width=8)
            fr.text((px + 250, py + 80), "+", BK(80), INK)
    elif tag in ("t1", "t1b"):
        counter(fr, d, x1, y0, 1)
        if tag == "t1":
            fr.text((x0 + 40, y0 + 20), "कार्ड बदलवाना", HB(58), INK)
            fr.text((x0 + 40, y0 + 110), "₹200", BK(110), GREY)
            fx.strike(d, t, t0 + .5, (x0 + 30, y0 + 175), (x0 + 330, y0 + 175), col=RED, width=14)
            if t > t0 + .8:
                ay = y0 + 175; d.line((x0 + 350, ay, x0 + 410, ay), fill=INK, width=12)
                d.polygon([(x0 + 435, ay), (x0 + 405, ay - 24), (x0 + 405, ay + 24)], fill=INK)
                fx.count_up(fr, t, t0 + .9, 300, (x0 + 450, y0 + 110), size=110, col=RED, dur=.35, fmt="₹{}", font=BK)
            if t > t0 + 1.5: chip(fr, x0 + 40, y0 + 240, "11 दिसंबर से · + GST", HB(46), RED, (255, 232, 228), RED)
        else:
            card(d, x0 + 60, y0 + 70, 1.1, crack=min(1, (t - t0) / .6))
            fr.text((x0 + 400, y0 + 60), "घिसा / टूटा?", HB(60), INK)
            if t > t0 + .8:
                fx.verdict_pill(fr, t, t0 + .8, "11 से पहले बदलवा लो", (x0 + 380, y0 + 170), size=48, bg=RED, font=HB)
    elif tag == "save":
        fr.text((x0 + 40, y0 + 14), "15 दिसंबर से पहले", HB(54), INK)
        counter(fr, d, x1, y0, 1)
        for j in range(3):
            y = y0 + 100 + j * 76; ok = j == 0
            d.rounded_rectangle((x0 + 30, y, x0 + 790, y + 66), 20, fill=(255, 255, 255), outline=INK, width=4)
            d.ellipse((x0 + 42, y + 8, x0 + 92, y + 58), fill=RED if ok else GREY)
            fr.text((x0 + 67, y + 33), str(j + 1), BK(34), (255, 255, 255), anchor="mm")
            if ok: fr.text((x0 + 112, y + 6), TIPS[0][1], HB(46), INK)
            else: d.rounded_rectangle((x0 + 112, y + 18, x0 + 112 + 420 + int(60 * math.sin(t * 6 + j)), y + 48), 14, fill=(236, 226, 222))
    elif tag == "t2":
        counter(fr, d, x1, y0, 2)
        fr.text((x0 + 40, y0 + 14), "कुछ ICICI कार्ड्स पर", HB(52), INK)
        ticket(d, x0 + 70, y0 + 110, 1.0); fr.text((x0 + 150, y0 + 255), "फ़्री मूवी", HB(42), INK, anchor="mm")
        umbrella(d, x0 + 470, y0 + 190, 95); fr.text((x0 + 470, y0 + 300), "फ़्री बीमा", HB(42), INK, anchor="mm")
        xmark(d, x0 + 185, y0 + 175, 70, (t - t0 - .9) / .35)
        xmark(d, x0 + 470, y0 + 175, 70, (t - t0 - 1.3) / .35)
        if t > t0 + 1.8:
            fx.verdict_pill(fr, t, t0 + 1.8, "15 से बंद", (x0 + 600, y0 + 110), size=50, bg=RED, font=HB)
    elif tag in ("t3", "t3b"):
        counter(fr, d, x1, y0, 3)
        if tag == "t3":
            fr.text((x0 + 40, y0 + 14), "Advance Tax · तीसरी किस्त", HB(52), INK)
            fx.count_up(fr, t, t0 + .4, 75, (x0 + 40, y0 + 80), size=150, col=RED, dur=.45, fmt="{}%", font=BK)
            if t > t0 + 1.1: fr.text((x0 + 420, y0 + 95), "साल के टैक्स का", HB(48), INK)
            if t > t0 + 1.6: chip(fr, x0 + 420, y0 + 165, "15 दिसंबर", HB(44), RED, (255, 232, 228), RED)
            # cumulative instalment bar (75% filled)
            bx, by, bw = x0 + 40, y0 + 262, 740
            d.rounded_rectangle((bx, by, bx + bw, by + 46), 16, fill=(240, 230, 226), outline=INK, width=4)
            k = eout((t - t0 - .5) / .8)
            if k > 0: d.rounded_rectangle((bx + 4, by + 4, bx + 4 + (bw - 8) * .75 * k, by + 42), 12, fill=RED)
        else:
            fr.text((x0 + 40, y0 + 14), "दुकान · फ़्रीलांस · किराया", HB(52), INK)
            fr.text((x0 + 40, y0 + 90), "टैक्स ₹10,000+?", HB(80), INK)
            if t > t0 + 2.0:
                fx.verdict_pill(fr, t, t0 + 2.0, "चूके = 1% महीना ब्याज", (x0 + 40, y0 + 205), size=58, bg=RED, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(46); txt = "सेव: 11 · 15 दिसंबर · टैक्स 75%"
    w = fr.d.textlength(txt, font=f) + 120
    fr.d.rounded_rectangle((90, 390, 90 + w, 490), 50, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 440, 26, fg)
    fr.text((180, 404), txt, f, fg)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=MAROON)
    d.ellipse((96, 290, 148, 342), fill=(255, 255, 255)); fr.text((122, 316), "श", HB(34), MAROON, anchor="mm")
    fr.text((166, 284), "शर्मा परिवार", HB(44), (255, 255, 255))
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

R = Reel("Trending_20261209_B", "story", LINES, tone="warm", seed=1209, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(40, 20, 28, 225), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: 15 दिसंबर की लिस्ट", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जिनका कार्ड भी है,\nऔर दुकान भी!",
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
