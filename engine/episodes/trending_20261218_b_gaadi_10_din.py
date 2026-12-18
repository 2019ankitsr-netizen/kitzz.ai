"""Trending Today · Kaam Ki Khabar (Reel B) · Fri 18 Dec 2026 · posts 3:43 PM IST · Notebook Math (Hindi).
"1 जनवरी से: पुरानी गाड़ी बेची? 10 दिन में वापस!" — used-vehicle sale-through-dealer rules from 1 Jan 2027.
Facts (PIB / MoRTH press release 16 Dec 2026, "Central Motor Vehicles (Eighteenth Amendment) Rules, 2026", VAHAN;
Daily Pioneer 17 Dec 2026 "New rules from January 1, 2027"; ETV Bharat 16 Dec 2026; Upstox; Particle):
- Effective 1 Jan 2027. Owner hands vehicle to an authorised dealer -> Form 29C online on VAHAN, no fee.
- 10 days after Form 29C: owner can take the vehicle back; dealer cannot transfer it onward in that period.
- Dealer cannot take a vehicle without valid RC, insurance or PUC, or with pending challans / tax demand / unpaid user fees,
  or under hypothecation (loan) / lease / hire-purchase.
- Not transferred via Form 30 within 6 months of Form 29C -> ownership passes to the dealer holding it.
- Dealer-to-dealer moves: Form 29CA (Rs 200), max 2 moves; owner is told electronically.
No logos/number plates/brands: drawn notebook, generic car, calendar strip, checklist, stamp-free forms.
Usage: python3 episodes/trending_20261218_b_gaadi_10_din.py OUT_DIR
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from reel import Reel, Line, F, ease, eout, eback, W, H, icon
import fx

V = os.environ.get("KITZZ_VOICE_B", "hm_omega")
SP = float(os.environ.get("KITZZ_SPEED_B", "1.25"))
FB = "/home/claude/gfonts/ofl/hind/Hind-Bold.ttf"; FSB = "/home/claude/gfonts/ofl/hind/Hind-SemiBold.ttf"
def HB(s): return ImageFont.truetype(FB, s)
def HS(s): return ImageFont.truetype(FSB, s)
def blk(s): return F("black", s)

LINES = [
    Line(V, "एक जनवरी से, गाड़ी बेचने का नियम बदला! दस दिन में, गाड़ी वापस!", "1 जनवरी से: गाड़ी बेची? 10 दिन में वापस!", lang="hi", tag="hook", sfx="hit", gap=.2),
    Line(V, "पापा, पुरानी गाड़ी, डीलर को देने का प्लान है? तो ये देख लो।", "पापा, पुरानी गाड़ी डीलर को देनी है? ये देख लो", lang="hi", tag="who", sfx="pop"),
    Line(V, "एक। गाड़ी डीलर को देते ही, वाहन पोर्टल पर, फ़ॉर्म उनतीस सी भरेगा। कोई फ़ीस नहीं।",
         "1. डीलर को देते ही Form 29C (VAHAN) · फ़ीस ₹0", lang="hi", tag="t1", sfx="pop"),
    Line(V, "सेव कर लो, पूरी लिस्ट आ रही है।", "सेव कर लो, पूरी लिस्ट आ रही है", lang="hi", tag="save", sfx="tick"),
    Line(V, "दो। दस दिन तक, डीलर गाड़ी आगे नहीं बेच सकता। मन बदला? तो गाड़ी वापस ले लो।",
         "2. 10 दिन: डीलर आगे नहीं बेच सकता · मन बदला? वापस लो", lang="hi", tag="t2", sfx="pop"),
    Line(V, "तीन। चालान बाकी, बीमा खत्म, या पी यू सी नहीं? तो डीलर, गाड़ी ले ही नहीं सकता।",
         "3. चालान बाकी? बीमा या PUC खत्म? डीलर नहीं ले सकता", lang="hi", tag="t3", sfx="pop"),
    Line(V, "और छह महीने में, नाम ट्रांसफ़र नहीं हुआ? तो गाड़ी, डीलर के नाम हो जाएगी।",
         "6 महीने में नाम ट्रांसफ़र नहीं? गाड़ी डीलर के नाम", lang="hi", tag="warn", sfx="hit"),
    Line(V, "ये रील, पापा को भेजो, जो नई गाड़ी के लिए, पुरानी बेचने वाले हैं!", "पापा को भेजो, जो नई के लिए पुरानी गाड़ी बेचने वाले हैं!", lang="hi", tag="cta", sfx="pop", gap=.2),
    Line(V, "क्योंकि एक जनवरी से, दस दिन का मौका!", "क्योंकि 1 जनवरी से… 10 दिन का मौका!", lang="hi", tag="loop", gap=.05),
]
for _L in LINES: _L.speed = SP

PAPER, LINE_C, MARGIN = (250, 248, 238), (200, 214, 236), (232, 150, 150)
INK, BLUE, RED, GREEN, HL, WHITE, GREY = (32, 30, 44), (30, 70, 170), (205, 40, 40), (30, 125, 75), (255, 228, 92), (255, 255, 255), (150, 150, 160)
SHADOW = (210, 204, 190)

def base():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(120, H, 58): d.line((0, y, W, y), fill=LINE_C, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    r = random.Random(1218)
    for _ in range(900): x, y = r.randint(0, W), r.randint(0, H); d.point((x, y), fill=(232, 226, 210))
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

def cross(d, t, t0, x, y, s, col=RED, w=8):
    if t < t0: return
    k = eout((t - t0) / .25)
    d.line((x, y, x + s * k, y + s * k), fill=col, width=w)
    if k > .5: d.line((x + s, y, x + s - s * (k - .5) * 2, y + s * (k - .5) * 2), fill=col, width=w)


def car(fr, d, x, y, s=1.0, col=(30, 70, 170), t=0.0, tag=None):
    """generic hatchback, no badge/plate text"""
    bob = math.sin(t * 6) * 3
    def P(px, py): return (x + px * s, y + py * s + bob)
    d.ellipse([P(10, 150), P(330, 182)], fill=SHADOW)
    d.polygon([P(0, 140), P(0, 90), P(40, 80), P(95, 30), P(230, 30), P(290, 80), P(340, 92), P(340, 140)], fill=col, outline=INK)
    d.polygon([P(108, 42), P(160, 42), P(160, 80), P(70, 80)], fill=(200, 230, 250), outline=INK)
    d.polygon([P(172, 42), P(222, 42), P(270, 80), P(172, 80)], fill=(200, 230, 250), outline=INK)
    for cx in (75, 265):
        d.ellipse([P(cx - 34, 112), P(cx + 34, 180)], fill=INK); d.ellipse([P(cx - 14, 132), P(cx + 14, 160)], fill=GREY)
    d.rectangle([P(140, 112), P(200, 132)], fill=WHITE, outline=INK)
    if tag: fr.text(P(170, -30), tag, HB(int(44 * s)), INK, anchor="mm")

def form(fr, d, x, y, t, t0, title, sub, col=BLUE):
    k = eback(min(1, max(0, (t - t0) / .35)))
    if k <= 0: return
    dy = (1 - k) * 80
    d.rounded_rectangle((x + 8, y + 10 + dy, x + 330 + 8, y + 400 + 10 + dy), 18, fill=SHADOW)
    d.rounded_rectangle((x, y + dy, x + 330, y + 400 + dy), 18, fill=WHITE, outline=INK, width=5)
    d.rectangle((x, y + dy, x + 330, y + 80 + dy), fill=col)
    fr.text((x + 165, y + 40 + dy), title, blk(52), WHITE, anchor="mm")
    for j in range(5):
        yy = y + 120 + j * 48 + dy
        d.line((x + 30, yy, x + 300 - (j % 2) * 60, yy), fill=GREY, width=5)
    fr.text((x + 165, y + 360 + dy), sub, HB(40), INK, anchor="mm")

def days_strip(fr, d, t, t0, x0=100, y0=620):
    """10 boxes that pen-tick themselves"""
    for i in range(10):
        x = x0 + i * 80; a = t - t0 - .25 - i * .12
        d.rounded_rectangle((x, y0, x + 70, y0 + 90), 12, fill=WHITE, outline=INK, width=4)
        fr.text((x + 35, y0 + 45), str(i + 1), blk(40), INK if a < 0 else RED, anchor="mm")
        if a > 0: pen_circle(d, t, t0 + .25 + i * .12, x + 35, y0 + 45, 30, 38, col=RED, w=5, dur=.15)

def checklist(fr, d, t, t0, items, x=100, y0=560, step=96):
    for j, it in enumerate(items):
        a = t - t0 - .4 - j * .4
        if a < 0: continue
        y = y0 + j * step
        d.rounded_rectangle((x, y, x + 64, y + 64), 12, fill=WHITE, outline=INK, width=4)
        cross(d, t, t0 + .4 + j * .4, x + 12, y + 12, 40)
        fr.text((x + 90, y - 2), it, HB(54), INK)

def tag_strip(fr, d):
    d.rounded_rectangle((90, 288, 470, 348), 14, fill=INK)
    fr.text((112, 290), "काम की खबर", HB(42), HL)

def head(fr, d, n, txt):
    d.rounded_rectangle((90, 380, 760, 470), 24, fill=HL, outline=INK, width=5)
    d.ellipse((104, 390, 174, 460), fill=RED); fr.text((139, 425), str(n), blk(48), WHITE, anchor="mm")
    fr.text((190, 390), txt, HB(52), INK)
    d.rounded_rectangle((790, 384, 910, 456), 20, fill=INK); fr.text((850, 420), f"{n}/3", blk(46), HL, anchor="mm")

def hook_vis(fr, d, t, h0, loop=False):
    fx.slam_word(fr, t, h0, "1 जनवरी", (100, 380), size=110, col=RED, font=HB)
    fx.words_in(fr, t, h0 + .15, ["गाड़ी", "बेची?"], (100, 520), size=96, col=INK, gap=.08, font=HB)
    fx.count_up(fr, t, h0 + .25, 10, (100, 640), size=230, col=BLUE, dur=.35, font=blk)
    if t > h0 + .5: fr.text((390, 700), "दिन में वापस!", HB(84), INK)
    if t > h0 + .5: underline(d, t, h0 + .55, 390, 900, 810, col=RED)
    if t > h0 + .7:
        k = eback(min(1, (t - h0 - .7) / .35))
        car(fr, d, 120 + (1 - k) * -300, 880, .95, t=t)
        # return arrow
        if k > .9:
            a = min(1, (t - h0 - 1.0) / .4); pts = [(640 + 200 * math.cos(math.pi * (1 - i / 20 * a)), 960 - 70 * math.sin(math.pi * (i / 20 * a))) for i in range(21)]
            if a > 0 and len(pts) > 1: d.line(pts, fill=RED, width=10, joint="curve")
    if loop and t > h0 + .3:
        fr.text((100, 290 + 0), "", HB(10), INK)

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
        fr.text((100, 500), "पुरानी गाड़ी", HB(80), INK); underline(d, t, t0 + .3, 100, 560, 600)
        fx.verdict_pill(fr, t, t0 + .6, "डीलर को देनी है?", (100, 640), size=80, bg=BLUE, fg=WHITE, font=HB)
        k = eback(min(1, max(0, (t - t0 - .3) / .35)))
        if k > .05: car(fr, d, 480, 820, .95 * k, col=GREEN, t=t)
    elif tag == "t1":
        head(fr, d, 1, "Form 29C · फ़ीस ₹0")
        car(fr, d, 100, 600, .8, t=t)
        if t > t0 + .3:
            a = eout(min(1, (t - t0 - .3) / .4)); d.line((400, 680, 400 + 110 * a, 680), fill=RED, width=10)
            if a > .9: d.polygon([(520, 680), (490, 660), (490, 700)], fill=RED)
        form(fr, d, 550, 520, t, t0 + .6, "29C", "VAHAN पोर्टल")
        if t > t0 + 1.4: fx.verdict_pill(fr, t, t0 + 1.4, "फ़ीस: ₹0", (100, 830), size=70, bg=GREEN, fg=WHITE, font=HB)
    elif tag == "save":
        form(fr, d, 550, 520, t, t0 - 5, "29C", "VAHAN पोर्टल")
        fx.verdict_pill(fr, t, t0 + .1, "पूरी लिस्ट?", (100, 380), size=80, bg=INK, fg=HL, font=HB)
        car(fr, d, 100, 600, .8, t=t)
    elif tag == "t2":
        head(fr, d, 2, "10 दिन: गाड़ी आपकी")
        fr.text((100, 500), "डीलर आगे नहीं बेच सकता", HB(54), INK)
        days_strip(fr, d, t, t0)
        if t > t0 + 1.6:
            fx.verdict_pill(fr, t, t0 + 1.6, "मन बदला? वापस लो!", (100, 760), size=72, bg=RED, fg=WHITE, font=HB)
            car(fr, d, 560, 870, .7, t=t)
    elif tag == "t3":
        head(fr, d, 3, "ये हो तो डीलर नहीं लेगा")
        checklist(fr, d, t, t0, ["चालान बाकी", "बीमा खत्म", "PUC नहीं", "लोन (हाइपोथिकेशन)"], y0=520, step=104)
    elif tag == "warn":
        fr.text((100, 390), "और ध्यान दो:", HB(84), INK); underline(d, t, t0 + .1, 100, 600, 500)
        fx.count_up(fr, t, t0 + .3, 6, (100, 530), size=200, col=RED, dur=.3, font=blk)
        if t > t0 + .5: fr.text((250, 580), "महीने में", HB(72), INK)
        if t > t0 + .7: fr.text((250, 670), "Form 30 = नाम ट्रांसफ़र", HB(54), BLUE)
        if t > t0 + dur * .5:
            fx.verdict_pill(fr, t, t0 + dur * .5, "वरना गाड़ी डीलर के नाम", (100, 820), size=64, bg=RED, fg=WHITE, font=HB)

def save_chip(fr, t, t0):
    blink = int((t - t0) / .45) % 2 == 0
    bg, fg = (HL, INK) if blink else (INK, HL)
    f = HB(46); txt = "सेव: 1 जनवरी · 29C · 10 दिन"
    w = fr.d.textlength(txt, font=f) + 110
    fr.d.rounded_rectangle((90, 380, 90 + w, 476), 48, fill=bg, outline=fg, width=4)
    icon(fr.d, "save", 140, 428, 24, fg)
    fr.text((180, 392), txt, f, fg)

R = Reel("Trending_20261218_B", "swiss", LINES, tone="warm", seed=1218)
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
    R.cta = dict(at=R.T("cta"), until=R.line("loop").t0 + .1, icon="send", head="पापा को भेजो", body="जो नई के लिए\nपुरानी गाड़ी बेचने वाले हैं!",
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
