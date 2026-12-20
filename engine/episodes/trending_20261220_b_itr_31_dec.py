"""Trending Today · Kaam Ki Khabar (Reel B) · Sun 20 Dec 2026 · posts 3:43 PM IST · Group Chat (Hindi).
"31 दिसंबर लास्ट डेट! ITR के 11 दिन बचे" — belated / revised ITR window for FY 2025-26 (AY 2026-27).
Facts (verified):
- Belated return deadline 31 Dec 2026; late fee (234F) Rs 5,000, Rs 1,000 if total income <= Rs 5 lakh
  (careerindia.com belated-itr-filing-ay-2026-27; Business Today 26 Nov 2026)
- Revised return: free till 31 Dec 2026; 1 Jan - 31 Mar 2027 attracts a fee under new section 234I (Rs 1,000 / Rs 5,000)
  - Budget 2026 extended the revision window to 12 months (Business Today 26 Nov 2026)
- After that only the updated return (ITR-U): additional tax 25% (yr 1) / 50% (yr 2), no refund claim (careerindia)
- Belated return cannot carry forward business / capital losses (careerindia)
Generic unbranded chat, drawn calendar / form / rupee coins; no tax-portal UI, logos or real people.
Usage: python3 episodes/trending_20261220_b_itr_31_dec.py OUT_DIR
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.35"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)
def BK(s): return F("black", s)

LINES = [
    Line(V, "इकत्तीस दिसंबर, लास्ट डेट! आई टी आर के, बस ग्यारह दिन बचे हैं।",
         "31 दिसंबर लास्ट डेट! ITR के बस 11 दिन बचे", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "भैया, आई टी आर भरना भूल गए? या रिटर्न में गलती है? तीन बातें, नोट करो।",
         "भैया, ITR भूल गए? या गलती है? 3 बातें नोट करो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। लेट रिटर्न, इकत्तीस दिसंबर तक। फ़ीस, पाँच हज़ार। पाँच लाख तक की इनकम पर, एक हज़ार।",
         "1. लेट ITR: 31 दिसंबर तक · फ़ीस ₹5,000 (₹5 लाख तक: ₹1,000)", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, बाकी दो बातें आ रही हैं।", "सेव कर लो, बाकी 2 बातें आ रही हैं", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। रिटर्न में गलती? इकत्तीस दिसंबर तक सुधारो, कोई फ़ीस नहीं। एक जनवरी से, फ़ीस लगेगी।",
         "2. गलती सुधारो: 31 दिसंबर तक फ़्री · 1 जनवरी से फ़ीस", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। उसके बाद, सिर्फ़ अपडेटेड रिटर्न। पच्चीस से पचास परसेंट, एक्स्ट्रा टैक्स। रिफ़ंड भी नहीं।",
         "3. फिर सिर्फ़ ITR-U: 25-50% एक्स्ट्रा टैक्स · रिफ़ंड नहीं", lang="hi", tag="t3", sfx="pop"),
    Line(V, "और लेट रिटर्न में, शेयर का नुकसान, अगले साल नहीं ले जा सकते।",
         "ध्यान दो: लेट रिटर्न में शेयर का लॉस आगे नहीं जाएगा", lang="hi", tag="note", sfx="hit"),
    Line(V, "ये रील, भैया को भेजो, जो हर साल बोलते हैं, कल भर दूँगा!",
         "भैया को भेजो जो हर साल बोलते हैं 'कल भर दूँगा'!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि इकत्तीस दिसंबर, लास्ट डेट!", "क्योंकि 31 दिसंबर… लास्ट डेट!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

# generic family chat: mint wallpaper, indigo header (differs from 17 Dec lilac/teal)
BG, PAPER, INK = (222, 242, 230), (255, 255, 252), (24, 28, 48)
TEAL, RED, GREEN, GOLD, GREY, BLUE = (52, 60, 150), (215, 45, 45), (32, 140, 90), (245, 180, 40), (150, 154, 166), (40, 95, 190)
ME, THEM = (226, 232, 252), (255, 255, 255)
SHADOW = (190, 214, 200)
WHITE = (255, 255, 255)

CHAT = [
    ("hook", "बंटी", "ITR? कल भर दूँगा", False),
    ("who", "मम्मी", "पिछले साल भी यही बोला था!", False),
    ("t1", "पिंकी", "31 दिसंबर लास्ट डेट है!", True),
    ("t2", "पापा", "गलती हो तो?", False),
    ("t3", "पिंकी", "31 तक फ़्री में सुधारो!", True),
    ("note", "मम्मी", "बंटी, अभी भरो!", False),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 56):
        for x in range((y // 56) % 2 * 28, W, 56): d.ellipse((x, y, x + 6, y + 6), fill=(200, 228, 212))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(190, 200, 220), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, TEAL if mine else RED)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def calendar(fr, d, x, y, s, day, top="दिसंबर 2026", col=RED):
    w, h = 260 * s, 260 * s
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 20, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 20, fill=WHITE, outline=INK, width=5)
    d.rectangle((x, y, x + w, y + 70 * s), fill=col, outline=INK, width=5)
    fr.text((x + w / 2, y + 36 * s), top, HB(int(34 * s)), WHITE, anchor="mm")
    fr.text((x + w / 2, y + 165 * s), day, BK(int(130 * s)), INK, anchor="mm")

def form(fr, d, x, y, t, t0, title, col=BLUE, w=300, h=320):
    k = eback(min(1, max(0, (t - t0) / .35)))
    if k <= 0: return
    dy = (1 - k) * 60
    d.rounded_rectangle((x + 8, y + 10 + dy, x + w + 8, y + h + 10 + dy), 18, fill=SHADOW)
    d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 18, fill=WHITE, outline=INK, width=5)
    d.rectangle((x, y + dy, x + w, y + 70 + dy), fill=col)
    fr.text((x + w / 2, y + 36 + dy), title, HB(46), WHITE, anchor="mm")
    for j in range(4):
        yy = y + 110 + j * 50 + dy
        d.line((x + 30, yy, x + w - 30 - (j % 2) * 60, yy), fill=GREY, width=5)

def coin(fr, d, cx, cy, r):
    d.ellipse((cx - r + 4, cy - r + 6, cx + r + 4, cy + r + 6), fill=SHADOW)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD, outline=INK, width=4)
    fr.text((cx, cy), "₹", HB(int(r * 1.1)), INK, anchor="mm")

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
        k = eback(min(1, max(0, (t - h0) / .3)))
        if k > .05: calendar(fr, d, x0 + 40, y0 + 35, max(.2, k), "31")
        fx.slam_word(fr, t, h0 + .05, "लास्ट डेट!", (x0 + 340, y0 + 30), size=96, col=RED, frm=200, font=HB)
        if t > h0 + .35:
            fx.count_up(fr, t, h0 + .35, 11, (x0 + 340, y0 + 130), size=140, col=INK, dur=.3, font=BK)
            fr.text((x0 + 560, y0 + 170), "दिन बचे", HB(60), INK)
        if t > h0 + .7:
            fx.verdict_pill(fr, t, h0 + .7, "ITR", (x0 + 340, y0 + 250), size=48, bg=BLUE, fg=WHITE, font=HB)
            fr.text((x0 + 470, y0 + 254), "FY 2025-26", HB(44), GREY)
    elif tag == "who":
        form(fr, d, x0 + 40, y0 + 20, t, t0, "ITR", BLUE, w=260, h=290)
        fr.text((x0 + 340, y0 + 30), "भैया,", HB(64), INK)
        fr.text((x0 + 340, y0 + 110), "भूल गए? गलती है?", HB(54), INK)
        if t > t0 + .7:
            fx.verdict_pill(fr, t, t0 + .7, "3 बातें नोट करो", (x0 + 340, y0 + 210), size=48, bg=TEAL, fg=WHITE, font=HB)
    elif tag in ("t1", "save"):
        counter(fr, d, x1, y0, 1)
        fr.text((x0 + 40, y0 + 18), "लेट रिटर्न", HB(58), INK)
        calendar(fr, d, x0 + 40, y0 + 110, .75, "31")
        st = t0 - 5 if tag == "save" else t0
        if t > st + .4:
            fx.count_up(fr, t, st + .4, 5000, (x0 + 300, y0 + 80), size=96, col=RED, dur=.45, fmt="₹{:,}", font=BK)
            fr.text((x0 + 300, y0 + 200), "लेट फ़ीस", HB(40), INK)
        if t > st + dur * .6:
            fx.verdict_pill(fr, t, st + dur * .6, "₹5 लाख तक इनकम: ₹1,000", (x0 + 300, y0 + 262), size=36, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "t2":
        counter(fr, d, x1, y0, 2)
        fr.text((x0 + 40, y0 + 18), "गलती सुधारो", HB(58), INK)
        # timeline: till 31 Dec free | 1 Jan - 31 Mar fee
        bx0, bx1, by = x0 + 40, x1 - 40, y0 + 130; mid = bx0 + (bx1 - bx0) * .45
        k = min(1, max(0, (t - t0 - .2) / (dur * .5)))
        d.rounded_rectangle((bx0, by, bx1, by + 70), 18, fill=(236, 236, 242), outline=INK, width=4)
        fillx = bx0 + (bx1 - bx0) * k
        d.rounded_rectangle((bx0, by, min(fillx, mid), by + 70), 18, fill=GREEN)
        if fillx > mid: d.rounded_rectangle((mid, by, fillx, by + 70), 18, fill=RED)
        d.line((mid, by - 14, mid, by + 84), fill=INK, width=5)
        fr.text((bx0 + (mid - bx0) / 2, by + 35), "फ़्री", HB(44), WHITE if k > .3 else INK, anchor="mm")
        if k > .7: fr.text((mid + (bx1 - mid) / 2, by + 35), "फ़ीस", HB(44), WHITE, anchor="mm")
        fr.text((mid, by + 110), "31 दिसंबर", HB(38), INK, anchor="mm")
        if t > t0 + dur * .72:
            fx.verdict_pill(fr, t, t0 + dur * .72, "1 जनवरी से फ़ीस", (x0 + 40, y0 + 260), size=42, bg=RED, fg=WHITE, font=HB)
    elif tag == "t3":
        counter(fr, d, x1, y0, 3)
        fr.text((x0 + 40, y0 + 18), "फिर सिर्फ़ ITR-U", HB(58), INK)
        for j in range(3):
            ts = t0 + .3 + j * .2
            if t > ts: coin(fr, d, x0 + 120 + j * 60, y0 + 190 - j * 30, 50)
        if t > t0 + .5:
            fx.slam_word(fr, t, t0 + .5, "25-50%", (x0 + 330, y0 + 100), size=110, col=RED, frm=200, font=BK)
            fr.text((x0 + 330, y0 + 215), "एक्स्ट्रा टैक्स", HB(48), INK)
        if t > t0 + dur * .7:
            fx.verdict_pill(fr, t, t0 + dur * .7, "रिफ़ंड नहीं", (x0 + 600, y0 + 210), size=44, bg=INK, fg=(255, 210, 60), font=HB)
    elif tag == "note":
        d.polygon([(x0 + 150, y0 + 60), (x0 + 260, y0 + 260), (x0 + 40, y0 + 260)], fill=GOLD, outline=INK)
        d.line([(x0 + 150, y0 + 60), (x0 + 260, y0 + 260), (x0 + 40, y0 + 260), (x0 + 150, y0 + 60)], fill=INK, width=6)
        fr.text((x0 + 150, y0 + 190), "!", BK(110), INK, anchor="mm")
        fr.text((x0 + 300, y0 + 40), "शेयर का लॉस", HB(56), INK)
        fr.text((x0 + 300, y0 + 115), "अगले साल ले जाना", HB(48), GREY)
        if t > t0 + dur * .45:
            fx.strike(d, t, t0 + dur * .45, (x0 + 295, y0 + 150), (x0 + 720, y0 + 130), col=RED, width=10)
            fx.verdict_pill(fr, t, t0 + dur * .5, "लेट रिटर्न में नहीं", (x0 + 300, y0 + 200), size=50, bg=RED, fg=WHITE, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(44); txt = "सेव: ITR 31 दिसंबर · ₹5,000 / ₹1,000"
    w = fr.d.textlength(txt, font=f) + 110
    fr.d.rounded_rectangle((90, 390, 90 + w, 488), 49, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 138, 439, 24, fg)
    fr.text((176, 405), txt, f, fg)

def scene(fr, t, R):
    fr.img = BASE.copy(); d = ImageDraw.Draw(fr.img); fr.d = d
    L = R.active(t); tag = L.tag if L else "hook"; t0 = L.t0 if L else 0
    d.rounded_rectangle((80, 280, 900, 352), 22, fill=TEAL)
    d.ellipse((96, 290, 148, 342), fill=WHITE); fr.text((122, 316), "व", HB(30), TEAL, anchor="mm")
    fr.text((166, 284), "वर्मा परिवार", HB(44), WHITE)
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

R = Reel("Trending_20261220_B", "story", LINES, tone="warm", seed=1220, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(30, 34, 90, 228), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: बाकी 2 बातें आ रही हैं", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="भैया को भेजो", body="जो हर साल बोलते हैं\n'कल भर दूँगा'!",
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
