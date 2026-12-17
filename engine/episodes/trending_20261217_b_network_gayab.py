"""Trending Today · Kaam Ki Khabar (Reel B) · Thu 17 Dec 2026 · posts 3:43 PM IST · Group Chat (Hindi).
"नेटवर्क 1 दिन गायब? वैलिडिटी +1 दिन!" — TRAI outage-compensation rule from 1 Jan 2027.
Facts (verified):
- TRAI amendment to the Standards of Quality of Service regulations (Regulation 01122026, trai.gov.in), most changes from
  1 Jan 2027, some from 1 Apr 2027 (Beebom 2 Dec 2026; Gizbot 14 Dec 2026; Jagran English 16 Dec 2026 "New rules from Jan 1")
- Significant outage: whole district down > 4 h, or > 10% of cells in a service area down > 4 h (new)
- Compensation when a significant outage lasts > 24 h; > 12 h down in a calendar day counts as a full day
- Prepaid: validity extended by the number of outage days; postpaid: proportional rental rebate on the next bill;
  fixed broadband outages also carry rebates
- Operators must publish coverage maps (Excellent / Good / Fair / Limited) per 2G/3G/4G/5G and show 4G, 5G speeds separately
- Caveat spoken: big outages only, not everyday signal drops. No claim about how fast/automatic the credit is.
Generic unbranded chat, drawn generic phone / tower / map; no operator names, logos or real UI.
Usage: python3 episodes/trending_20261217_b_network_gayab.py OUT_DIR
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
    Line(V, "नेटवर्क एक दिन गायब? तो वैलिडिटी, एक दिन एक्स्ट्रा! एक जनवरी से।",
         "नेटवर्क 1 दिन गायब? वैलिडिटी +1 दिन! 1 जनवरी से", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "ट्राई का नया नियम। तीन बातें, नोट करो।", "TRAI का नया नियम · 3 बातें नोट करो",
         lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। बड़ा आउटेज, यानी पूरे इलाके में नेटवर्क गायब। चौबीस घंटे से ज़्यादा चला, तो मुआवज़ा।",
         "1. बड़ा आउटेज, 24 घंटे से ज़्यादा = मुआवज़ा", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, बाकी दो बातें आ रही हैं।", "सेव कर लो, बाकी 2 बातें आ रही हैं", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। एक दिन में, बारह घंटे से ज़्यादा बंद, तो पूरा एक दिन गिना जाएगा।",
         "2. एक दिन में 12 घंटे+ बंद = पूरा 1 दिन", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। प्रीपेड में, जितने दिन बंद, उतने दिन की वैलिडिटी, एक्स्ट्रा। पोस्टपेड में, बिल में छूट।",
         "3. प्रीपेड: उतने दिन वैलिडिटी एक्स्ट्रा · पोस्टपेड: बिल में छूट", lang="hi", tag="t3", sfx="pop"),
    Line(V, "और कंपनियों को, कवरेज मैप दिखाना होगा। फोर जी, फाइव जी, अलग अलग।",
         "बोनस: कवरेज मैप · 4G, 5G अलग-अलग", lang="hi", tag="bonus", sfx="pop"),
    Line(V, "ध्यान दो, ये छोटे सिग्नल ड्रॉप पर नहीं, बड़े आउटेज पर है।",
         "ध्यान दो: छोटा सिग्नल ड्रॉप नहीं, बड़ा आउटेज", lang="hi", tag="note", sfx="hit"),
    Line(V, "उस दोस्त को भेजो, जिसे नेटवर्क के लिए, छत पर जाना पड़ता है!",
         "उस दोस्त को भेजो जिसे नेटवर्क के लिए छत पर जाना पड़ता है!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि नेटवर्क एक दिन गायब, तो एक दिन एक्स्ट्रा!", "क्योंकि नेटवर्क 1 दिन गायब… तो +1 दिन!",
         lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

# generic family chat: pale lilac wallpaper, teal header (differs from 15 Dec sky/plum)
BG, PAPER, INK = (232, 224, 246), (255, 255, 252), (24, 28, 48)
TEAL, RED, GREEN, GOLD, GREY, BLUE = (16, 110, 120), (215, 45, 45), (32, 140, 90), (245, 180, 40), (150, 154, 166), (40, 95, 190)
ME, THEM = (214, 240, 236), (255, 255, 255)
SHADOW = (200, 190, 222)
WHITE = (255, 255, 255)

CHAT = [
    ("hook", "बंटी", "कल से नेटवर्क ही नहीं!", False),
    ("who", "मम्मी", "रिचार्ज के पैसे बेकार?", False),
    ("t1", "पिंकी", "1 जनवरी से मुआवज़ा मिलेगा!", True),
    ("t2", "पापा", "आधा दिन गया तो?", False),
    ("t3", "पिंकी", "12 घंटे+ = पूरा दिन!", True),
    ("bonus", "मम्मी", "मैं तो छत पर जाती हूँ!", False),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 56):
        for x in range((y // 56) % 2 * 28, W, 56): d.ellipse((x, y, x + 6, y + 6), fill=(214, 204, 236))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(196, 190, 220), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, TEAL if mine else RED)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def phone(d, cx, cy, s=1.0, bars=0, t=0.0):
    w, h = 150 * s, 270 * s
    d.rounded_rectangle((cx - w / 2 + 6, cy - h / 2 + 8, cx + w / 2 + 6, cy + h / 2 + 8), 26 * s, fill=SHADOW)
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 26 * s, fill=INK)
    d.rounded_rectangle((cx - w / 2 + 12 * s, cy - h / 2 + 22 * s, cx + w / 2 - 12 * s, cy + h / 2 - 22 * s), 14 * s, fill=(236, 242, 250))
    # signal bars
    bx, by = cx - 45 * s, cy - 20 * s
    for i in range(4):
        hh = (20 + i * 18) * s; x = bx + i * 26 * s
        d.rectangle((x, by + 70 * s - hh, x + 18 * s, by + 70 * s), fill=GREEN if i < bars else (200, 204, 214), outline=INK, width=2)
    if bars == 0:
        r = 26 * s; ox, oy = cx + 40 * s, cy - 70 * s
        d.ellipse((ox - r, oy - r, ox + r, oy + r), fill=RED, outline=INK, width=3)
        d.line((ox - r * .45, oy - r * .45, ox + r * .45, oy + r * .45), fill=WHITE, width=max(3, int(6 * s)))
        d.line((ox - r * .45, oy + r * .45, ox + r * .45, oy - r * .45), fill=WHITE, width=max(3, int(6 * s)))

def tower(d, cx, cy, s=1.0, down=True):
    pts = [(cx - 55 * s, cy + 110 * s), (cx, cy - 110 * s), (cx + 55 * s, cy + 110 * s)]
    d.line(pts, fill=INK, width=max(4, int(8 * s)))
    for k in (.35, .65):
        y = cy - 110 * s + 220 * s * k; half = 55 * s * k
        d.line((cx - half, y, cx + half, y), fill=INK, width=max(3, int(6 * s)))
    d.ellipse((cx - 16 * s, cy - 126 * s, cx + 16 * s, cy - 94 * s), fill=RED if down else GREEN, outline=INK, width=3)
    for r in (40, 70):
        col = GREY if down else GREEN
        d.arc((cx - r * s, cy - 110 * s - r * s, cx + r * s, cy - 110 * s + r * s), 200, 250, fill=col, width=max(3, int(6 * s)))
        d.arc((cx - r * s, cy - 110 * s - r * s, cx + r * s, cy - 110 * s + r * s), 290, 340, fill=col, width=max(3, int(6 * s)))
    if down:
        d.line((cx - 70 * s, cy - 40 * s, cx + 70 * s, cy + 60 * s), fill=RED, width=max(5, int(10 * s)))

def counter(fr, d, x1, y0, i):
    d.rounded_rectangle((x1 - 150, y0 + 20, x1 - 30, y0 + 84), 20, fill=INK)
    fr.text((x1 - 90, y0 + 52), f"{i}/3", BK(42), (255, 210, 60), anchor="mm")

def option(fr, d, x, y, w, h, title, sub, col, k=1.0):
    if k <= 0: return None
    yy = y + (1 - eback(min(1, k))) * 60
    d.rounded_rectangle((x + 6, yy + 8, x + w + 6, yy + h + 8), 22, fill=SHADOW)
    d.rounded_rectangle((x, yy, x + w, yy + h), 22, fill=WHITE, outline=INK, width=5)
    fr.text((x + w / 2, yy + 50), title, HB(50), INK, anchor="mm")
    d.rounded_rectangle((x + 16, yy + h - 70, x + w - 16, yy + h - 16), 18, fill=col)
    fr.text((x + w / 2, yy + h - 43), sub, HB(34), WHITE, anchor="mm")
    return yy

def hero(fr, t, R, tag, t0):
    d = fr.d
    x0, y0, x1, y1 = 80, 370, 900, 700
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), 34, fill=SHADOW)
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=PAPER, outline=INK, width=4)
    L = R.line(tag); dur = L.t1 - L.t0
    if tag in ("hook", "loop"):
        h0 = t0 if tag == "loop" else 0.0
        phone(d, x0 + 150, y0 + 165, .95, bars=0)
        fr.text((x0 + 300, y0 + 26), "नेटवर्क 1 दिन गायब?", HB(52), INK)
        fx.slam_word(fr, t, h0 + .1, "+1", (x0 + 300, y0 + 100), size=150, col=GREEN, frm=260, font=BK)
        if t > h0 + .35: fr.text((x0 + 520, y0 + 130), "दिन", HB(64), INK)
        if t > h0 + .35: fr.text((x0 + 520, y0 + 200), "वैलिडिटी", HB(48), GREEN)
        if t > h0 + .6:
            fx.verdict_pill(fr, t, h0 + .6, "1 जनवरी से", (x0 + 300, y0 + 250), size=46, bg=RED, fg=WHITE, font=HB)
    elif tag == "who":
        # tear-off calendar page
        d.rounded_rectangle((x0 + 40, y0 + 40, x0 + 300, y0 + 300), 20, fill=WHITE, outline=INK, width=5)
        d.rectangle((x0 + 40, y0 + 40, x0 + 300, y0 + 110), fill=RED, outline=INK, width=5)
        fr.text((x0 + 170, y0 + 76), "जनवरी 2027", HB(36), WHITE, anchor="mm")
        fx.count_up(fr, t, t0 + .05, 1, (x0 + 130, y0 + 110), size=170, col=INK, dur=.3, font=BK)
        fr.text((x0 + 340, y0 + 34), "TRAI का", HB(64), INK)
        fr.text((x0 + 340, y0 + 110), "नया नियम", HB(64), INK)
        if t > t0 + .7:
            fx.verdict_pill(fr, t, t0 + .7, "3 बातें नोट करो", (x0 + 340, y0 + 210), size=48, bg=TEAL, fg=WHITE, font=HB)
    elif tag in ("t1", "save"):
        counter(fr, d, x1, y0, 1)
        fr.text((x0 + 40, y0 + 18), "बड़ा आउटेज", HB(58), INK)
        tower(d, x0 + 170, y0 + 200, .9, down=True)
        if tag == "save" or t > t0 + dur * .45:
            fx.slam_word(fr, t, (t0 + dur * .45) if tag == "t1" else t0 - 1, "24+", (x0 + 330, y0 + 100), size=130, col=RED, frm=220, font=BK)
            fr.text((x0 + 610, y0 + 140), "घंटे", HB(60), INK)
        if tag == "save" or t > t0 + dur * .75:
            fx.verdict_pill(fr, t, (t0 + dur * .75) if tag == "t1" else t0 - 1, "= मुआवज़ा!", (x0 + 330, y0 + 240), size=52, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "t2":
        counter(fr, d, x1, y0, 2)
        fr.text((x0 + 40, y0 + 18), "एक दिन = 24 घंटे", HB(56), INK)
        bx0, bx1, by = x0 + 40, x1 - 40, y0 + 130
        d.rounded_rectangle((bx0, by, bx1, by + 70), 18, fill=(236, 236, 242), outline=INK, width=4)
        k = min(1, max(0, (t - t0 - .3) / (dur * .45)))
        hrs = 13 * k
        fill = bx0 + (bx1 - bx0) * hrs / 24
        if hrs > .2: d.rounded_rectangle((bx0, by, fill, by + 70), 18, fill=RED)
        mid = bx0 + (bx1 - bx0) * 12 / 24
        d.line((mid, by - 14, mid, by + 84), fill=INK, width=5)
        fr.text((mid, by + 110), "12 घंटे", HB(40), INK, anchor="mm")
        if t > t0 + dur * .7:
            fx.verdict_pill(fr, t, t0 + dur * .7, "12 घंटे+ बंद = पूरा 1 दिन", (x0 + 40, y0 + 255), size=46, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "t3":
        counter(fr, d, x1, y0, 3)
        fr.text((x0 + 40, y0 + 18), "मिलेगा क्या?", HB(56), INK)
        option(fr, d, x0 + 40, y0 + 110, 350, 190, "प्रीपेड", "वैलिडिटी + दिन", GREEN, (t - t0 - .3) / .35)
        option(fr, d, x0 + 430, y0 + 110, 350, 190, "पोस्टपेड", "बिल में छूट", BLUE, (t - t0 - dur * .5) / .35)
    elif tag == "bonus":
        fr.text((x0 + 40, y0 + 18), "बोनस: कवरेज मैप", HB(56), INK)
        cols = [(40, 160, 80), (140, 200, 90), (245, 190, 60), (225, 80, 70)]
        labs = ["Excellent", "Good", "Fair", "Limited"]
        for j in range(4):
            ts = t0 + .2 + j * .2
            if t < ts: continue
            x = x0 + 40 + j * 190; k = eback(min(1, (t - ts) / .25))
            d.rounded_rectangle((x, y0 + 110, x + 170, y0 + 110 + 110 * k), 16, fill=cols[j], outline=INK, width=4)
            if k > .9: fr.text((x + 85, y0 + 165), labs[j], F("xb", 30), INK, anchor="mm")
        if t > t0 + dur * .5:
            fx.verdict_pill(fr, t, t0 + dur * .5, "4G · 5G स्पीड अलग-अलग", (x0 + 40, y0 + 250), size=46, bg=TEAL, fg=WHITE, font=HB)
    elif tag == "note":
        d.polygon([(x0 + 150, y0 + 60), (x0 + 260, y0 + 260), (x0 + 40, y0 + 260)], fill=GOLD, outline=INK)
        d.line([(x0 + 150, y0 + 60), (x0 + 260, y0 + 260), (x0 + 40, y0 + 260), (x0 + 150, y0 + 60)], fill=INK, width=6)
        fr.text((x0 + 150, y0 + 190), "!", BK(110), INK, anchor="mm")
        fr.text((x0 + 300, y0 + 50), "छोटा सिग्नल ड्रॉप", HB(50), GREY)
        if t > t0 + .5: fx.strike(d, t, t0 + .5, (x0 + 295, y0 + 100), (x0 + 740, y0 + 80), col=RED, width=10)
        if t > t0 + dur * .5:
            fx.verdict_pill(fr, t, t0 + dur * .5, "बड़ा आउटेज: हाँ", (x0 + 300, y0 + 170), size=56, bg=GREEN, fg=WHITE, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(44); txt = "सेव: 1 जनवरी · 24 घंटे+ · 12 घंटे = 1 दिन"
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
        phone(d, 240, 640, .7, bars=int(t * 3) % 5)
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

R = Reel("Trending_20261217_B", "cctv", LINES, tone="warm", seed=1217, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(10, 50, 56, 228), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: बाकी 2 बातें आ रही हैं", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="उस दोस्त को भेजो", body="जिसे नेटवर्क के लिए\nछत पर जाना पड़ता है!",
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
