"""Trending Today · Kaam Ki Khabar (Reel B) · Tue 29 Dec 2026 · posts 3:43 PM IST · Group Chat (Hindi).
"1 जनवरी से गाड़ी बेचने का नियम बदला! 10 दिन में वापस" — used-vehicle sale via authorised dealers.
Facts (verified):
- Central Motor Vehicles (Eighteenth Amendment) Rules, 2026 (MoRTH), effective 1 Jan 2027 (Upstox News; IBTimes India;
  Sanskriti IAS Jan-2027 rules list)
- Owner hands vehicle to an authorised dealer -> submits Form 29C (electronically); owner can take the vehicle back
  within 10 days; in those 10 days no Form 30 transfer and no move to another dealer (Upstox; IBTimes)
- Not sold / no Form 30 within 6 months of Form 29C -> ownership automatically passes to the dealer holding it;
  the 6 months don't restart on dealer moves (Upstox; IBTimes)
- Ineligible: invalid registration, insurance or PUC; pending challans, unpaid tax / user fees; hypothecation/lease
  (Upstox; IBTimes)
- Dealer-to-dealer moves via Form 29CA on VAHAN, max 2 times before Form 30; owner informed electronically (Upstox; IBTimes)
Generic unbranded family chat; drawn car / form / calendar / key; no VAHAN or ministry logo, no app UI clone, no car brand.
Usage: python3 episodes/trending_20261229_b_gaadi_10_din.py OUT_DIR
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
    Line(V, "एक जनवरी से, गाड़ी बेचने का, नियम बदला! दस दिन में, गाड़ी वापस!",
         "1 जनवरी से गाड़ी बेचने का नियम बदला! 10 दिन में वापस", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "पापा, पुरानी गाड़ी, डीलर को देने वाले हो? तीन बातें, नोट करो।",
         "पापा, पुरानी गाड़ी डीलर को? 3 बातें नोट करो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। डीलर को गाड़ी दी, तो फ़ॉर्म, उनतीस सी, ऑनलाइन भरना होगा। फिर दस दिन तक, मन बदले, तो गाड़ी वापस।",
         "1. Form 29C भरो · 10 दिन में गाड़ी वापस ले सकते हो", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, छह महीने वाली बात, आ रही है।", "सेव कर लो, 6 महीने वाली बात आ रही है", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। छह महीने में, गाड़ी नहीं बिकी, और ट्रांसफ़र नहीं हुआ, तो गाड़ी, अपने आप, डीलर के नाम।",
         "2. 6 महीने में नहीं बिकी? गाड़ी अपने आप डीलर के नाम", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। चालान बाकी है, या बीमा, या पी यू सी, खत्म? तो डीलर को, गाड़ी दे ही नहीं पाओगे। पहले, चालान भरो।",
         "3. चालान बाकी या बीमा/PUC खत्म? पहले वो निपटाओ", lang="hi", tag="t3", sfx="pop"),
    Line(V, "और डीलर, आगे दूसरे डीलर को, ज़्यादा से ज़्यादा, दो बार दे सकता है। हर बार, आपको, खबर आएगी।",
         "डीलर से डीलर: बस 2 बार, हर बार आपको खबर", lang="hi", tag="note", sfx="hit"),
    Line(V, "ये रील, पापा को भेजो, जो इस साल, गाड़ी बदलने वाले हैं!",
         "पापा को भेजो, जो इस साल गाड़ी बदलने वाले हैं!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि एक जनवरी से, नियम बदल रहा है!", "क्योंकि 1 जनवरी से… नियम बदल रहा है!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES:
    _L.speed = SP
    if _L.gap == .35: _L.gap = .22

# generic family chat: pale lavender wallpaper, deep teal-blue header (vs 27 Dec mint/maroon, 24 Dec butter/indigo)
BG, PAPER, INK = (234, 230, 248), (255, 255, 252), (30, 26, 40)
TEAL, RED, GREEN, GOLD, GREY, BLUE = (20, 80, 110), (210, 50, 40), (32, 140, 90), (245, 180, 40), (150, 150, 160), (40, 95, 190)
ME, THEM = (222, 240, 246), (255, 255, 255)
SHADOW = (208, 202, 228)
WHITE = (255, 255, 255)
CARC = (230, 90, 60)

CHAT = [
    ("hook", "बंटी", "पापा, गाड़ी बेचने का नियम बदला!", True),
    ("who", "पापा", "अरे! मैं तो exchange करने वाला था", False),
    ("t1", "पिंकी", "10 दिन में मन बदले तो वापस!", True),
    ("t2", "पापा", "और नहीं बिकी तो?", False),
    ("t3", "मम्मी", "पहले चालान भरो जी!", False),
    ("note", "बंटी", "हर बार फ़ोन पे खबर आएगी", True),
]

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 56):
        for x in range((y // 56) % 2 * 28, W, 56): d.ellipse((x, y, x + 6, y + 6), fill=(218, 212, 238))
    return im
BASE = base()

def bubble(fr, y, who, text, mine, k):
    f = HS(48); fw = HB(28)
    tw = fr.d.textlength(text, font=f); w = min(820, tw + 60); h = 100
    x = 900 - w if mine else 80
    dy = (1 - eback(min(1, max(0, k)))) * 40
    fr.d.rounded_rectangle((x, y + dy, x + w, y + h + dy), 26, fill=ME if mine else THEM, outline=(206, 200, 214), width=2)
    fr.text((x + 30, y + 4 + dy), who, fw, TEAL if mine else RED)
    fr.text((x + 30, y + 32 + dy), text, f, INK)

def car(d, x, y, s=1.0, col=CARC):
    """generic flat hatchback, no brand"""
    def P(px, py): return (x + px * s, y + py * s)
    body = [P(0, 70), P(30, 20), P(90, 0), P(200, 0), P(260, 40), P(320, 50), P(330, 100), P(0, 100)]
    d.polygon([(a + 6, b + 8) for a, b in body], fill=SHADOW)
    d.polygon(body, fill=col, outline=INK)
    d.line(body + [body[0]], fill=INK, width=5)
    d.polygon([P(50, 50), P(95, 14), P(150, 14), P(150, 50)], fill=(200, 230, 250), outline=INK)
    d.polygon([P(165, 14), P(200, 14), P(245, 50), P(165, 50)], fill=(200, 230, 250), outline=INK)
    for wx in (75, 255):
        cx, cy = P(wx, 100)
        r = 34 * s
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK)
        d.ellipse((cx - r * .45, cy - r * .45, cx + r * .45, cy + r * .45), fill=GREY)
    d.ellipse((P(305, 60)[0], P(305, 60)[1], P(322, 77)[0], P(322, 77)[1]), fill=GOLD, outline=INK)

def form(fr, d, x, y, s=1.0, title="Form 29C"):
    w, h = 250 * s, 300 * s
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 14, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 14, fill=WHITE, outline=INK, width=5)
    fr.text((x + w / 2, y + 40 * s), title, BK(int(38 * s)), TEAL, anchor="mm")
    for j in range(4):
        yy = y + (90 + j * 46) * s
        d.rectangle((x + 24 * s, yy, x + 50 * s, yy + 26 * s), outline=INK, width=3)
        d.line((x + 64 * s, yy + 14 * s, x + w - 26 * s, yy + 14 * s), fill=GREY, width=6)

def calendar(fr, d, x, y, n, sub="दिन", col=RED, s=1.0):
    w, h = 220 * s, 220 * s
    d.rounded_rectangle((x + 6, y + 8, x + w + 6, y + h + 8), 18, fill=SHADOW)
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=WHITE, outline=INK, width=5)
    d.rounded_rectangle((x, y, x + w, y + 58 * s), 18, fill=col, outline=INK, width=5)
    d.rectangle((x + 3, y + 40 * s, x + w - 3, y + 58 * s), fill=col)
    for rx in (x + 55 * s, x + w - 55 * s): d.rounded_rectangle((rx - 8, y - 16, rx + 8, y + 22), 6, fill=INK)
    fr.text((x + w / 2, y + 120 * s), str(n), BK(int(96 * s)), INK, anchor="mm")
    fr.text((x + w / 2, y + 186 * s), sub, HB(int(40 * s)), INK, anchor="mm")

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
        fx.slam_word(fr, t, h0 + .02, "1 जनवरी से", (x0 + 40, y0 + 24), size=72, col=TEAL, frm=200, font=HB)
        if t > h0 + .25: fr.text((x0 + 40, y0 + 120), "गाड़ी बेचने का", HB(58), INK)
        fx.count_up(fr, t, h0 + .05, 10, (x0 + 470, y0 + 96), size=140, col=RED, dur=.25, font=BK)
        if t > h0 + .25: fr.text((x0 + 640, y0 + 130), "दिन", HB(66), RED)
        if t > h0 + .6:
            fx.verdict_pill(fr, t, h0 + .6, "मन बदला? गाड़ी वापस!", (x0 + 40, y0 + 240), size=50, bg=TEAL, fg=WHITE, font=HB)
    elif tag == "who":
        car(d, x0 + 40, y0 + 110, 1.0)
        fr.text((x0 + 440, y0 + 30), "पापा,", HB(64), INK)
        fr.text((x0 + 440, y0 + 110), "डीलर को गाड़ी?", HB(54), INK)
        if t > t0 + .7:
            fx.verdict_pill(fr, t, t0 + .7, "3 बातें नोट करो", (x0 + 440, y0 + 210), size=46, bg=TEAL, fg=WHITE, font=HB)
    elif tag in ("t1", "save"):
        counter(fr, d, x1, y0, 1)
        form(fr, d, x0 + 40, y0 + 18, .95)
        if tag == "save" or t > t0 + dur * .45:
            calendar(fr, d, x0 + 330, y0 + 60, 10, "दिन", RED, .95)
        if tag == "save" or t > t0 + dur * .7:
            fr.text((x0 + 580, y0 + 110), "मन बदला?", HB(48), INK)
            fx.verdict_pill(fr, t, (t0 - 5 if tag == "save" else t0 + dur * .7), "गाड़ी वापस", (x0 + 580, y0 + 180), size=46, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "t2":
        counter(fr, d, x1, y0, 2)
        calendar(fr, d, x0 + 40, y0 + 60, 6, "महीने", TEAL, .95)
        fr.text((x0 + 300, y0 + 40), "नहीं बिकी?", HB(56), INK)
        if t > t0 + dur * .45:
            car(d, x0 + 300, y0 + 140, .62)
            wob = math.sin(t * 6) * 6
            d.line((x0 + 520 + wob, y0 + 190, x0 + 580 + wob, y0 + 190), fill=RED, width=10)
            d.polygon([(x0 + 605 + wob, y0 + 190), (x0 + 575 + wob, y0 + 168), (x0 + 575 + wob, y0 + 212)], fill=RED)
            fr.text((x0 + 620, y0 + 158), "डीलर", HB(56), RED)
        if t > t0 + dur * .7:
            fx.verdict_pill(fr, t, t0 + dur * .7, "अपने आप डीलर के नाम", (x0 + 300, y0 + 250), size=42, bg=RED, fg=WHITE, font=HB)
    elif tag == "t3":
        counter(fr, d, x1, y0, 3)
        items = [("चालान बाकी", RED), ("बीमा खत्म", RED), ("PUC खत्म", RED)]
        for j, (a, col) in enumerate(items):
            if t > t0 + .2 + j * dur * .15:
                y = y0 + 40 + j * 84
                d.ellipse((x0 + 40, y + 8, x0 + 100, y + 68), fill=col, outline=INK, width=4)
                d.line((x0 + 56, y + 24, x0 + 84, y + 52), fill=WHITE, width=7)
                d.line((x0 + 84, y + 24, x0 + 56, y + 52), fill=WHITE, width=7)
                fr.text((x0 + 120, y + 2), a, HB(54), INK)
        if t > t0 + dur * .55:
            fx.verdict_pill(fr, t, t0 + dur * .55, "डीलर को नहीं दे पाओगे", (x0 + 40, y0 + 270 - 10), size=42, bg=RED, fg=WHITE, font=HB)
        if t > t0 + dur * .75:
            fx.verdict_pill(fr, t, t0 + dur * .75, "पहले भरो!", (x0 + 560, y0 + 120), size=56, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "note":
        fr.text((x0 + 40, y0 + 30), "डीलर से डीलर", HB(60), TEAL)
        fr.text((x0 + 40, y0 + 120), "ज़्यादा से ज़्यादा", HB(52), INK)
        fx.count_up(fr, t, t0 + .3, 2, (x0 + 480, y0 + 90), size=120, col=RED, dur=.3, font=BK)
        fr.text((x0 + 580, y0 + 120), "बार", HB(56), RED)
        if t > t0 + dur * .5:
            fx.verdict_pill(fr, t, t0 + dur * .5, "हर बार आपको ऑनलाइन खबर", (x0 + 40, y0 + 230), size=46, bg=GOLD, fg=INK, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = ((255, 210, 60), INK) if blink else (INK, (255, 210, 60))
    f = HB(44); txt = "सेव: 10 दिन · 6 महीने · पहले चालान"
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

R = Reel("Trending_20261229_B", "story", LINES, tone="warm", seed=1229, tail=.35)
R.cap_style = dict(fg=(255, 255, 255), hi=(255, 210, 60), bg=(16, 64, 90, 228), font="xb", who_fg=(255, 210, 60),
                   fontfile=FB, size=50, lh=62, maxchars=24)

def setup(R):
    s = R.T("save") - .1
    R.nudge = dict(text="सेव कर लो: 6 महीने वाली बात आ रही है", icon="save", at=s, dur=4.5, bg=(255, 210, 60), fg=(20, 20, 20), fontfile=FB)
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जो इस साल\nगाड़ी बदलने वाले हैं!",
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
